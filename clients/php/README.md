# HashCheck for PHP

**English** · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Quick start](../../docs/quick-start.md)

Use PHP 8.1 or later with the cURL extension. No Composer packages are required. Run these commands here with your own file or directory.

```sh
php cli.php hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
php cli.php file ./example.bin
php cli.php dir ./uploads
```

Allow ten seconds between lookups from the same IP. The CLI prints a JSON object keyed by digest or local path. It reports errors on stderr and exits with a nonzero status.

## Use in an application

Copy [HashCheck.php](HashCheck.php) alongside your script.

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

- `HashCheck::hashFile($path)` computes a local SHA-256 digest without a request.
- `$client->checkHashes([$digest, ...])` returns an associative array keyed by lowercase SHA-256.
- `$client->checkDirectory($path)` returns codes keyed by local path. It checks regular files recursively and skips symbolic links.
- Each call sends only digests in batches of up to 100 distinct hashes with a ten-second pause between batches. Run large jobs outside the web request lifecycle.

Read the [result codes](../../docs/response-codes.md) before deciding what to do with a match.
