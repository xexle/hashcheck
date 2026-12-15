# Rust

**English** · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Quick start](../../docs/quick-start.md)

Use stable Rust and Cargo. Run one command from this directory. The first build downloads dependencies from crates.io.

```sh
cargo run --locked -- hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
cargo run --locked -- file ./example.bin
cargo run --locked -- dir ./samples
```

To use the library in another local project, add `xexle-hashcheck = { path = "../hashcheck/clients/rust" }` under `[dependencies]` in your Cargo.toml. Adjust the relative path to your checkout.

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

`client.check_hashes(&[...])` returns codes keyed by lowercase digest. `client.check_directory(path)` returns codes keyed by UTF-8 paths including the directory. `hash_file(path)` computes a local digest without sending a request.

These operations are synchronous. Each operation pauses ten seconds between batches. Space separate operations at least ten seconds apart on the same IP.
