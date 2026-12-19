# Mengen, Permutationen, Graphen und numerische Backends

Mit denselben drei Atomen A, B und C kann eine Menge ausdrücken, welche Mitglieder vorhanden sind, eine Permutation zusätzlich deren Reihenfolge, und ein Graph kann Verzweigungen und Zusammenführungen darstellen. Zuerst bestimmt man die Bedeutung des Fokalelements, dann wählt man die Operation zwischen Fokalelementen und schließlich legt man fest, wie leere Ergebnisse behandelt werden.

## Jedes Fokalelement hat seine eigene Wahrheitstabelle

Zwei Sensoren überwachen die drei Schalter A, B und C. Die erste Aufzeichnung weiß nur, dass einer von A und B offen ist; die zweite bestätigt, dass A und B beide offen sind. Beide Aufzeichnungen schließen C aus. Schreibt man nur die beteiligten Schalter `{A, B}`, geht der Unterschied zwischen den beiden Aufzeichnungen verloren.

[![The “A or B” row has features (0, 0, −1) and mass 0.2. The “A and B” row has features (+1, +1, −1) and mass 0.8.](../assets/features.png){ .lesson-figure }](../assets/features.png)

Nach der Konvention der balancierten Ternärkodierung in Abschnitt 2.4 von [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913) steht `−1` für falsch, `0` für halbwahr und `1` für wahr. Weiß man nur, dass ein Urteil den Wert `1` noch nicht erreicht hat, bleiben zwei Möglichkeiten, `0` und `−1`. Das folgende Beispiel stellt den noch zu unterscheidenden Zustand aus Tabelle 2 und den Zustand gleichzeitigen Eintretens aus Gleichung (14) nebeneinander.

| Aufzeichnung | A | B | C | Masse der ganzen Aufzeichnung |
| --- | ---: | ---: | ---: | ---: |
| A, B noch zu unterscheiden | 0 | 0 | −1 | 0.2 |
| A, B gleichzeitig offen | 1 | 1 | −1 | 0.8 |

In einer zufälligen Graphenmenge ist jede Zeile ein Graph. Hier wird derselbe Scheitelpunktsatz verwendet, und `features` hält die Urteile dieser Zeile fest. Ändert man den Wert eines beliebigen Scheitelpunkts, kann man diesem Graphen getrennt Masse zuweisen. Scheitelpunkte ohne Beobachtung dürfen ihre Merkmale weglassen, ein ausdrückliches `0` hat dagegen seine eigene Bedeutung.

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, ternary_features
>>> either = Graph("ABC", features=ternary_features("ABC", {"A", "B"}))
>>> both = Graph("ABC", features={"A": 1, "B": 1, "C": -1})
>>> readings = Evidence({Element(either): 0.2, Element(both): 0.8})
>>> [(dict(k.value.features)["A"], m) for k, m in readings.items()]
[(0, 0.2), (1, 0.8)]

```

`ternary_features` wandelt Mengenfokalelemente gemäß dem Transferable Belief Model (TBM) um. Das Mitglied eines einelementigen Fokalelements erhält `1`, jedes Mitglied eines mehrelementigen Fokalelements erhält `0`, und die übrigen Aussagen im Rahmen erhalten `−1`. Um „gleichzeitiges Eintreten“ auszudrücken, gibt man die Zeile direkt an wie bei `both`.

Die erste Zeile von Gleichung (14) im Aufsatz lässt auch C halbwahr, mit der Kodierung `(0, 0, 0)`. Projiziert man diese Zeile zusammen mit der zweiten auf Mengen, sieht man, dass die Masse `0.2` auf `{A, B, C}` entfällt.

```pycon
>>> from dstz.evpiece import ternary_mass
>>> pending = Graph("ABC", features=ternary_features("ABC", set("ABC")))
>>> original = Evidence({Element(pending): 0.2, Element(both): 0.8})
>>> ternary_mass(original) == {Element(set("ABC")): 0.2, Element(set("AB")): 0.8}
True

