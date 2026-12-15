# PHP용 HashCheck

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · **한국어**

[빠른 시작](../../docs/ko/quick-start.md)

cURL 확장이 활성화된 PHP 8.1 이상을 사용하세요. Composer 패키지는 필요하지 않습니다.

## 현재 디렉터리에서 실행

명령 하나를 선택하고 예시 경로나 해시를 실제 값으로 바꾸세요.

```sh
php cli.php hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
php cli.php file ./example.bin
php cli.php dir ./uploads
```

명령줄 도구는 숫자 [결과 코드](../../docs/ko/response-codes.md)가 담긴 JSON 객체를 출력합니다. `hash`의 키는 소문자 해시이며 `file`과 `dir`의 키는 로컬 파일 경로입니다. `dir`에서는 각 경로에 지정한 디렉터리가 포함됩니다. 오류가 발생하면 표준 오류로 메시지를 출력하고 0이 아닌 종료 코드를 반환합니다.

클라이언트는 SHA-256 해시만 전송하며, 중복을 제외하고 한 번에 최대 100개씩 보냅니다. 각 요청 사이에는 10초를 기다립니다. 같은 IP에서 따로 조회할 때도 [최소 10초 간격](../../docs/ko/limits.md)을 두세요.

## 연동 예시

스크립트와 같은 디렉터리에 [HashCheck.php](HashCheck.php)를 복사하세요.

```php
<?php

use Xexle\HashCheck;

require_once __DIR__ . '/HashCheck.php';

$client = new HashCheck();
try {
    $code = $client->checkFile(__DIR__ . '/example.bin');
    echo $code, ' ', HashCheck::SOURCES[$code], PHP_EOL;
} catch (Throwable $error) {
    error_log('HashCheck lookup incomplete');
}
```

`$client->checkHashes([$digest, ...])`는 소문자 해시를 키로 사용해 결과 코드를 반환합니다. `$client->checkDirectory($path)`는 지정한 디렉터리를 포함한 파일 경로를 키로 사용합니다. `HashCheck::hashFile($path)`은 요청을 보내지 않고 로컬에서 SHA-256을 계산합니다.

일괄 조회는 연관 배열을 반환합니다. 디렉터리 안의 일반 파일은 재귀적으로 검사하고 심볼릭 링크는 건너뜁니다. 대규모 작업은 웹 요청과 분리해 백그라운드에서 실행하세요. 일치 항목을 처리하기 전에 [코드의 의미](../../docs/ko/response-codes.md)를 확인하세요.
