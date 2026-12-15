<img src="assets/hashcheck.png" width="76" alt="">

# Xexle HashCheck — API für SHA-256-Abfragen zur Moderation von Inhalten

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Deutsch** · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

**Mit der kostenlosen API von Xexle HashCheck kannst du prüfen, ob Xexle den SHA-256-Hash einer Datei erfasst hat.** Die neun Clients berechnen die Hashwerte lokal. Dateien, Dateinamen und Pfade bleiben auf deinem Gerät. Für öffentliche Abfragen brauchst du keinen API-Schlüssel.

Du kannst eine einzelne Datei, ein Verzeichnis oder bis zu **100 SHA-256-Hashwerte pro Anfrage** prüfen. Bei jedem Treffer zeigt HashCheck an, woher der Eintrag stammt. So können Moderatoren entscheiden, welche Uploads sie überprüfen sollten.

[Schnellstart](docs/de/quick-start.md) · [API-Referenz](docs/de/api.md) · [OpenAPI](openapi/openapi.yaml) · [Online-Abfrage](https://hashcheck.xexle.com/?lang=de)

## Erste Abfrage

Führe diesen Befehl mit Python 3.10 oder neuer im Stammverzeichnis des Repositorys aus. Er sendet den Hashwert der Datei README.md an die öffentliche API. Zusätzliche Pakete brauchst du nicht.

```sh
python3 clients/python/xexle_hashcheck.py file README.md
```

Die Beispielausgabe `{"README.md": 0}` bedeutet, dass die Abfrage abgeschlossen ist und kein Eintrag zum Hashwert gefunden wurde. Das Ergebnis kann sich ändern. Warte zwischen Abfragen von derselben IP-Adresse **mindestens 10 Sekunden**. Das Webformular zählt mit.

## Client auswählen

Jedes Verzeichnis enthält eine Bibliothek und ein Beispiel für die Kommandozeile. Der [Schnellstart](docs/de/quick-start.md) zeigt dir, wie du dieselbe Datei in allen neun Programmiersprachen prüfst.

| Client | Voraussetzungen | Client | Voraussetzungen |
| --- | --- | --- | --- |
| [Python](clients/python/README.de.md) | Python 3.10+ | [Go](clients/go/README.de.md) | Go 1.22+ |
| [JavaScript](clients/javascript/README.de.md) | Node.js 24.3+ | [TypeScript](clients/typescript/README.de.md) | Node.js 24.3+ |
| [PHP](clients/php/README.de.md) | PHP 8.1+, cURL | [C#](clients/csharp/README.de.md) | .NET 10 |
| [Java](clients/java/README.de.md) | JDK 17+, Gson | [Rust](clients/rust/README.de.md) | Stabile Rust-Version und Cargo |
| [Bash](clients/bash/README.de.md) | Bash, curl, jq, OpenSSL | [HTTP](docs/de/api.md) | Beliebiger HTTPS-Client |

## Wie können Plattformen HashCheck einsetzen?

- **Soziale Netzwerke.** Prüfe ein Bild, bevor du seine Größe für einen Beitrag änderst. Stimmt der Hashwert mit einer Nutzermeldung überein, [stelle den Upload zur Prüfung in die Warteschlange](examples/README.de.md) und gib die Quelle der Meldung an.
- **Filehosting-Dienste.** Prüfe mit `dir PATH` ein Verzeichnis mit hochgeladenen Dateien. Die Clients fragen jeden Hashwert pro Durchlauf nur einmal ab und ordnen das Ergebnis allen zugehörigen lokalen Pfaden zu. Für 250 Dateien mit 80 verschiedenen Hashwerten genügt eine einzige Anfrage.
- **Messenger-Apps.** Wenn ein Nutzer einen Anhang meldet, prüfe dessen Hashwert auf einem Gerät, das bereits Zugriff auf die Datei hat. Der Moderator kann das Ergebnis mit der Meldung abgleichen, ohne den Anhang an HashCheck zu senden.

## Ergebnisse verstehen

Die [Abfrage-API](docs/de/api.md) liefert für jeden Treffer einen Code, der die Quelle des Eintrags angibt. Kommt derselbe Hashwert in mehreren Quellen vor, gibt die API nur den Code mit der höchsten Priorität zurück. Dabei gilt die Reihenfolge `1` → `2` → `3`. Der Code zeigt, wer den Eintrag übermittelt hat. Er sagt nichts über das Risiko aus.

| Code | Quelle | Bedeutung |
| --- | --- | --- |
| `0` | `not_found` | Kein Eintrag gefunden. Das garantiert keine Sicherheit. |
| `1` | `service_listed` | Der Hashwert steht auf der Liste von Xexle. |
| `2` | `validator_submitted` | Ein zugelassener Validator hat den Eintrag übermittelt. |
| `3` | `user_reported` | Die Meldung stammt von einem Nutzer und wurde noch nicht geprüft. |

Ein Treffer allein belegt weder die Schädlichkeit noch die Rechtswidrigkeit einer Datei. Prüfe vor einer Entscheidung [Quelle und Kontext](docs/de/response-codes.md). **Bei einem Fehler bleibt das Ergebnis offen.** Gib für eine fehlgeschlagene Abfrage niemals den Code `0` zurück.

## Häufige Fragen

### Erkennt HashCheck umbenannte oder bearbeitete Dateien?

Beim Umbenennen einer Datei bleibt ihr SHA-256-Hash unverändert. Wenn du ein Bild erneut komprimierst oder seine Metadaten bearbeitest, können sich die Bytes der Datei und damit ihr Hashwert ändern. HashCheck findet nur exakte Übereinstimmungen. Ähnlich aussehende Bilder erkennt der Dienst nicht.

### Welche Daten erhält die API?

Die Clients senden SHA-256-Hashwerte und eine Abfrageoption über HTTPS. Der Dienst kann die IP-Adresse sehen, von der die Verbindung ausgeht. Identische Dateien haben denselben Hashwert. Lies nach, [welche Daten dein Gerät verlassen](docs/de/privacy.md).

### Warum gibt die API ein leeres `data`-Objekt zurück?

Wenn eine erfolgreiche Abfrage keine Treffer ergibt, bleibt das Objekt `data` leer. Standardmäßig gibt `/api/check` nur Treffer zurück. Prüfe zuerst, ob `status` den Wert `true` hat und weder eine Fehlermeldung noch eine Aufforderung zum Warten vorliegt. Sende `include_missing=1`, um für jeden akzeptierten Hashwert ein explizites Ergebnis zu erhalten. Sieh dir das [Beispiel für Anfrage und Antwort](docs/de/api.md) an.

### Kann HashCheck einen Malware-Scanner ersetzen?

Nein. HashCheck sucht anhand des Hashwerts nach vorhandenen Einträgen. Der Dienst untersucht weder den Inhalt noch das Verhalten einer Datei. Führe deine Malware-Scans und Moderationsprüfungen weiterhin durch.

## Ressourcen für die Integration

Auf der [offiziellen HashCheck-Website](https://hashcheck.xexle.com/?lang=de) findest du die [API-Dokumentation](https://hashcheck.xexle.com/api?lang=de), [Codebeispiele](https://hashcheck.xexle.com/libraries?lang=de) und [Antworten auf häufige Fragen zum Dienst](https://hashcheck.xexle.com/faq?lang=de).

- [Abfrage-API](docs/de/api.md) · [Anfragelimits](docs/de/limits.md) · [Beispiele](examples/README.de.md) · [Leitfaden für KI-Assistenten](ai/integration.de.md)
- [Zugang für Validatoren](docs/de/validators.md) · [Datenschutz](docs/de/privacy.md) · [Häufige Fragen](docs/de/faq.md) · [Support](https://xexle.com/contact)
- [Mitwirken und lokal testen](CONTRIBUTING.de.md) · [Sicherheit](SECURITY.de.md) · [Änderungsprotokoll](CHANGELOG.de.md)

© 2026 Xexle. Für die Clients und die zugehörige Dokumentation gilt die [MIT-Lizenz](LICENSE). Für den Onlinedienst gelten eigene [Nutzungsbedingungen](https://hashcheck.xexle.com/terms?lang=de).
