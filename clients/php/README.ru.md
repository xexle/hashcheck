# PHP

[English](README.md) · [Быстрый старт](../../docs/ru/quick-start.md)

Нужен PHP 8.1 или новее с расширением cURL. Composer не требуется. Для интеграции скопируйте [HashCheck.php](HashCheck.php) рядом со своим скриптом.

## Запуск из этой папки

Выберите одну команду и подставьте свой путь или хеш.

```sh
php cli.php hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
php cli.php file ./example.bin
php cli.php dir ./uploads
```

Результат — объект JSON с [кодами источников](../../docs/ru/response-codes.md). При ошибке клиент завершает работу с ненулевым кодом. Выдерживайте [паузу 10 секунд](../../docs/ru/limits.md) между вызовами с одного IP.

## Пример интеграции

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

Метод `HashCheck::hashFile($path)` вычисляет SHA-256 локально. Метод `$client->checkHashes($hashes)` возвращает ассоциативный массив кодов по хешам, а `$client->checkDirectory($path)` — по путям. Проверку больших каталогов лучше выполнять в фоновом задании.
