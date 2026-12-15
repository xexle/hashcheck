# Java

[English](README.md) · [简体中文](README.zh-CN.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Deutsch** · [Français](README.fr.md) · [Русский](README.ru.md) · [한국어](README.ko.md)

[Schnellstart](../../docs/de/quick-start.md)

Verwende das JDK ab Version 17. Führe unter macOS oder Linux `sh build.sh` in diesem Verzeichnis aus. Das Skript lädt Gson 2.13.2 mit curl von Maven Central herunter, prüft mit shasum den SHA-256-Hashwert und kompiliert den Client.

## Im aktuellen Verzeichnis ausführen

Wähle einen Befehl und setze deinen eigenen Pfad oder Hashwert ein.

```sh
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck hash e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck file ./example.bin
java -cp build:build/gson.jar com.xexle.hashcheck.HashCheck dir ./samples
```

Das Kommandozeilenprogramm gibt ein JSON-Objekt mit numerischen [Ergebniscodes](../../docs/de/response-codes.md) aus. Bei `hash` dienen Hashwerte in Kleinbuchstaben als Schlüssel, bei `file` und `dir` die lokalen Dateipfade. Bei `dir` enthält jeder Pfad das angegebene Verzeichnis. Bei Fehlern schreibt das Programm eine Meldung auf die Standardfehlerausgabe und endet mit einem Exitcode ungleich null.

Der Client überträgt nur SHA-256-Hashwerte, höchstens 100 verschiedene Werte pro Anfrage. Zwischen den Anfragen wartet er 10 Sekunden. Halte auch bei separaten Aufrufen über dieselbe IP-Adresse einen [Abstand von mindestens 10 Sekunden](../../docs/de/limits.md) ein.

## Einbindung in ein Projekt

Kopiere [HashCheck.java](HashCheck.java) in deinem Projekt in das Paket `com.xexle.hashcheck` und füge `com.google.code.gson:gson:2.13.2` als Abhängigkeit hinzu.

```java
import com.xexle.hashcheck.HashCheck;
import java.nio.file.Path;

class Example {
    public static void main(String[] args) throws Exception {
        var client = new HashCheck();
        int code = client.checkFile(Path.of("example.bin"));
        System.out.println(HashCheck.source(code));
    }
}
```

`checkHashes(Collection<String>)` liefert Codes mit Hashwerten in Kleinbuchstaben als Schlüssel. Bei `checkDirectory(Path)` dienen Dateipfade einschließlich des angegebenen Verzeichnisses als Schlüssel. `HashCheck.hashFile(Path)` berechnet den SHA-256-Hashwert lokal und sendet keine Anfrage.

Eine Ausnahme bedeutet, dass die Prüfung fehlgeschlagen ist.
