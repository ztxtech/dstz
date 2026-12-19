# Evidenz mit Matrizen kombinieren und zurückziehen

[`dstz.math.matrix.dual` API](../../../../api/math/matrix/dual.md)

## Eine Kombinationsregel mit selbst gewählter Matrix prüfen {#usage-dstz.math.matrix.dual.matrix_rule}

[`matrix_rule` · Prinzip und Parameter ansehen](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule)

Man übergibt die Atomreihenfolge der Matrix unverändert an `fod`. Das Beispiel prüft die Konjunktion mit `get_qfrm(2)`,
liest zuerst den Konflikt `0.75` und die für `A` verbleibende `0.25` ab und setzt dann das Ergebnis an die erste Stelle, um mit `mul=False` die zweite Evidenz zurückzuziehen.
Die zweite Evidenz behält `0.25` für die Gesamtmenge, daher ist jede Obermengensumme größer null, und nach dem Zurückziehen lässt sich die erste Evidenz wiederfinden.
Stützt sie nur `B`, so ist nach der Konjunktion nicht zu unterscheiden, ob die erste Evidenz `A` oder die leere Menge stützt. Bei `0/0` erhält man nur eine Kandidatenlösung.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.const import get_qfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> matrix, frame = get_qfrm(2), ['A', 'B']
>>> result = matrix_rule(first, second, matrix, frame)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)
>>> matrix_rule(result, second, matrix, frame, mul=False) == first
True

```

## Die Meinungsverschiedenheit zweier Geräte behalten {#usage-dstz.math.matrix.dual.conjunctive_rule}

[`conjunctive_rule` · Prinzip und Parameter ansehen](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule)

Beurteilen zwei Geräte unabhängig dasselbe Ziel, kann man zuerst die Konjunktion berechnen und sehen, wie viel Evidenz sich widerspricht.
Im Beispiel stützt das erste Gerät nur `A`, das zweite gibt `0.75` an `B` und lässt für den Rest `A` oder `B` zu.
Die `0.75` der leeren Menge im Ergebnis ist der Konflikt; für `A` bleiben `0.25` Masse.
Soll weiter über die nichtleere Masse normalisiert werden, kommt `dstz.ds_rule` in Betracht.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import conjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> result = conjunctive_rule(first, second)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)

```

## Ein Gerät aus dem Konjunktionsergebnis zurücknehmen {#usage-dstz.math.matrix.dual.de_conjunctive_rule}

[`de_conjunctive_rule` · Prinzip und Parameter ansehen](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule)

Muss ein Gerät neu kalibriert werden, kann man zuerst die Evidenz entfernen, die es zuvor beigesteuert hat. Man übergibt das Konjunktionsergebnis mit erhaltenem Konflikt an
`ev1` und die Evidenz des ursprünglichen Geräts an `ev2`. Das Beispiel stellt die Masse `1.0` wieder her, die das andere Gerät `A` zuweist.
Hier weist `ev2` der Gesamtmenge `0.25` zu, jede Obermengensumme ist also von null verschieden. Ist eine Obermengensumme null,
können selbst bei erhaltenem Konflikt mehrere Evidenzen dasselbe Ergebnis erzeugen. Wurde nur das normalisierte Ergebnis gespeichert, ist die ursprüngliche Konfliktmasse
bereits verloren. In beiden Fällen ist eine Neuberechnung aus den Rohdaten empfohlen.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> combined = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> known = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> de_conjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## Kandidaten sammeln, die mindestens ein Gerät stützt {#usage-dstz.math.matrix.dual.disjunctive_rule}

[`disjunctive_rule` · Prinzip und Parameter ansehen](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule)

Kann man nur sicher sein, dass mindestens ein Gerät zuverlässig ist, aber nicht entscheiden, welches, so behält man die Kandidaten beider Seiten.
Im Beispiel wählt das erste Gerät nur `A`, das zweite wählt `B` oder lässt beide zu. Nach der Kombination hat `{'A', 'B'}` die Masse `1.0`;
das bedeutet, dass die beiden Kandidaten noch nicht zu unterscheiden sind, und man darf daraus nicht schließen, dass sie je zur Hälfte gelten.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import disjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> disjunctive_rule(first, second)[Element({'A', 'B'})]
1.0

