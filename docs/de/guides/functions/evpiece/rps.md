# Unterstützung und Rangfolge für Permutationsevidenz berechnen

[`dstz.evpiece.rps` API](../../../api/evpiece/rps.md)

## Die Masse von Kandidatengruppen ohne Rücksicht auf die Reihenfolge zusammenfassen {#usage-dstz.evpiece.rps.rps_support_mass}

[`rps_support_mass` · Prinzip und Parameter ansehen](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass)

Zwei Ranglisten unterscheiden sich nur in der Position von A und B; nach dem Zusammenfassen entfällt die gesamte Masse auf dieselbe Menge.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_support_mass
>>> ev = Evidence({Element(('A', 'B')): 0.3, Element(('B', 'A')): 0.7})
>>> rps_support_mass(ev)[Element({'A', 'B'})]
1.0

```

## Den Einfluss einer Umkehrung auf eine Rangliste quantifizieren {#usage-dstz.evpiece.rps.rps_measures}

[`rps_measures` · Prinzip und Parameter ansehen](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures)

B,A und A,B enthalten dieselben Mitglieder; die Trägerplausibilität ist 1. Die relativen Reihenfolgen beider Ranglisten widersprechen sich,
daher beträgt die ordnungstreue Plausibilität 0. Masse wird nur dann Letzterer zugerechnet, wenn die gemeinsamen Mitglieder nicht leer sind und beide Projektionen übereinstimmen.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_measures
>>> scores = rps_measures('AB', Evidence({Element(('B', 'A')): 1.0}))
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.0)

```

## Die Reihenfolgen beider Seiten vergleichen und die Konfliktmasse prüfen {#usage-dstz.evpiece.rps.adjacency_rule}

[`adjacency_rule` · Prinzip und Parameter ansehen](../../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule)

Standardmäßig wird nach der linken Reihenfolge kombiniert und über nichtleere Ereignisse normalisiert. Mit `normalize=False` lässt sich der Konflikt aus dem Schlüssel des leeren Tupels ablesen.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import adjacency_rule
>>> first = Evidence({Element(('A', 'B')): 1.0})
>>> second = Evidence({Element(('B', 'A')): 1.0})
>>> adjacency_rule(first, second, 'AB', side='right') == second
True

```

## Aus mehreren Kehrbewertungen eine Rangordnungsverteilung schätzen {#usage-dstz.evpiece.rps.sample_rankings}

[`sample_rankings` · Prinzip und Parameter ansehen](../../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings)

Übergeben Sie die wiederholten Bewertungen eines Beurteilers für jeden Kandidaten. Im Beispiel sind die Punkte für A und B festgelegt und C hat nur eine einzige Bewertung,
daher ist die Rangfolge aller Stichproben A,B.

```pycon
>>> from dstz import Element
>>> from dstz.evpiece.rps import sample_rankings
>>> ev, errors = sample_rankings({'A': [9, 9], 'B': [7, 7], 'C': [8]}, seed=1)
>>> ev[Element(('A', 'B'))], errors['A']
(1.0, 0.0)

```

## Bewertungsquellen mit unterschiedlicher Abdeckung zusammenführen {#usage-dstz.evpiece.rps.fuse_rankings}

[`fuse_rankings` · Prinzip und Parameter ansehen](../../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

Listen Sie die `sample_rankings`-Ergebnisse der Quellen in Eingabereihenfolge auf. Im Beispiel sind die Bewertungen beider Seiten stabil,
eine Quelle, die alle Kandidaten abdeckt, erhält den höheren Wert. Als gemeinsamer Kandidat bleibt nur A übrig, also wird schließlich nur A behalten.

```pycon
>>> from dstz.evpiece.rps import sample_rankings, fuse_rankings
>>> a = sample_rankings({'A': [9, 9], 'B': [6, 6]})
>>> b = sample_rankings({'A': [8, 8]})
>>> result, scores = fuse_rankings([a, b], 'AB')
>>> next(iter(result)).value, scores
(('A',), {0: 1.0, 1: 0.75})

```

## Kandidatenwahrscheinlichkeiten aus entgegengesetzten Ranglisten gewinnen {#usage-dstz.evpiece.rps.rps_marginal}

[`rps_marginal` · Prinzip und Parameter ansehen](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal)

A steht mit Masse 0.6 auf dem ersten Platz und mit Masse 0.4 auf dem zweiten. Bei Verteilung nach 0.7, 0.3 ergibt sich 0.54.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_marginal
>>> ev = Evidence({Element(('A', 'B')): 0.6, Element(('B', 'A')): 0.4})
>>> round(rps_marginal(ev)[Element('A')], 2)
0.54

```

## Interne Implementierung

Diese Hilfsfunktionen dienen zum Lesen des Quellcodes und zum Debuggen.

### Prüfen, ob eine Verteilung für Wahrscheinlichkeitsrechnungen verwendet werden kann {#usage-dstz.evpiece.rps._check_rps}

[`_check_rps` · Prinzip und Parameter ansehen](../../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps)

Nach Übergabe der Evidenz prüft die Funktion Punkt für Punkt die Permutation, die Masse des leeren Ereignisses und die Gesamtmasse.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import _check_rps
>>> _check_rps(Evidence({Element(('A',)): 1.0})) is None
True

```

### Die jedem Rang zugeteilten Anteile nachprüfen {#usage-dstz.evpiece.rps._meowa_weights}

[`_meowa_weights` · Prinzip und Parameter ansehen](../../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights)

Bei zwei Rängen erhält der erste Platz direkt die gegebene Präferenz. Eine Rangfolge mit einem einzelnen Eintrag erhält stets die gesamte Masse.

```pycon
>>> from dstz.evpiece.rps import _meowa_weights
>>> [round(w, 2) for w in _meowa_weights(2, 0.7)]
[0.7, 0.3]

```
