# 哪些数据会离开设备

[English](../privacy.md) · **简体中文** · [Español](../es/privacy.md) · [Português](../pt-BR/privacy.md) · [Deutsch](../de/privacy.md) · [Français](../fr/privacy.md) · [Русский](../ru/privacy.md) · [한국어](../ko/privacy.md)

[首页](../../README.zh-CN.md) · [使用条款](https://hashcheck.xexle.com/terms?lang=zh)

客户端在本地读取文件并计算 SHA-256。查询时会通过 HTTPS 发送哈希值和 `include_missing` 参数。文件内容、名称和路径都保留在设备上。服务可以看到 IP 地址等常规连接信息。

相同的文件可以通过哈希值关联起来。请根据实际情况将哈希值和本地报告作为敏感数据保护。只检查您有权处理的材料。限制对结果的访问，避免记录完整请求，不要在公开议题中附上真实文件或非公开的哈希值。

HashCheck 会保存提交的记录和少量元数据。为了维持服务运行和防止滥用，服务可能会处理请求时间、IP 地址、访问限制和验证者的活动信息。按日汇总的统计数据可能会无限期保留，其中不包含提交的哈希值、IP 地址或验证者凭据。集成前请阅读服务条款。
