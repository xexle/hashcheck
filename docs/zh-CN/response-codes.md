# 如何解读匹配结果

[English](../response-codes.md) · **简体中文** · [Español](../es/response-codes.md) · [Português](../pt-BR/response-codes.md) · [Deutsch](../de/response-codes.md) · [Français](../fr/response-codes.md) · [Русский](../ru/response-codes.md) · [한국어](../ko/response-codes.md)

[首页](../../README.zh-CN.md) · [API](api.md)

服务通过比对文件原始字节的 SHA-256 哈希值进行查询。返回的代码表示记录的来源。

| 代码 | 客户端标签 | 建议解读方式 |
| --- | --- | --- |
| 0 | `not_found` | 未找到记录。请继续执行常规安全检查。 |
| 1 | `service_listed` | Xexle 列表中有此记录。请按您的政策进行审核。 |
| 2 | `validator_submitted` | 记录由获准提交数据的验证者提供。请结合具体情况审核。 |
| 3 | `user_reported` | 未经核实的用户举报。需要独立审核。 |

如果同一哈希值出现在多个来源中，服务会按 **1 → 2 → 3** 的优先顺序返回一个代码。这些数字仅标识来源，不代表严重程度。

例如，用户和验证者都提交了同一个哈希值时，服务会返回 `2`。仅凭匹配结果无法证明文件违法或任何人存在不当行为。切勿将用户举报当作已核实的封禁名单。查询失败时，结果仍然未知。只有完整模式会明确返回 `0`。

以上含义仅适用于 `/api/check`。[提交记录](validators.md)时，返回的代码表示写入结果。
