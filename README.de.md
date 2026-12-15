<img src="assets/hashcheck.png" width="76" alt="">

# Xexle HashCheck

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Deutsch** · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

**Prüfe, ob Xexle einen Eintrag zu einer Datei hat, ohne die Datei hochzuladen.** Die Clients berechnen den SHA-256-Hash lokal und senden nur den Hashwert. Öffentliche Abfragen sind kostenlos und erfordern keinen API-Schlüssel.

[Schnellstart](docs/de/quick-start.md) · [API-Referenz](docs/de/api.md) · [OpenAPI](openapi/openapi.yaml) · [Online-Abfrage](https://hashcheck.xexle.com/?lang=de)

## Erste Abfrage

Führe den folgenden Befehl im Stammverzeichnis des Projekts aus, um eine lokale Datei zu prüfen. Du brauchst Python 3.10 oder neuer. Zusätzliche Pakete sind nicht erforderlich.

```sh
python3 clients/python/xexle_hashcheck.py file README.md
```

Die Beispielausgabe `{"README.md": 0}` bedeutet, dass die Abfrage abgeschlossen ist und kein Eintrag zum Hashwert gefunden wurde. Das Ergebnis kann sich ändern. Warte zwischen Abfragen von derselben IP-Adresse **mindestens 10 Sekunden**. Das Webformular zählt mit.

## Client auswählen

Jedes Verzeichnis enthält eine Bibliothek und ein Beispiel für die Kommandozeile. Wähle eine Programmiersprache aus, um die Voraussetzungen und ein Integrationsbeispiel zu sehen.

| Client | Voraussetzungen | Client | Voraussetzungen |
| --- | --- | --- | --- |
| [Python](clients/python/README.de.md) | Python 3.10+ | [Go](clients/go/README.de.md) | Go 1.22+ |
| [JavaScript](clients/javascript/README.de.md) | Node.js 24.3+ | [TypeScript](clients/typescript/README.de.md) | Node.js 24.3+ |
| [PHP](clients/php/README.de.md) | PHP 8.1+, cURL | [C#](clients/csharp/README.de.md) | .NET 10 |
| [Java](clients/java/README.de.md) | JDK 17+, Gson | [Rust](clients/rust/README.de.md) | Stabile Rust-Version und Cargo |
| [Bash](clients/bash/README.de.md) | Bash, curl, jq, OpenSSL | [HTTP](docs/de/api.md) | Beliebiger HTTPS-Client |

Mit `dir PFAD` prüfst du ein Verzeichnis mit hochgeladenen Dateien. Die Clients fragen jeden eindeutigen Hashwert einmal ab, bündeln bis zu 100 Werte pro Anfrage und ordnen die Ergebnisse den lokalen Pfaden zu. So kannst du eine [Warteschlange für die Prüfung](examples/README.de.md) anlegen, ohne Dateien zu verschieben oder zu löschen.

## Ergebnisse verstehen

| Code | Quelle | Bedeutung |
| --- | --- | --- |
| `0` | `not_found` | Kein Eintrag gefunden. Das garantiert keine Sicherheit. |
| `1` | `service_listed` | Der Hashwert steht auf der Liste von Xexle. |
| `2` | `validator_submitted` | Ein zugelassener Validator hat den Eintrag übermittelt. |
| `3` | `user_reported` | Die Meldung stammt von einem Nutzer und wurde noch nicht geprüft. |

Ein Treffer allein belegt weder die Schädlichkeit noch die Rechtswidrigkeit einer Datei. Prüfe vor einer Entscheidung [Quelle und Kontext](docs/de/response-codes.md). **Bei einem Fehler bleibt das Ergebnis offen.** Gib für eine fehlgeschlagene Abfrage niemals den Code `0` zurück.

## Integration

- [Abfrage-API](docs/de/api.md) · [Anfragelimits](docs/de/limits.md) · [Beispiele](examples/README.de.md) · [Leitfaden für KI-Assistenten](ai/integration.de.md)
- [Zugang für Validatoren](docs/de/validators.md) · [Datenschutz](docs/de/privacy.md) · [Häufige Fragen](docs/de/faq.md) · [Support](https://xexle.com/contact)
- [Mitwirken und lokal testen](CONTRIBUTING.de.md) · [Sicherheit](SECURITY.de.md) · [Änderungsprotokoll](CHANGELOG.de.md)

© 2026 Xexle. Für die Clients und die zugehörige Dokumentation gilt die [MIT-Lizenz](LICENSE). Für den Onlinedienst gelten eigene [Nutzungsbedingungen](https://hashcheck.xexle.com/terms?lang=de).
