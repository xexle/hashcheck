# Python

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · **한국어**

[빠른 시작](../../docs/ko/quick-start.md)

Python 3.10 이상을 사용하세요. 외부 패키지는 필요하지 않습니다.

## 현재 디렉터리에서 실행

```sh
python3 xexle_hashcheck.py file README.md
```

명령줄 도구는 숫자 [결과 코드](../../docs/ko/response-codes.md)가 담긴 JSON 객체를 출력합니다. `hash`의 키는 소문자 해시이며 `file`과 `dir`의 키는 로컬 파일 경로입니다. `dir`에서는 각 경로에 지정한 디렉터리가 포함됩니다. 오류가 발생하면 표준 오류로 메시지를 출력하고 0이 아닌 종료 코드를 반환합니다.

클라이언트는 SHA-256 해시만 전송하며, 중복을 제외하고 한 번에 최대 100개씩 보냅니다. 각 요청 사이에는 10초를 기다립니다. 같은 IP에서 따로 조회할 때도 [최소 10초 간격](../../docs/ko/limits.md)을 두세요.

## 연동 예시

현재 디렉터리에서 예시를 실행하거나 [xexle_hashcheck.py](xexle_hashcheck.py)를 애플리케이션에 복사하세요.

```python
from xexle_hashcheck import HashCheck, hash_file

client = HashCheck()
result = client.check_file("README.md")
print(result.code, result.source)
```

`hash_file(path)`는 오프라인에서 SHA-256을 계산하고 소문자로 반환합니다. `client.check_hashes([digest, ...])`는 각 소문자 해시를 결과에 연결합니다. `client.check_directory(path)`는 내용이 같은 파일도 경로별로 결과를 반환합니다. 각 결과에는 `code`와 `source`가 있습니다.

조회에 실패하면 **결과를 판단할 수 없습니다**. 애플리케이션에서 클라이언트를 호출하는 지점에 `LookupFailure`, `OSError`, `http.client.HTTPException`, `ValueError` 예외 처리를 추가하세요. [검토 대기열 예시](../../examples/README.ko.md)와 [소스 코드](../../examples/review.py)를 참고하세요.
