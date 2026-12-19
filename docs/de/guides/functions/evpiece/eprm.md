# Musteroperatoren zur Evidenzfusion und Rangfolgeinferenz verwenden

[`dstz.evpiece.eprm` API](../../../api/evpiece/eprm.md)

## Eine Gruppe von Berichten in Quellenreihenfolge fusionieren {#usage-dstz.evpiece.eprm.pattern_fusion}

[`pattern_fusion` · Prinzip und Parameter ansehen](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion)

Ordnen Sie zuerst die Quellen demselben Ereignisraum zu. Bei Mengenschnitt steht B im Beispiel in Konflikt mit A,
daher fällt die verbleibende Masse vollständig an A. Der Operator muss weder kommutativ noch assoziativ sein; der dritte Bericht
wird mit dem bereits normalisierten Ergebnis der ersten beiden kombiniert.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import pattern_fusion
>>> first = Evidence({Element({'A'}): 0.25, Element({'B'}): 0.75})
>>> second = Evidence({Element({'A'}): 1.0})
>>> pattern_fusion([first, second], set.intersection) == second
True

```

## Eine Entscheidungsregel für dasselbe Fusionsergebnis wählen {#usage-dstz.evpiece.eprm.eprm}

[`eprm` · Prinzip und Parameter ansehen](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm)

Bei Mengenevidenz wird standardmäßig nach der größten pignistischen Wahrscheinlichkeit entschieden; das Beispiel verwendet `criterion`, um die größte Glaubwürdigkeit zu wählen.
Bei Rangordnungs-Graphen-Evidenz werden `ranking_pattern` und `ranking_decision` einzeln übergeben.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import eprm
>>> source = Evidence({Element({'A'}): 0.8, Element({'B'}): 0.2})
>>> eprm([source, source], set.union, preferences={'criterion': 'bel'}) == {Element({'A'})}
True

```

## Herausfinden, welche Kandidaten ein beobachteter Wert unterscheiden kann {#usage-dstz.evpiece.eprm.score_interval_counts}

[`score_interval_counts` · Prinzip und Parameter ansehen](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts)

Jeder Eintrag hat sein eigenes Minimum und Maximum als Grenzen. Im Beispiel kommt die Bewertung 2 zweimal vor,
beide Male treffen sie gleichzeitig A und B, daher wird die aus beiden gebildete Gruppe zweimal gezählt. Werte, die alle Einträge treffen, werden gemäß Algorithmus 2 übersprungen.

```pycon
>>> from dstz.evpiece.eprm import score_interval_counts
>>> counts = score_interval_counts({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> counts[frozenset('AB')], counts[frozenset('A')]
(2, 3)

```

## Mehrere Bewertungsgruppen in eine gewichtete Partialordnung umwandeln {#usage-dstz.evpiece.eprm.score_evidence}

[`score_evidence` · Prinzip und Parameter ansehen](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence)

Die drei Einzelgruppen des Beispiels erzeugen dieselbe Kette und werden 7-mal gezählt. Die 2-malige Gruppe aus A und B ergibt dagegen
zwei Kanten, die beide auf C zeigen. Mit `score_interval_counts` lassen sich zuerst die Häufigkeiten der Gruppen anzeigen.

```pycon
>>> from dstz import Element, Graph
>>> from dstz.evpiece.eprm import score_evidence
>>> source = score_evidence({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> source[Element(Graph.from_order('ABC'))] == 7 / 9
True

```

## Rangordnungen mit Richtungsabweichungen zusammenführen {#usage-dstz.evpiece.eprm.ranking_pattern}

[`ranking_pattern` · Prinzip und Parameter ansehen](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern)

Zwei Graphen stützen A vor B, ein Graph die Gegenrichtung; bei gemeinsamer Zählung bleibt die Kante von A nach B übrig.
In `pattern_fusion` werden jeweils nur zwei Graphen übergeben; jede Runde gibt einen einfachen Graphen aus, und die Stimmen der vorherigen Runde werden zurückgesetzt.

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import ranking_pattern
>>> ab, ba = Graph.from_order('AB'), Graph.from_order('BA')
>>> ranking_pattern(ab, ba) == Graph(())
True
>>> ranking_pattern(ab, ab, ba) == ab
True

