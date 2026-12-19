# Gerichtete Graphen erstellen und zusammenführen

[`dstz.element.graph` API](../../../api/element/graph.md)

## Beziehungen zwischen Kandidaten mit gerichteten Kanten aufzeichnen {#usage-dstz.element.graph.Graph}

[`Graph` · Prinzip und Parameter ansehen](../../../api/element/graph.md#dstz.element.graph.Graph)

Enthält eine Beobachtung zugleich Vorrangbeziehungen und Kandidaten ohne Verbindungskante, sammelt man alle Knoten und die bekannten gerichteten Kanten getrennt.
Im Beispiel gibt es nur eine Kante, doch alle drei Knoten stehen im Graphen.
Nachdem der Graph als Element verpackt ist, kann man dem gesamten Graphen Masse zuweisen.

```pycon
>>> from dstz.element.graph import Graph
>>> graph = Graph(['a', 'b', 'c'], [('a', 'b')])
>>> len(graph.edges), sorted(graph.vertices)
(1, ['a', 'b', 'c'])

```

## Prüfen, ob Knoten ohne Kanten erhalten bleiben {#usage-dstz.element.graph.Graph.\_\_init\_\_}

[`Graph.__init__` · Prinzip und Parameter ansehen](../../../api/element/graph.md#dstz.element.graph.Graph.__init__)

Vor dem Aufbau eines Graphen aus einer Kantenliste bereitet man eine vollständige Knotenliste vor und führt besonders die Knoten auf, die nicht in der Kantenliste vorkommen.
Das Beispiel verbindet nur a mit b; die Prüfung der Knotenmenge liefert dennoch `True`, also wurde auch c gespeichert.
Mit `features` lassen sich außerdem Beurteilungen der Knoten getrennt aufzeichnen. Beim zweiten Graphen hat A den Wert `0`,
B den Wert `0.25` und C ist nicht aufgezeichnet. Das Auslesen von A liefert `0` und lässt sich vom fehlenden C unterscheiden.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('abc', [('a', 'b')]).vertices == frozenset('abc')
True
>>> dict(Graph('ABC', features={'A': 0, 'B': 0.25}).features)['A']
0

```

## Arbeitsschritte in Abhängigkeiten zwischen benachbarten Schritten umwandeln {#usage-dstz.element.graph.Graph.from_order}

[`Graph.from_order` · Prinzip und Parameter ansehen](../../../api/element/graph.md#dstz.element.graph.Graph.from_order)

Ist die Reihenfolge der Schritte bekannt, übergibt man paarweise verschiedene Schrittnamen in Ausführungsreihenfolge.
Das Beispiel bestätigt, dass a vor b gleichwertig zu einer Kante von a nach b ist.
Namen mit mehreren Zeichen übergibt man in einer Liste, um eine Zerlegung in einzelne Zeichen zu vermeiden.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab') == Graph('ab', [('a', 'b')])
True

```

## Übereinstimmende Richtungen in zwei Abläufen finden {#usage-dstz.element.graph.Graph.intersection}

[`Graph.intersection` · Prinzip und Parameter ansehen](../../../api/element/graph.md#dstz.element.graph.Graph.intersection)

Vor dem Vergleich der Abläufe vereinheitlicht man die Schrittnamen und bildet dann den Schnitt der beiden Graphen.
Im Beispiel enthalten beide Seiten a und b, die Verbindungsrichtung ist jedoch umgekehrt; das Ergebnis gleicht daher dem kantenlosen Graphen, der nur diese beiden Knoten enthält.
Um festzustellen, ob überhaupt keine gemeinsamen Schritte vorliegen, prüft man die Knotenmenge.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab').intersection(Graph.from_order('ba')) == Graph('ab')
True

```

## Die in mehreren Aufzeichnungen vorkommenden Schritte zusammenfassen {#usage-dstz.element.graph.Graph.union}

[`Graph.union` · Prinzip und Parameter ansehen](../../../api/element/graph.md#dstz.element.graph.Graph.union)

Beim Ordnen zweier lokaler Abläufe legt man die jeweils beobachteten Knoten und Kanten in getrennte Graphen und bildet dann ihre Vereinigung.
Im Beispiel bleiben beide isolierten Knoten erhalten; das Ergebnis gleicht dem Graphen, der nur a und b enthält.
Will man zusätzlich Vorrangbeziehungen erschließen, braucht man weitere Evidenz, um Kanten zu ergänzen.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('a').union(Graph('b')) == Graph('ab')
True

```

## Interne Implementierung

Diese Hilfsfunktionen dienen zum Lesen des Quellcodes und zum Debuggen.

### Unterschiedliche Beurteilungen zweier Graphen an demselben Knoten prüfen {#usage-dstz.element.graph.Graph._merge_features}

[`Graph._merge_features` · Prinzip und Parameter ansehen](../../../api/element/graph.md#dstz.element.graph.Graph._merge_features)

Beim Aufruf von Graphschnitt oder Graphvereinigung übergibt man eine Regel für die Werte beider Seiten. Ein Wert, der nur einmal vorkommt, bleibt direkt erhalten;
ein Knoten, dem auf keiner Seite ein Wert zugewiesen ist, bleibt weiterhin unbesetzt.

```pycon
>>> from dstz import Graph
>>> a = Graph('x', features={'x': 1})
>>> b = Graph('x', features={'x': 0})
>>> dict(a.intersection(b, feature_rule=lambda node, x, y: min(x, y)).features)
{'x': 0}

```
