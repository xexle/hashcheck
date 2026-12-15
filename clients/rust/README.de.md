# Rust

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Deutsch** · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Schnellstart](../../docs/de/quick-start.md)

Verwende die stabile Version von Rust und Cargo. Beim ersten Build lädt Cargo die Abhängigkeiten von crates.io herunter.

## Im aktuellen Verzeichnis ausführen

Wähle einen Befehl und setze deinen eigenen Pfad oder Hashwert ein.

```sh
cargo run --locked -- hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
cargo run --locked -- file ./example.bin
cargo run --locked -- dir ./samples
```

Das Kommandozeilenprogramm gibt ein JSON-Objekt mit numerischen [Ergebniscodes](../../docs/de/response-codes.md) aus. Bei `hash` dienen Hashwerte in Kleinbuchstaben als Schlüssel, bei `file` und `dir` die lokalen Dateipfade. Bei `dir` enthält jeder Pfad das angegebene Verzeichnis. Bei Fehlern schreibt das Programm eine Meldung auf die Standardfehlerausgabe und endet mit einem Exitcode ungleich null.

Der Client überträgt nur SHA-256-Hashwerte, höchstens 100 verschiedene Werte pro Anfrage. Zwischen den Anfragen wartet er 10 Sekunden. Halte auch bei separaten Aufrufen über dieselbe IP-Adresse einen [Abstand von mindestens 10 Sekunden](../../docs/de/limits.md) ein.

## Einbindung in ein Projekt

Füge im anderen lokalen Projekt unter `[dependencies]` in der Cargo.toml den Eintrag `xexle-hashcheck = { path = "../hashcheck/clients/rust" }` ein. Passe den relativen Pfad an deine lokale Kopie des Repositorys an.

```rust
use std::path::Path;
use xexle_hashcheck::{source, Client, Result};

fn main() -> Result<()> {
    let client = Client::default();
    let code = client.check_file(Path::new("example.bin"))?;
    println!("{code} {}", source(code));
    Ok(())
}
```

`client.check_hashes(&[...])` liefert Codes mit Hashwerten in Kleinbuchstaben als Schlüssel. Bei `client.check_directory(path)` dienen Dateipfade einschließlich des angegebenen Verzeichnisses als Schlüssel. `hash_file(path)` berechnet den SHA-256-Hashwert lokal und sendet keine Anfrage.

Die Aufrufe sind synchron. Die Pfade, die als Schlüssel dienen, sind UTF-8-kodiert. Behandle Fehler über `Result`.
