# TypeScript용 HashCheck

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · **한국어**

[빠른 시작](../../docs/ko/quick-start.md)

TypeScript를 기본 지원하는 Node.js 24.3 이상을 사용하세요. 두 클라이언트가 네트워크 통신, 유효성 검사, 파일 처리 코드를 공유할 수 있도록 이 디렉터리와 [javascript](../javascript/README.ko.md)를 같은 상위 디렉터리에 두세요. 별도의 빌드나 런타임 패키지는 필요하지 않습니다.

## 현재 디렉터리에서 실행

명령 하나를 선택하고 예시 경로나 해시를 실제 값으로 바꾸세요.

```sh
node cli.mts hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
node cli.mts file ./example.bin
node cli.mts dir ./uploads
```

명령줄 도구는 숫자 [결과 코드](../../docs/ko/response-codes.md)가 담긴 JSON 객체를 출력합니다. `hash`의 키는 소문자 해시이며 `file`과 `dir`의 키는 로컬 파일 경로입니다. `dir`에서는 각 경로에 지정한 디렉터리가 포함됩니다. 오류가 발생하면 표준 오류로 메시지를 출력하고 0이 아닌 종료 코드를 반환합니다.

클라이언트는 SHA-256 해시만 전송하며, 중복을 제외하고 한 번에 최대 100개씩 보냅니다. 각 요청 사이에는 10초를 기다립니다. 같은 IP에서 따로 조회할 때도 [최소 10초 간격](../../docs/ko/limits.md)을 두세요.

## 연동 예시

[hashcheck.mts](hashcheck.mts)와 같은 디렉터리에 모듈을 저장하세요.

```ts
import { HashCheck, type FileResult } from "./hashcheck.mts";

const client = new HashCheck();
const result: FileResult = await client.inspectFile("./example.bin");
console.log(result.path, result.code, result.source);
```

`inspectFile`은 로컬 경로, 타입이 지정된 코드, [출처 이름](../../docs/ko/response-codes.md)을 반환합니다. 요청이 실패하면 프로미스가 거부됩니다. 숫자 코드만 필요하면 `checkFile`을 사용하세요. [공통 Node.js 메서드](../javascript/README.ko.md) 중 `checkHashes`는 여러 해시를 조회하고 `checkDirectory`는 디렉터리를 재귀적으로 검사합니다.

로컬에 TypeScript 5.9 이상이 설치되어 있다면 다음 명령으로 타입을 검사할 수 있습니다.

```sh
tsc --strict --noEmit --module nodenext --allowImportingTsExtensions cli.mts
```
