# Contributing

**English** · [简体中文](CONTRIBUTING.zh-CN.md) · [Español](CONTRIBUTING.es.md) · [Português](CONTRIBUTING.pt-BR.md) · [Deutsch](CONTRIBUTING.de.md) · [Français](CONTRIBUTING.fr.md) · [Русский](CONTRIBUTING.ru.md) · [한국어](CONTRIBUTING.ko.md)

Use synthetic data. Include a reproducible test for changes to request or response handling. Preserve the shared commands, the source codes and the distinction between a failed lookup and a missing record. Update all eight language versions together.

## Local tests

Run from the repository root on macOS or Linux with Python 3.10+ and the [toolchains for your clients](README.md).

```sh
python3 tests/docs.py
bash tests/run.sh python
```

Pass any combination of `python javascript typescript php bash go java rust csharp` to `tests/run.sh`, or omit the names to run all nine. The tests use a temporary directory and a local HTTP server. Each client waits ten real seconds between batches. The runner sets `HASHCHECK_TEST_PORT` for child commands only. Leave it unset for normal use.

The tests do not contact Xexle. Builds may fetch tools and dependencies. To validate the schema in a virtual environment, install `openapi-spec-validator==0.9.0` and run `openapi-spec-validator openapi/openapi.yaml`.

Use the [private reporting channel](SECURITY.md) for security issues. Do not post real files, private hashes, credentials or personal data.
