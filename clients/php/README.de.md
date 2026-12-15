# HashCheck für PHP

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Deutsch** · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Schnellstart](../../docs/de/quick-start.md)

Verwende PHP ab Version 8.1 mit der cURL-Erweiterung. Du benötigst keine Composer-Pakete.

## Im aktuellen Verzeichnis ausführen

Wähle einen Befehl und setze deinen eigenen Pfad oder Hashwert ein.

```sh
php cli.php hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
php cli.php file ./example.bin
php cli.php dir ./uploads
```

Das Kommandozeilenprogramm gibt ein JSON-Objekt mit numerischen [Ergebniscodes](../../docs/de/response-codes.md) aus. Bei `hash` dienen Hashwerte in Kleinbuchstaben als Schlüssel, bei `file` und `dir` die lokalen Dateipfade. Bei `dir` enthält jeder Pfad das angegebene Verzeichnis. Bei Fehlern schreibt das Programm eine Meldung auf die Standardfehlerausgabe und endet mit einem Exitcode ungleich null.

Der Client überträgt nur SHA-256-Hashwerte, höchstens 100 verschiedene Werte pro Anfrage. Zwischen den Anfragen wartet er 10 Sekunden. Halte auch bei separaten Aufrufen über dieselbe IP-Adresse einen [Abstand von mindestens 10 Sekunden](../../docs/de/limits.md) ein.

## Einbindung in ein Projekt

Kopiere [HashCheck.php](HashCheck.php) in das Verzeichnis deines Skripts.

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

`$client->checkHashes([$digest, ...])` liefert Codes mit Hashwerten in Kleinbuchstaben als Schlüssel. Bei `$client->checkDirectory($path)` dienen Dateipfade einschließlich des angegebenen Verzeichnisses als Schlüssel. `HashCheck::hashFile($path)` berechnet den SHA-256-Hashwert lokal und sendet keine Anfrage.

Sammelabfragen liefern ein assoziatives Array. Die Verzeichnisprüfung erfasst reguläre Dateien rekursiv und überspringt symbolische Links. Führe große Aufgaben außerhalb der Webanfrage im Hintergrund aus. Lies die [Erläuterungen zu den Codes](../../docs/de/response-codes.md), bevor du auf einen Treffer reagierst.
