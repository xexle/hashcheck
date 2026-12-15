# Rust

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · **한국어**

[빠른 시작](../../docs/ko/quick-start.md)

안정 버전의 Rust와 Cargo를 사용하세요. 처음 빌드할 때 Cargo가 crates.io에서 의존성을 다운로드합니다.

## 현재 디렉터리에서 실행

명령 하나를 선택하고 예시 경로나 해시를 실제 값으로 바꾸세요.

```sh
cargo run --locked -- hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
cargo run --locked -- file ./example.bin
cargo run --locked -- dir ./samples
```

명령줄 도구는 숫자 [결과 코드](../../docs/ko/response-codes.md)가 담긴 JSON 객체를 출력합니다. `hash`의 키는 소문자 해시이며 `file`과 `dir`의 키는 로컬 파일 경로입니다. `dir`에서는 각 경로에 지정한 디렉터리가 포함됩니다. 오류가 발생하면 표준 오류로 메시지를 출력하고 0이 아닌 종료 코드를 반환합니다.

클라이언트는 SHA-256 해시만 전송하며, 중복을 제외하고 한 번에 최대 100개씩 보냅니다. 각 요청 사이에는 10초를 기다립니다. 같은 IP에서 따로 조회할 때도 [최소 10초 간격](../../docs/ko/limits.md)을 두세요.

## 연동 예시

다른 로컬 프로젝트의 Cargo.toml에서 `[dependencies]` 아래에 `xexle-hashcheck = { path = "../hashcheck/clients/rust" }`를 추가하세요. 로컬 저장소 위치에 맞게 상대 경로를 수정하세요.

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

`client.check_hashes(&[...])`는 소문자 해시를 키로 사용해 결과 코드를 반환합니다. `client.check_directory(path)`는 지정한 디렉터리를 포함한 파일 경로를 키로 사용합니다. `hash_file(path)`은 요청을 보내지 않고 로컬에서 SHA-256을 계산합니다.

모든 작업은 동기식입니다. 키로 사용하는 파일 경로는 UTF-8로 인코딩됩니다. `Result`로 오류를 처리하세요.
