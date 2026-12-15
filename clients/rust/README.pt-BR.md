# Rust

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · **Português** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Início rápido](../../docs/pt-BR/quick-start.md)

Use a versão estável do Rust e o Cargo. Na primeira compilação, o Cargo baixa as dependências de crates.io.

## Execução no diretório atual

Escolha um comando e substitua o caminho ou o hash de exemplo pelo seu.

```sh
cargo run --locked -- hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
cargo run --locked -- file ./example.bin
cargo run --locked -- dir ./samples
```

A ferramenta de linha de comando exibe um objeto JSON com [códigos de resultado](../../docs/pt-BR/response-codes.md) numéricos. As chaves são os hashes em minúsculas em `hash` e os caminhos locais em `file` e `dir`. Em `dir`, cada caminho inclui o diretório informado. Em caso de erro, a ferramenta grava a mensagem na saída de erro padrão e encerra com um código diferente de zero.

O cliente envia apenas hashes SHA-256 em lotes de até 100 valores distintos e aguarda 10 segundos entre os lotes. Respeite também o intervalo de [pelo menos 10 segundos](../../docs/pt-BR/limits.md) entre consultas separadas do mesmo IP.

## Exemplo de integração

No Cargo.toml do outro projeto local, adicione `xexle-hashcheck = { path = "../hashcheck/clients/rust" }` à seção `[dependencies]`. Ajuste o caminho relativo à sua cópia do repositório.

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

`client.check_hashes(&[...])` retorna códigos indexados por hash em minúsculas. `client.check_directory(path)` retorna códigos por caminho de arquivo, incluindo o diretório informado. `hash_file(path)` calcula o SHA-256 localmente sem enviar uma solicitação.

Essas operações são síncronas. Os caminhos usados como chaves estão em UTF-8. Trate os erros com `Result`.
