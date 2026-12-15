# 常见问题

[English](../faq.md) · **简体中文** · [Español](../es/faq.md) · [Português](../pt-BR/faq.md) · [Deutsch](../de/faq.md) · [Français](../fr/faq.md) · [Русский](../ru/faq.md) · [한국어](../ko/faq.md)

[首页](../../README.zh-CN.md) · [服务常见问题](https://hashcheck.xexle.com/faq?lang=zh)

## 需要密钥或付费账户吗？

公开查询免费，无需 API 密钥。[自动添加记录](validators.md)需要事先获得批准。

## 可以使用文件名、MD5 或感知哈希吗？

请根据文件的原始字节计算 SHA-256 哈希值。重命名文件不会改变哈希值。HashCheck 只查找完全匹配的记录，无法判断文件的相似程度。

## 为什么响应为空？

默认情况下，查询只返回匹配项。请先检查 `status` 和 `message`。如需每个哈希值的明确结果，请设置 `include_missing=1`，并将返回的键与输入逐一核对。请参阅 [API 错误](api.md)。

## 可以仅凭一次匹配就封禁用户吗？

匹配仅表示存在相关记录。请核查来源、具体情况和平台规则。用户提交的举报未经核实。未找到记录也不能证明文件安全。

## 可以在不访问 HashCheck 的情况下测试吗？

可以。请使用本地服务器和模拟数据[运行接口契约测试](../../CONTRIBUTING.zh-CN.md)。常规命令行操作会访问在线服务。

## 如何反馈错误记录？

请联系 [Xexle 支持团队](https://xexle.com/contact)。请勿在公开议题中发布哈希值、令牌或事件详情。
