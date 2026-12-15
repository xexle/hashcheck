<img src="assets/hashcheck.png" width="76" alt="">

# Xexle HashCheck

[English](README.md) · **简体中文** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

**无需上传文件，即可查询 Xexle 是否收录了该文件的哈希值。** 客户端在本地计算 SHA-256，只发送哈希值。公开查询免费，无需 API 密钥。

[快速入门](docs/zh-CN/quick-start.md) · [API 参考](docs/zh-CN/api.md) · [OpenAPI](openapi/openapi.yaml) · [在线查询](https://hashcheck.xexle.com/?lang=zh)

## 首次查询

在项目根目录运行以下命令，即可检查本地文件。只需 Python 3.10 或更高版本，无需安装额外的软件包。

```sh
python3 clients/python/xexle_hashcheck.py file README.md
```

例如，`{"README.md": 0}` 表示查询已完成，但未找到对应的哈希值。实际结果可能会变化。同一 IP 地址的请求之间应至少间隔 **10 秒**，在线表单也计入此限制。

## 选择客户端

每个目录都包含客户端库和命令行示例。选择编程语言，查看安装说明和集成示例。

| 客户端 | 运行要求 | 客户端 | 运行要求 |
| --- | --- | --- | --- |
| [Python](clients/python/README.zh-CN.md) | Python 3.10+ | [Go](clients/go/README.zh-CN.md) | Go 1.22+ |
| [JavaScript](clients/javascript/README.zh-CN.md) | Node.js 24.3+ | [TypeScript](clients/typescript/README.zh-CN.md) | Node.js 24.3+ |
| [PHP](clients/php/README.zh-CN.md) | PHP 8.1+, cURL | [C#](clients/csharp/README.zh-CN.md) | .NET 10 |
| [Java](clients/java/README.zh-CN.md) | JDK 17+, Gson | [Rust](clients/rust/README.zh-CN.md) | 稳定版 Rust 和 Cargo |
| [Bash](clients/bash/README.zh-CN.md) | Bash, curl, jq, OpenSSL | [HTTP](docs/zh-CN/api.md) | 任意 HTTPS 客户端 |

要检查用户上传文件的目录，请运行 `dir PATH`。客户端对哈希值去重，每次最多查询 100 个，再将结果对应到各个本地路径。可以[创建人工审核队列](examples/README.zh-CN.md)，原文件保留在原处。

## 理解查询结果

| 代码 | 来源 | 含义 |
| --- | --- | --- |
| `0` | `not_found` | 未找到记录。不能据此认定文件安全。 |
| `1` | `service_listed` | Xexle 列表中有该哈希值的记录。 |
| `2` | `validator_submitted` | 记录由获准提交数据的验证者提供。 |
| `3` | `user_reported` | 记录由用户举报，尚未核实。 |

仅凭命中记录无法判断文件有害或违法。采取措施前，请核实[记录来源与具体情况](docs/zh-CN/response-codes.md)。**查询失败时，结果未知。** 切勿将失败的查询记为 `0`。

## 集成指南

- [查询 API](docs/zh-CN/api.md) · [请求限制](docs/zh-CN/limits.md) · [示例](examples/README.zh-CN.md) · [AI 集成指南](ai/integration.zh-CN.md)
- [验证者权限](docs/zh-CN/validators.md) · [隐私](docs/zh-CN/privacy.md) · [常见问题](docs/zh-CN/faq.md) · [联系支持团队](https://xexle.com/contact)
- [参与贡献和本地测试](CONTRIBUTING.zh-CN.md) · [安全问题](SECURITY.zh-CN.md) · [更新日志](CHANGELOG.zh-CN.md)

© 2026 Xexle. 客户端软件和随附文档采用 [MIT 许可证](LICENSE)。使用在线服务时请遵守[使用条款](https://hashcheck.xexle.com/terms?lang=zh)。
