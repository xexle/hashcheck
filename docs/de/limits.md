# Anfragelimits

[English](../limits.md) · [简体中文](../zh-CN/limits.md) · [Español](../es/limits.md) · [Português](../pt-BR/limits.md) · **Deutsch** · [Français](../fr/limits.md) · [Русский](../ru/limits.md) · [한국어](../ko/limits.md)

[Startseite](../../README.de.md) · [Aktuelle Limits des Dienstes](https://hashcheck.xexle.com/api?lang=de)

| Vorgang | Gültige Hashwerte pro Anfrage | Mindestabstand |
| --- | ---: | --- |
| Abfrage über Website und API zusammen | 100 | 10 Sekunden pro IP-Adresse |
| [Nutzermeldung über das Onlineformular](https://hashcheck.xexle.com/add?lang=de) | 3 | 15 Minuten pro IP-Adresse |
| [Übermittlung durch einen zugelassenen Validator](validators.md) | 10.000 | 5 Sekunden |

Bei 215 verschiedenen Hashwerten sendest du zunächst 100, wartest mindestens 10 Sekunden, sendest weitere 100, wartest erneut mindestens 10 Sekunden und sendest die restlichen 15. Die Clients erledigen das innerhalb eines Aufrufs automatisch. Sie halten Dateipfade und Ergebnisse im Arbeitsspeicher. Teile sehr große Verzeichnisse in kleinere Aufträge auf.

Verschiedene Aufrufe, Prozesse und Personen mit derselben öffentlichen IP-Adresse teilen sich das Abfragelimit. Nutze bei Bedarf eine gemeinsame Warteschlange. Wenn der Dienst dich zum Warten auffordert, halte die angegebene Pause ein. Wiederhole blockierte Anfragen nicht weiter. Wende dich für Integrationen mit höherem Datenvolumen an den [Support](https://xexle.com/contact).
