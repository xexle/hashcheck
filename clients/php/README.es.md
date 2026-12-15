# HashCheck para PHP

[English](README.md) · [简体中文](README.zh-CN.md) · **Español** · [Português](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Inicio rápido](../../docs/es/quick-start.md)

Usa PHP 8.1 o posterior con la extensión cURL. No se necesitan paquetes de Composer.

## Ejecución desde este directorio

Elige un comando y sustituye la ruta o el hash de ejemplo por el tuyo.

```sh
php cli.php hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
php cli.php file ./example.bin
php cli.php dir ./uploads
```

La herramienta de línea de comandos imprime un objeto JSON con [códigos de resultado](../../docs/es/response-codes.md) numéricos. Las claves son los hashes en minúsculas para `hash` y las rutas locales para `file` y `dir`. Con `dir`, cada ruta incluye el directorio indicado. Si se produce un error, se escribe en la salida de error estándar y el proceso termina con un código distinto de cero.

El cliente envía solo hashes SHA-256 en lotes de hasta 100 valores distintos y espera 10 segundos entre lotes. Deja también [al menos 10 segundos](../../docs/es/limits.md) entre consultas independientes desde la misma IP.

## Ejemplo de integración

Copia [HashCheck.php](HashCheck.php) en el mismo directorio que tu script.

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

`$client->checkHashes([$digest, ...])` devuelve códigos indexados por hash en minúsculas. `$client->checkDirectory($path)` devuelve códigos por ruta de archivo, incluido el directorio indicado. `HashCheck::hashFile($path)` calcula el SHA-256 localmente sin enviar ninguna solicitud.

Las consultas por lotes devuelven un array asociativo. La búsqueda recursiva comprueba archivos normales y omite enlaces simbólicos. Ejecuta los trabajos grandes en segundo plano, fuera de la petición web. Revisa el [significado de los códigos](../../docs/es/response-codes.md) antes de actuar sobre una coincidencia.
