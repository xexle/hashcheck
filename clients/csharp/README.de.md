# C# / .NET

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Deutsch** · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Schnellstart](../../docs/de/quick-start.md)

Verwende das .NET 10 SDK und führe `dotnet build -c Release` in diesem Verzeichnis aus. Unter macOS und Linux unterscheidet der Client leere Dateien mit dem Systemprogramm `test` von benannten Pipes.

## Im aktuellen Verzeichnis ausführen

Wähle einen Befehl und setze deinen eigenen Pfad oder Hashwert ein.

```sh
dotnet bin/Release/net10.0/HashCheck.dll hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
dotnet bin/Release/net10.0/HashCheck.dll file ./example.bin
dotnet bin/Release/net10.0/HashCheck.dll dir ./samples
```

Das Kommandozeilenprogramm gibt ein JSON-Objekt mit numerischen [Ergebniscodes](../../docs/de/response-codes.md) aus. Bei `hash` dienen Hashwerte in Kleinbuchstaben als Schlüssel, bei `file` und `dir` die lokalen Dateipfade. Bei `dir` enthält jeder Pfad das angegebene Verzeichnis. Bei Fehlern schreibt das Programm eine Meldung auf die Standardfehlerausgabe und endet mit einem Exitcode ungleich null.

Der Client überträgt nur SHA-256-Hashwerte, höchstens 100 verschiedene Werte pro Anfrage. Zwischen den Anfragen wartet er 10 Sekunden. Halte auch bei separaten Aufrufen über dieselbe IP-Adresse einen [Abstand von mindestens 10 Sekunden](../../docs/de/limits.md) ein.

## Einbindung in ein Projekt

Füge im anderen .NET-10-Projekt einen Projektverweis auf [HashCheck.csproj](HashCheck.csproj) hinzu.

```csharp
using Xexle;

var client = new HashCheck();
int code = await client.CheckFileAsync("example.bin");
Console.WriteLine(HashCheck.Source(code));
```

`CheckHashesAsync(IEnumerable<string>)` liefert Codes mit Hashwerten in Kleinbuchstaben als Schlüssel. Bei `CheckDirectoryAsync(string)` dienen Dateipfade einschließlich des angegebenen Verzeichnisses als Schlüssel. `HashCheck.HashFileAsync(string)` berechnet den SHA-256-Hashwert lokal und sendet keine Anfrage.

Alle asynchronen Methoden akzeptieren ein Abbruchtoken. Eine Ausnahme bedeutet, dass die Prüfung fehlgeschlagen ist.