```

Der Graphschnitt bestimmt, welche Scheitelpunkte und Kanten erhalten bleiben. Wie zwei Urteile an einem gemeinsamen Scheitelpunkt zusammengeführt werden, legt `feature_rule` fest. Nur für dieses Beispiel wird vereinbart, dass das kleinere der beiden Urteile genommen wird. Nach dem Schnitt der ersten mit der zweiten Aufzeichnung behalten A und B ihre Zwischenwerte. `graph_rule` summiert die Massen gleicher Ergebnisse.

```pycon
>>> from functools import partial
>>> operation = partial(Graph.intersection, feature_rule=lambda node, x, y: min(x, y))
>>> result = graph_rule(readings, Evidence({Element(either): 1.0}), operation)
>>> result == {Element(either): 1.0}
True
>>> sensor = Graph("ABC", features={"A": 0.35, "B": -0.1})
>>> dict(sensor.features)["A"]
0.35

```

Die Operation erhält einen Scheitelpunkt sowie den linken und rechten Wert, daher können verschiedene Scheitelpunkte eigene Regeln haben. Um Regeln nach Fokalelement zu wählen, liest man in der an `graph_rule` übergebenen `operation` die `features` beider Graphen und ruft dann den Graphschnitt oder die Graphenvereinigung auf. Geben beide Seiten verschiedene Werte an und ist keine Regel angegeben, wird `ValueError` ausgelöst. Liefert nur eine Seite einen Wert, bleibt dieser erhalten, wenn der Scheitelpunkt im Ergebnis verbleibt.

Gleitkommamerkmale können kontinuierliche Messwerte aufzeichnen. Ist die Beobachtung selbst ein Bereich und sind beide Endpunkte unsicher, kann man die Dichte über [Intervallfokalelemente](evidence.md#interval-evidence) integrieren.

### Likelihood aus dreiwertigen Aufzeichnungen berechnen

In Tabelle 5 des Aufsatzes bezeichnen A und B den Nachweis von Rissen bzw. Beschichtungsfehlern. Beide Felder der fünf Arten von Prüfaufzeichnungen verwenden `1`, `−1` und `0` für nachgewiesen, ausgeschlossen und ausstehend. Jede Zeile hat ihre eigene Wahrscheinlichkeit. Um die Likelihood eines Risses zu berechnen, sammelt man die Felder mit dem Wert `0` oder `1` jeder Zeile in einer Menge und addiert dann die Wahrscheinlichkeiten für gleiche Mengen.

```pycon
>>> from dstz import Element, Evidence, Graph, pl
>>> from dstz.evpiece import ternary_mass
>>> rows = {(1, -1): 0.10, (-1, 1): 0.05, (1, 1): 0.20, (1, 0): 0.25, (0, 0): 0.40}
>>> records = Evidence({Element(Graph("AB", features={"A": x, "B": y})): p
...                     for (x, y), p in rows.items()})
>>> masses = ternary_mass(records)
>>> round(masses[Element({"A", "B"})], 2), round(pl(Element("A"), masses), 2)
(0.85, 0.95)

```

Die letzten drei Zeilen behalten alle A und B, ihre Massen summieren sich zu `0.85`. Zusammen mit dem `0.10`, das nur A behält, ergibt sich `Pl(A) = 0.95`. Dieser Schritt fasst drei Aufzeichnungsarten zu einer Menge zusammen; wenn man nachgewiesen und ausstehend unterscheiden muss, kann man weiterhin die ursprünglichen `records` heranziehen.

Dieselbe Gruppe von Aufzeichnungen lässt sich auch zur Prüfung des ternären Präfixcodes in Tabelle 6 verwenden. Aus der Auftretenswahrscheinlichkeit jeder Zeile berechnet man die mittlere Codelänge in Ternärziffern pro Aufzeichnung. Teilt man die Shannon-Entropie in Bit durch `log₂ 3`, erhält man die Entropie in derselben Einheit.

```pycon
>>> import math
>>> from dstz.math.stat.moment import shannon_entropy
>>> words = {(0, 0): "0", (1, 0): "1", (1, 1): "20", (1, -1): "21", (-1, 1): "22"}
>>> round(sum(p * len(words[row]) for row, p in rows.items()), 2)
1.35
>>> round(shannon_entropy(records) / math.log2(3), 3)
1.288

