# 신뢰할 수 있는 검증자

[English](../validators.md) · [简体中文](../zh-CN/validators.md) · [Español](../es/validators.md) · [Português](../pt-BR/validators.md) · [Deutsch](../de/validators.md) · [Français](../fr/validators.md) · [Русский](../ru/validators.md) · **한국어**

[홈](../../README.ko.md) · [신청 요건 (영어)](https://hashcheck.xexle.com/validators?lang=en)

검증자는 기록 제출 권한을 승인받은 참여자입니다. 신청하려면 [Xexle 지원팀](https://xexle.com/contact)에 소속 조직, 제출 목적, 데이터 처리 및 공유 권한, 예상 제출량을 알려 주세요. 신청서에 인증 정보를 절대 포함하지 마세요. 공개 조회에는 토큰이 필요하지 않습니다.

## 기록 제출

처리하고 공유할 권한이 있는 기록만 제출하세요. [공개 양식 (영어)](https://hashcheck.xexle.com/add?lang=en)에서는 IP 주소당 15분에 최대 3건의 미검증 신고를 제출할 수 있습니다. 자동 제출에는 사전 승인과 토큰이 필요합니다. 이 프로젝트에서 제공하는 클라이언트는 해시 조회만 지원합니다.

신뢰할 수 있는 서버에서 HTTPS를 통해 `https://hashcheck.xexle.com/api/add`로 다음 폼 필드를 담은 POST 요청을 보내세요.

| 필드 | 의미 |
| --- | --- |
| `validator` | 안전한 저장소에서 가져온 현재 토큰. 빈 값은 사용할 수 없습니다. |
| `hashes` | 쉼표로 구분한 SHA-256 해시. 요청당 최대 10,000개입니다. |

제출 간격은 최소 5초입니다. 토큰이 비어 있으면 전송 전에 요청을 취소하세요. 토큰을 생략하면 일반 사용자 제출 절차가 적용됩니다. `status`, `message`와 `data`의 각 항목을 확인하세요. 여기서 `1`은 저장 성공, `0`은 저장 실패를 뜻합니다. 일괄 제출에 실패해도 일부 기록은 저장되었을 수 있습니다. 다시 시도하기 전에 개별 결과를 대조하세요.

## 토큰 교체

신뢰할 수 있는 서버에서 현재 토큰을 `validator` 폼 필드에 넣어 `https://hashcheck.xexle.com/api/renew-validator`로 POST 요청을 보내세요. 이 작업은 인증 정보를 변경합니다. 성공하면 `data.validator`에 새 토큰이 한 번만 표시됩니다. 즉시 안전한 곳에 저장하세요. `data.key`는 새 토큰의 SHA-256 지문입니다. `data.old_key_removed` 값이 `1`인지 확인하세요. 값이 `0`이거나 응답을 받지 못했다면 작업을 중단하고 다시 시도하기 전에 지원팀에 문의하세요.

두 쓰기 엔드포인트는 호환성을 위해 GET도 지원합니다. URL, 브라우저, 저장소, 대화 기록, 로그에 인증 정보를 남기지 마세요. [OpenAPI 명세](../../openapi/openapi.yaml)에는 쓰기 작업에 권장하는 POST 방식이 나와 있습니다. 공개 API 테스트 도구에서 실제 토큰으로 이 작업을 테스트하지 마세요.
