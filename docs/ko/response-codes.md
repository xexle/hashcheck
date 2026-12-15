# 일치 결과 해석

[English](../response-codes.md) · [简体中文](../zh-CN/response-codes.md) · [Español](../es/response-codes.md) · [Português](../pt-BR/response-codes.md) · [Deutsch](../de/response-codes.md) · [Français](../fr/response-codes.md) · [Русский](../ru/response-codes.md) · **한국어**

[홈](../../README.ko.md) · [API](api.md)

조회 시 파일의 원본 바이트에서 계산한 SHA-256 해시를 비교합니다. 코드는 기록의 출처를 나타냅니다.

| 코드 | 클라이언트 표시 이름 | 권장 해석 |
| --- | --- | --- |
| 0 | `not_found` | 기록을 찾지 못했습니다. 평소와 같이 안전성 검사를 계속하세요. |
| 1 | `service_listed` | Xexle 목록에 기록이 있습니다. 자체 정책에 따라 검토하세요. |
| 2 | `validator_submitted` | 승인된 검증자가 제출한 기록입니다. 관련 맥락을 살펴보세요. |
| 3 | `user_reported` | 확인되지 않은 사용자 신고입니다. 별도의 독립적인 검토가 필요합니다. |

여러 출처에 같은 해시가 있으면 서비스는 **1 → 2 → 3** 순서로 우선순위를 적용해 코드 하나를 반환합니다. 이 숫자는 출처를 식별하며 심각도를 나타내지 않습니다.

예를 들어 사용자와 검증자가 같은 해시를 제출했다면 결과는 `2`입니다. 일치 결과만으로 파일의 불법성이나 누군가의 잘못이 입증되지는 않습니다. 사용자 신고를 검증된 차단 목록으로 사용하지 마세요. 조회에 실패하면 결과는 미확정 상태로 남습니다. 코드 `0`은 전체 모드에서만 명시적으로 반환됩니다.

위 의미는 `/api/check`에만 적용됩니다. [기록 제출](validators.md) 시에는 코드가 저장 결과를 나타냅니다.