```

## Das Fokalelement bestimmt, wie geschnitten wird

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, rps_left_rule, rps_right_rule
>>> left = Evidence({Element(("A", "B", "C")): 1.0})
>>> right = Evidence({Element(("C", "A")): 1.0})
>>> next(iter(rps_left_rule(left, right))).value
('A', 'C')
>>> next(iter(rps_right_rule(left, right))).value
('C', 'A')
>>> chain = Graph.from_order(("A", "B", "C"))
>>> shortcut = Graph.from_order(("A", "C"))
>>> chain.intersection(shortcut) == Graph({"A", "C"})
True

```

Der Graphschnitt behält gemeinsame Scheitelpunkte und gemeinsame Kanten. Dem ersten Graphen fehlt die Kante `A → C`, daher bleiben nach dem Schnitt nur zwei isolierte Punkte. Der Linksschnitt von Permutationen filtert dagegen B heraus und lässt A und C im Ergebnis benachbart sein. Dieser Unterschied bedeutet, dass die beiden Schnittarten nicht austauschbar sind.

```pycon
>>> first = Evidence({Element(chain): 1.0})
>>> second = Evidence({Element(shortcut): 1.0})
>>> graph_rule(first, second, Graph.union)[Element(chain.union(shortcut))]
1.0
>>> from dstz.evpiece import combine_focals
>>> combined = combine_focals(first, second, Graph.intersection)
>>> combined[Element(Graph({"A", "C"}))]
1.0

```

1. **Wie werden zwei Fokalelemente verknüpft?** `combine_focals` übergibt die Rohwerte zweier Fokalelemente an `operation` und erhält für jedes Paar ein Ergebnis. Das obige Beispiel verwendet `Graph.intersection` für den Graphschnitt.
2. **Wie werden zwei Massen zusammengeführt?** [`combine_focals`](../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) multipliziert die Massen jedes Fokalelementpaares und summiert dann die Produkte gleicher Ergebnisse. Um die Art der Massenzusammenführung zu ändern, muss man eine eigene Massenberechnungsfunktion schreiben.

Ein Paar von Permutationen kann mehrere Kandidatenreihenfolgen erzeugen; `wang_orthogonal_rule` teilt das Massenprodukt dieses Paares gleichmäßig auf die Kandidaten auf. `graph_rule` normiert standardmäßig nach der Summe der Massen nichtleerer Graphen; mit `normalize=False` bleibt der Konflikt erhalten. Ein Graph gilt nicht als leer, solange er noch Scheitelpunkte enthält.

## Permutationen durch Adjazenzmatrizen darstellen

Die Diagonale hält fest, welche Einträge vorgekommen sind, die übrigen Einträge verbinden nur benachbarte Paare. Entfernt man B aus `A → B → C`, bleibt die Aussage der Permutation bestehen, dass A vor C steht; bei der Beschränkung auf A und C muss der Pfad daher neu verbunden werden.

```pycon
>>> from dstz import Element, Evidence, encode_adjacency, decode_adjacency, rps_measures
>>> from dstz.element.adjacency import adjacency_intersection
>>> abc = encode_adjacency("ABC", "ABC")
>>> ca = encode_adjacency("CA", "ABC")
>>> decode_adjacency(adjacency_intersection(abc, ca), "ABC").value
('A', 'C')
>>> decode_adjacency(adjacency_intersection(abc, ca, side="right"), "ABC").value
('C', 'A')
>>> rankings = Evidence({Element(("A", "C")): .7, Element(("C", "A")): .3})
>>> scores = rps_measures("AC", rankings)
>>> scores["pl_sup"], scores["pl_oc"]
(1.0, 0.7)

```

