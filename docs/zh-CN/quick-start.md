# 快速入门

[English](../quick-start.md) · **简体中文** · [Español](../es/quick-start.md) · [Português](../pt-BR/quick-start.md) · [Deutsch](../de/quick-start.md) · [Français](../fr/quick-start.md) · [Русский](../ru/quick-start.md) · [한국어](../ko/quick-start.md)

[首页](../../README.zh-CN.md)

## 检查单个文件

打开项目目录，**任选一条**命令。以下示例都会检查同一个本地 README 文件，并向 HashCheck 发送真实请求。如果想在不发送哈希值的情况下试用客户端，请运行[本地测试](../../CONTRIBUTING.zh-CN.md)。

| 语言 | 在仓库根目录运行的命令 |
| --- | --- |
| Python | `python3 clients/python/xexle_hashcheck.py file README.md` |
| JavaScript | `node clients/javascript/cli.mjs file README.md` |
| TypeScript | `node clients/typescript/cli.mts file README.md` |
| PHP | `php clients/php/cli.php file README.md` |
| Bash | `bash clients/bash/hashcheck.sh file README.md` |
| Go | `(cd clients/go && go run ./cmd/hashcheck file ../../README.md)` |
| Rust | `cargo run --locked --manifest-path clients/rust/Cargo.toml -- file README.md` |
| C# | `dotnet run --project clients/csharp -- file README.md` |
| Java | `sh clients/java/build.sh && java -cp clients/java/build:clients/java/build/gson.jar com.xexle.hashcheck.HashCheck file README.md` |

这些命令适用于 macOS 和 Linux。Java 和 Rust 首次构建时可能会下载依赖项。TypeScript 使用相邻目录中的 JavaScript 模块。请参阅[运行环境要求](../../README.zh-CN.md)。

## 更改输入

将命令末尾的 `file README.md` 替换为以下选项之一。

- `hash DIGEST [DIGEST ...]` 检查一个或多个 SHA-256 哈希值，每个值由 64 个十六进制字符组成。输出以小写哈希值为键。
- `file "my file.bin"` 检查一个普通文件。输出以本地路径为键。
- `dir ./uploads` 递归检查目录中的普通文件，跳过符号链接。如果目录为空，则直接返回 `{}`，不会发送请求。

命令成功时会输出包含[结果代码](response-codes.md)的 JSON 对象。失败时会向标准错误流输出诊断信息，并以非零状态码退出。读取输出前请先检查退出状态。不同程序也要遵守[同一 IP 地址共享的请求限制](limits.md)。

如需直接发送 HTTP 请求，请参阅 [curl 示例](api.md)。如需使用客户端库，请参阅[集成示例](../../examples/README.zh-CN.md)。
