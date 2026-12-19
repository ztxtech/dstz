# Evidenz speichern und laden

[`dstz.serialization` API](../../api/serialization.md)

## Eine leere Verteilung als lesbaren Text speichern {#usage-dstz.serialization.dumps}

[`dumps` · Prinzip und Parameter ansehen](../../api/serialization.md#dstz.serialization.dumps)

Solange noch keine Beobachtung eingegangen ist, kann man die leere Verteilung speichern, um beim nächsten Lesen weiter Aufzeichnungen hinzuzufügen.
Im Beispiel ist die Versionsnummer 1 und das Array der Aufzeichnungen leer; es wurde also kein Fokalelement geschrieben.
Beim Speichern in eine Datei schreibt man die zurückgegebene Zeichenkette als UTF-8.

```pycon
>>> from dstz.core.distribution import Evidence
>>> from dstz.serialization import dumps
>>> dumps(Evidence())
'{"version":1,"records":[]}'

```

## Fremde Evidenz einlesen und das Gewicht eines einzelnen Eintrags prüfen {#usage-dstz.serialization.loads}

[`loads` · Prinzip und Parameter ansehen](../../api/serialization.md#dstz.serialization.loads)

Nach Erhalt einer Evidenzdatei liest man zuerst den ganzen Text als UTF-8 und übergibt ihn dann an den Parser.
Im Beispiel findet man unter dem Zeichenkettiketikett 甲 den Wert 0.5; das ursprüngliche Gewicht bleibt also erhalten.
Soll die Evidenz als vollständige Wahrscheinlichkeitsverteilung dienen, ist zusätzlich die fehlende andere Hälfte der Masse zu prüfen.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.serialization import loads
>>> loads('{"version":1,"records":[["甲",0.5]]}')[Element('甲')]
0.5

```

## Interne Implementierung

Diese Hilfsfunktionen dienen zum Lesen des Quellcodes und zum Debuggen.

### Zusammengesetzte Etiketten wiederherstellen, die als Wörterbuchschlüssel taugen {#usage-dstz.serialization._label}

[`_label` · Prinzip und Parameter ansehen](../../api/serialization.md#dstz.serialization._label)

Liest man aus JSON ein Etikett, das aus Region und Nummer besteht, schaltet man die Dekodieroption ein, um Arrays anzunehmen.
Das Beispiel behält die Reihenfolge von 甲 und der Zahl 2; das entstandene Tupel lässt sich direkt in eine Menge aufnehmen.
Für das umgekehrte Schreiben übergibt man ein Tupel und behält die Standardoption.

```pycon
>>> from dstz.serialization import _label
>>> _label(['甲', 2], decoding=True)
('甲', 2)

```

### Die Darstellung eines ungeordneten Fokalelements vor dem Schreiben prüfen {#usage-dstz.serialization._encode}

[`_encode` · Prinzip und Parameter ansehen](../../api/serialization.md#dstz.serialization._encode)

Beim Vergleich zweier exportierter Aufzeichnungen prüft man zuerst, wie eine Menge in ein Objekt mit Typmarkierung umgewandelt wird.
Im Beispiel erscheinen die beiden eingegebenen Zahlen unter dem Feld set, nach Kodierungstext geordnet als 1, 2.
Die Textsortierung mehrstelliger Zahlen kann von der numerischen Sortierung abweichen.

```pycon
>>> from dstz.serialization import _encode
>>> _encode({2, 1})
{'set': [1, 2]}

```

### Doppelte Feldnamen beim Parsen erkennen {#usage-dstz.serialization._object}

[`_object` · Prinzip und Parameter ansehen](../../api/serialization.md#dstz.serialization._object)

Beim Prüfen fremder JSON-Dateien lässt man den Parser zuerst die ursprünglichen Feldpaare behalten, damit ein gleichnamiges Feld nicht vom späteren Wert überschrieben wird.
Im Beispiel gibt es das Feld version nur einmal, daher lässt es sich in ein Wörterbuch zurückführen.
Tritt es doppelt auf, wird ein Fehler gemeldet, selbst wenn zweimal 1 eingetragen ist.

```pycon
>>> from dstz.serialization import _object
>>> _object([('version', 1)])
{'version': 1}

```

### Verschachtelte Arrays in Mitglieder einer Menge zurückführen {#usage-dstz.serialization._members}

[`_members` · Prinzip und Parameter ansehen](../../api/serialization.md#dstz.serialization._members)

Beim Lesen von Etiketten des Produktraums listet das äußere Array die Mitglieder auf, und ein inneres Array stellt ein zusammengesetztes Etikett dar.
Das Beispiel führt nur ein Tupel aus 1 und 2 zurück.
Soll zwei unabhängige Atome bezeichnet werden, sind sie nebeneinander in das äußere Array zu setzen.

```pycon
>>> from dstz.serialization import _members
>>> _members([[1, 2]])
{(1, 2)}

```
