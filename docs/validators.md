# Trusted validators

**English** · [简体中文](zh-CN/validators.md) · [Español](es/validators.md) · [Português](pt-BR/validators.md) · [Deutsch](de/validators.md) · [Français](fr/validators.md) · [Русский](ru/validators.md) · [한국어](ko/validators.md)

[Home](../README.md) · [Eligibility](https://hashcheck.xexle.com/validators)

A validator is an approved submitter. Contact [Xexle support](https://xexle.com/contact) to apply. Explain your organization, purpose, data rights and expected volume. Never send a credential in your application. Public lookup requires no token.

## Submissions

Only submit records you are entitled to process and share. The [public form](https://hashcheck.xexle.com/add) accepts up to three unverified reports every 15 minutes per IP. Automated submissions require approval and a token. The bundled clients only check hashes.

From a trusted server, send POST form fields over HTTPS to `https://hashcheck.xexle.com/api/add`.

| Field | Meaning |
| --- | --- |
| `validator` | Current nonempty token, supplied from protected storage |
| `hashes` | Comma-separated SHA-256 digests, up to 10,000 per request |

Wait at least five seconds between submissions. Abort locally if the token is empty. An omitted token selects the user submission flow. Check `status`, `message` and every entry in `data`. Here `1` means written and `0` means failed. A failed batch may include successful writes. Reconcile individual results before retrying.

## Token rotation

POST the current `validator` form field to `https://hashcheck.xexle.com/api/renew-validator` from a trusted server. This operation changes credentials. On success, `data.validator` contains the new secret once. Save it immediately. `data.key` is its SHA-256 fingerprint. Confirm `data.old_key_removed` equals `1`. If it is `0` or a response is lost, stop and contact support before retrying.

Both write endpoints also accept GET for compatibility. Keep credentials out of URLs, browsers, repositories, transcripts and logs. The [OpenAPI definition](../openapi/openapi.yaml) exposes the recommended POST operations for writes. Never test them with a real token in a public API explorer.
