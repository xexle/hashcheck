# Schnellstart

[English](../quick-start.md) · [简体中文](../zh-CN/quick-start.md) · [Español](../es/quick-start.md) · [Português](../pt-BR/quick-start.md) · **Deutsch** · [Français](../fr/quick-start.md) · [Русский](../ru/quick-start.md) · [한국어](../ko/quick-start.md)

[Startseite](../../README.de.md)

## Eine Datei prüfen

Öffne den Projektordner und wähle **einen einzigen Befehl**. Alle Beispiele prüfen dieselbe lokale README-Datei und senden eine echte Anfrage an HashCheck. Mit den [lokalen Tests](../../CONTRIBUTING.de.md) kannst du die Clients ausprobieren, ohne Hashwerte an den Dienst zu senden.

| Sprache | Befehl im Stammverzeichnis des Repositorys |
| --- | --- |
| Python | `python3 clients/python/xexle_hashcheck.py file README.md` |
| JavaScript | `node clients/javascript/cli.mjs file README.md` |
| TypeScript | `node clients/typescript/cli.mts file README.md` |
| PHP | `php clients/php/cli.php file README.md` |
| Bash | `bash clients/bash/hashcheck.sh file README.md` |
| Go | `(cd clients/go && go run ./cmd/hashcheck file ../../README.md)` |
| Rust | `cargo run --locked --manifest-path clients/rust/Cargo.toml -- file README.md` |
| C# | `dotnet run --project clients/csharp -- file README.md` |
| Java | `sh clients/java/build.sh && java -cp clients/java/build:clients/java/build/gson.jar com.xexle.hashcheck.HashCheck file README.md` |

Die Befehle sind für macOS und Linux ausgelegt. Beim ersten Build können Java und Rust Abhängigkeiten herunterladen. TypeScript verwendet das Modul aus dem benachbarten JavaScript-Verzeichnis. Beachte die [Systemanforderungen](../../README.de.md).

## Eingabe ändern

Ersetze `file README.md` am Ende des Befehls durch eine der folgenden Optionen.

- `hash DIGEST [DIGEST ...]` prüft SHA-256-Hashwerte aus jeweils 64 Hexadezimalzeichen. Die Schlüssel der Ausgabe sind die Hashwerte in Kleinbuchstaben.
- `file "my file.bin"` prüft eine reguläre Datei. Der Schlüssel der Ausgabe ist der lokale Pfad.
- `dir ./uploads` prüft reguläre Dateien im Verzeichnis und in allen Unterverzeichnissen. Symbolische Links werden übersprungen. Bei einem leeren Verzeichnis gibt der Client ohne Anfrage `{}` zurück.

Bei Erfolg gibt der Befehl ein JSON-Objekt mit [Ergebniscodes](response-codes.md) aus. Bei einem Fehler schreibt er eine Diagnose auf stderr und endet mit einem von null verschiedenen Exitcode. Prüfe diesen Code, bevor du die Ausgabe auswertest. Beachte das [gemeinsame Limit pro IP-Adresse](limits.md) auch bei mehreren Programmen.

Für direkte HTTP-Anfragen gibt es ein [Beispiel mit curl](api.md). Die [Integrationsbeispiele](../../examples/README.de.md) zeigen, wie du eine Bibliothek einbindest.
