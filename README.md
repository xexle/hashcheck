<img src="assets/hashcheck.png" width="76" alt="">

# Xexle HashCheck — SHA-256 hash lookup API for content moderation

**English** · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

**Xexle HashCheck is a free API for checking whether a file’s SHA-256 hash appears in Xexle’s records.** The nine clients compute hashes locally. Files, names and paths stay on your device. Public lookups require no API key.

You can check a single file, a directory or up to **100 SHA-256 hashes per request**. For each match, HashCheck identifies the source of the record. Moderators can use that information to decide which uploads need review.

[Quick start](docs/quick-start.md) · [API reference](docs/api.md) · [OpenAPI](openapi/openapi.yaml) · [Online lookup](https://hashcheck.xexle.com/)

## Try one lookup

Run this from the repository root with Python 3.10 or later. It sends the hash of this README to the public API. No extra packages are needed.

```sh
python3 clients/python/xexle_hashcheck.py file README.md
```

For example, `{"README.md": 0}` means the lookup completed and the hash was absent. The actual result can change. Allow **10 seconds between requests** from the same IP, including the online form.

## Use a client

Each folder contains a library and a command-line example. The [quick start](docs/quick-start.md) shows how to check the same file in all nine languages.

| Client | Requirements | Client | Requirements |
| --- | --- | --- | --- |
| [Python](clients/python/README.md) | Python 3.10+ | [Go](clients/go/README.md) | Go 1.22+ |
| [JavaScript](clients/javascript/README.md) | Node.js 24.3+ | [TypeScript](clients/typescript/README.md) | Node.js 24.3+ |
| [PHP](clients/php/README.md) | PHP 8.1+, cURL | [C#](clients/csharp/README.md) | .NET 10 |
| [Java](clients/java/README.md) | JDK 17+, Gson | [Rust](clients/rust/README.md) | Stable Rust, Cargo |
| [Bash](clients/bash/README.md) | Bash, curl, jq, OpenSSL | [HTTP](docs/api.md) | Any HTTPS client |

## How can a platform use HashCheck?

- **Social networks.** Check an image before resizing it for a post. If the hash matches a user report, [queue the upload for review](examples/README.md) with the source of the report.
- **File hosting services.** Use `dir PATH` to check a folder of uploads. The clients look up each distinct hash once per run and map the results back to every local path. For 250 files with 80 distinct hashes, one lookup request is enough.
- **Messaging apps.** When a user reports an attachment, check its hash on a device that already has access to the file. The moderator can compare the result with the report without sending the attachment to HashCheck.

## Read the result

The [lookup API](docs/api.md) returns a code that identifies the source of each match. If several sources have the same hash, the API returns one code in priority order `1` → `2` → `3`. These codes identify who supplied the record. They do not measure risk.

| Code | Source | What it tells you |
| --- | --- | --- |
| `0` | `not_found` | No record was found. This does not establish safety. |
| `1` | `service_listed` | Xexle has a record for this digest. |
| `2` | `validator_submitted` | An approved contributor submitted it. |
| `3` | `user_reported` | A user reported it. The report is unverified. |

A match alone cannot establish that a file is harmful or illegal. Review the [source and context](docs/response-codes.md) before taking action. **An error leaves the result unknown.** Never turn a failed lookup into code `0`.

## Frequently asked questions

### Can HashCheck find a renamed or edited file?

Renaming a file leaves its SHA-256 hash unchanged. Recompressing an image or editing its metadata can change the file bytes and therefore its hash. HashCheck checks for exact matches and cannot find visually similar images.

### What does the API receive?

The clients send SHA-256 hashes and a lookup option over HTTPS. The service can see the connecting IP address, and identical files have the same hash. See [what leaves your device](docs/privacy.md).

### Why did the API return an empty `data` object?

A successful lookup with no matches returns an empty `data` object. By default, `/api/check` returns matches only. First check that `status` is `true` and there is no error or wait message. To get an explicit result for every accepted hash, send `include_missing=1`. See the [request and response example](docs/api.md).

### Can I replace a malware scanner with HashCheck?

No. HashCheck looks up existing records by hash. It does not examine a file’s contents or behavior. Keep your malware scans and moderation checks in place.

## Integration resources

On the [official HashCheck site](https://hashcheck.xexle.com/), see the [API documentation](https://hashcheck.xexle.com/api), [code examples](https://hashcheck.xexle.com/libraries) and [service FAQ](https://hashcheck.xexle.com/faq).

- [Lookup API](docs/api.md) · [Request limits](docs/limits.md) · [Examples](examples/README.md) · [AI integration guide](ai/integration.md)
- [Validator access](docs/validators.md) · [Privacy](docs/privacy.md) · [FAQ](docs/faq.md) · [Support](https://xexle.com/contact)
- [Contributing and local tests](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changes](CHANGELOG.md)

© 2026 Xexle. The [MIT license](LICENSE) covers the client software and accompanying documentation. The hosted service has its own [terms of use](https://hashcheck.xexle.com/terms).
