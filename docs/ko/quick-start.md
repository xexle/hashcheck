# 빠른 시작

[English](../quick-start.md) · [简体中文](../zh-CN/quick-start.md) · [Español](../es/quick-start.md) · [Português](../pt-BR/quick-start.md) · [Deutsch](../de/quick-start.md) · [Français](../fr/quick-start.md) · [Русский](../ru/quick-start.md) · **한국어**

[홈](../../README.ko.md)

## 파일 하나 확인하기

프로젝트 폴더를 열고 명령을 **하나만** 선택하세요. 아래 예제는 모두 같은 로컬 README 파일을 확인하며 HashCheck에 실제 요청을 보냅니다. 서비스에 해시를 보내지 않고 클라이언트를 사용해 보려면 [로컬 테스트](../../CONTRIBUTING.ko.md)를 실행하세요.

| 언어 | 저장소 루트에서 실행할 명령 |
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

이 명령은 macOS와 Linux용입니다. Java와 Rust는 처음 빌드할 때 의존 패키지를 다운로드할 수 있습니다. TypeScript는 바로 옆 JavaScript 디렉터리의 모듈을 사용합니다. [실행 환경 요구 사항](../../README.ko.md)을 확인하세요.

## 입력 변경하기

명령 끝의 `file README.md`를 다음 중 하나로 바꾸세요.

- `hash DIGEST [DIGEST ...]`는 16진수 64자리로 구성된 SHA-256 해시를 하나 이상 확인합니다. 출력 키는 소문자로 변환된 해시입니다.
- `file "my file.bin"`은 일반 파일 하나를 확인합니다. 출력 키는 로컬 경로입니다.
- `dir ./uploads`는 하위 디렉터리까지 일반 파일을 확인하고 심볼릭 링크는 건너뜁니다. 빈 디렉터리인 경우 요청을 보내지 않고 `{}`를 반환합니다.

명령이 성공하면 [결과 코드](response-codes.md)가 담긴 JSON 객체를 출력합니다. 실패하면 표준 오류 스트림(stderr)에 진단 메시지를 출력하고 0이 아닌 코드로 종료합니다. 출력을 읽기 전에 종료 코드를 확인하세요. 여러 프로그램을 사용하더라도 [동일한 IP 주소에 적용되는 공통 제한](limits.md)을 지켜야 합니다.

HTTP 요청을 직접 보내려면 [curl 예제](api.md)를, 라이브러리를 사용하려면 [연동 예제](../../examples/README.ko.md)를 참고하세요.
