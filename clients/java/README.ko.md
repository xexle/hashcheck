# Java

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · **한국어**

[빠른 시작](../../docs/ko/quick-start.md)

JDK 17 이상을 사용하세요. macOS나 Linux에서는 현재 디렉터리에서 `sh build.sh`를 실행하세요. 스크립트는 curl로 Maven Central에서 Gson 2.13.2를 다운로드하고 shasum으로 SHA-256을 검증한 뒤 클라이언트를 컴파일합니다.

## 현재 디렉터리에서 실행

명령 하나를 선택하고 예시 경로나 해시를 실제 값으로 바꾸세요.

```sh
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck file ./example.bin
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck dir ./samples
```

명령줄 도구는 숫자 [결과 코드](../../docs/ko/response-codes.md)가 담긴 JSON 객체를 출력합니다. `hash`의 키는 소문자 해시이며 `file`과 `dir`의 키는 로컬 파일 경로입니다. `dir`에서는 각 경로에 지정한 디렉터리가 포함됩니다. 오류가 발생하면 표준 오류로 메시지를 출력하고 0이 아닌 종료 코드를 반환합니다.

클라이언트는 SHA-256 해시만 전송하며, 중복을 제외하고 한 번에 최대 100개씩 보냅니다. 각 요청 사이에는 10초를 기다립니다. 같은 IP에서 따로 조회할 때도 [최소 10초 간격](../../docs/ko/limits.md)을 두세요.

## 연동 예시

다른 프로젝트에서는 [HashCheck.java](HashCheck.java)를 `com.xexle.hashcheck` 패키지에 복사하고 `com.google.code.gson:gson:2.13.2` 의존성을 추가하세요.

```java
import com.xexle.hashcheck.HashCheck;
import java.nio.file.Path;

class Example {
    public static void main(String[] args) throws Exception {
        var client = new HashCheck();
        int code = client.checkFile(Path.of("example.bin"));
        System.out.println(HashCheck.source(code));
    }
}
```

`checkHashes(Collection<String>)`는 소문자 해시를 키로 사용해 결과 코드를 반환합니다. `checkDirectory(Path)`는 지정한 디렉터리를 포함한 파일 경로를 키로 사용합니다. `HashCheck.hashFile(Path)`은 요청을 보내지 않고 로컬에서 SHA-256을 계산합니다.

예외가 발생하면 조회 실패로 처리하세요.
