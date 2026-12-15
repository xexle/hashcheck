# 请求限制

[English](../limits.md) · **简体中文** · [Español](../es/limits.md) · [Português](../pt-BR/limits.md) · [Deutsch](../de/limits.md) · [Français](../fr/limits.md) · [Русский](../ru/limits.md) · [한국어](../ko/limits.md)

[首页](../../README.zh-CN.md) · [服务的当前限制](https://hashcheck.xexle.com/api?lang=zh)

| 操作 | 每次请求允许的有效哈希值数量 | 最短间隔 |
| --- | ---: | --- |
| 查询（网页与 API 共用） | 100 | 每个 IP 地址 10 秒 |
| [用户在线举报](https://hashcheck.xexle.com/add?lang=zh) | 3 | 每个 IP 地址 15 分钟 |
| [获批验证者提交记录](validators.md) | 10,000 | 5 秒 |

查询 215 个不同的哈希值时，先发送 100 个，至少等待 10 秒，再发送 100 个，再等待至少 10 秒，最后发送余下的 15 个。客户端会在一次调用中自动完成分批和等待。文件路径和结果保存在内存中。对于特别大的目录，建议拆分成多个较小的任务。

共用同一公网 IP 地址的调用、进程和用户共享查询限额。必要时请使用共享队列。如果服务要求等待，请按提示暂停。请求被阻止后，请停止重试。如需集成大批量查询，请联系[支持团队](https://xexle.com/contact)。
