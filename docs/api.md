# Lookup API

**English** · [简体中文](zh-CN/api.md) · [Español](es/api.md) · [Português](pt-BR/api.md) · [Deutsch](de/api.md) · [Français](fr/api.md) · [Русский](ru/api.md) · [한국어](ko/api.md)

[Home](../README.md) · [OpenAPI](../openapi/openapi.yaml) · [Service documentation](https://hashcheck.xexle.com/api)

Use `https://hashcheck.xexle.com/api/check`. Public lookup is free. It accepts GET query parameters or POST form fields without authentication. Prefer POST to keep hashes out of URLs. Send a form rather than a JSON body.

## Request

This example checks the SHA-256 of the three bytes `abc`. It sends a real request.

```sh
curl --fail --silent --show-error --max-time 30 \
  --data-urlencode 'hashes=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad' \
  --data 'include_missing=1' \
  https://hashcheck.xexle.com/api/check
```

| Field | Required | Value |
| --- | --- | --- |
| `hashes` | Yes | 1–100 SHA-256 digests of 64 hexadecimal characters each. Use commas between digests. |
| `include_missing` | No | `1` requests an explicit code for each accepted hash. By default only matches appear. |
| `found_only` | No | Legacy option. `0` also requests explicit results. Prefer `include_missing=1`. |

The service also accepts whitespace and semicolons between hashes. It lowercases values, skips invalid entries, removes duplicates and stops at the limit. Validate all input first and split large requests. Do not mix form and query fields. Either `include_missing=1` or `found_only=0` enables full results.

## Response

An illustrative full response for a missing digest follows. The records can change.

```json
{
  "status": true,
  "data": {
    "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad": 0
  }
}
```

The `data` object maps each returned digest to a [source code](response-codes.md). With the default settings, a completed lookup with no matches returns `{"status":true,"data":{}}`.

## Errors and limits

```json
{"status":true,"data":{},"message":"Please wait 7 seconds before the next request."}
```

1. Stop on a network failure, an unsuccessful HTTP status or invalid JSON.
2. Require boolean `status` equal to `true`. Treat a nonempty `message` as an incomplete lookup even when `status` is true. Invalid input, rate limits and blocked access can all use this form.
3. In full mode, require an integer from 0 to 3 for every requested digest. A missing result means the check is incomplete.
4. Respect the [wait interval](limits.md). Stop on access denial. Do not infer a negative match from an error.

The examples use read-only access. The [validator API](validators.md) documents submissions and credential renewal.
