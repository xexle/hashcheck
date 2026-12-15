# Mitwirken

[English](CONTRIBUTING.md) · [简体中文](CONTRIBUTING.zh-CN.md) · [Español](CONTRIBUTING.es.md) · [Português](CONTRIBUTING.pt-BR.md) · **Deutsch** · [Français](CONTRIBUTING.fr.md) · [Русский](CONTRIBUTING.ru.md) · [한국어](CONTRIBUTING.ko.md)

Verwende synthetische Daten. Füge bei Änderungen an der Verarbeitung von Anfragen oder Antworten einen reproduzierbaren Test hinzu. Behalte die gemeinsamen Befehle und Quellencodes bei. Unterscheide weiterhin zwischen einer fehlgeschlagenen Abfrage und einem fehlenden Eintrag. Aktualisiere alle acht Sprachfassungen gemeinsam.

## Lokale Tests

Führe die Befehle unter macOS oder Linux im Stammverzeichnis des Projekts aus. Du brauchst Python 3.10 oder neuer und die [Werkzeuge für deine Clients](README.de.md).

```sh
python3 tests/docs.py
bash tests/run.sh python
```

Übergib `tests/run.sh` einen oder mehrere Namen aus der Liste `python javascript typescript php bash go java rust csharp`. Ohne Argumente prüft das Skript alle neun Clients. Die Tests verwenden ein temporäres Verzeichnis und einen lokalen HTTP-Server. Jeder Client wartet zwischen den Anfragen tatsächlich zehn Sekunden. Das Skript setzt `HASHCHECK_TEST_PORT` nur für die gestarteten Prozesse. Lass die Variable im normalen Betrieb ungesetzt.

Die Tests greifen nicht auf Xexle zu. Beim Kompilieren können Werkzeuge und Abhängigkeiten heruntergeladen werden. Installiere zur Prüfung des Schemas `openapi-spec-validator==0.9.0` in einer virtuellen Umgebung und führe `openapi-spec-validator openapi/openapi.yaml` aus.

Nutze für Sicherheitsprobleme den [vertraulichen Meldeweg](SECURITY.de.md). Veröffentliche keine echten Dateien, privaten Hashwerte, Zugangsdaten oder personenbezogenen Daten.
