<img src="assets/hashcheck.png" width="76" alt="">

# Xexle HashCheck

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · **한국어**

**파일을 업로드하지 않고 Xexle에 해당 파일의 해시가 등록되어 있는지 확인하세요.** 클라이언트는 기기에서 SHA-256을 계산하고 해시만 전송합니다. 공개 조회는 무료이며 API 키가 필요하지 않습니다.

[빠른 시작](docs/ko/quick-start.md) · [API 참조](docs/ko/api.md) · [OpenAPI](openapi/openapi.yaml) · [온라인 조회 (영어)](https://hashcheck.xexle.com/?lang=en)

## 첫 조회

프로젝트 루트에서 다음 명령으로 로컬 파일을 확인합니다. Python 3.10 이상만 있으면 되며 추가 패키지를 설치할 필요가 없습니다.

```sh
python3 clients/python/xexle_hashcheck.py file README.md
```

예를 들어 `{"README.md": 0}`은 조회가 완료되었으며 해당 해시의 기록이 없다는 뜻입니다. 실제 결과는 달라질 수 있습니다. 같은 IP 주소에서는 온라인 양식을 통한 요청까지 포함해 **최소 10초 간격**으로 조회하세요.

## 클라이언트 선택

각 폴더에는 라이브러리와 명령줄 예제가 있습니다. 프로그래밍 언어를 선택하면 설치 요건과 연동 예제를 볼 수 있습니다.

| 클라이언트 | 요구 사항 | 클라이언트 | 요구 사항 |
| --- | --- | --- | --- |
| [Python](clients/python/README.ko.md) | Python 3.10+ | [Go](clients/go/README.ko.md) | Go 1.22+ |
| [JavaScript](clients/javascript/README.ko.md) | Node.js 24.3+ | [TypeScript](clients/typescript/README.ko.md) | Node.js 24.3+ |
| [PHP](clients/php/README.ko.md) | PHP 8.1+, cURL | [C#](clients/csharp/README.ko.md) | .NET 10 |
| [Java](clients/java/README.ko.md) | JDK 17+, Gson | [Rust](clients/rust/README.ko.md) | Rust 안정 버전 및 Cargo |
| [Bash](clients/bash/README.ko.md) | Bash, curl, jq, OpenSSL | [HTTP](docs/ko/api.md) | 모든 HTTPS 클라이언트 |

사용자가 업로드한 파일이 들어 있는 폴더를 검사하려면 `dir 경로`를 실행하세요. 클라이언트는 중복된 해시를 제거한 뒤 한 번에 최대 100개씩 조회하고 각 로컬 경로에 결과를 연결합니다. 파일을 옮기거나 삭제하지 않고 [검토 대기열을 만들 수 있습니다](examples/README.ko.md).

## 결과 해석

| 코드 | 출처 | 의미 |
| --- | --- | --- |
| `0` | `not_found` | 일치하는 기록이 없습니다. 파일의 안전성을 보장하지는 않습니다. |
| `1` | `service_listed` | Xexle 목록에 해당 해시가 있습니다. |
| `2` | `validator_submitted` | 승인된 검증자가 등록한 기록입니다. |
| `3` | `user_reported` | 사용자가 신고한 기록으로, 아직 검증되지 않았습니다. |

해시가 일치한다는 사실만으로 파일이 유해하거나 불법이라고 판단할 수 없습니다. 조치를 취하기 전에 [기록의 출처와 맥락](docs/ko/response-codes.md)을 확인하세요. **오류가 발생하면 결과를 알 수 없습니다.** 조회 실패를 코드 `0`으로 처리하지 마세요.

## 연동

- [조회 API](docs/ko/api.md) · [요청 제한](docs/ko/limits.md) · [예제](examples/README.ko.md) · [AI 도우미 연동 가이드](ai/integration.ko.md)
- [검증자 권한](docs/ko/validators.md) · [개인정보 보호](docs/ko/privacy.md) · [자주 묻는 질문](docs/ko/faq.md) · [지원](https://xexle.com/contact)
- [기여 및 로컬 테스트](CONTRIBUTING.ko.md) · [보안](SECURITY.ko.md) · [변경 이력](CHANGELOG.ko.md)

© 2026 Xexle. 클라이언트 소프트웨어와 관련 문서에는 [MIT 라이선스](LICENSE)가 적용됩니다. 온라인 서비스에는 별도의 [이용 약관 (영어)](https://hashcheck.xexle.com/terms?lang=en)이 적용됩니다.
