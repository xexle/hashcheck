# Treffer richtig einordnen

[English](../response-codes.md) · [简体中文](../zh-CN/response-codes.md) · [Español](../es/response-codes.md) · [Português](../pt-BR/response-codes.md) · **Deutsch** · [Français](../fr/response-codes.md) · [Русский](../ru/response-codes.md) · [한국어](../ko/response-codes.md)

[Startseite](../../README.de.md) · [API](api.md)

Die Abfrage vergleicht den SHA-256-Hash der exakten Bytefolge einer Datei. Der Code gibt die Quelle des Eintrags an.

| Code | Bezeichnung im Client | Empfohlene Einordnung |
| --- | --- | --- |
| 0 | `not_found` | Kein Eintrag gefunden. Setze die üblichen Sicherheitsprüfungen fort. |
| 1 | `service_listed` | Die Xexle-Liste enthält einen Eintrag. Prüfe ihn gemäß deinen Richtlinien. |
| 2 | `validator_submitted` | Ein zugelassener Validator hat den Eintrag übermittelt. Prüfe den Kontext. |
| 3 | `user_reported` | Ungeprüfte Nutzermeldung. Veranlasse eine unabhängige Prüfung. |

Kommt derselbe Hashwert in mehreren Quellen vor, gibt der Dienst genau einen Code nach der Rangfolge **1 → 2 → 3** zurück. Die Zahlen kennzeichnen die Quelle und sagen nichts über die Schwere eines möglichen Verstoßes aus.

Wenn etwa ein Nutzer und ein Validator denselben Hashwert gemeldet haben, lautet das Ergebnis `2`. Ein Treffer allein beweist weder die Rechtswidrigkeit einer Datei noch ein Fehlverhalten. Verwende Nutzermeldungen niemals als geprüfte Sperrliste. Schlägt eine Abfrage fehl, bleibt das Ergebnis offen. Der Code `0` erscheint ausdrücklich nur im vollständigen Modus.

Diese Bedeutungen gelten nur für `/api/check`. Beim [Übermitteln von Einträgen](validators.md) geben die Codes das Ergebnis des Schreibvorgangs an.
