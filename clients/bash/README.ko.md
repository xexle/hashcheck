# Bash

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · **한국어**

[빠른 시작](../../docs/ko/quick-start.md)

Bash 3.2 이상, OpenSSL, curl, jq 1.6 이상, 표준 Unix 유틸리티가 필요합니다.

## 현재 디렉터리에서 실행

명령 하나를 선택하고 예시 경로나 해시를 실제 값으로 바꾸세요.

```sh
bash hashcheck.sh hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
bash hashcheck.sh file ./example.bin
bash hashcheck.sh dir ./samples
```

명령줄 도구는 숫자 [결과 코드](../../docs/ko/response-codes.md)가 담긴 JSON 객체를 출력합니다. `hash`의 키는 소문자 해시이며 `file`과 `dir`의 키는 로컬 파일 경로입니다. `dir`에서는 각 경로에 지정한 디렉터리가 포함됩니다. 오류가 발생하면 표준 오류로 메시지를 출력하고 0이 아닌 종료 코드를 반환합니다.

클라이언트는 SHA-256 해시만 전송하며, 중복을 제외하고 한 번에 최대 100개씩 보냅니다. 각 요청 사이에는 10초를 기다립니다. 같은 IP에서 따로 조회할 때도 [최소 10초 간격](../../docs/ko/limits.md)을 두세요.

## 연동 예시

`source`로 스크립트를 불러와 함수를 재사용하세요. 종료 코드가 0이 아니면 조회에 실패한 것입니다.

```bash
source ./hashcheck.sh
path=./example.bin
result=$(hashcheck_file "$path") || exit 1
code=$(jq -er --arg path "$path" '.[$path]' <<< "$result") || exit 1
hashcheck_source "$code"
```

`hashcheck_sha256 PATH`는 로컬에서 해시를 계산하고 `hashcheck_hashes HASH [HASH ...]`는 여러 해시를 조회합니다. 디렉터리를 재귀적으로 검사하려면 `hashcheck_dir PATH`를 사용하세요. 클라이언트는 경로, 해시, 결과를 비공개 임시 디렉터리에 보관한 뒤 종료할 때 삭제합니다.
