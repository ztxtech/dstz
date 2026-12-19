# Kandidatenreihenfolge bewahren

[`dstz.element.permutation` API](../../../api/element/permutation.md)

## Alle nichtleeren Rangfolgen zweier Kandidaten auflisten {#usage-dstz.element.permutation.permutation_set}

[`permutation_set` · Prinzip und Parameter ansehen](../../../api/element/permutation.md#dstz.element.permutation.permutation_set)

Will man zugleich den Fall betrachten, dass nur einer gewählt wird, und den Fall, dass beide gewählt werden, übergibt man zwei Kandidaten und behält die Standardeinstellungen.
Das Beispiel listet vier Ergebnisse auf, wobei A zuerst und B zuerst je als eigene Rangfolge zählen.
Soll auch Konflikt dargestellt werden, lässt sich die Option für leere Permutationen einschalten.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import permutation_set
>>> s = {Element('A'), Element('B')}
>>> sorted(x.value for x in permutation_set(s))
[('A',), ('A', 'B'), ('B',), ('B', 'A')]

```

## Gemeinsame Kandidaten in der Reihenfolge der Hauptliste filtern {#usage-dstz.element.permutation.left_intersection}

[`left_intersection` · Prinzip und Parameter ansehen](../../../api/element/permutation.md#dstz.element.permutation.left_intersection)

Die Liste, deren Rangfolge erhalten bleiben soll, kommt nach links; die andere Liste dient nur zum Filtern.
Im ersten Beispiel steht 3 weiterhin vor 2, im zweiten werden beide 1 entfernt, weil die rechte Seite sie nicht enthält.
Vertauscht man die beiden Listen, kann sich die Reihenfolge der behaltenen Elemente ändern.

```pycon
>>> from dstz.element.permutation import left_intersection
>>> left_intersection((1, 3, 2), (2, 3))
(3, 2)
>>> left_intersection((1, 1, 2), (2,))
(2,)

```

## Zwei Rangfolgen zusammenführen und Gleichstände erkennen {#usage-dstz.element.permutation.order_code_intersection}

[`order_code_intersection` · Prinzip und Parameter ansehen](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection)

Beide Rangfolgen müssen mehrfach gelesen werden; wandeln Sie einmalige Iteratoren zuerst in Tupel um.
Im ersten Beispiel steht c im zusammengeführten Ergebnis vor b, daher gibt es nur ein Ergebnis.
Im zweiten Beispiel sind a und b gleichrangig; man erhält zwei Einzelkandidaten, und bei der Masseverteilung sind beide Ergebnisse zu berücksichtigen.

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('b', 'c'), ('c', 'a', 'b'))
[('c', 'b')]
>>> order_code_intersection('ab', 'ba')
[('a',), ('b',)]

```

## Interne Implementierung

Diese Hilfsfunktionen dienen zum Lesen des Quellcodes und zum Debuggen.

### Die Etikettenreihenfolge vor dem Entfalten der Permutationen prüfen {#usage-dstz.element.permutation._raw_atoms}

[`_raw_atoms` · Prinzip und Parameter ansehen](../../../api/element/permutation.md#dstz.element.permutation._raw_atoms)

Mischt eine Rangfolge verpackte Elemente und nackte Etiketten, prüft man, ob die an den Permutationskonstruktor übergebenen Mitglieder bereits ausgepackt sind.
Das Beispiel liest B, A aus: Auch nach dem Entfernen der Verpackung steht der erste Eintrag noch vorn.
Ist die Eingabe bereits eine Menge, lässt sich die ursprüngliche Rangfolge daraus nicht zurückgewinnen.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import _raw_atoms
>>> _raw_atoms([Element('B'), 'A'])
['B', 'A']

```

### Die aus gleichrangigen Positionen entstehenden mehrfachen Ergebnisse verfolgen {#usage-dstz.element.permutation.order_code_intersection.swap_key_value}

[`order_code_intersection.swap_key_value` · Prinzip und Parameter ansehen](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value)

Beim Debuggen des Ordnungscode-Schnitts können zwei genau entgegengesetzte Farbrangfolgen den internen Gruppierungsschritt auslösen.
Rot und Blau fallen beide auf Positionscode 1; jede Wahl aus der Gruppe wählt nur eine Farbe, daher erhält der äußere Aufruf zwei Einzeltupel.
Dieser Schritt geschieht im Inneren der Funktion; die Wirkung der Gruppierung lässt sich an den zurückgegebenen Kandidatenreihenfolgen prüfen.

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]

```
