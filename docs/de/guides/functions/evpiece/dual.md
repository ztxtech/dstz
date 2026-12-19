# Mengen-, Permutations- und Graphenevidenz kombinieren

[`dstz.evpiece.dual` API](../../../api/evpiece/dual.md)

## Zwei Berichte mit einer eigenen Mengenoperation kombinieren {#usage-dstz.evpiece.dual.combine_focals}

[`combine_focals` · Prinzip und Parameter ansehen](../../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals)

Wenn bereits eine Regel für zwei Mengen vorliegt, prüfen Sie zuerst, ob sie jedes Mal genau ein Ergebnis liefert.
Im Beispiel wird derselbe Bericht, der nur A stützt, mit sich selbst vereinigt; das Ergebnis gleicht dem ursprünglichen Bericht, daher ist die Ausgabe True.
Kann die Operation die leere Menge liefern, müssen Sie anschließend gesondert entscheiden, wie ihre Masse behandelt wird.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import combine_focals
>>> source = Evidence({Element({'A'}): 1.0})
>>> combine_focals(source, source, set.union) == source
True

```

## Auf dem verträglichen Teil zweier unabhängiger Berichte entscheiden {#usage-dstz.evpiece.dual.ds_rule}

[`ds_rule` · Prinzip und Parameter ansehen](../../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule)

Gleichen Sie zuerst die Klassen beider Berichte an und prüfen Sie dann, wie groß die sich gegenseitig ausschließende Masse ist.
Im Beispiel beträgt der direkte Konflikt zwischen A und B 0.4; die restlichen 0.6 dienen als Nenner,
daher steigt die alleinige Stützung von A von 0.4 auf etwa 0.667. Wenn Sie den Konflikt zusätzlich analysieren möchten, behalten Sie zuerst das unnormalisierte Konjunktionsergebnis.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import ds_rule
>>> ev1 = Evidence({Element({'A'}): 0.8, Element({'A', 'B'}): 0.2})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in ds_rule(ev1, ev2).items())
[(['A'], 0.667), (['A', 'B'], 0.167), (['B'], 0.167)]

```

## Mögliche Klassen behalten, die mindestens eine Quelle stützt {#usage-dstz.evpiece.dual.disjunctive_rule}

[`disjunctive_rule` · Prinzip und Parameter ansehen](../../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule)

Wenn nur feststeht, dass mindestens einer der beiden Berichte zuverlässig ist, können Sie für jedes Kandidatenpaar die Vereinigung bilden.
Im Beispiel hat jede Seite zwei gleichgewichtige Einzelpunkte; die vier Kombinationen tragen je 0.25, und nur wenn beide Seiten B wählen, bleibt der Einzelpunkt B übrig.
Die übrigen drei Terme sind weiterhin zusammengesetzte Ereignisse; Sie dürfen deren gesamte Masse nicht einer der Klassen zurechnen.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import disjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'C'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in disjunctive_rule(ev1, ev2).items())
[(['A', 'B'], 0.25), (['A', 'C'], 0.25), (['B'], 0.25), (['B', 'C'], 0.25)]

```

## Beim Zusammenführen von Berichten den Anteil des Widerspruchs behalten {#usage-dstz.evpiece.dual.conjunctive_rule}

[`conjunctive_rule` · Prinzip und Parameter ansehen](../../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule)

Prüfen Sie beim Vergleich zweier Beobachtungen zuerst die Ausgabe auf die leere Menge, indem Sie alle Schnittmengen behalten.
Im Beispiel geben beide Berichte A und B jeweils die Hälfte der Masse; dieses Paar trägt 0.25 Konflikt bei,
die übrigen drei Terme je 0.25. Wenn Sie für eine Entscheidung den Konflikt ausschließen möchten, normalisieren Sie anschließend den nichtleeren Teil.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import conjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in conjunctive_rule(ev1, ev2).items())
[([], 0.25), (['A'], 0.25), (['A', 'B'], 0.25), (['B'], 0.25)]

```

## Die von zwei Beziehungsgraphen gemeinsam gestützte Struktur extrahieren {#usage-dstz.evpiece.dual.graph_rule}

[`graph_rule` · Prinzip und Parameter ansehen](../../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule)

Gleichen Sie zuerst Knotenbezeichner und Kantenrichtung an; standardmäßig behält der Graphschnitt die gemeinsamen Knoten und Kanten beider Seiten.
Im Beispiel haben beide Graphen nur den Knoten a und keine Kante; das Kombinationsergebnis gleicht wieder dem ursprünglichen Graphen, daher ist die Ausgabe True.
Wenn Sie auch erfahren möchten, wie viel Masse beider Berichte auf Fälle ohne gemeinsamen Knoten entfällt, schalten Sie die Normalisierung aus.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.element.graph import Graph
>>> from dstz.evpiece.dual import graph_rule
>>> ev = Evidence({Element(Graph('a')): 1.0})
>>> graph_rule(ev, ev) == ev
True