```

## Durch Evidenz gestützte lokale Rangordnungen extrahieren {#usage-dstz.evpiece.eprm.ranking_decision}

[`ranking_decision` · Prinzip und Parameter ansehen](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision)

Stehen A und B beide vor C, lassen sich A und B aber nicht vergleichen, behält das Beispiel beide Wege.
Sind mehrere Graphen gleichzeitig optimal, werden sie zuerst gemeinsam mit `ranking_pattern` behandelt; isolierte Einträge ergeben keine Rangordnung.
Auch bei einem einzigen Gewinnergraphen wird nach Start und Endpunkt gefiltert, damit gemeinsame Kanten verschiedener Wege keine Abkürzung zusammensetzen.

```pycon
>>> from dstz import Element, Evidence, Graph
>>> from dstz.evpiece.eprm import ranking_decision
>>> graph = Graph('ABC', [('A', 'C'), ('B', 'C')])
>>> sorted(ranking_decision(Evidence({Element(graph): 1.0})))
[('A', 'C'), ('B', 'C')]

```

## Interne Implementierung

Diese Hilfsfunktionen dienen zum Lesen des Quellcodes und zum Debuggen.

### Graphen ohne Kanten von leeren Graphen unterscheiden {#usage-dstz.evpiece.eprm._empty_pattern}

[`_empty_pattern` · Prinzip und Parameter ansehen](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern)

Enthält der Graph noch Knoten, behält die allgemeine Fusion ihn. Der Skalar 0 ist ebenfalls ein gültiges Ereignis.

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import _empty_pattern
>>> _empty_pattern(Graph('A')), _empty_pattern(Graph(())), _empty_pattern(0)
(False, True, False)

```

### Ereignisse mit Masse null von Fusion oder Entscheidung ausschließen {#usage-dstz.evpiece.eprm._pattern_source}

[`_pattern_source` · Prinzip und Parameter ansehen](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source)

Prüfen Sie zuerst die gesamte Verteilung, damit ungültige Eingaben nicht bei späterer Multiplikation und Addition aufgehoben werden.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import _pattern_source
>>> source = Evidence({Element(()): 0.0, Element(('A',)): 1.0})
>>> len(_pattern_source(source, lambda order: not order))
1

```

### Den letzten Schritt gleich langer längster Wege finden {#usage-dstz.evpiece.eprm._longest_predecessors}

[`_longest_predecessors` · Prinzip und Parameter ansehen](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors)

Überträgt die Distanz in topologischer Reihenfolge. Kann ein Knoten über mehrere gleich lange Wege erreicht werden, bleiben alle optimalen Vorgänger erhalten.

```pycon
>>> from dstz.evpiece.eprm import _longest_predecessors
>>> graph = {'A': {'B', 'C'}, 'B': {'C'}, 'C': set()}
>>> _longest_predecessors('A', graph, 'ABC')['C']
{'B'}

```

### Abkürzungen entfernen, die Zwischeneinträge überspringen {#usage-dstz.evpiece.eprm._longest_edges}

[`_longest_edges` · Prinzip und Parameter ansehen](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges)

Existiert bereits ein Weg von A über B nach C, wird die direkte Kante zu C entfernt. Zuerst wird in topologischer Reihenfolge
die maximale Distanz von jedem Startpunkt berechnet, danach wird von den Endpunkten rückwärts gerechnet, um nicht alle Wege aufzählen zu müssen.

```pycon
>>> from dstz.evpiece.eprm import _longest_edges
>>> kept = _longest_edges({('A', 'B'), ('B', 'C'), ('A', 'C')})
>>> sorted(kept)
[('A', 'B'), ('B', 'C')]

```
