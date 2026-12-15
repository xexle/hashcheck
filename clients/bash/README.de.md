# Bash

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Deutsch** · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Schnellstart](../../docs/de/quick-start.md)

Du brauchst Bash ab Version 3.2, OpenSSL, curl, jq ab Version 1.6 und die Unix-Standardwerkzeuge.

## Im aktuellen Verzeichnis ausführen

Wähle einen Befehl und setze deinen eigenen Pfad oder Hashwert ein.

```sh
bash hashcheck.sh hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
bash hashcheck.sh file ./example.bin
bash hashcheck.sh dir ./samples
```

Das Kommandozeilenprogramm gibt ein JSON-Objekt mit numerischen [Ergebniscodes](../../docs/de/response-codes.md) aus. Bei `hash` dienen Hashwerte in Kleinbuchstaben als Schlüssel, bei `file` und `dir` die lokalen Dateipfade. Bei `dir` enthält jeder Pfad das angegebene Verzeichnis. Bei Fehlern schreibt das Programm eine Meldung auf die Standardfehlerausgabe und endet mit einem Exitcode ungleich null.

Der Client überträgt nur SHA-256-Hashwerte, höchstens 100 verschiedene Werte pro Anfrage. Zwischen den Anfragen wartet er 10 Sekunden. Halte auch bei separaten Aufrufen über dieselbe IP-Adresse einen [Abstand von mindestens 10 Sekunden](../../docs/de/limits.md) ein.

## Einbindung in ein Projekt

Lade das Skript mit `source`, um seine Funktionen zu verwenden. Ein Exitcode ungleich null bedeutet, dass die Prüfung fehlgeschlagen ist.

```bash
source ./hashcheck.sh
path=./example.bin
result=$(hashcheck_file "$path") || exit 1
code=$(jq -er --arg path "$path" '.[$path]' <<< "$result") || exit 1
hashcheck_source "$code"
```

`hashcheck_sha256 PATH` berechnet den Hashwert lokal. Mit `hashcheck_hashes HASH [HASH ...]` fragst du Hashwerte ab, mit `hashcheck_dir PATH` prüfst du ein Verzeichnis rekursiv. Der Client speichert Pfade, Hashwerte und Ergebnisse in einem privaten temporären Verzeichnis und löscht es beim Beenden.
