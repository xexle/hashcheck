# AI 编程助手集成指南

[English](integration.md) · **简体中文** · [Español](integration.es.md) · [Português](integration.pt-BR.md) · [Deutsch](integration.de.md) · [Français](integration.fr.md) · [Русский](integration.ru.md) · [한국어](integration.ko.md)

[首页](../README.zh-CN.md)

在应用中集成 HashCheck 只读查询时，可以将以下说明提供给编程助手。

> 选择与应用开发语言对应的[客户端](../README.zh-CN.md)。将用户文件保留在用户设备上。以流式方式读取原始字节并计算 SHA-256。只发送用户已授权查询的哈希值。切勿上传文件、文件名或路径。
>
> 自行实现请求逻辑时，请遵循 [API 参考文档](../docs/zh-CN/api.md)。通过 HTTPS 发送 POST 请求，使用表单字段 `hashes` 和 `include_missing=1`。将哈希值转换为小写并去重。每次最多检查 100 个哈希值，同一 IP 地址的请求之间至少间隔 10 秒。协调并行任务，保持 TLS 验证开启并设置超时。
>
> 如果网络故障、请求被拒绝、响应不完整、消息非空或结果代码无效，请将结果视为无法确定。按照服务指示等待，访问被拒绝时立即停止。保留[四种来源标签](../docs/zh-CN/response-codes.md)的区别。采取可能对用户不利的措施前，必须先由人工审核。切勿仅凭匹配结果删除文件或封禁用户。
>
> 使用模拟数据和[本地测试环境](../CONTRIBUTING.zh-CN.md)进行验证。未经运营方许可，不得调用线上 API。不得提交记录、轮换凭据或将密钥等敏感信息写入日志。请准确说明实际执行的测试。