Beide Permutationen enthalten A und C, daher beträgt die Plausibilität der Trägermenge 1. Verlangt man zusätzlich, dass ihre Reihenfolge übereinstimmt, bleiben nur 0.7 übrig.
Liegen mehrere Bewertungsgruppen vor, kann man mit [sample_rankings, fuse_rankings und rps_marginal](functions/evpiece/rps.md) aus Beobachtungen Permutationsevidenz erzeugen, sie nach Zuverlässigkeit fusionieren und anschließend Masse nach Position verteilen. Hier stehen höhere Punktwerte vorn. [Cheng et al., Definitionen 9–12 und Abschnitt 6.2](https://doi.org/10.1016/j.cja.2026.104569)

## Reihenfolge aus Bewertungsintervallen im Graphen ableiten

In der ersten Gruppe überschneiden sich die Wertebereiche von A und B bei 2; die zweite Gruppe kann sie trennen. `score_evidence` erzeugt aus der Überschneidung der Intervalle Graphenevidenz. Hier zeigen die Pfeile von niedrigeren zu höheren Werten, und `ranking_decision` gibt einen Pfad von niedrig nach hoch zurück.

```pycon
>>> from dstz import eprm, pattern_fusion
>>> from dstz.evpiece import score_evidence, ranking_pattern, ranking_decision
>>> group1 = score_evidence({"A": [1, 2], "B": [2, 3], "C": [4]})
>>> group2 = score_evidence({"A": [1], "B": [2], "C": [3]})
>>> sorted(eprm([group1, group2], ranking_pattern, ranking_decision))
[('A', 'B', 'C')]

```

Um die einzelnen Graphen und ihre Massen vor der Entscheidung anzusehen, ruft man `pattern_fusion([group1, group2], ranking_pattern)`.
Es fusioniert Paare in der angegebenen Reihenfolge und teilt bei jedem Schritt durch die Gesamtmasse der nichtleeren Ereignisse. Bei vollständigem Konflikt wird `ValueError` ausgelöst.
Die genauen Konventionen stehen in [Musterfusion und Entscheidung](functions/evpiece/eprm.md) und in [Zhan et al., Abschnitt 3.5 und Algorithmen 1–5](https://arxiv.org/abs/2402.13058v2).

## Zufällige Graphenmenge mit NetworkX erweitern

In einer zufälligen Graphenmenge (Random Graph Set, RGS) ist ein Graph ein Fokalelement, und die Masse wird dem ganzen Graphen zugewiesen. Von `A → B → C` und `A → C` aus kann man jeweils von A nach C gelangen. Damit das Fusionergebnis diese gemeinsame Erreichbarkeit bewahrt, übergibt man an die `operation` von `graph_rule` einfach eine Funktion, die zwei Graphen entgegennimmt und einen Graphen zurückgibt.

Die optionale Abhängigkeit NetworkX für dieses Beispiel lässt sich mit `python -m pip install networkx` installieren. Man fügt zuerst alle Scheitelpunkte zum gerichteten Graphen hinzu und dann die Kanten, damit isolierte Punkte und Kantenrichtungen erhalten bleiben. Mit [`transitive_closure`](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_closure.html) ergänzt man Kanten zwischen erreichbaren Scheitelpunktpaaren; `reflexive=None` verhindert Selbstschleifen.

```pycon
>>> import networkx as nx
>>> from dstz import Element, Evidence, Graph, graph_rule
>>> def reachability(graph: Graph) -> Graph:
...     network = nx.DiGraph()
...     network.add_nodes_from(graph.vertices)
...     network.add_edges_from(graph.edges)
...     paths = nx.transitive_closure(network, reflexive=None)
...     return Graph(paths.nodes, paths.edges, features=graph.features)
...
>>> def common_reachability(left: Graph, right: Graph) -> Graph:
...     return reachability(left).intersection(reachability(right))
...
>>> chain = Graph.from_order(("A", "B", "C"))
>>> shortcut = Graph.from_order(("A", "C"))
>>> first = Evidence({Element(chain): 0.6, Element(shortcut): 0.4})
>>> second = Evidence({Element(shortcut): 0.75, Element(Graph({"D"})): 0.25})
>>> direct = graph_rule(first, second, normalize=False)
>>> reachable = graph_rule(first, second, operation=common_reachability, normalize=False)
>>> target = Element(shortcut)
>>> isolated = Element(Graph({"A", "C"}))
>>> empty = Element(Graph(()))
>>> for result in (direct, reachable):
...     print(f"{result.get(target, 0.0):.2f}",
...           f"{result.get(isolated, 0.0):.2f}",
...           f"{result.get(empty, 0.0):.2f}")
0.30 0.45 0.25
0.75 0.00 0.25

```

Die drei Spalten geben in dieser Reihenfolge die Rohmassen des Graphen `A → C` mit nur einer Kante, des Graphen mit nur den beiden isolierten Punkten A und C und des leeren Graphen an.

In der ersten Zeile bedeuten die Pfeile Direktverbindungen. Die Kante bleibt nur erhalten, wenn sich die beiden Direktrouten schneiden; die Masse beträgt `0.4 × 0.75 = 0.30`. Der Schnitt von Kette und Direktroute lässt nur zwei isolierte Punkte übrig und ergibt `0.6 × 0.75 = 0.45`. In der zweiten Zeile bedeuten die Pfeile Erreichbarkeit, wobei auch der Weg über B zählt; daher beträgt die Masse von `A → C` `0.30 + 0.45 = 0.75`.

Der Graph mit nur D hat mit beiden Graphen der ersten Evidenz keinen gemeinsamen Scheitelpunkt, daher beträgt der Konflikt in beiden Fällen `0.25`. Ersetzt man D durch A und führt das Beispiel erneut aus, sind die Konflikte in beiden Zeilen null, und mit `reachable.get(Element(Graph({"A"})), 0.0)` liest man die `0.25` ab, die der Graph mit nur dem Scheitelpunkt A erhält.

Um die von einer beliebigen Quelle gestützte Erreichbarkeit zu behalten, ersetzt man zuerst das A in der zweiten Evidenz wieder durch das D des ursprünglichen Beispiels und tauscht dann in `common_reachability` das `intersection` gegen `union`.

## Verbindungen zeichnen

`plot_focals` nimmt entweder Permutationsevidenz oder Graphenevidenz entgegen. Jedes Fokalelement erhält ein eigenes Teildiagramm, geordnet nach Masse. Im ersten Graphen unten gibt es zwischen A und B Kanten in beiden Richtungen, und D ist isoliert. Das letzte Fokalelement hat keine Scheitelpunkte und behält den Konflikt von 0.1.

```pycon
>>> from dstz import plot_focals
>>> network = Graph("ABCD", [("A", "B"), ("B", "A"), ("B", "C")])
>>> graphs = Evidence({Element(network): 0.55, Element(shortcut): 0.35, Element(Graph(())): 0.1})
>>> drawing = plot_focals(graphs)
>>> len(drawing.axes), len(plot_focals(left).axes)
(3, 1)

```

![Drei Graph-Fokalelemente mit den Massen 0.55, 0.35 und 0.1, die einen Graphen mit vier Scheitelpunkten, eine Kette und den leeren Graphen darstellen.](structured.png)

Man speichert mit `drawing.savefig("graphs.svg")`. Hier werden kleine Graphen mit kurzen Beschriftungen dargestellt; komplexe Netzwerke lassen sich besser in Gruppen anzeigen.

## Wann sich Arrays lohnen

Hat eine Evidenz nur wenige Fokalelemente, zieht man die spärliche `Evidence` vor. Liegt bereits eine ganze Gruppe von Vektoren vor, deren letzte Achse nach der binären Teilmengenordnung angeordnet ist, kann man die schnelle Möbius-Transformation verwenden. Im Rahmen `["A", "B"]` bezeichnen die Indizes 0, 1, 2 und 3 der Reihe nach die leere Menge, A, B und die Gesamtmenge. Zwei Vektoren müssen dieselbe Atomreihenfolge verwenden.

```pycon
>>> from dstz import get_backend, use_backend
>>> from dstz.math.matrix.transforms import mass_vector, combine_vectors, from_mass_vector
>>> frame = ["A", "B"]
>>> source = Evidence({Element({"A"}): 0.6, Element(set(frame)): 0.4})
>>> with use_backend("numpy"):
...     vector = mass_vector(source, frame)
...     fused = combine_vectors(vector, [0, 0, 0.3, 0.7])
...     print([round(value, 2) for value in fused.tolist()])
[0.18, 0.42, 0.12, 0.28]
>>> result = from_mass_vector(fused, frame, atol=1e-12)
>>> round(result[Element(set())], 2)
0.18
>>> get_backend()
'numpy'

```

Ersetzt man den Namen in `use_backend("numpy")` durch `torch` oder `jax`, wechselt man das Backend. Aufrufe lassen sich verschachteln; nach Verlassen des Blocks wird die ursprüngliche Einstellung wiederhergestellt. Die führenden Achsen von `combine_vectors` können übertragen (broadcast) werden, die Länge der letzten Achse muss übereinstimmen. Die Array-Schnittstelle bewahrt den Rechengraphen; nach der Rückkehr zur spärlichen `Evidence` verwendet man Python-Gleitkommazahlen.

Die Betriebsart `commonality` von `powerset_transform` bildet Summen über Obermengen, `implicability` Summen über Teilmengen. Beide behalten den Term der leeren Menge; daher ist der nullte Term bei `commonality` die Gesamtmasse und bei `implicability` der Konflikt. Die ältere skalare Abfrage `dstz.q` schließt die Masse der leeren Menge aus, und `q(∅)` ist die Summe der nichtleeren Massen. Mischt man diese beiden Definitionen, verliert die Rücktransformation den Konflikt.

`belief_transform` berechnet Bel oder Pl im Stapel. Keines von beiden hält die Masse der leeren Menge direkt fest; bei der Umkehrung wird der Konflikt durch Subtraktion des Gesamtmengenwerts von der bekannten Gesamtmasse wiederhergestellt. Standardmäßig ist die Gesamtmasse 1; bei nicht normierten Daten übergibt man `total_mass`.

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> bounds = belief_transform(fused, domain="plausibility")
>>> [round(value, 2) for value in bounds.tolist()]
[0.0, 0.7, 0.4, 0.82]
>>> restored = belief_transform(bounds, domain="plausibility", inverse=True)
>>> [round(value, 2) for value in restored.tolist()]
[0.18, 0.42, 0.12, 0.28]

```

Die schnellen Transformationen bearbeiten jedes Bit einmal; pro Vektor sind `O(n 2ⁿ)` Operationen und `O(2ⁿ)` Speicher nötig. Ein Vektor in doppelter Genauigkeit mit 20 Atomen belegt 8 MiB, eine explizite quadratische Matrix bräuchte 8 TiB. Die tatsächliche Berechnung erzeugt außerdem Zwischenarrays und Gradienten. Bei vielen Atomen kann man mit `monte_carlo_conjunctive` die Schnitthäufigkeit schätzen; bei extrem hohem Konflikt trifft eine endliche Stichprobe möglicherweise auf kein kompatibles Paar.

## Gleiche Masse, verschiedene Zahlen interner Zustände

```pycon
>>> from dstz.math.stat.moment import deng_entropy, rps_entropy, shannon_entropy, nonspecificity
>>> pair = Evidence({Element(("A", "B")): 1.0})
>>> [round(measure(pair), 3) for measure in (shannon_entropy, nonspecificity, deng_entropy, rps_entropy)]
[0.0, 1.0, 1.585, 2.0]

```

Konzentriert sich die Masse auf einem Fokalelement, beträgt die Shannon-Entropie über die Massekategorien 0. Dieses Fokalelement enthält zwei Atome, die Nichtspezifität ist 1 Bit. Die Deng-Entropie zählt drei nichtleere Teilmengen, die RPS-Entropie vier nichtleere Permutationen. Beide ergeben `log₂ 3` bzw. `log₂ 4`.

`ternary_codes` liefert den vollständigen ternären Raum aus Gleichung (18), einschließlich all-falsch und all-wahr. Bei der Berechnung der maximalen Deng-Entropie führen die Tabellen 3 und 4 des Aufsatzes nur Kodierungen mit mindestens einer halbwahren Stelle auf. Für $n$ Aussagen gibt es $3^n-2^n$ solcher Kodierungen, jede mit gleicher Masse.

```pycon
>>> from dstz import max_deng_codes, ternary_codes
>>> len(list(ternary_codes(2))), len(list(ternary_codes(3)))
(9, 27)
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]
>>> len(list(max_deng_codes(3)))
19

```

Man sammelt die Atome mit dem Wert `0` oder `1` jeder Zeile in einer Menge. Bei zwei Atomen entsprechen die letzten drei Zeilen alle `{A, B}`, daher erhält diese Menge `3/5`, die beiden einelementigen Mengen je `1/5`. Um Gleichung (15) des Aufsatzes anhand der Kodierungen zu prüfen, projiziert man die gleichmäßig aufgeteilte Masse jeder Zeile auf Mengen und berechnet dann die Deng-Entropie.

```pycon
>>> frame = "ABC"
>>> codes = list(max_deng_codes(len(frame)))
>>> uniform = Evidence({Element(Graph(frame, features=dict(zip(frame, code)))): 1 / len(codes)
...                     for code in codes})
>>> math.isclose(deng_entropy(ternary_mass(uniform)), math.log2(19))
True

```

### Wie man die Entropieobergrenze allein aus der Atomzahl berechnet

Braucht man nur eine Obergrenze, übergibt man direkt die Zahl der Atome im Identifikationsrahmen. `max_deng_entropy` berechnet die Zahl der Zustände mit $3^n-2^n$ aus Gleichung (15). `max_rps_entropy` zählt nach Permutationslänge; beide Funktionen vermeiden den Aufwand der Fokalelement-Aufzählung.

Bevor man die gemessene Entropie mit einer Obergrenze vergleicht, vereinheitlicht man die Darstellung der Fokalelemente und führt Massen desselben Fokalelements zusammen. Stellen etwa `Element("A")` und `Element({"A"})` beide die einelementige Menge A dar und haben je Masse `0.5`, so erhält man, wenn man beide Schlüssel direkt an `deng_entropy` übergibt, 1 Bit. Nach dem Zusammenführen hat A die Masse `1.0` und die Entropie 0 Bit. Einelementige Permutationen schreibt man ebenfalls einheitlich als `Element(("A",))`.

Dürfen etwa A, B und C in beliebiger Reihenfolge auftreten, haben die drei einelementigen Permutationen je 1 internen Zustand, die sechs zweielementigen je 4 und die sechs dreielementigen je 15. Zusammen sind das $3\times1+6\times4+6\times15=117$; die entsprechende maximale RPS-Entropie beträgt $\log_2 117$ Bit. [Maximum Entropy of Random Permutation Set, Gleichung (19) und Tabelle 1](https://arxiv.org/abs/2203.11941v1)

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(max_deng_entropy(3), deng_entropy(ternary_mass(uniform)))
True

```

Um zu sehen, wie viel Masse auf jedes Fokalelement entfällt, kann man auf einem kleinen Rahmen `max_deng_entropy_distribution` oder `max_rps_entropy_distribution` aus `dstz.math.stat.distribution` aufrufen.

Die nächste Seite stellt [das Training evidenzieller Modelle](learning.md) vor.