```

## Aus der ersten Rangliste die gemeinsamen Optionen beider Seiten herausfiltern {#usage-dstz.evpiece.dual.rps_left_rule}

[`rps_left_rule` · Prinzip und Parameter ansehen](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule)

Stellen Sie die verlässliche Rangliste auf die linke Seite; die rechte Seite liefert nur die Auswahlliste.
Im Beispiel wird 1 entfernt, 3 bleibt vor 2; die einzige erhaltene Permutation erhält 1.0.
Bei Verwendung der rechten Reihenfolge kehrt sich die Rangfolge der beiden Optionen um.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_left_rule
>>> ev1 = Evidence({Element((1, 3, 2)): 1.0})
>>> ev2 = Evidence({Element((2, 3)): 1.0})
>>> {str(k): v for k, v in rps_left_rule(ev1, ev2).items()}
{'(3, 2)': 1.0}

```

## Optionen mit der alten Liste filtern und die neue Rangfolge übernehmen {#usage-dstz.evpiece.dual.rps_right_rule}

[`rps_right_rule` · Prinzip und Parameter ansehen](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule)

Legen Sie die alte Liste nach links und die neueste Rangfolge nach rechts; jede Rangfolge wird als geordnetes Tupel dargestellt.
Im Beispiel enthalten beide Listen dieselben Mitglieder in umgekehrter Reihenfolge; das Ergebnis gleicht der rechten Rangfolge, daher ist der Vergleich True.
Wenn Sie die alte Rangfolge behalten möchten, verwenden Sie die Linksschnitt-Regel.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_right_rule
>>> left = Evidence({Element((1, 2)): 1.0})
>>> right = Evidence({Element((2, 1)): 1.0})
>>> rps_right_rule(left, right) == right
True

```

## Optionen behandeln, deren Rangfolgen in zwei Ranglisten widersprüchlich sind {#usage-dstz.evpiece.dual.wang_orthogonal_rule}

[`wang_orthogonal_rule` · Prinzip und Parameter ansehen](../../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule)

Wenn beide Ranglisten an der Sortierung teilnehmen sollen, behalten Sie die ursprünglichen Positionen in Tupeln. Im ersten Beispiel wird zur Anzeige der Mitglieder sortiert;
Ergebnisse mit b und c tragen etwa 0.783; für die tatsächliche Reihenfolge lesen Sie die Tupel direkt.
Im zweiten Beispiel sind beide Ranglisten genau umgekehrt; a und b haben denselben Positionscode, bilden je einen Kandidaten und erhalten je 0.5.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import wang_orthogonal_rule
>>> ev1 = Evidence({Element(('b', 'c')): 0.9, Element(('a',)): 0.1})
>>> ev2 = Evidence({Element(('c', 'a', 'b')): 0.4, Element(('a',)): 0.6})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in wang_orthogonal_rule(ev1, ev2).items())
[(['a'], 0.217), (['b', 'c'], 0.783)]
>>> left = Evidence({Element(('a', 'b')): 1.0})
>>> right = Evidence({Element(('b', 'a')): 1.0})
>>> sorted((key.value, mass) for key, mass in wang_orthogonal_rule(left, right).items())
[(('a',), 0.5), (('b',), 0.5)]

```

## Interne Implementierung

Diese Hilfsfunktionen dienen zum Lesen des Quellcodes und zum Debuggen.

### Den Konflikt aus dem Kombinationsergebnis abziehen und neu verteilen {#usage-dstz.evpiece.dual._drop_empty_and_renormalize}

[`_drop_empty_and_renormalize` · Prinzip und Parameter ansehen](../../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize)

Wenn Sie die ursprüngliche Konfliktmasse für eine Analyse erhalten möchten, merken Sie sich zuerst die Masse des leeren Schlüssels und übergeben dann einen Leerschlüssel von der zum Fokalelement passenden Art.
Im Beispiel bleibt nach Entfernen der 0.75 nur A übrig; die ursprünglichen 0.25 werden zu 1.0 normalisiert.
Dieser Vorgang verändert die übergebene Tabelle direkt; danach lässt sich die ursprüngliche Konfliktmasse nicht mehr aus der Tabelle ablesen.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import _drop_empty_and_renormalize
>>> masses = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> _drop_empty_and_renormalize(masses, Element(set()))[Element({'A'})]
1.0

```
