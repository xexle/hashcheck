package com.xexle.hashcheck;

import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import com.google.gson.JsonObject;
import com.google.gson.JsonPrimitive;
import com.google.gson.Strictness;

import java.io.IOException;
import java.io.OutputStream;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.file.Files;
import java.nio.file.LinkOption;
import java.nio.file.Path;
import java.security.DigestInputStream;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.time.Duration;
import java.util.Arrays;
import java.util.Collection;
import java.util.HexFormat;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;

/** Read-only SHA-256 lookups. Use one call for all files that can share a batch. */
public final class HashCheck {
    private static final URI API = URI.create("https://hashcheck.xexle.com/api/check");
    private static final Gson JSON = new GsonBuilder().setStrictness(Strictness.STRICT).create();
    private final HttpClient http = HttpClient.newBuilder()
            .connectTimeout(Duration.ofSeconds(10))
            .followRedirects(HttpClient.Redirect.NEVER).build();
    private final URI endpoint;

    public HashCheck() {
        this(API);
    }

    private HashCheck(URI endpoint) {
        this.endpoint = endpoint;
    }

    public static String source(int code) {
        return switch (code) {
            case 0 -> "not_found";
            case 1 -> "service_listed";
            case 2 -> "validator_submitted";
            case 3 -> "user_reported";
            default -> throw new IllegalArgumentException("Unknown result code");
        };
    }

    public static String hashFile(Path file) throws IOException {
        if (!Files.isRegularFile(file, LinkOption.NOFOLLOW_LINKS)) {
            throw new IOException("Expected a regular file");
        }
        try {
            var digest = MessageDigest.getInstance("SHA-256");
            try (var input = new DigestInputStream(Files.newInputStream(file, LinkOption.NOFOLLOW_LINKS), digest)) {
                input.transferTo(OutputStream.nullOutputStream());
            }
            return HexFormat.of().formatHex(digest.digest());
        } catch (NoSuchAlgorithmException ex) {
            throw new IllegalStateException(ex);
        }
    }

    public int checkFile(Path file) throws IOException, InterruptedException {
        String hash = hashFile(file);
        return checkHashes(List.of(hash)).get(hash);
    }

    public Map<String, Integer> checkDirectory(Path root) throws IOException, InterruptedException {
        if (!Files.isDirectory(root, LinkOption.NOFOLLOW_LINKS)) {
            throw new IOException("Expected a directory");
        }
        var files = new LinkedHashMap<String, String>();
        try (var paths = Files.find(root, Integer.MAX_VALUE, (p, a) -> a.isRegularFile())) {
            var entries = paths.iterator();
            while (entries.hasNext()) {
                Path path = entries.next();
                files.put(path.toString(), hashFile(path));
            }
        }
        var results = new LinkedHashMap<String, Integer>();
        if (!files.isEmpty()) {
            var codes = checkHashes(files.values());
            files.forEach((path, hash) -> results.put(path, codes.get(hash)));
        }
        return results;
    }

    public Map<String, Integer> checkHashes(Collection<String> hashes) throws IOException, InterruptedException {
        if (hashes.isEmpty()) throw new IllegalArgumentException("Supply at least one SHA-256 hash");
        for (String hash : hashes) {
            if (!hash.matches("[a-fA-F0-9]{64}")) throw new IllegalArgumentException("Invalid SHA-256");
        }
        var unique = hashes.stream().map(h -> h.toLowerCase(Locale.ROOT)).distinct().toList();
        var results = new LinkedHashMap<String, Integer>();
        for (int start = 0; start < unique.size(); start += 100) {
            if (start > 0) Thread.sleep(10_000);
            var batch = unique.subList(start, Math.min(start + 100, unique.size()));
            var request = HttpRequest.newBuilder(endpoint).timeout(Duration.ofSeconds(30))
                    .header("Content-Type", "application/x-www-form-urlencoded")
                    .POST(HttpRequest.BodyPublishers.ofString(
                            "hashes=" + String.join("%2C", batch) + "&include_missing=1"))
                    .build();
            var response = http.send(request, HttpResponse.BodyHandlers.ofString());
            if (response.statusCode() / 100 != 2) {
                throw new IOException("HashCheck HTTP " + response.statusCode());
            }
            var body = JSON.fromJson(response.body(), JsonObject.class);
            if (body == null || !new JsonPrimitive(true).equals(body.get("status"))
                    || (body.has("message") && !new JsonPrimitive("").equals(body.get("message")))) {
                throw new IOException("Lookup incomplete. Check the request and rate limit.");
            }
            var data = body.getAsJsonObject("data");
            if (data == null || data.size() != batch.size()) throw new IOException("Invalid result count");
            for (var hash : batch) {
                var value = data.get(hash);
                if (!(value instanceof JsonPrimitive code) || !code.isNumber()
                        || !code.getAsString().matches("[0-3]")) {
                    throw new IOException("Missing or invalid result code");
                }
                results.put(hash, code.getAsInt());
            }
        }
        return results;
    }

    public static void main(String[] args) {
        try {
            var port = System.getenv("HASHCHECK_TEST_PORT");
            URI endpoint = API;
            if (port != null) {
                if (!port.matches("[0-9]{1,5}") || Integer.parseInt(port) < 1 || Integer.parseInt(port) > 65535) {
                    throw new IllegalArgumentException("Invalid test port");
                }
                endpoint = URI.create("http://127.0.0.1:" + port + "/api/check");
            }
            var client = new HashCheck(endpoint);
            Map<String, Integer> result;
            if (args.length >= 2 && args[0].equals("hash")) {
                result = client.checkHashes(Arrays.asList(args).subList(1, args.length));
            } else if (args.length == 2 && args[0].equals("file")) {
                result = Map.of(args[1], client.checkFile(Path.of(args[1])));
            } else if (args.length == 2 && args[0].equals("dir")) {
                result = client.checkDirectory(Path.of(args[1]));
            } else {
                throw new IllegalArgumentException("Usage: hash HASH [HASH...] | file PATH | dir PATH");
            }
            System.out.println(JSON.toJson(result));
        } catch (Exception ex) {
            System.err.println("HashCheck: " + ex.getMessage());
            System.exit(1);
        }
    }
}
