# 연동 예제

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · **한국어**

[홈](../README.ko.md)

## 수신한 파일 검토하기

저장소 루트에서 다음 명령을 실행하세요. `./uploads`는 확인 권한이 있는 로컬 디렉터리로 바꾸세요.

```sh
python3 examples/review.py ./uploads
```

[review.py](review.py)는 [Python 클라이언트](../clients/python/README.ko.md)를 사용해 일치하는 항목마다 JSON 한 줄을 출력합니다. 아래 예제의 파일 이름과 결과는 가상 데이터입니다.

```json
{"path": "uploads/sample.bin", "review_source": "user_reported"}
```

스크립트는 파일을 변경하지 않습니다. 운영자는 조치를 취하기 전에 출처를 조사할 수 있습니다. 종료 코드가 0이고 출력이 없다면 확인한 파일 중 일치하는 항목이 없거나 디렉터리가 비어 있다는 뜻입니다. 종료 코드가 0이 아니면 검토가 완료되지 않은 것입니다. 출력에 로컬 경로가 포함되므로 접근을 제한하세요.

## 해시 두 개를 한 번에 확인하기

`clients/python`에서 실행하세요. 두 테스트 문자열은 모두 로컬에서 생성되며 API에는 해시만 전송됩니다.

```python
from hashlib import sha256
from xexle_hashcheck import HashCheck

digests = [sha256(value).hexdigest() for value in (b"alpha", b"beta")]
for result in HashCheck().check_hashes(digests).values():
    print(result.source)
```

두 예제 모두 공개 서비스를 사용합니다. 동일한 IP 주소에서 보내는 요청 사이에 최소 10초의 간격을 두세요. 오프라인에서 실행하려면 [로컬 테스트](../CONTRIBUTING.ko.md)를 참고하세요.
