# Instructions for an AI coding assistant

[Home](../README.md) · [Русский](integration.ru.md)

Use this brief when adding a read-only HashCheck integration to an application.

> Choose the [client](../README.md) for the application language. Keep the user's files on their device. Calculate SHA-256 from the exact bytes using a stream. Send only digests the user has authorized for lookup. Never upload a file, its name or its path.
>
> For custom transports follow the [API reference](../docs/api.md). Use HTTPS POST form fields `hashes` and `include_missing=1`. Deduplicate lowercase digests. Check up to 100 per call and wait at least 10 seconds between calls from one IP. Coordinate concurrent workers. Leave TLS verification enabled and use timeouts.
>
> Treat network failures, denied requests, incomplete answers, nonempty messages and invalid codes as inconclusive. Respect wait instructions and stop when access is denied. Preserve all four [source labels](../docs/response-codes.md) and require human review before adverse action. Do not delete or block based solely on a match.
>
> Test with synthetic data and [the local fixture](../CONTRIBUTING.md). Do not call the live API without the operator's permission. Do not submit records, rotate credentials or log secrets. Report exactly what was tested.
