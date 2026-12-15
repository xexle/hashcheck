<img src="assets/hashcheck.png" width="76" alt="">

# Xexle HashCheck — 用于内容审核的 SHA-256 哈希查询 API

[English](README.md) · **简体中文** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

**Xexle HashCheck 提供免费 API，可查询 Xexle 的记录中是否包含某个文件的 SHA-256 哈希值。** 九种客户端都在本地计算哈希值。文件、文件名和路径均保留在您的设备上。公开查询无需 API 密钥。

您可以检查单个文件或整个目录，也可以**每次请求查询最多 100 个 SHA-256 哈希值**。对于每个匹配项，HashCheck 都会标明记录来源，帮助审核人员判断哪些上传内容需要复核。

[快速入门](docs/zh-CN/quick-start.md) · [API 参考](docs/zh-CN/api.md) · [OpenAPI](openapi/openapi.yaml) · [在线查询](https://hashcheck.xexle.com/?lang=zh)

## 首次查询

在仓库根目录使用 Python 3.10 或更高版本运行以下命令。该命令会将这份 README 文件的哈希值发送到公开 API。无需安装额外的软件包。

```sh
python3 clients/python/xexle_hashcheck.py file README.md
```

例如，`{"README.md": 0}` 表示查询已完成，但未找到对应的哈希值。实际结果可能会变化。同一 IP 地址的请求之间应至少间隔 **10 秒**，在线表单也计入此限制。

## 选择客户端

每个目录都包含客户端库和命令行示例。[快速入门](docs/zh-CN/quick-start.md)展示了如何用九种编程语言分别检查同一个文件。

| 客户端 | 运行要求 | 客户端 | 运行要求 |
| --- | --- | --- | --- |
| [Python](clients/python/README.zh-CN.md) | Python 3.10+ | [Go](clients/go/README.zh-CN.md) | Go 1.22+ |
| [JavaScript](clients/javascript/README.zh-CN.md) | Node.js 24.3+ | [TypeScript](clients/typescript/README.zh-CN.md) | Node.js 24.3+ |
| [PHP](clients/php/README.zh-CN.md) | PHP 8.1+, cURL | [C#](clients/csharp/README.zh-CN.md) | .NET 10 |
| [Java](clients/java/README.zh-CN.md) | JDK 17+, Gson | [Rust](clients/rust/README.zh-CN.md) | 稳定版 Rust 和 Cargo |
| [Bash](clients/bash/README.zh-CN.md) | Bash, curl, jq, OpenSSL | [HTTP](docs/zh-CN/api.md) | 任意 HTTPS 客户端 |

## 平台如何使用 HashCheck？

- **社交网络。** 在调整帖子图片的尺寸之前，先检查原图。如果哈希值与用户举报的记录匹配，请将上传的图片连同举报来源一起[加入审核队列](examples/README.zh-CN.md)。
- **文件托管服务。** 使用 `dir PATH` 检查存放上传文件的目录。每次运行时，客户端都会先去除重复的哈希值。每个哈希值只查询一次，查询结果会关联到所有对应的本地路径。如果 250 个文件只有 80 个不同的哈希值，一次查询请求就足够了。
- **即时通信应用。** 当用户举报附件时，在已有权访问该文件的设备上查询其哈希值。审核人员可以将查询结果与举报内容进行比对，无需将附件发送给 HashCheck。

## 理解查询结果

[查询 API](docs/zh-CN/api.md) 会为每个匹配项返回一个来源代码。如果多个来源记录了同一个哈希值，API 会按 `1` → `2` → `3` 的优先顺序只返回一个代码。这些代码表明记录由谁提供，不代表风险等级。

| 代码 | 来源 | 含义 |
| --- | --- | --- |
| `0` | `not_found` | 未找到记录。不能据此认定文件安全。 |
| `1` | `service_listed` | Xexle 列表中有该哈希值的记录。 |
| `2` | `validator_submitted` | 记录由获准提交数据的验证者提供。 |
| `3` | `user_reported` | 记录由用户举报，尚未核实。 |

仅凭命中记录无法判断文件有害或违法。采取措施前，请核实[记录来源与具体情况](docs/zh-CN/response-codes.md)。**查询失败时，结果未知。** 切勿将失败的查询记为 `0`。

## 常见问题

### 文件重命名或编辑后，HashCheck 还能找到匹配记录吗？

重命名文件不会改变其 SHA-256 哈希值。重新压缩图片或编辑图片的元数据可能会改变文件的字节内容，进而改变哈希值。HashCheck 只查找完全匹配的哈希值，无法找出视觉上相似的图片。

### API 会收到哪些数据？

客户端通过 HTTPS 发送 SHA-256 哈希值和一个查询选项。服务可以看到发起连接的 IP 地址。内容完全相同的文件具有相同的哈希值。请参阅[哪些数据会离开设备](docs/zh-CN/privacy.md)。

### 为什么 API 返回的 `data` 对象为空？

查询成功但没有匹配项时，API 会返回空的 `data` 对象。默认情况下，`/api/check` 只返回匹配项。请先确认 `status` 为 `true`，且没有错误或等待提示。要让 API 为它接受的每个哈希值都返回明确结果，请在请求中加入 `include_missing=1`。请参阅[请求和响应示例](docs/zh-CN/api.md)。

### 可以用 HashCheck 替代恶意软件扫描工具吗？

不可以。HashCheck 根据哈希值查询现有记录，不分析文件的内容或行为。请继续执行原有的恶意软件扫描和内容审核流程。

## 集成资源

在 [HashCheck 官网](https://hashcheck.xexle.com/?lang=zh)上，您可以查看 [API 文档](https://hashcheck.xexle.com/api?lang=zh)、[代码示例](https://hashcheck.xexle.com/libraries?lang=zh)和[服务常见问题](https://hashcheck.xexle.com/faq?lang=zh)。

- [查询 API](docs/zh-CN/api.md) · [请求限制](docs/zh-CN/limits.md) · [示例](examples/README.zh-CN.md) · [AI 集成指南](ai/integration.zh-CN.md)
- [验证者权限](docs/zh-CN/validators.md) · [隐私](docs/zh-CN/privacy.md) · [常见问题](docs/zh-CN/faq.md) · [联系支持团队](https://xexle.com/contact)
- [参与贡献和本地测试](CONTRIBUTING.zh-CN.md) · [安全问题](SECURITY.zh-CN.md) · [更新日志](CHANGELOG.zh-CN.md)

© 2026 Xexle. 客户端软件和随附文档采用 [MIT 许可证](LICENSE)。使用在线服务时请遵守[使用条款](https://hashcheck.xexle.com/terms?lang=zh)。
