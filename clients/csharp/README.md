# C# / .NET

**English** · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Quick start](../../docs/quick-start.md)

Use the .NET 10 SDK. On macOS and Linux, the client uses the system `test` utility to distinguish empty files from named pipes. Build with `dotnet build -c Release` in this directory, then choose one example.

```sh
dotnet bin/Release/net10.0/HashCheck.dll hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
dotnet bin/Release/net10.0/HashCheck.dll file ./example.bin
dotnet bin/Release/net10.0/HashCheck.dll dir ./samples
```

From another .NET 10 project, add a project reference to `HashCheck.csproj` to reuse the client.

```csharp
using Xexle;

var client = new HashCheck();
int code = await client.CheckFileAsync("example.bin");
Console.WriteLine(HashCheck.Source(code));
```

`CheckHashesAsync(IEnumerable<string>)` returns codes keyed by lowercase hash. `CheckDirectoryAsync(string)` returns codes keyed by file path, including the directory. `HashCheck.HashFileAsync(string)` only computes the local hash. All async methods accept a cancellation token.

Each call pauses ten seconds between batches. Space separate calls at least ten seconds apart on the same IP. Treat exceptions as failed checks.
