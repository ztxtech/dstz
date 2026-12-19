# Zwischen Rahmen wechseln

[`dstz.evpiece.frame` API](../../../api/evpiece/frame.md)

## Einen Grobklassifikationsbericht auf einen Feinordnungskatalog abbilden {#usage-dstz.evpiece.frame.refinement}

[`refinement` · Prinzip und Parameter ansehen](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement)

Wenn ein alter Bericht nur die Grobklasse a angibt und der neue Katalog sie in 1 und 2 aufteilt, geben Sie für a einen Block aus diesen beiden Unterklassen an.
Im Beispiel bleibt 1.0 auf dem gesamten Block erhalten, was bedeutet, dass nur bekannt ist, dass eine der beiden gilt.
Später lässt sich das mit Feinklassifikationsevidenz kombinieren, ohne den beiden Unterklassen selbst je die Hälfte zuzuweisen.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> refinement(Evidence({Element('a'): 1.0}), {'a': {1, 2}})[Element({1, 2})]
1.0

```

## Feinklassifikationsvorhersagen zu Grobklassenevidenz zusammenfassen {#usage-dstz.evpiece.frame.coarsening}

[`coarsening` · Prinzip und Parameter ansehen](../../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening)

Berichten Sie Ergebnisse auf Grobklassenebene, verwenden Sie denselben Katalog wie bei der Verfeinerung und schreiben die Grobklasse als Schlüssel und die Teilklassenmenge als Wert.
Im Beispiel kann die feine Klasse 1 bereits eindeutig a zugeordnet werden, daher erhält die Grobklasse a den Wert 1.0.
Überspannt ein Fokalelement zwei Grobklassen, bleibt die Masse auf der Menge aus diesen beiden Grobklassen erhalten.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import coarsening
>>> coarsening(Evidence({Element(1): 1.0}), {'a': {1, 2}})[Element({'a'})]
1.0

```

## Einen univariaten Bericht um die unbekannte andere Dimension ergänzen {#usage-dstz.evpiece.frame.vacuous_extension}

[`vacuous_extension` · Prinzip und Parameter ansehen](../../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension)

Wenn Sie einen univariaten Bericht mit einem gemeinsamen Bericht zusammenführen möchten, listen Sie zuerst alle möglichen Werte der anderen Dimension auf und richten die Spaltenreihenfolge aus.
Im Beispiel liegt der bekannte Wert a links und rechts gibt es nur 1, daher erhält die Einpunktmenge aus dem Zweiertupel 1.0.
Gibt es rechts weitere Werte, sollten Sie sie alle in die Gesamtmenge aufnehmen; die gesamte Gruppe möglicher Kombinationen teilt die ursprüngliche Masse.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import vacuous_extension
>>> vacuous_extension(Evidence({Element('a'): 1.0}), {1})[Element({('a', 1)})]
1.0

```

## Aus einer gemeinsamen Aufzeichnung mit zwei Spalten die Evidenz einer Spalte extrahieren {#usage-dstz.evpiece.frame.marginalization}

[`marginalization` · Prinzip und Parameter ansehen](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization)

Bei einer gemeinsamen Aufzeichnung werden die Zweiertupel in eine Menge gesetzt, danach wird die zu behaltende Spalte angegeben.
Das Beispiel behält die linke Spalte, daher erhält die Einpunktmenge mit a den Wert 1.0. Ist die rechte Spalte von Interesse, wählen Sie Koordinate 1
und fragen das Ergebnis mit den Werten der rechten Spalte ab.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> marginalization(Evidence({Element({('a', 1)}): 1.0}))[Element({'a'})]
1.0

```

## Interne Implementierung

Diese Hilfsfunktionen dienen zum Lesen des Quellcodes und zum Debuggen.

### Vor der Transformation die Schreibweise von Einzelpunkt-Fokalelementen vereinheitlichen {#usage-dstz.evpiece.frame._transform}

[`_transform` · Prinzip und Parameter ansehen](../../../api/evpiece/frame.md#dstz.evpiece.frame._transform)

Bei Daten, die Skalare und Mengen mischen, kann man zuerst den Mengenkonstruktor als Abbildung verwenden.
Im Beispiel wird der Skalar 1 zur Menge, die nur 1 enthält; die abgefragte Masse bleibt 1.0.
Bei einer eigenen Abbildung müssen alle Schlüssel abgedeckt sein; auch Terme mit Masse null durchlaufen die Abbildungsprüfung.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import _transform
>>> _transform(Evidence({Element(1): 1.0}), set)[Element({1})]
1.0

```

### Prüfen, ob eine feine Klasse nur eine Zugehörigkeit besitzt {#usage-dstz.evpiece.frame._owners}

[`_owners` · Prinzip und Parameter ansehen](../../../api/evpiece/frame.md#dstz.evpiece.frame._owners)

Bevor feine Klassen zusammengefasst werden, listen Sie zuerst je grobe Klasse die enthaltenen feinen Klassen auf.
Im Beispiel verweist die Rückverweisungstabelle die feine Klasse 1 auf die grobe Klasse a zurück; darauf lässt sich später die Gruppierung stützen.
Wenn zwei grobe Klassen beide 1 enthalten, korrigieren Sie zuerst diese Partition, bevor Sie vergröbern.

```pycon
>>> from dstz.evpiece.frame import _owners
>>> _owners({'a': {1}})
{1: 'a'}

```

### Prüfen, welche Unterklassen ein grobes Fokalelement nach der Ausweitung enthält {#usage-dstz.evpiece.frame.refinement.expand}

[`refinement.expand` · Prinzip und Parameter ansehen](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand)

Bei der Fehlersuche, wenn bei der Verfeinerung Einträge fehlen, übergeben Sie durch die äußere Verfeinerungsfunktion ein Fokalelement, das nur a enthält, zusammen mit seinen Blöcken.
Im Beispiel liefert der Vergleich True; die ausgeweitete Menge enthält also sowohl 1 als auch 2.
Enthält das ursprüngliche Fokalelement mehrere Grobklassen, ist das erwartete Ergebnis die Vereinigung aller zugehörigen Blöcke.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True

```

### Prüfen, ob nach der Projektion mehrerer Zeilen korrekt Duplikate entfernt werden {#usage-dstz.evpiece.frame.marginalization.project}

[`marginalization.project` · Prinzip und Parameter ansehen](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project)

Übergeben Sie durch die äußere Randfunktion zwei Datenzeilen mit gleicher linker und verschiedener rechter Spalte und behalten Sie die linke Spalte.
Im Beispiel liefert der Vergleich True; nach der Projektion der beiden Zeilen bleibt also nur ein a.
Die beiden Zeilen gehörten ursprünglich zum selben Fokalelement, daher darf die Masse dieses Fokalelements nur einmal gezählt werden.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True

```
