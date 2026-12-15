# Anweisungen für KI-Programmierassistenten

[English](integration.md) · [简体中文](integration.zh-CN.md) · [Español](integration.es.md) · [Português](integration.pt-BR.md) · **Deutsch** · [Français](integration.fr.md) · [Русский](integration.ru.md) · [한국어](integration.ko.md)

[Startseite](../README.de.md)

Mit diesen Anweisungen lässt sich HashCheck für rein lesende Abfragen in eine Anwendung integrieren.

> Wähle den [Client](../README.de.md) für die Programmiersprache der Anwendung. Belasse die Dateien auf dem Gerät des Nutzers. Berechne SHA-256 aus den unveränderten Bytes in einem Datenstrom. Sende nur Hashwerte, deren Abfrage der Nutzer genehmigt hat. Lade niemals eine Datei, ihren Namen oder ihren Pfad hoch.
>
> Richte dich bei einem eigenen HTTP-Client nach der [API-Referenz](../docs/de/api.md). Verwende HTTPS und POST-Anfragen mit den Formularfeldern `hashes` und `include_missing=1`. Wandle die Hashwerte in Kleinbuchstaben um und entferne Duplikate. Prüfe höchstens 100 Hashwerte pro Anfrage und warte zwischen Anfragen von derselben IP-Adresse mindestens 10 Sekunden. Stimme parallele Aufgaben aufeinander ab. Lass die TLS-Prüfung aktiviert und lege Zeitlimits fest.
>
> Behandle das Ergebnis bei Netzwerkfehlern, abgelehnten Anfragen, unvollständigen Antworten, nicht leeren Meldungen und ungültigen Codes als ungeklärt. Halte die angegebenen Wartezeiten ein und stoppe bei verweigertem Zugriff. Unterscheide alle [vier Quellenkennzeichnungen](../docs/de/response-codes.md) und verlange vor nachteiligen Maßnahmen eine Prüfung durch einen Menschen. Lösche keine Dateien und sperre keine Nutzer allein aufgrund eines Treffers.
>
> Teste mit synthetischen Daten und der [lokalen Testumgebung](../CONTRIBUTING.de.md). Rufe die produktive API nur mit Genehmigung des Betreibers auf. Übermittle keine neuen Einträge, erneuere keine Zugangsdaten und schreibe keine Geheimnisse in Protokolle. Gib genau an, was du getestet hast.
