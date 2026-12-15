# Go

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Deutsch** · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Schnellstart](../../docs/de/quick-start.md)

Verwende Go ab Version 1.22. Der Client benötigt nur die Standardbibliothek.

## Im aktuellen Verzeichnis ausführen

Wähle einen Befehl und setze deinen eigenen Pfad oder Hashwert ein.

```sh
go run ./cmd/hashcheck hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
go run ./cmd/hashcheck file ./example.bin
go run ./cmd/hashcheck dir ./samples
```

Das Kommandozeilenprogramm gibt ein JSON-Objekt mit numerischen [Ergebniscodes](../../docs/de/response-codes.md) aus. Bei `hash` dienen Hashwerte in Kleinbuchstaben als Schlüssel, bei `file` und `dir` die lokalen Dateipfade. Bei `dir` enthält jeder Pfad das angegebene Verzeichnis. Bei Fehlern schreibt das Programm eine Meldung auf die Standardfehlerausgabe und endet mit einem Exitcode ungleich null.

Der Client überträgt nur SHA-256-Hashwerte, höchstens 100 verschiedene Werte pro Anfrage. Zwischen den Anfragen wartet er 10 Sekunden. Halte auch bei separaten Aufrufen über dieselbe IP-Adresse einen [Abstand von mindestens 10 Sekunden](../../docs/de/limits.md) ein.

## Einbindung in ein Projekt

In diesem Modul importierst du `xexle/hashcheck`. Kopiere [hashcheck.go](hashcheck.go) in anderen Projekten in ein Paket und passe den Importpfad an.

```go
package main

import (
    "fmt"
    "log"
    "xexle/hashcheck"
)

func main() {
    client := hashcheck.Client{}
    code, err := client.CheckFile("example.bin")
    if err != nil {
        log.Fatal(err)
    }
    fmt.Println(code, code.Source())
}
```

`client.CheckHashes([]string{...})` liefert Codes mit Hashwerten in Kleinbuchstaben als Schlüssel. Bei `client.CheckDirectory(path)` dienen Dateipfade einschließlich des angegebenen Verzeichnisses als Schlüssel. `hashcheck.HashFile(path)` berechnet den SHA-256-Hashwert lokal und sendet keine Anfrage.

Prüfe immer zuerst `err`, bevor du die Ergebnisse auswertest.
