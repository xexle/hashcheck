# Häufige Fragen

[English](../faq.md) · [简体中文](../zh-CN/faq.md) · [Español](../es/faq.md) · [Português](../pt-BR/faq.md) · **Deutsch** · [Français](../fr/faq.md) · [Русский](../ru/faq.md) · [한국어](../ko/faq.md)

[Startseite](../../README.de.md) · [Häufige Fragen zum Dienst](https://hashcheck.xexle.com/faq?lang=de)

## Brauche ich einen Schlüssel oder ein kostenpflichtiges Konto?

Öffentliche Abfragen sind kostenlos und erfordern keinen API-Schlüssel. Für das [automatische Hinzufügen von Einträgen](validators.md) ist vorab eine Genehmigung erforderlich.

## Kann ich einen Dateinamen, MD5 oder einen perzeptuellen Hash verwenden?

Berechne den SHA-256-Hashwert aus den Bytes der Datei. Eine Umbenennung ändert den Hashwert nicht. HashCheck sucht nach exakten Übereinstimmungen und kann die Ähnlichkeit von Dateien nicht beurteilen.

## Warum ist die Antwort leer?

Standardmäßig liefert die Abfrage nur Treffer. Prüfe zuerst `status` und `message`. Fordere mit `include_missing=1` für jeden Hashwert ein ausdrückliches Ergebnis an und vergleiche die zurückgegebenen Schlüssel mit deiner Eingabe. Siehe [API-Fehler](api.md).

## Rechtfertigt ein Treffer die Sperrung eines Nutzers?

Ein Treffer weist auf einen Eintrag hin. Prüfe die Quelle, den Kontext und die Regeln deiner Plattform. Meldungen von Nutzern sind ungeprüft. Auch ein fehlender Eintrag garantiert nicht, dass eine Datei sicher ist.

## Kann ich ohne Verbindung zu HashCheck testen?

Ja. [Führe die Schnittstellentests](../../CONTRIBUTING.de.md) mit einem lokalen Server und synthetischen Daten aus. Die üblichen Befehle der Clients nutzen den Onlinedienst.

## Wo kann ich einen falschen Eintrag melden?

Wende dich an den [Support von Xexle](https://xexle.com/contact). Veröffentliche in öffentlichen Issues keine Hashwerte, Tokens oder Einzelheiten zum Fall.
