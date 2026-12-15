# 受信任的验证者

[English](../validators.md) · **简体中文** · [Español](../es/validators.md) · [Português](../pt-BR/validators.md) · [Deutsch](../de/validators.md) · [Français](../fr/validators.md) · [Русский](../ru/validators.md) · [한국어](../ko/validators.md)

[首页](../../README.zh-CN.md) · [申请条件](https://hashcheck.xexle.com/validators?lang=zh)

验证者是获准提交记录的参与者。请联系 [Xexle 支持团队](https://xexle.com/contact)申请，说明所属组织、使用目的、处理和共享数据的权限以及预计提交量。切勿在申请中附上访问凭据。公开查询无需令牌。

## 提交记录

请仅提交您有权处理和共享的记录。每个 IP 地址每 15 分钟可通过[公开表单](https://hashcheck.xexle.com/add?lang=zh)提交最多 3 条未经核实的举报。自动提交需事先获得批准并使用令牌。本项目提供的客户端仅支持哈希查询。

请从受信任的服务器通过 HTTPS 向 `https://hashcheck.xexle.com/api/add` 发送 POST 请求，使用以下表单字段。

| 字段 | 含义 |
| --- | --- |
| `validator` | 从安全存储中读取的当前有效令牌，不能为空 |
| `hashes` | 用英文逗号分隔的 SHA-256 哈希值，每次请求最多 10,000 个 |

两次提交之间至少间隔 5 秒。如果令牌为空，请在本地取消请求。省略令牌会触发普通用户的提交流程。检查 `status`、`message` 和 `data` 中的每一项。此处 `1` 表示写入成功，`0` 表示写入失败。即使批量提交失败，也可能有部分记录已写入。重试前请逐项核对结果。

## 轮换令牌

请从受信任的服务器向 `https://hashcheck.xexle.com/api/renew-validator` 发送 POST 请求，在 `validator` 表单字段中传入当前令牌。该操作会更换访问凭据。成功后，服务仅在 `data.validator` 中返回一次新令牌。请立即安全保存。`data.key` 是新令牌的 SHA-256 指纹。请确认 `data.old_key_removed` 等于 `1`。如果该值为 `0` 或未收到响应，请停止操作，先联系支持团队，再考虑重试。

为保持兼容，这两个写入接口也接受 GET 请求。切勿在 URL、浏览器、代码仓库、对话记录或日志中暴露凭据。[OpenAPI 定义](../../openapi/openapi.yaml)列出了写入操作推荐使用的 POST 方法。切勿在公共 API 调试工具中使用真实令牌测试这些操作。
