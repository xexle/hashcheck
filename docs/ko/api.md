# 해시 조회 API

[English](../api.md) · [简体中文](../zh-CN/api.md) · [Español](../es/api.md) · [Português](../pt-BR/api.md) · [Deutsch](../de/api.md) · [Français](../fr/api.md) · [Русский](../ru/api.md) · **한국어**

[홈](../../README.ko.md) · [OpenAPI](../../openapi/openapi.yaml) · [서비스 문서 (영어)](https://hashcheck.xexle.com/api?lang=en)

`https://hashcheck.xexle.com/api/check`에서 인증 없이 무료로 해시를 조회할 수 있습니다. GET 요청의 쿼리 매개변수 또는 POST 요청의 폼 필드로 값을 전달하세요. 해시가 URL에 남지 않도록 POST 사용을 권장합니다. 데이터는 폼으로 전송하세요. JSON 요청 본문은 지원하지 않습니다.

## 요청

다음 명령은 세 바이트 `abc`의 SHA-256 해시를 조회하는 실제 요청을 보냅니다.

```sh
curl --fail --silent --show-error --max-time 30 \
  --data-urlencode 'hashes=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad' \
  --data 'include_missing=1' \
  https://hashcheck.xexle.com/api/check
```

| 필드 | 필수 여부 | 값 |
| --- | --- | --- |
| `hashes` | 필수 | 각각 64자리 16진수로 구성된 SHA-256 해시 1~100개를 쉼표로 구분합니다. |
| `include_missing` | 선택 | `1`로 설정하면 서비스가 받아들인 모든 해시에 대해 개별 코드를 반환합니다. 기본 설정에서는 일치하는 해시만 반환합니다. |
| `found_only` | 선택 | 이전 버전과의 호환을 위한 옵션입니다. `0`으로 설정해도 전체 결과를 받습니다. `include_missing=1` 사용을 권장합니다. |

공백 문자와 세미콜론도 구분자로 사용할 수 있습니다. 서비스는 값을 소문자로 변환하고 잘못된 항목을 건너뛴 뒤 중복을 제거하며, 한도에 도달하면 처리를 멈춥니다. 전송 전에 모든 입력값을 검증하고 긴 목록은 여러 묶음으로 나누세요. 폼 필드와 쿼리 매개변수를 함께 사용하지 마세요. `include_missing=1` 또는 `found_only=0` 중 하나만 지정해도 전체 결과를 받을 수 있습니다.

## 응답

일치하는 해시가 없을 때의 전체 응답 예시입니다. 서비스의 기록은 바뀔 수 있습니다.

```json
{
  "status": true,
  "data": {
    "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad": 0
  }
}
```

`data` 객체는 반환된 각 해시를 [출처 코드](response-codes.md)와 연결합니다. 기본 모드에서 조회를 완료했지만 일치하는 항목이 없으면 `{"status":true,"data":{}}`를 반환합니다.

## 오류 및 제한

```json
{"status":true,"data":{},"message":"Please wait 7 seconds before the next request."}
```

1. 네트워크에 문제가 생기거나 HTTP 상태 코드가 실패를 나타내거나 JSON이 유효하지 않으면 처리를 중단하세요.
2. `status`가 불리언 값 `true`인지 확인하세요. 이 값이 참이더라도 `message`가 비어 있지 않으면 조회가 완료되지 않은 것으로 처리하세요. 입력값이 잘못되었거나 요청 한도에 도달했거나 접근이 차단된 경우 이런 응답을 받을 수 있습니다.
3. 전체 모드에서는 요청한 해시마다 0부터 3까지의 정수가 하나씩 있는지 확인하세요. 결과가 하나라도 빠지면 조회가 완료되지 않은 것입니다.
4. [요청 간격](limits.md)을 지키세요. 접근이 거부되면 요청을 중단하세요. 오류가 발생했을 때는 일치하는 항목이 없다고 판단할 수 없습니다.

예시는 읽기 전용 조회만 수행합니다. 기록 제출 및 인증 정보 갱신 방법은 [검증자 API](validators.md)에서 확인하세요.
