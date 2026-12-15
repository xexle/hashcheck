# 기여 방법

[English](CONTRIBUTING.md) · [简体中文](CONTRIBUTING.zh-CN.md) · [Español](CONTRIBUTING.es.md) · [Português](CONTRIBUTING.pt-BR.md) · [Deutsch](CONTRIBUTING.de.md) · [Français](CONTRIBUTING.fr.md) · [Русский](CONTRIBUTING.ru.md) · **한국어**

합성 데이터를 사용하세요. 요청이나 응답 처리 방식을 변경할 때는 재현 가능한 테스트를 추가하세요. 공통 명령과 출처 코드를 유지하고 조회 실패와 기록 없음을 구분하세요. 8개 언어의 문서를 함께 업데이트하세요.

## 로컬 테스트

macOS 또는 Linux에서 Python 3.10 이상과 [선택한 클라이언트에 필요한 도구](README.ko.md)를 준비한 후 프로젝트 루트에서 다음 명령을 실행하세요.

```sh
python3 tests/docs.py
bash tests/run.sh python
```

`tests/run.sh` 뒤에 `python javascript typescript php bash go java rust csharp` 중 하나 이상의 이름을 지정하세요. 이름을 생략하면 9개 클라이언트를 모두 테스트합니다. 테스트는 임시 폴더와 로컬 HTTP 서버를 사용합니다. 각 클라이언트는 요청 묶음 사이에 실제로 10초를 기다립니다. 테스트 스크립트는 자식 프로세스에만 `HASHCHECK_TEST_PORT`를 설정합니다. 평소에는 이 변수를 설정하지 마세요.

테스트는 Xexle에 접속하지 않습니다. 빌드 과정에서 도구와 의존성을 다운로드할 수 있습니다. 스키마를 검증하려면 가상 환경에 `openapi-spec-validator==0.9.0` 패키지를 설치한 후 `openapi-spec-validator openapi/openapi.yaml` 명령을 실행하세요.

보안 문제는 [비공개 경로](SECURITY.ko.md)로 신고하세요. 실제 파일, 비공개 해시, 인증 정보 또는 개인정보를 게시하지 마세요.
