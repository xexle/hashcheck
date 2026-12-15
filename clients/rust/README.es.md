# Rust

[English](README.md) · [简体中文](README.zh-CN.md) · **Español** · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Inicio rápido](../../docs/es/quick-start.md)

Usa la versión estable de Rust y Cargo. En la primera compilación, Cargo descarga las dependencias de crates.io.

## Ejecución desde este directorio

Elige un comando y sustituye la ruta o el hash de ejemplo por el tuyo.

```sh
cargo run --locked -- hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
cargo run --locked -- file ./example.bin
cargo run --locked -- dir ./samples
```

La herramienta de línea de comandos imprime un objeto JSON con [códigos de resultado](../../docs/es/response-codes.md) numéricos. Las claves son los hashes en minúsculas para `hash` y las rutas locales para `file` y `dir`. Con `dir`, cada ruta incluye el directorio indicado. Si se produce un error, se escribe en la salida de error estándar y el proceso termina con un código distinto de cero.

El cliente envía solo hashes SHA-256 en lotes de hasta 100 valores distintos y espera 10 segundos entre lotes. Deja también [al menos 10 segundos](../../docs/es/limits.md) entre consultas independientes desde la misma IP.

## Ejemplo de integración

En el archivo Cargo.toml del otro proyecto local, añade `xexle-hashcheck = { path = "../hashcheck/clients/rust" }` en la sección `[dependencies]`. Ajusta la ruta relativa a tu copia del repositorio.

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

`client.check_hashes(&[...])` devuelve códigos indexados por hash en minúsculas. `client.check_directory(path)` devuelve códigos por ruta de archivo, incluido el directorio indicado. `hash_file(path)` calcula el SHA-256 localmente sin enviar ninguna solicitud.

Estas operaciones son síncronas. Las rutas que se usan como claves están en UTF-8. Gestiona los errores con `Result`.
