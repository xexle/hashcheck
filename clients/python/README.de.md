# Python

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Deutsch** · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Schnellstart](../../docs/de/quick-start.md)

Verwende Python ab Version 3.10. Du benötigst keine externen Pakete.

## Im aktuellen Verzeichnis ausführen

```sh
python3 xexle_hashcheck.py file README.md
```

Das Kommandozeilenprogramm gibt ein JSON-Objekt mit numerischen [Ergebniscodes](../../docs/de/response-codes.md) aus. Bei `hash` dienen Hashwerte in Kleinbuchstaben als Schlüssel, bei `file` und `dir` die lokalen Dateipfade. Bei `dir` enthält jeder Pfad das angegebene Verzeichnis. Bei Fehlern schreibt das Programm eine Meldung auf die Standardfehlerausgabe und endet mit einem Exitcode ungleich null.

Der Client überträgt nur SHA-256-Hashwerte, höchstens 100 verschiedene Werte pro Anfrage. Zwischen den Anfragen wartet er 10 Sekunden. Halte auch bei separaten Aufrufen über dieselbe IP-Adresse einen [Abstand von mindestens 10 Sekunden](../../docs/de/limits.md) ein.

## Einbindung in ein Projekt

Führe das Beispiel in diesem Verzeichnis aus oder kopiere [xexle_hashcheck.py](xexle_hashcheck.py) in deine Anwendung.

```python
from xexle_hashcheck import HashCheck, hash_file

client = HashCheck()
result = client.check_file("README.md")
print(result.code, result.source)
```

`hash_file(path)` berechnet den SHA-256-Hashwert offline und gibt ihn in Kleinbuchstaben aus. `client.check_hashes([digest, ...])` ordnet jedem kleingeschriebenen Hashwert ein Ergebnis zu. `client.check_directory(path)` liefert ein Ergebnis für jeden Dateipfad, auch bei Dateien mit identischem Inhalt. Jedes Ergebnis enthält `code` und `source`.

Bei einem Fehler bleibt das Ergebnis **offen**. Fange `LookupFailure`, `OSError`, `http.client.HTTPException` und `ValueError` beim Aufruf des Clients in deiner Anwendung ab. Sieh dir das [Beispiel für eine Prüfwarteschlange](../../examples/README.de.md) und den [Quellcode](../../examples/review.py) an.
