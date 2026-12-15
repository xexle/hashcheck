# HashCheck für Node.js

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Deutsch** · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Schnellstart](../../docs/de/quick-start.md)

Verwende Node.js ab Version 24.3. Der Client verwendet integrierte Module und benötigt keine npm-Pakete.

## Im aktuellen Verzeichnis ausführen

Wähle einen Befehl und setze deinen eigenen Pfad oder Hashwert ein.

```sh
node cli.mjs hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
node cli.mjs file ./example.bin
node cli.mjs dir ./uploads
```

Das Kommandozeilenprogramm gibt ein JSON-Objekt mit numerischen [Ergebniscodes](../../docs/de/response-codes.md) aus. Bei `hash` dienen Hashwerte in Kleinbuchstaben als Schlüssel, bei `file` und `dir` die lokalen Dateipfade. Bei `dir` enthält jeder Pfad das angegebene Verzeichnis. Bei Fehlern schreibt das Programm eine Meldung auf die Standardfehlerausgabe und endet mit einem Exitcode ungleich null.

Der Client überträgt nur SHA-256-Hashwerte, höchstens 100 verschiedene Werte pro Anfrage. Zwischen den Anfragen wartet er 10 Sekunden. Halte auch bei separaten Aufrufen über dieselbe IP-Adresse einen [Abstand von mindestens 10 Sekunden](../../docs/de/limits.md) ein.

## Einbindung in ein Projekt

Kopiere [hashcheck.mjs](hashcheck.mjs) in das Verzeichnis deines Anwendungsmoduls.

```js
import { HashCheck, sources } from "./hashcheck.mjs";

const client = new HashCheck();
try {
  const code = await client.checkFile("./example.bin");
  console.log(code, sources[code]);
} catch (error) {
  console.error("Lookup incomplete", error.message);
}
```

`client.checkHashes([digest, ...])` liefert Codes mit Hashwerten in Kleinbuchstaben als Schlüssel. Bei `client.checkDirectory(path)` dienen Dateipfade einschließlich des angegebenen Verzeichnisses als Schlüssel. `hashFile(path)` berechnet den SHA-256-Hashwert lokal und sendet keine Anfrage.

`hashFile` wird separat exportiert. Die Verzeichnisprüfung durchsucht Unterverzeichnisse rekursiv und überspringt symbolische Links. Fange Fehler bei asynchronen Aufrufen mit `try/catch` ab. Lies die [Erläuterungen zu den Codes](../../docs/de/response-codes.md), bevor du einen Treffer für eine Moderationsentscheidung heranziehst.
