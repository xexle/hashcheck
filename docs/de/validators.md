# Vertrauenswürdige Validatoren

[English](../validators.md) · [简体中文](../zh-CN/validators.md) · [Español](../es/validators.md) · [Português](../pt-BR/validators.md) · **Deutsch** · [Français](../fr/validators.md) · [Русский](../ru/validators.md) · [한국어](../ko/validators.md)

[Startseite](../../README.de.md) · [Voraussetzungen](https://hashcheck.xexle.com/validators?lang=de)

Ein Validator hat die Erlaubnis, Einträge zu übermitteln. Um Zugang zu beantragen, wende dich an den [Xexle-Support](https://xexle.com/contact). Beschreibe deine Organisation, den Zweck, deine Rechte an den Daten und das erwartete Datenvolumen. Füge dem Antrag niemals Zugangsdaten bei. Öffentliche Abfragen erfordern kein Token.

## Einträge übermitteln

Übermittle nur Einträge, die du verarbeiten und weitergeben darfst. Das [öffentliche Formular](https://hashcheck.xexle.com/add?lang=de) akzeptiert pro IP-Adresse bis zu drei ungeprüfte Meldungen in 15 Minuten. Für automatische Übermittlungen brauchst du eine Freigabe und ein Token. Die mitgelieferten Clients prüfen ausschließlich Hashwerte.

Sende von einem vertrauenswürdigen Server aus eine HTTPS-Anfrage per POST an `https://hashcheck.xexle.com/api/add`. Verwende die folgenden Formularfelder.

| Feld | Bedeutung |
| --- | --- |
| `validator` | Aktuelles, nicht leeres Token aus einem geschützten Speicher |
| `hashes` | Durch Kommas getrennte SHA-256-Hashwerte, bis zu 10.000 pro Anfrage |

Warte zwischen Übermittlungen mindestens fünf Sekunden. Ist das Token leer, brich die Anfrage vor dem Versand ab. Ohne Token verarbeitet der Dienst die Anfrage als gewöhnliche Nutzermeldung. Prüfe `status`, `message` und jeden Eintrag in `data`. Hier bedeutet `1`, dass der Eintrag gespeichert wurde. `0` steht für einen Fehler. Auch wenn die Verarbeitung des gesamten Pakets fehlschlägt, können einzelne Einträge gespeichert worden sein. Gleiche vor einem erneuten Versuch die Einzelergebnisse ab.

## Token wechseln

Sende von einem vertrauenswürdigen Server aus das aktuelle Token im Formularfeld `validator` per POST an `https://hashcheck.xexle.com/api/renew-validator`. Dieser Vorgang ändert die Zugangsdaten. Bei Erfolg enthält `data.validator` einmalig das neue Token. Speichere es sofort. In `data.key` steht sein SHA-256-Fingerabdruck. Prüfe, ob `data.old_key_removed` den Wert `1` hat. Bei `0` oder einer verloren gegangenen Antwort brich ab und kontaktiere vor einem erneuten Versuch den Support.

Aus Kompatibilitätsgründen akzeptieren beide Schreibendpunkte auch GET. Halte Zugangsdaten aus URLs, Browsern, Repositorys, Gesprächsmitschriften und Protokollen heraus. Die [OpenAPI-Spezifikation](../../openapi/openapi.yaml) beschreibt die für Schreibzugriffe empfohlenen POST-Operationen. Teste sie niemals mit einem echten Token in einem öffentlichen API-Explorer.
