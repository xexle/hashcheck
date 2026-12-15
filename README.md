<img src="assets/hashcheck.png" width="76" alt="">

# Xexle HashCheck

**English** · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

**Check a file against Xexle’s records without uploading it.** The clients compute SHA-256 locally and send only the digest. Public lookups are free and require no API key.

[Quick start](docs/quick-start.md) · [API reference](docs/api.md) · [OpenAPI](openapi/openapi.yaml) · [Online lookup](https://hashcheck.xexle.com/)

## Try one lookup

From the repository root, check a local file with Python 3.10 or later. No installation is needed.

```sh
python3 clients/python/xexle_hashcheck.py file README.md
```

For example, `{"README.md": 0}` means the lookup completed and the hash was absent. The actual result can change. Allow **10 seconds between requests** from the same IP, including the online form.

## Use a client

Each folder contains a library and a command-line example. Pick a language to see setup instructions and a working integration.

| Client | Requirements | Client | Requirements |
| --- | --- | --- | --- |
| [Python](clients/python/README.md) | Python 3.10+ | [Go](clients/go/README.md) | Go 1.22+ |
| [JavaScript](clients/javascript/README.md) | Node.js 24.3+ | [TypeScript](clients/typescript/README.md) | Node.js 24.3+ |
| [PHP](clients/php/README.md) | PHP 8.1+, cURL | [C#](clients/csharp/README.md) | .NET 10 |
| [Java](clients/java/README.md) | JDK 17+, Gson | [Rust](clients/rust/README.md) | Stable Rust, Cargo |
| [Bash](clients/bash/README.md) | Bash, curl, jq, OpenSSL | [HTTP](docs/api.md) | Any HTTPS client |

For a directory of user uploads, run `dir PATH`. The clients check each distinct digest once, in batches of up to 100, then map results back to the local paths. [Build a review queue](examples/README.md) without deleting or moving files.

## Read the result

| Code | Source | What it tells you |
| --- | --- | --- |
| `0` | `not_found` | No record was found. This does not establish safety. |
| `1` | `service_listed` | Xexle has a record for this digest. |
| `2` | `validator_submitted` | An approved contributor submitted it. |
| `3` | `user_reported` | A user reported it. The report is unverified. |

A match alone cannot establish that a file is harmful or illegal. Review the [source and context](docs/response-codes.md) before taking action. **An error leaves the result unknown.** Never turn a failed lookup into code `0`.

## Integrate

- [Lookup API](docs/api.md) · [Request limits](docs/limits.md) · [Examples](examples/README.md) · [AI integration guide](ai/integration.md)
- [Validator access](docs/validators.md) · [Privacy](docs/privacy.md) · [FAQ](docs/faq.md) · [Support](https://xexle.com/contact)
- [Contributing and local tests](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changes](CHANGELOG.md)

© 2026 Xexle. The [MIT license](LICENSE) covers the client software and accompanying documentation. The hosted service has its own [terms of use](https://hashcheck.xexle.com/terms).
