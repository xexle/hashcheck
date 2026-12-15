# Rust

[English](README.md) · [Быстрый старт](../../docs/ru/quick-start.md)

Нужны стабильный Rust и Cargo. При первой сборке Cargo скачивает зависимости. В другом проекте добавьте `xexle-hashcheck = { path = "../hashcheck/clients/rust" }` в раздел `[dependencies]` файла Cargo.toml. Подставьте свой относительный путь.

## Запуск из этой папки

Выберите одну команду и подставьте свой путь или хеш.

```sh
cargo run --locked -- hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
cargo run --locked -- file ./example.bin
cargo run --locked -- dir ./samples
```

Результат — объект JSON с [кодами источников](../../docs/ru/response-codes.md). При ошибке клиент завершает работу с ненулевым кодом. Выдерживайте [паузу 10 секунд](../../docs/ru/limits.md) между вызовами с одного IP.

## Пример интеграции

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

Функция `hash_file(path)` вычисляет хеш локально. Метод `client.check_hashes` возвращает коды по хешам, а `client.check_directory` — по путям в UTF-8. Вызовы синхронные.
