# Rust

[English](README.md) · **简体中文** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[快速入门](../../docs/zh-CN/quick-start.md)

请使用稳定版 Rust 和 Cargo。首次构建时，Cargo 会从 crates.io 下载依赖项。

## 在当前目录运行

选择一条命令，将示例路径或哈希值替换为自己的值。

```sh
cargo run --locked -- hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
cargo run --locked -- file ./example.bin
cargo run --locked -- dir ./samples
```

命令行工具输出一个 JSON 对象，其值为数字[结果代码](../../docs/zh-CN/response-codes.md)。`hash` 使用小写哈希值作为键，`file` 和 `dir` 使用本地文件路径作为键。`dir` 返回的路径包含指定的目录。出错时，工具将错误信息写入标准错误流并以非零状态码退出。

客户端只发送 SHA-256 哈希值，每批最多 100 个不同的值，批次之间暂停 10 秒。同一 IP 地址发起的两次独立查询也要[至少间隔 10 秒](../../docs/zh-CN/limits.md)。

## 集成示例

在另一个本地项目的 Cargo.toml 中，在 `[dependencies]` 下添加 `xexle-hashcheck = { path = "../hashcheck/clients/rust" }`。请根据本地仓库的位置调整相对路径。

```rust
use std::path::Path;
use xexle_hashcheck::{source, Client, Result};

fn main() -> Result<()> {
    let client = Client::default();
    let code = client.check_file(Path::new("example.bin"))?;
    println!("{code} {}", source(code));
    Ok(())
}
```

`client.check_hashes(&[...])` 返回以小写哈希值为键的结果代码。`client.check_directory(path)` 返回以文件路径为键的结果代码，路径中包含指定的目录。`hash_file(path)` 仅在本地计算 SHA-256，不发送请求。

这些操作都是同步的。目录查询的键是 UTF-8 路径。请通过 `Result` 处理错误。
