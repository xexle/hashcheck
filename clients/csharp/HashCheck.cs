using System.Diagnostics;
using System.Security.Cryptography;
using System.Text.Json;

namespace Xexle;

/// <summary>Read-only SHA-256 lookups. Group files into one call to share a batch.</summary>
public sealed class HashCheck
{
    private static readonly HttpClient Http = new(new HttpClientHandler
    {
        AllowAutoRedirect = false,
        UseCookies = false
    })
    {
        Timeout = TimeSpan.FromSeconds(30),
        MaxResponseContentBufferSize = 1024 * 1024
    };

    private readonly Uri endpoint;

    public HashCheck() : this(new Uri("https://hashcheck.xexle.com/api/check")) { }

    private HashCheck(Uri endpoint) => this.endpoint = endpoint;

    public static string Source(int code) => code switch
    {
        0 => "not_found",
        1 => "service_listed",
        2 => "validator_submitted",
        3 => "user_reported",
        _ => throw new ArgumentOutOfRangeException(nameof(code))
    };

    private static bool IsRegularFile(string path)
    {
        if ((File.GetAttributes(path) & (FileAttributes.Directory | FileAttributes.ReparsePoint | FileAttributes.Device)) != 0)
            return false;
        if (OperatingSystem.IsWindows() || new FileInfo(path).Length > 0) return true;

        // .NET reports Unix FIFOs as empty files. Opening one can block indefinitely.
        var test = File.Exists("/bin/test") ? "/bin/test" : "/usr/bin/test";
        using var process = Process.Start(new ProcessStartInfo(test)
        {
            UseShellExecute = false,
            ArgumentList = { "-f", path }
        }) ?? throw new IOException("Cannot inspect file type");
        process.WaitForExit();
        return process.ExitCode == 0;
    }

    public static Task<string> HashFileAsync(string path, CancellationToken ct = default)
    {
        if (!IsRegularFile(path)) throw new IOException("Expected a regular file");
        return ReadHashAsync(path, ct);
    }

    private static async Task<string> ReadHashAsync(string path, CancellationToken ct)
    {
        await using var input = File.OpenRead(path);
        return Convert.ToHexStringLower(await SHA256.HashDataAsync(input, ct));
    }

    public async Task<int> CheckFileAsync(string path, CancellationToken ct = default)
    {
        var hash = await HashFileAsync(path, ct);
        return (await CheckHashesAsync([hash], ct))[hash];
    }

    public async Task<Dictionary<string, int>> CheckDirectoryAsync(string root, CancellationToken ct = default)
    {
        if (!Directory.Exists(root) || File.GetAttributes(root).HasFlag(FileAttributes.ReparsePoint))
            throw new IOException("Expected a directory");
        var options = new EnumerationOptions
        {
            RecurseSubdirectories = true,
            AttributesToSkip = FileAttributes.ReparsePoint | FileAttributes.Device,
            IgnoreInaccessible = false
        };
        var files = new Dictionary<string, string>();
        foreach (var path in Directory.EnumerateFiles(root, "*", options))
        {
            if (IsRegularFile(path)) files[path] = await ReadHashAsync(path, ct);
        }
        if (files.Count == 0) return [];
        var codes = await CheckHashesAsync(files.Values, ct);
        return files.ToDictionary(pair => pair.Key, pair => codes[pair.Value]);
    }

    public async Task<Dictionary<string, int>> CheckHashesAsync(IEnumerable<string> hashes, CancellationToken ct = default)
    {
        var unique = new HashSet<string>();
        foreach (var hash in hashes)
        {
            if (hash.Length != 64 || !hash.All(char.IsAsciiHexDigit))
                throw new ArgumentException("Invalid SHA-256");
            unique.Add(hash.ToLowerInvariant());
        }
        if (unique.Count == 0) throw new ArgumentException("Supply at least one SHA-256 hash");

        var results = new Dictionary<string, int>();
        foreach (var batch in unique.Chunk(100))
        {
            if (results.Count > 0) await Task.Delay(TimeSpan.FromSeconds(10), ct);
            using var form = new FormUrlEncodedContent(new Dictionary<string, string>
            {
                ["hashes"] = string.Join(",", batch),
                ["include_missing"] = "1"
            });
            using var response = await Http.PostAsync(endpoint, form, ct);
            response.EnsureSuccessStatusCode();
            using var document = JsonDocument.Parse(await response.Content.ReadAsByteArrayAsync(ct),
                new JsonDocumentOptions { AllowDuplicateProperties = false });
            var body = document.RootElement;
            if (body.GetProperty("status").ValueKind != JsonValueKind.True ||
                (body.TryGetProperty("message", out var message) && message.GetString() != ""))
                throw new InvalidDataException("Lookup incomplete. Check the request and rate limit.");

            var data = body.GetProperty("data");
            if (data.GetPropertyCount() != batch.Length)
                throw new InvalidDataException("Invalid result count");
            foreach (var hash in batch)
            {
                if (!data.TryGetProperty(hash, out var value) || !value.TryGetInt32(out var code) || code is < 0 or > 3)
                    throw new InvalidDataException("Missing or invalid result code");
                results.Add(hash, code);
            }
        }
        return results;
    }

    private static async Task<int> Main(string[] args)
    {
        try
        {
            var client = new HashCheck();
            if (Environment.GetEnvironmentVariable("HASHCHECK_TEST_PORT") is string port)
            {
                if (!port.All(char.IsAsciiDigit) || !ushort.TryParse(port, out var number) || number == 0)
                    throw new ArgumentException("Invalid test port");
                client = new HashCheck(new Uri($"http://127.0.0.1:{number}/api/check"));
            }
            Dictionary<string, int> results = args switch
            {
                ["hash", .. var hashes] => await client.CheckHashesAsync(hashes),
                ["file", var file] => new() { [file] = await client.CheckFileAsync(file) },
                ["dir", var dir] => await client.CheckDirectoryAsync(dir),
                _ => throw new ArgumentException("Usage: hash HASH [HASH...] | file PATH | dir PATH")
            };
            Console.WriteLine(JsonSerializer.Serialize(results));
            return 0;
        }
        catch (Exception ex)
        {
            Console.Error.WriteLine("HashCheck: " + ex.Message);
            return 1;
        }
    }
}
