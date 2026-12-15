# Integrationsbeispiele

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Deutsch** · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Startseite](../README.de.md)

## Eingehende Dateien überprüfen

Führe den Befehl im Stammverzeichnis des Repositorys aus. Ersetze `./uploads` durch ein lokales Verzeichnis, das du prüfen darfst.

```sh
python3 examples/review.py ./uploads
```

[review.py](review.py) verwendet den [Python-Client](../clients/python/README.de.md) und gibt für jeden Treffer eine JSON-Zeile aus. Die Dateinamen und Ergebnisse in dieser Beispielausgabe sind frei erfunden.

```json
{"path": "uploads/sample.bin", "review_source": "user_reported"}
```

Das Skript verändert die Dateien nicht. Das Moderationsteam kann vor einer Entscheidung die Quelle prüfen. Ein Exitcode von null ohne Ausgabe bedeutet, dass es unter den geprüften Dateien keine Treffer gab oder das Verzeichnis leer ist. Ein anderer Exitcode zeigt eine unvollständige Prüfung an. Schütze die Ausgabe, da sie lokale Pfade enthält.

## Zwei Hashwerte in einem Schritt prüfen

Führe den Code im Verzeichnis `clients/python` aus. Beide Testzeichenfolgen entstehen lokal. Nur ihre Hashwerte gelangen an die API.

```python
from hashlib import sha256
from xexle_hashcheck import HashCheck

digests = [sha256(value).hexdigest() for value in (b"alpha", b"beta")]
for result in HashCheck().check_hashes(digests).values():
    print(result.source)
```

Beide Beispiele nutzen den öffentlichen Dienst. Warte zwischen Anfragen von derselben IP-Adresse mindestens 10 Sekunden. Für Prüfungen ohne Internetverbindung nutze die [lokalen Tests](../CONTRIBUTING.de.md).
