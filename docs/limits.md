# Request limits

**English** · [简体中文](zh-CN/limits.md) · [Español](es/limits.md) · [Português](pt-BR/limits.md) · [Deutsch](de/limits.md) · [Français](fr/limits.md) · [Русский](ru/limits.md) · [한국어](ko/limits.md)

[Home](../README.md) · [Current service limits](https://hashcheck.xexle.com/api)

| Operation | Valid hashes per request | Minimum interval |
| --- | ---: | --- |
| Lookup, online and API combined | 100 | 10 seconds per IP |
| [Online user report](https://hashcheck.xexle.com/add) | 3 | 15 minutes per IP |
| [Approved validator submission](validators.md) | 10,000 | 5 seconds |

For 215 distinct digests, send 100, wait at least 10 seconds, send 100, wait again and send 15. The clients do this within one call. They keep file paths and results in memory. Split very large directories into manageable jobs.

Separate calls, processes and people behind the same public IP share the lookup limit. Use a shared queue when needed. If the service asks you to wait, pause as instructed. Do not keep retrying blocked requests. Contact [support](https://xexle.com/contact) for higher-volume integrations.
