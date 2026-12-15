# Instructions for an AI coding assistant

**English** · [简体中文](integration.zh-CN.md) · [Español](integration.es.md) · [Português](integration.pt-BR.md) · [Deutsch](integration.de.md) · [Français](integration.fr.md) · [Русский](integration.ru.md) · [한국어](integration.ko.md)

[Home](../README.md)

Use this brief when adding a read-only HashCheck integration to an application.

> Choose the [client](../README.md) for the application language. Keep the user's files on their device. Calculate SHA-256 from the exact bytes using a stream. Send only digests the user has authorized for lookup. Never upload a file, its name or its path.
>
> For custom transports follow the [API reference](../docs/api.md). Use HTTPS POST form fields `hashes` and `include_missing=1`. Deduplicate lowercase digests. Check up to 100 per call and wait at least 10 seconds between calls from one IP. Coordinate concurrent workers. Leave TLS verification enabled and use timeouts.
>
> Treat network failures, denied requests, incomplete answers, nonempty messages and invalid codes as inconclusive. Respect wait instructions and stop when access is denied. Preserve all four [source labels](../docs/response-codes.md) and require human review before adverse action. Do not delete or block based solely on a match.
>
> Test with synthetic data and [the local fixture](../CONTRIBUTING.md). Do not call the live API without the operator's permission. Do not submit records, rotate credentials or log secrets. Report exactly what was tested.
