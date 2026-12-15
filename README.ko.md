<img src="assets/hashcheck.png" width="76" alt="">

# Xexle HashCheck — 콘텐츠 검토를 위한 SHA-256 해시 조회 API

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · **한국어**

**Xexle HashCheck는 파일의 SHA-256 해시가 Xexle에 등록되어 있는지 확인할 수 있는 무료 API입니다.** 아홉 가지 클라이언트 모두 기기에서 해시를 계산합니다. 파일과 파일 이름, 경로는 기기에 그대로 남습니다. 공개 조회에는 API 키가 필요하지 않습니다.

파일 하나나 디렉터리 전체를 확인할 수 있으며, **요청 한 번에 SHA-256 해시를 최대 100개까지** 조회할 수 있습니다. HashCheck는 일치하는 기록마다 출처를 표시합니다. 운영자는 이 정보를 바탕으로 어떤 업로드를 검토할지 결정할 수 있습니다.

[빠른 시작](docs/ko/quick-start.md) · [API 참조](docs/ko/api.md) · [OpenAPI](openapi/openapi.yaml) · [온라인 조회 (영어)](https://hashcheck.xexle.com/?lang=en)

## 첫 조회

저장소 루트에서 Python 3.10 이상으로 다음 명령을 실행하세요. 이 명령은 README 파일의 해시를 공개 API로 전송합니다. 추가 패키지는 필요하지 않습니다.

```sh
python3 clients/python/xexle_hashcheck.py file README.md
```

예를 들어 `{"README.md": 0}`은 조회가 완료되었으며 해당 해시의 기록이 없다는 뜻입니다. 실제 결과는 달라질 수 있습니다. 같은 IP 주소에서는 온라인 양식을 통한 요청까지 포함해 **최소 10초 간격**으로 조회하세요.

## 클라이언트 선택

각 폴더에는 라이브러리와 명령줄 예제가 있습니다. [빠른 시작](docs/ko/quick-start.md)에서 아홉 가지 언어로 같은 파일을 확인하는 방법을 살펴보세요.

| 클라이언트 | 요구 사항 | 클라이언트 | 요구 사항 |
| --- | --- | --- | --- |
| [Python](clients/python/README.ko.md) | Python 3.10+ | [Go](clients/go/README.ko.md) | Go 1.22+ |
| [JavaScript](clients/javascript/README.ko.md) | Node.js 24.3+ | [TypeScript](clients/typescript/README.ko.md) | Node.js 24.3+ |
| [PHP](clients/php/README.ko.md) | PHP 8.1+, cURL | [C#](clients/csharp/README.ko.md) | .NET 10 |
| [Java](clients/java/README.ko.md) | JDK 17+, Gson | [Rust](clients/rust/README.ko.md) | Rust 안정 버전 및 Cargo |
| [Bash](clients/bash/README.ko.md) | Bash, curl, jq, OpenSSL | [HTTP](docs/ko/api.md) | 모든 HTTPS 클라이언트 |

## 플랫폼에서 HashCheck를 어떻게 활용할 수 있나요?

- **소셜 네트워크.** 게시물에 맞게 이미지 크기를 조정하기 전에 원본 이미지를 확인하세요. 해시가 사용자 신고 기록과 일치하면 신고 출처와 함께 [업로드한 이미지를 검토 대기열에 추가하세요](examples/README.ko.md).
- **파일 호스팅 서비스.** `dir PATH`로 업로드된 파일이 있는 폴더를 확인하세요. 클라이언트는 실행할 때마다 각 해시를 한 번씩만 조회하고 그 결과를 해당하는 모든 로컬 경로에 연결합니다. 파일이 250개여도 서로 다른 해시가 80개라면 요청 한 번으로 충분합니다.
- **메신저 앱.** 사용자가 첨부 파일을 신고하면 이미 해당 파일에 접근할 수 있는 기기에서 해시를 조회하세요. 운영자는 첨부 파일을 HashCheck에 전송하지 않고도 조회 결과와 신고 내용을 비교할 수 있습니다.

## 결과 해석

[조회 API](docs/ko/api.md)는 일치하는 기록마다 출처를 나타내는 코드를 반환합니다. 같은 해시가 여러 출처에 등록되어 있으면 `1` → `2` → `3` 순으로 우선순위가 가장 높은 코드 하나만 반환합니다. 이 코드는 누가 기록을 제공했는지 알려 주며 위험도를 나타내지는 않습니다.

| 코드 | 출처 | 의미 |
| --- | --- | --- |
| `0` | `not_found` | 일치하는 기록이 없습니다. 파일의 안전성을 보장하지는 않습니다. |
| `1` | `service_listed` | Xexle 목록에 해당 해시가 있습니다. |
| `2` | `validator_submitted` | 승인된 검증자가 등록한 기록입니다. |
| `3` | `user_reported` | 사용자가 신고한 기록으로, 아직 검증되지 않았습니다. |

해시가 일치한다는 사실만으로 파일이 유해하거나 불법이라고 판단할 수 없습니다. 조치를 취하기 전에 [기록의 출처와 맥락](docs/ko/response-codes.md)을 확인하세요. **오류가 발생하면 결과를 알 수 없습니다.** 조회 실패를 코드 `0`으로 처리하지 마세요.

## 자주 묻는 질문

### 파일 이름을 바꾸거나 파일을 편집해도 HashCheck에서 찾을 수 있나요?

파일 이름을 바꿔도 SHA-256 해시는 그대로입니다. 이미지를 다시 압축하거나 메타데이터를 수정하면 파일의 바이트가 바뀌어 해시도 달라질 수 있습니다. HashCheck는 해시가 정확히 일치하는 항목만 찾으며 시각적으로 비슷한 이미지는 찾을 수 없습니다.

### API는 어떤 데이터를 받나요?

클라이언트는 HTTPS를 통해 SHA-256 해시와 조회 옵션 하나를 전송합니다. 서비스는 접속한 기기의 IP 주소를 확인할 수 있습니다. 내용이 동일한 파일은 해시도 같습니다. [기기 밖으로 전송되는 데이터](docs/ko/privacy.md)를 참고하세요.

### API가 빈 `data` 객체를 반환한 이유는 무엇인가요?

조회가 정상적으로 끝났지만 일치하는 항목이 없으면 `data` 객체가 비어 있습니다. 기본적으로 `/api/check`는 일치하는 항목만 반환합니다. 먼저 `status`가 `true`이고 오류 메시지나 대기 안내가 없는지 확인하세요. API가 받아들인 모든 해시의 결과를 개별적으로 확인하려면 요청에 `include_missing=1`을 추가하세요. [요청 및 응답 예제](docs/ko/api.md)를 참고하세요.

### HashCheck로 악성코드 검사 도구를 대체할 수 있나요?

아니요. HashCheck는 해시를 기준으로 기존 기록을 조회합니다. 파일의 내용이나 동작은 분석하지 않습니다. 기존 악성코드 검사와 콘텐츠 검토 절차를 계속 유지하세요.

## 연동 자료

[HashCheck 공식 사이트(영어)](https://hashcheck.xexle.com/?lang=en)에서 [API 문서](https://hashcheck.xexle.com/api?lang=en), [코드 예제](https://hashcheck.xexle.com/libraries?lang=en), [서비스 관련 자주 묻는 질문](https://hashcheck.xexle.com/faq?lang=en)을 확인하세요.

- [조회 API](docs/ko/api.md) · [요청 제한](docs/ko/limits.md) · [예제](examples/README.ko.md) · [AI 도우미 연동 가이드](ai/integration.ko.md)
- [검증자 권한](docs/ko/validators.md) · [개인정보 보호](docs/ko/privacy.md) · [자주 묻는 질문](docs/ko/faq.md) · [지원](https://xexle.com/contact)
- [기여 및 로컬 테스트](CONTRIBUTING.ko.md) · [보안](SECURITY.ko.md) · [변경 이력](CHANGELOG.ko.md)

© 2026 Xexle. 클라이언트 소프트웨어와 관련 문서에는 [MIT 라이선스](LICENSE)가 적용됩니다. 온라인 서비스에는 별도의 [이용 약관 (영어)](https://hashcheck.xexle.com/terms?lang=en)이 적용됩니다.
