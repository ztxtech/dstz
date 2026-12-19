# Evidenz mit JSON speichern und wiederherstellen

## Ein Urteil speichern

Angenommen, zwei Urteile über das Wetter sollen an ein anderes Programm übergeben werden. `dumps` liefert eine Zeichenkette, und der Empfänger stellt die Evidenz mit `loads` wieder her. Chinesische Bezeichnungen sind direkt lesbar.

```pycon
>>> import json
>>> from dstz import Element, Evidence
>>> from dstz.serialization import dumps, loads
>>> weather = Evidence({Element({'晴'}): 0.6, Element({'晴', '雨'}): 0.3, Element(set()): 0.0})
>>> text = dumps(weather)
>>> json.loads(text)['version']
1
>>> restored = loads(text)
>>> restored[Element({'晴', '雨'})]
0.3
>>> restored[Element(set())]
0.0
>>> restored == weather
True

```

Jede Aufzeichnung speichert nur die bereits angegebenen Fokalelemente und endliche Gleitkommagewichte. Nullwerte, negative Gewichte und Gewichte größer als 1 bleiben unverändert erhalten; fehlende Einträge werden nicht ergänzt, und es findet keine Normalisierung statt. Bevor das Ergebnis als Wahrscheinlichkeitszuweisung verwendet wird, sind Bereich und Summe nach den Anforderungen der Anwendung zu prüfen.

## In eine Datei schreiben und wieder einlesen

Der Text wird in UTF-8 gespeichert. Das unten verwendete temporäre Verzeichnis wird beim Verlassen des `with`-Blocks automatisch gelöscht.

```pycon
>>> from pathlib import Path
>>> from tempfile import TemporaryDirectory
>>> with TemporaryDirectory() as folder:
...     path = Path(folder) / 'weather.json'
...     written = path.write_text(text, encoding='utf-8')
...     saved = loads(path.read_text(encoding='utf-8'))
>>> saved == weather
True

```

## Skalare, Mengen, Permutationen und Graphen unterscheiden

In Version 1 ist `records` ein Array von `[Fokalelement, Gewicht]`-Aufzeichnungen. Ein Skalar kann eine Zeichenkette, eine ganze Zahl oder eine endliche Gleitkommazahl sein. Arrays stehen für geordnete Tupel, Objekte mit dem Feld `set` für Mengen, und Arrays innerhalb einer Menge für Tupelatome eines Produktrahmens. `set` und `frozenset` werden beim Einlesen einheitlich zu `set`. Graphen speichern Knoten `vertices` und gerichtete Kanten `edges` getrennt, sodass auch isolierte Knoten erhalten bleiben. Graphen mit Merkmalen speichern zusätzlich ein Array `features`, dessen Einträge jeweils `[Knoten, Wert]` sind. Dreiwertige ganze Zahlen und kontinuierliche Messwerte lassen sich gemeinsam wieder einlesen.

```pycon
>>> from dstz import Graph
>>> route = Graph(['甲', '乙', '丙'], [('乙', '甲')])
>>> choices = Evidence({Element('甲'): 0.1, Element({'甲'}): 0.2, Element(('乙', '甲')): 0.3, Element(route): 0.4})
>>> loads(dumps(choices)) == choices
True

```

Beim Einlesen wird bei unbekannter Version, doppelten Fokalelementen, nicht endlichen Zahlenwerten oder ungültigem Graphen ein `ValueError` ausgelöst. Zeichenketten-Bezeichnungen müssen als UTF-8 kodierbar sein. Schreibt man JSON von Hand, sind für Gewichte Gleitkommazahlen wie `1.0` zu verwenden. Formatdetails stehen unter [serialization](../api/serialization.md).
