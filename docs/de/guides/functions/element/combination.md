# Mengen und Teilmengen erzeugen

[`dstz.element.combination` API](../../../api/element/combination.md)

## Aufzeichnungen mit Skalaren und Einpunktmengen zusammenführen {#usage-dstz.element.combination.focal_set}

[`focal_set` · Prinzip und Parameter ansehen](../../../api/element/combination.md#dstz.element.combination.focal_set)

Verschiedene Datenquellen schreiben dieselbe Farbe möglicherweise als String oder als einelementige Menge; vor dem Summieren der Massen lässt sich die Darstellung vereinheitlichen.
Das Beispiel bestätigt, dass red zu einer Menge wird, die nur eine Farbe enthält.
Bei einer Permutation muss zuerst entschieden werden, ob die Reihenfolge aufgegeben wird, danach wird explizit umgewandelt.

```pycon
>>> from dstz.element.combination import focal_set
>>> focal_set('red') == {'red'}
True

```

## Noch zu unterscheidende Kandidaten und gleichzeitig geltende Ereignisse auseinanderhalten {#usage-dstz.element.combination.ternary_features}

[`ternary_features` · Prinzip und Parameter ansehen](../../../api/element/combination.md#dstz.element.combination.ternary_features)

Legen Sie die Reihenfolge der Aussagen fest und erzeugen Sie die Scheitelpunktmerkmale Fokalelement für Fokalelement. Wenn bekannt ist, dass A und B zugleich gelten, weisen Sie beiden direkt 1 zu.
Die Aufzeichnung unten bedeutet, dass A und B noch zu unterscheiden sind und C ausgeschlossen ist.

```pycon
>>> from dstz.element.combination import ternary_features
>>> ternary_features('ABC', {'A', 'B'})
{'A': 0, 'B': 0, 'C': -1}
>>> ternary_features('ABC', 'A')
{'A': 1, 'B': -1, 'C': -1}

```

## Die vollständige dreiwertige Wahrheitstabelle bilden {#usage-dstz.element.combination.ternary_codes}

[`ternary_codes` · Prinzip und Parameter ansehen](../../../api/element/combination.md#dstz.element.combination.ternary_codes)

Legen Sie zuerst die Reihenfolge der Aussagen fest und ordnen Sie dann jeden Zeilencode einer Aussage zu. Zwei Prüfungen haben neun Aufzeichnungen,
darunter den Fall gleichzeitiger Erkennung, gleichzeitigen Ausschlusses sowie den Fall, dass mindestens ein Prüfungsergebnis halbwahr ist.

```pycon
>>> from dstz.element.combination import ternary_codes
>>> list(ternary_codes(1))
[(-1,), (0,), (1,)]
>>> len(list(ternary_codes(2)))
9

```

## Prüfen, wie viele Zustände jedes Fokalelement in der Maximum-Entropie-Verteilung enthält {#usage-dstz.element.combination.max_deng_codes}

[`max_deng_codes` · Prinzip und Parameter ansehen](../../../api/element/combination.md#dstz.element.combination.max_deng_codes)

Halten Sie die Rahmengröße fest und schließen Sie stellengenau −1 aus; behalten Sie die Atome, die 0 und 1 entsprechen.
Bei zwei Atomen gibt es fünf gleichgewichtige Codes, von denen drei auf dieselbe Zwielementemenge abbilden.

```pycon
>>> from dstz.element.combination import max_deng_codes
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]

```

## Alphabetische Bezeichner für kleine Handrechnungen vorbereiten {#usage-dstz.element.combination.simple_space}

[`simple_space` · Prinzip und Parameter ansehen](../../../api/element/combination.md#dstz.element.combination.simple_space)

Um mit drei sich gegenseitig ausschließenden Hypothesen zu rechnen, übergeben Sie die Zahl der Hypothesen und erhalten gut schreibbare Bezeichner.
Im Beispiel wird erst sortiert, damit A, B, C erscheinen; die ursprüngliche Menge hat keine feste Reihenfolge.
Bei der Verwendung als Vektorindizes sollten Sie diese sortierte Reihenfolge speichern.

```pycon
>>> from dstz.element.combination import simple_space
>>> sorted(str(x) for x in simple_space(3))
['A', 'B', 'C']

```

## Die Kandidatenereignisse einschließlich der leeren Menge auflisten {#usage-dstz.element.combination.powerset}

[`powerset` · Prinzip und Parameter ansehen](../../../api/element/combination.md#dstz.element.combination.powerset)

Um den durch Kombination entstehenden Konflikt zu prüfen, setzen Sie zwei Atome in denselben Rahmen und aktivieren die Option für die leere Menge.
Im Beispiel stehen die vier Einträge der Reihe nach für die leere Menge, nur A, die Menge aus beiden und nur B.
Der erste Eintrag erscheint als leeres Tupel nur wegen der Sortierung; das tatsächliche Fokalelement speichert weiterhin eine Menge.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import powerset
>>> s = {Element('A'), Element('B')}
>>> sorted(tuple(sorted(x.value)) for x in powerset(s, allow_empty=True))
[(), ('A',), ('A', 'B'), ('B',)]

```

## Interne Implementierung

Diese Hilfsfunktionen dienen zum Lesen des Quellcodes und zum Debuggen.

### Das Problem mehrfach gekapselter Teilmengenmitglieder untersuchen {#usage-dstz.element.combination._raw_atoms}

[`_raw_atoms` · Prinzip und Parameter ansehen](../../../api/element/combination.md#dstz.element.combination._raw_atoms)

Wenn von Hand angelegte Atome und von Werkzeugen erzeugte Elemente gemischt werden, lassen sich die Zwischenwerte vor dem Aufbau der Teilmenge prüfen.
Im Beispiel verliert A eine Hülle, B bleibt unverändert; die danach gebildete Menge lässt sich direkt mit den ursprünglichen Bezeichnern vergleichen.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import _raw_atoms
>>> _raw_atoms([Element('A'), 'B'])
['A', 'B']

```