```

## Aus den Kandidatenvereinigungen die andere Evidenz wiederherstellen {#usage-dstz.math.matrix.dual.de_disjunctive_rule}

[`de_disjunctive_rule` · Prinzip und Parameter ansehen](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule)

Kennt man die ursprüngliche Zuweisung einer Quelle und das Disjunktionsergebnis beider, so übergibt man sie in der Reihenfolge „Ergebnis, bekannte Quelle“.
Im Beispiel hat die bekannte Quelle `0.25` Masse auf der leeren Menge; das bewahrt die Information, die zur Unterscheidung der anderen Evidenz nötig ist,
und daher lässt sich für `A` die Masse `1.0` wiederherstellen. Enthält die Teilmengensumme der bekannten Quelle eine Null, behält man besser zugleich die ursprünglichen Aufzeichnungen.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_disjunctive_rule
>>> combined = Evidence({Element({'A'}): 0.25, Element({'A', 'B'}): 0.75})
>>> known = Evidence({Element(set()): 0.25, Element({'B'}): 0.75})
>>> de_disjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## Interne Implementierung

Diese Hilfsfunktionen dienen zum Lesen des Quellcodes und zum Debuggen.

### Nullkomponenten bei der umgekehrten Kombination nachspüren {#usage-dstz.math.matrix.dual._combine}

[`_combine` · Prinzip und Parameter ansehen](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine)

Beim Debuggen von `matrix_rule` betrachtet man zuerst die beiden transformierten Arrays. Setzt man den bereits zusammengeführten Wert nach links
und den bekannten Faktor nach rechts, übergibt man `False`. Im Beispiel lässt sich die erste Position zu `0.5` berechnen;
an der zweiten Position sind beide Zahlen null, und die zurückgegebene Null ist nur ein Kandidatenwert. Hat man die ursprüngliche Evidenz zur Hand, ruft man direkt die entsprechende Funktion der umgekehrten Kombination auf.

```pycon
>>> from dstz.math.backend import as_array
>>> from dstz.math.matrix.dual import _combine
>>> _combine(as_array([1, 0]), as_array([2, 0]), False).tolist()
[0.5, 0.0]

```

### Beurteilen, ob ein Inversionsergebnis als Massenzuweisung taugt {#usage-dstz.math.matrix.dual._positive_masses}

[`_positive_masses` · Prinzip und Parameter ansehen](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses)

Beim Prüfen eines Inversionsergebnisses übergibt man die ursprüngliche Atomreihenfolge. Die beiden Positionen im Beispiel stehen für die leere Menge und `{'A'}`;
die zurückgegebene Verteilung behält nur die letztere mit Masse `1.0`. Überschreiten negative Werte die Toleranz, prüft man Matrix und bekannten Faktor noch einmal;
die Bildung des Absolutbetrags würde die Massenzuweisung verändern.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.dual import _positive_masses
>>> _positive_masses([0, 1], ['A'])[Element({'A'})]
1.0

```

### Die von einer Kombinationsregel verwendete Transformation prüfen {#usage-dstz.math.matrix.dual._standard_rule}

[`_standard_rule` · Prinzip und Parameter ansehen](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule)

Beim Debuggen der Standardregel prüft man zuerst mit einer Evidenz, die nur `A` stützt. Die Konjunktion verwendet `commonality`
und übergibt `True`; beide Seiten sind dann `A`, das Ergebnis sollte unverändert bleiben. Bei fachlichen Daten verwendet man direkt
`conjunctive_rule` oder `disjunctive_rule`, die die Transformation auswählen.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import _standard_rule
>>> source = Evidence({Element({'A'}): 1.0})
>>> _standard_rule(source, source, 'commonality', True) == source
True

```
