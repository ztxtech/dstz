# Permutationen mit Adjazenzmatrizen kodieren und wiederherstellen

[`dstz.element.adjacency` API](../../../api/element/adjacency.md)

## Eine lokale Rangordnung in einem festen Rahmen erfassen {#usage-dstz.element.adjacency.encode_adjacency}

[`encode_adjacency` · Prinzip und Parameter ansehen](../../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency)

Alle Rangordnungen teilen dieselbe Zeilen- und Spaltenreihenfolge. Im Beispiel steht B vor A, daher ist die zweite Zeile erste Spalte gleich 1.

```pycon
>>> from dstz.element.adjacency import encode_adjacency
>>> encode_adjacency(('B', 'A'), ('A', 'B')).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```

## Eine Rangordnung aus der Adjazenzmatrix wiederherstellen {#usage-dstz.element.adjacency.decode_adjacency}

[`decode_adjacency` · Prinzip und Parameter ansehen](../../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency)

Die Bezeichner in der Zeilen- und Spaltenreihenfolge der Kodierung übergeben. Hat die Matrix nur einen aktiven Knoten, ergibt die Dekodierung eine einelementige Permutation.

```pycon
>>> from dstz.element.adjacency import decode_adjacency
>>> decode_adjacency([[0, 0], [0, 1]], ('A', 'B')).value
('B',)

```

## Ungültige Permutationskodierungen aussortieren {#usage-dstz.element.adjacency.is_valid_adjacency}

[`is_valid_adjacency` · Prinzip und Parameter ansehen](../../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency)

Im Beispiel kommen beide Einträge vor, sind aber nicht verbunden, die Reihenfolge lässt sich nicht bestimmen. Braucht man den konkreten Grund, ruft man direkt die Dekodierungsfunktion auf.

```pycon
>>> from dstz.element.adjacency import is_valid_adjacency
>>> is_valid_adjacency([[1, 0], [0, 1]])
False

```

## Einen Kandidaten in der Mitte der Rangordnung löschen {#usage-dstz.element.adjacency.restrict_adjacency}

[`restrict_adjacency` · Prinzip und Parameter ansehen](../../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency)

Nach Auswahl des ersten und dritten Eintrags verbindet die neue Matrix diese beiden in der ersten Zeile dritten Spalte direkt.

```pycon
>>> from dstz.element.adjacency import encode_adjacency, restrict_adjacency
>>> matrix = encode_adjacency('ABC', 'ABC')
>>> restrict_adjacency(matrix, [[1, 0, 0], [0, 0, 0], [0, 0, 1]]).tolist()[0]
[1.0, 0.0, 1.0]

```

## Gleiche Mitglieder und gleiche Reihenfolge unterscheiden {#usage-dstz.element.adjacency.adjacency_contains}

[`adjacency_contains` · Prinzip und Parameter ansehen](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains)

Im Beispiel kommen beide Mitglieder in der ursprünglichen Rangordnung vor, aber in umgekehrter Reihenfolge. Sollen nur die Mitglieder geprüft werden, übergibt man `ordered=False`.

```pycon
>>> from dstz.element.adjacency import adjacency_contains, encode_adjacency
>>> adjacency_contains(encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC'))
False

```

## Entscheiden, welche Rangordnung die gemeinsamen Kandidaten übernehmen {#usage-dstz.element.adjacency.adjacency_intersection}

[`adjacency_intersection` · Prinzip und Parameter ansehen](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection)

Links steht A vor C, rechts ist die Reihenfolge umgekehrt. Beim Rechtsschnitt erhält man C, A.

```pycon
>>> from dstz.element.adjacency import adjacency_intersection, decode_adjacency, encode_adjacency
>>> a, b = encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC')
>>> decode_adjacency(adjacency_intersection(a, b, side='right'), 'ABC').value
('C', 'A')

```

## Interne Implementierung

Diese Hilfsfunktionen dienen zum Lesen des Quellcodes und zum Debuggen.

### Bezeichner in einer Permutation prüfen {#usage-dstz.element.adjacency._labels}

[`_labels` · Prinzip und Parameter ansehen](../../../api/element/adjacency.md#dstz.element.adjacency._labels)

Man übergibt ein Permutations-Fokalelement an diese Funktion und liest seine ursprüngliche Reihenfolge aus. Der Rahmen wird nach derselben Regel geprüft.

```pycon
>>> from dstz import Element
>>> from dstz.element.adjacency import _labels
>>> _labels(Element(('B', 'A')))
('B', 'A')

```

### Die rohen Einträge einer diskreten Matrix lesen {#usage-dstz.element.adjacency._binary_square}

[`_binary_square` · Prinzip und Parameter ansehen](../../../api/element/adjacency.md#dstz.element.adjacency._binary_square)

Zuerst die Rohwerte prüfen und dann Kanten entnehmen, damit nach dem Runden von Dezimalwerten kein gültiger Pfad fälschlich erkannt wird.

```pycon
>>> from dstz.element.adjacency import _binary_square
>>> _binary_square(((1, 0), (0, 0)))
[[1, 0], [0, 0]]

```
