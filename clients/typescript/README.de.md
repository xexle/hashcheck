# HashCheck für TypeScript

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Deutsch** · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Schnellstart](../../docs/de/quick-start.md)

Verwende Node.js ab Version 24.3 mit nativer TypeScript-Unterstützung. Behalte dieses Verzeichnis neben [javascript](../javascript/README.de.md), damit beide Clients denselben Code für Netzwerkzugriffe, Validierung und Dateiverarbeitung nutzen. Du brauchst weder einen Build-Schritt noch zusätzliche Laufzeitpakete.

## Im aktuellen Verzeichnis ausführen

Wähle einen Befehl und setze deinen eigenen Pfad oder Hashwert ein.

```sh
node cli.mts hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
node cli.mts file ./example.bin
node cli.mts dir ./uploads
```

Das Kommandozeilenprogramm gibt ein JSON-Objekt mit numerischen [Ergebniscodes](../../docs/de/response-codes.md) aus. Bei `hash` dienen Hashwerte in Kleinbuchstaben als Schlüssel, bei `file` und `dir` die lokalen Dateipfade. Bei `dir` enthält jeder Pfad das angegebene Verzeichnis. Bei Fehlern schreibt das Programm eine Meldung auf die Standardfehlerausgabe und endet mit einem Exitcode ungleich null.

Der Client überträgt nur SHA-256-Hashwerte, höchstens 100 verschiedene Werte pro Anfrage. Zwischen den Anfragen wartet er 10 Sekunden. Halte auch bei separaten Aufrufen über dieselbe IP-Adresse einen [Abstand von mindestens 10 Sekunden](../../docs/de/limits.md) ein.

## Einbindung in ein Projekt

Speichere dein Modul im selben Verzeichnis wie [hashcheck.mts](hashcheck.mts).

```ts
import { HashCheck, type FileResult } from "./hashcheck.mts";

const client = new HashCheck();
const result: FileResult = await client.inspectFile("./example.bin");
console.log(result.path, result.code, result.source);
```

`inspectFile` liefert den lokalen Pfad, einen typisierten Code und die [Bezeichnung der Quelle](../../docs/de/response-codes.md). Bei einem Fehler wird das Promise abgelehnt. Verwende `checkFile`, wenn du nur den numerischen Code brauchst. Die [gemeinsamen Node.js-Methoden](../javascript/README.de.md) `checkHashes` und `checkDirectory` unterstützen mehrere Hashwerte bzw. die rekursive Verzeichnisprüfung.

Mit einer lokalen Installation von TypeScript ab Version 5.9 kannst du optional die Typen prüfen.

```sh
tsc --strict --noEmit --module nodenext --allowImportingTsExtensions cli.mts
```
