# API für Hash-Abfragen

[English](../api.md) · [简体中文](../zh-CN/api.md) · [Español](../es/api.md) · [Português](../pt-BR/api.md) · **Deutsch** · [Français](../fr/api.md) · [Русский](../ru/api.md) · [한국어](../ko/api.md)

[Startseite](../../README.de.md) · [OpenAPI](../../openapi/openapi.yaml) · [Dokumentation des Dienstes](https://hashcheck.xexle.com/api?lang=de)

Die öffentliche Abfrage unter `https://hashcheck.xexle.com/api/check` ist kostenlos und erfordert keine Authentifizierung. Übermittle die Werte per GET als URL-Parameter oder per POST als Formularfelder. Verwende möglichst POST, damit die Hashwerte nicht in der URL stehen. Sende ein Formular. Der Dienst unterstützt keinen JSON-Anfragekörper.

## Anfrage

Dieser Befehl sendet eine echte Anfrage für den SHA-256-Hash der drei Bytes `abc`.

```sh
curl --fail --silent --show-error --max-time 30 \
  --data-urlencode 'hashes=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad' \
  --data 'include_missing=1' \
  https://hashcheck.xexle.com/api/check
```

| Feld | Pflichtfeld | Wert |
| --- | --- | --- |
| `hashes` | Ja | 1 bis 100 SHA-256-Hashwerte mit jeweils 64 Hexadezimalzeichen, durch Kommas getrennt. |
| `include_missing` | Nein | Mit `1` forderst du für jeden akzeptierten Hashwert einen expliziten Code an. Standardmäßig erscheinen nur Treffer. |
| `found_only` | Nein | Ältere Option. Auch `0` fordert vollständige Ergebnisse an. Verwende vorzugsweise `include_missing=1`. |

Der Dienst akzeptiert auch Leerraumzeichen und Semikolons als Trennzeichen. Er wandelt die Werte in Kleinbuchstaben um, überspringt ungültige Einträge, entfernt Duplikate und stoppt beim Erreichen des Limits. Prüfe zuerst alle Eingaben und teile lange Listen in Pakete auf. Kombiniere Formularfelder und URL-Parameter nicht miteinander. Für vollständige Ergebnisse genügt `include_missing=1` oder `found_only=0`.

## Antwort

Das folgende Beispiel zeigt eine vollständige Antwort für einen Hashwert ohne Treffer. Die Einträge können sich ändern.

```json
{
  "status": true,
  "data": {
    "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad": 0
  }
}
```

Das Objekt `data` ordnet jedem zurückgegebenen Hashwert einen [Code für die Herkunft des Eintrags](response-codes.md) zu. Im Standardmodus liefert eine abgeschlossene Abfrage ohne Treffer `{"status":true,"data":{}}`.

## Fehler und Limits

```json
{"status":true,"data":{},"message":"Please wait 7 seconds before the next request."}
```

1. Brich die Verarbeitung bei einem Netzwerkfehler, einem erfolglosen HTTP-Status oder ungültigem JSON ab.
2. Prüfe, ob `status` den booleschen Wert `true` hat. Wenn `message` nicht leer ist, gilt die Abfrage auch bei diesem Status als unvollständig. Mögliche Gründe sind ungültige Eingaben, zu viele Anfragen oder eine Zugriffssperre.
3. Prüfe im vollständigen Modus, ob für jeden angefragten Hashwert eine ganze Zahl von 0 bis 3 vorliegt. Fehlt ein Ergebnis, ist die Abfrage unvollständig.
4. Halte den [Mindestabstand zwischen Anfragen](limits.md) ein. Beende die Anfragen, wenn der Zugriff verweigert wird. Aus einem Fehler lässt sich nicht schließen, dass es keinen Treffer gibt.

Die Beispiele greifen nur lesend auf den Dienst zu. Die [API für Validatoren](validators.md) beschreibt, wie du Einträge übermittelst und Zugangsdaten erneuerst.
