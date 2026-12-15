# Interpreting matches

**English** · [简体中文](zh-CN/response-codes.md) · [Español](es/response-codes.md) · [Português](pt-BR/response-codes.md) · [Deutsch](de/response-codes.md) · [Français](fr/response-codes.md) · [Русский](ru/response-codes.md) · [한국어](ko/response-codes.md)

[Home](../README.md) · [API](api.md)

A lookup compares the SHA-256 of the exact bytes. The code identifies the source of a record.

| Code | Client label | Suggested interpretation |
| --- | --- | --- |
| 0 | `not_found` | No record found. Continue the usual safety checks. |
| 1 | `service_listed` | The Xexle list has a record. Review it under your policy. |
| 2 | `validator_submitted` | An approved submitter provided the record. Review the context. |
| 3 | `user_reported` | Unverified report. Require independent review. |

If several sources have the same digest, the service returns one code in priority order **1 → 2 → 3**. These numbers are source identifiers, not severity levels.

For example, a user's report and a validator entry for the same digest produce `2`. This alone does not prove illegality or wrongdoing. Never treat reports as a verified blocklist. A failed check remains unresolved. Code `0` is explicit only in full mode.

These meanings apply only to `/api/check`. [Submissions](validators.md) use separate write results.
