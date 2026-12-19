---
title: Zufällige Permutationsmengen (RPS) und zufällige Graphenmengen (RGS) in Python
description: Vergleiche Mengen, Permutationen und gerichtete Graphen anhand von Paketzustellaufzeichnungen. Anhand der Beispiele von DSTZ zu Links-/Rechts-Schnitt und Graphenfusion wird gezeigt, wie Stationsreihenfolge und Direktverbindungen das Ergebnis beeinflussen.
image: assets/routes.png
---

# 13　Von Mengen zu Permutationen und Graphenmengen

!!! abstract "Kernpunkte dieses Kapitels"
    - **Frage**: Tragen Aufzeichnungen Reihenfolge und Direktverbindungen, passen sie nicht in Fokalelemente, die Mengen sind.
    - **Wegweiser**: Zwei Aufzeichnungen haben dieselben Mitglieder in verschiedener Reihenfolge; kann der Mengenschnitt sie noch unterscheiden? Nachdem die Fokalelemente zu Permutationen oder gerichteten Graphen geworden sind, wie bilden gemeinsame Mitglieder und gemeinsame Kanten die Ausgabe? Wie wird die Masse der übrigen Fokalelemente normalisiert, nachdem der leere Graph entfernt wurde?
    - **Vorgehen**: Die Masse wird Permutationen und gerichteten Graphen zugewiesen, paarweise geschnitten und nach derselben Formel zusammengefasst.
    - **Grenzen**: Die Massen summieren sich zu 1; die Kosten liegen im Umfang und in der nicht eindeutigen Vereinigung.

**Aufbau dieses Kapitels**

```mermaid
mindmap
  root((Von Mengen zu Permutationen und Graphenmengen))
    13.1 Permutationsschnitt
      Wessen Reihenfolge bleibt erhalten
      Links- und Rechtsschnitt
    13.2-13.3 Graphenmengen, leerer Graph und Forschungsübungen
      Der ganze Graph als Fokalelement
      Schnitt über gemeinsame Direktkanten
      Leerer Graph nur bei leerer Knotenmenge
    13.4 Bedeutung einer fehlenden Kante
      Eine ungeprüfte Kante darf nicht als fehlend gelten
      Die Lesart fehlender Kanten wird in den Rahmen geschrieben
    Grenzen und Kosten
      Umfang wächst mit der Kantenzahl
      Rücknahme bleibt Einheit 14
```

### Rückblick auf das Vorherige

Einheit 1 addiert die Massen der vollständig in ein Ereignis fallenden Fokalelemente zur unteren Schranke $\operatorname{Bel}(A)$ und die Massen der das Ereignis schneidenden Fokalelemente zur oberen Schranke $\operatorname{Pl}(A)$. In den Einheiten 1–11 sind die Fokalelemente Mengen, deren Mitglieder keine Reihenfolge haben; Einheit 4 multipliziert die Fokalelemente zweier Evidenzen paarweise, fasst nach dem Schnitt zusammen, vermerkt die Masse mit leerem Schnitt als $K$ und teilt jeden nichtleeren Term durch $1-K$, um zu normalisieren. Einheit 12 zählt für eine Menge der Größe $k$ die $2^k-1$ nichtleeren Teilmengen; weist man die gesamte Masse $\{甲,乙\}$ zu, ergibt die Deng-Entropie $\log_2 3\approx1.585$ Bit. Für geordnete Ereignisse verwendet man stattdessen die Zahl interner Zustände, nämlich die Zahl aller nichtleeren partiellen Permutationen eines geordneten Ereignisses der Länge $k$, $\sum_{j=1}^k k!/(k-j)!$; A, B, AB und BA ergeben vier, und dasselbe Atompaar liefert 2 Bit. Abschnitt 12.6 projiziert die geordnete Maximum-Entropie-Verteilung auf Mengen zurück: Die beiden Reihenfolgen verschmelzen zur selben Menge mit Massen 0.1, 0.1, 0.8, Deng-Entropie 2.1899 Bit, ein Unterschied von 0.1320 Bit zu den 2.3219 Bit der Maximum-Entropie-Verteilung auf Mengen.

Permutationen dienten nur zur Zählung interner Zustände und zur entsprechenden Entropieberechnung; wie zwei Permutationen zu vereinigen sind, war jedoch nicht definiert. Der Mengenschnitt behält nur gemeinsame Mitglieder und kann über die Reihenfolge oder Direktstrecken wie A→C nichts aussagen. Eine Operation, die einen ganzen Graphen als Fokalelement nimmt und paarweise nach gemeinsamen Direktkanten schneidet, war ebenfalls nicht definiert.

### Bisherige Einschränkungen

- **Reihenfolgenblindheit**: (A,B,C) und (A,C,B) werden in der Mengendarstellung beide zu $\{A,B,C\}$; der paarweise Schnitt liefert weiterhin nur $\{A,B,C\}$ und erkennt die verschiedene Reihenfolge der beiden Routen nicht.
- **Projektion verliert Struktur**: [Die Reihenfolge entfernen](information.md#forget-order) vereinigt die beiden Reihenfolgen wieder zu einer Menge; die projizierte Deng-Entropie beträgt 2.1899 Bit gegenüber 2.3219 Bit der Maximum-Entropie-Verteilung auf Mengen. Der Unterschied von 0.1320 Bit ist genau die KL-Divergenz der projizierten Verteilung relativ zur optimalen Mengenverteilung.
- **Auch die Kanten bleiben unsagbar**: Die zweite Aufzeichnung besitzt die Direktkante A→C, die erste verläuft als A→B→C; der Mengenschnitt $\{A,C\}$ behält nur die gemeinsamen Knoten und sagt kein Wort über diese Kante.
- **Vereinigung fehlt**: Einheit 12 verwendet Permutationszahlen zur Entropieberechnung, definiert aber die Vereinigung zwischen Permutationen nicht; Links- und Rechtsschnitt erscheinen bei Deng 2022 zur zufälligen Permutationsmenge und werden in 13.1 übernommen; die orthogonale Summe von Wang, Li und Deng 2024 wird in 13.1 erwähnt und in Einheit 21 berechnet.

| Zu erhaltende Information | Erste Aufzeichnung | Zweite Aufzeichnung | Gemeinsamer Inhalt |
| --- | --- | --- | --- |
| Besuchte Stationen | {A,B,C} | {A,C} | A, C |
| Reihenfolge des Auftretens | (A,B,C) | (A,C) | A vor C |
| Beobachtete Direktstrecken | A → B → C | A → C | Zwei Knoten, null gemeinsame Direktkanten |

[![Beide Routen besuchen A und C, aber nur die zweite besitzt eine Direktkante von A nach C.](../../assets/routes.png){ .lesson-figure }](../../assets/routes.png)

Die drei Zeilen der obigen Tabelle vergleichen Mitglieder, Reihenfolge und Direktstrecken; die Mengendarstellung deckt nur die erste Zeile ab, die beiden anderen Zeilen sind Fragen, die sie nicht beantworten kann.

### Einsichten dieses Kapitels

- **Wo die Reihenfolge hingehört**: Behält man alle Kandidatenreihenfolgen, verteilt sich die Masse auf mehrere Ausgaben und ist nicht mehr eine einzelne Permutation (das Beispiel zur orthogonalen Summe von Wang steht in Einheit 21); behält man nur eine Seite, bleibt das Ergebnis eine einzelne Permutation, zu dem Preis, dass die Vereinigung von der Eingabereihenfolge abhängt.
- **Links- und Rechtsschnitt**: Bei erster Aufzeichnung (A,B,C) und zweiter (C,A) ergeben die beiden (A,C) bzw. (C,A).
- **Graphenfokalelemente**: Die Kette A→B→C und die Verzweigung A→B, A→C haben dieselben Knoten, aber verschiedene Kanten; als Graphenfokalelemente sind sie zwei Kandidaten.
- **Beispiel zum Graphschnitt**: A→C erscheint nur im Verzweigungsgraphen und trägt $0.4\times0.75=0.30$ bei; Kette und Direktgraph teilen nur Knoten und tragen $0.6\times0.75=0.45$ bei; der Graph ohne gemeinsame Knoten fällt auf den leeren Graphen, $0.6\times0.25+0.4\times0.25=0.25$.
- **Normalisierung**: Der Nenner beträgt 0.75; nach Entfernen des leeren Graphen entfallen 0.40 auf den Graphen mit der Direktkante A→C und 0.60 auf den Graphen mit zwei isolierten Knoten; die Beispiele in 13.1 und 13.2 verwenden nur den paarweisen Schnitt.

!!! important "Kernaussage"
    Die Definition des Schnitts wechselt zu gemeinsamen Mitgliedern in der Reihenfolge einer Seite oder zu gemeinsamen Direktkanten; die unnormalisierte Summenformel und die Formel zur Normalisierung über nichtleere Ergebnisse bleiben unverändert.

### Grenzen und Kosten

- **Umfang**: Permutationen der Länge $k$ ohne Wiederholung im Inneren gibt es $n!/(n-k)!$; die internen Zustände dreier Atome steigen von 19 auf 117 (Definition in Abschnitt 12.4); auf einer festen Knotenmenge gibt es höchstens $2^d$ Kandidatennetze, wenn alle Anwesenheits-Abwesenheits-Kombinationen von $d$ Kanten erlaubt sind.
- **Nicht eindeutige Vereinigung**: Links- und Rechtsschnitt liefern die beiden Antworten (A,C) und (C,A); die Semantik muss vor der Verwendung vereinbart werden; nur eine leere Knotenmenge zählt als leerer Graph, ein Graph mit Knoten aber ohne Kanten kann weiterhin Masse tragen, und die Lesart fehlender Kanten wird durch den Rahmen festgelegt und in Abschnitt 13.4 als Bedingung formuliert.
- **Rücknahme**: Will man nach der Vereinigung eine Aufzeichnung zurücknehmen, muss aus dem Ergebnis die ursprüngliche Aufzeichnung zurückgeschlossen werden; dies bleibt der kanonischen Zerlegung in Einheit 14 überlassen.

!!! warning "Leicht in die Irre zu führen"
    Ein Graph mit Knoten und ohne Kanten ist nicht der leere Graph; ob eine fehlende Kante „existiert nicht“ oder „wurde nicht geprüft“ bedeutet, muss im Rahmen festgelegt werden (13.4), und vor der Vereinigung zweier geordneter Aufzeichnungen ist zu vereinbaren, wessen Reihenfolge erhalten bleibt.
## 13.1　Wessen Reihenfolge behält der Permutationsschnitt {#_1}

Sobald die Reihenfolge in das Fokalelement eintritt, muss die Vereinigung beantworten, in wessen Reihenfolge die gemeinsamen Mitglieder angeordnet werden. Die zufällige Permutationsmenge (Random Permutation Set, RPS) weist geordneten Ereignissen Masse zu. Auf einem Rahmen mit $n$ Atomen gibt es $n!/(n-k)!$ Permutationen der Länge $k$ ohne Wiederholung im Inneren. Links- und Rechtsschnitt behalten nur die gemeinsamen Mitglieder: Der Linksschnitt folgt der Reihenfolge der ersten Aufzeichnung, der Rechtsschnitt der der zweiten. Ändert man die zweite Aufzeichnung zu (C,A), welche Ergebnisse liefern die beiden Operationen?

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, rps_left_rule, rps_right_rule
>>> original = Evidence({Element(("A", "B", "C")): 1.0})
>>> other = Evidence({Element(("C", "A")): 1.0})
>>> next(iter(rps_left_rule(original, other))).value
('A', 'C')
>>> next(iter(rps_right_rule(original, other))).value
('C', 'A')

```

Legt die erste Aufzeichnung die Abfahrtsreihenfolge fest und nennt die zweite nur die zu behaltenden Stationen, lässt sich mit dem Linksschnitt (A,C) erhalten. Sind beide Ordnungen gleich wichtig und soll ein Vertauschen der Eingaben das Ergebnis nicht willkürlich ändern, sind andere Operationen zu untersuchen. Wang, Li und Deng untersuchen eine andere orthogonale Summe; die DSTZ-Implementierung verteilt die Masse eines Paares von Eingaben auf mehrere Kandidatenreihenfolgen. Zuerst ist zu entscheiden, ob das Problem mehrere Ausgaben erlaubt, danach der Operator zu wählen. [Deng 2022](https://doi.org/10.15837/ijccc.2022.1.4542) · [Wang, Li und Deng 2024](https://doi.org/10.1016/j.fss.2024.109034)

## 13.2　Der Ausgangspunkt von GraphSet: den ganzen Graphen zum Fokalelement machen {#graphset}

Eine Permutation kann nur eine lineare Ordnung ausdrücken; bei einer Verzweigung muss das Fokalelement wechseln: Eine Sortiermaschine schickt ein Paket von A nach B oder C, und der Ablaufplan verzweigt sich. Man schreibt das Muster als $G=(V,E)$, wobei $V$ die Stationsmenge und $E$ die Menge der gerichteten Direktkanten ist. Die zufällige Graphenmenge (Random Graph Set, RGS) weist jedem Kandidatengraphen Masse zu. Zwei Graphen können dieselben Knoten besitzen und dennoch in ihren Kanten unterschiedliche Information tragen.

```pycon
>>> chain = Graph.from_order(("A", "B", "C"))
>>> fork = Graph("ABC", [("A", "B"), ("A", "C")])
>>> chain.vertices == fork.vertices, chain.edges == fork.edges
(True, False)
>>> scan = Evidence({Element(chain): 0.6, Element(fork): 0.4})
>>> direct = Graph.from_order(("A", "C"))
>>> check = Evidence({Element(direct): 0.75, Element(Graph({"D"})): 0.25})
>>> raw = graph_rule(scan, check, normalize=False)
>>> isolated, empty = Graph("AC"), Graph(())
>>> [round(raw[Element(g)], 3) for g in (direct, isolated, empty)]
[0.3, 0.45, 0.25]

```

Angenommen, die Kandidatengraphen in den beiden Aufzeichnungen nehmen unabhängig Werte an; die gemeinsame Masse jedes Graphenpaares ist das Produkt der beiden Massen. Standardmäßig behält der Graphschnitt nur gemeinsame Knoten und gemeinsame Direktkanten. A→C erscheint nur im Verzweigungsgraphen und trägt $0.4\times0.75=0.30$ bei. Kette und Direktgraph teilen nur Knoten und tragen $0.6\times0.75=0.45$ bei. Der Graph, der nur D enthält, teilt mit keinem der beiden Kandidaten einen Knoten, sodass der leere Graph die Masse $0.6\times0.25+0.4\times0.25=0.25$ erhält. Der Graph, der nur die beiden isolierten Knoten A und C enthält, ist weiterhin nicht leer. Nach Entfernen des leeren Graphen entfallen $0.30/0.75=0.40$ auf Graphen mit der Direktkante A→C.

```pycon
>>> normalized = graph_rule(scan, check)
>>> round(normalized[Element(direct)], 3), round(normalized[Element(isolated)], 3)
(0.4, 0.6)
>>> chain.intersection(direct) == isolated
True
>>> Graph.from_order(("A", "C")) == isolated
False

```

Die letzten beiden Zeilen zeigen den Einfluss der Operationsreihenfolge. Wandelt man zuerst die Permutation in eine Kette um und bildet dann gemeinsame Direktkanten, bleiben A und C unverbunden; lässt man dagegen (A,B,C) und (C,A) zuerst den Permutations-Linksschnitt bilden und wandelt dann in eine Kette um, entsteht eine Kette mit der Direktkante A→C, verschieden vom Graphen isolierter Knoten. Die Bedeutung dieser Kante ist nunmehr „nach dem Filtern benachbart“. Das [NetworkX-Beispiel mit Erreichbarkeitsrelation](../structure.md) liefert eine dritte Deutung.

## 13.3　Arbeit, Implementierung und offene Fragen {#_2}

Der Links- und Rechtsschnitt aus 13.1 und der Graphschnitt aus 13.2 verwenden nur die Vereinigungsoperatoren selbst; ihre Definitionen und die Konventionen dieses Pakets sind hier zu ergänzen. Der Preprint von Zhan, Li und Deng erörtert verschiedene Evidenztypen mit Musteroperationen. Liest man Gleichungen (21)–(22) und Algorithmus 1 in Abschnitt 3.5, hält man zuerst fest, wie ein Musterpaar eine Ausgabe erzeugt. Dann liest man die Abschnitte 4.2 und 4.3 und prüft, wie Graphen und Graphenoperationen in dieses Rahmenwerk eingehen. Hier wird fest die Version v2 verwendet. [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2)

Der DSTZ-[Graph](../../api/element/graph.md#dstz.element.graph.Graph) verwendet einfache gerichtete Graphen ohne Selbstschleifen. Die obigen Beispiele verwenden nur Knoten und Kanten. Haben zwei Aufzeichnungen identische Knoten und Kanten, unterscheiden sich aber in ihrem Urteil über einen Schalterzustand, lässt sich jedem Graphenfokalelement [eine eigene Wahrheitstabelle](../structure.md) zuordnen. Unten werden weiterhin merkmalsfreie Graphen verwendet; die Standardoperation nimmt gemeinsame Knoten und gemeinsame Kanten, und nur eine leere Knotenmenge zählt als leerer Graph; bei einem benutzerdefinierten $f$ sind Kommutativität und Assoziativität vom Aufrufer zu bestätigen. Sei $f$ eine Operation, die für jedes Eingabepaar einen Graphen zurückgibt; die Rohmasse lautet

$$
u(G)=\sum_{f(G_1,G_2)=G}m_1(G_1)m_2(G_2).
$$

Der Nenner der Normalisierung ist die Summe der Rohmassen aller Graphen mit Knoten. Im obigen Beispiel beträgt der Nenner daher genau 0.75. Man gelangt über die [Verwendung der Graphenkombination](../functions/evpiece/dual.md#usage-dstz.evpiece.dual.graph_rule) zu [graph_rule](../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule) und betrachtet dann [Graph.intersection](../../api/element/graph.md#dstz.element.graph.Graph.intersection) sowie [combine_focals](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals). Eine Gegenüberstellung der Nennerbezeichnung der Originalarbeit mit den Konventionen dieses Pakets findet sich in den [Reproduktionshinweisen](../../development/validation.md).

**Forschungsübung 1.** Angenommen, es gibt keine Knotenmerkmale. Ist es dasselbe, standardmäßig zu schneiden und danach alle Kanten zu vergessen, wie zuerst die Kanten zu vergessen und dann den Mengenschnitt zu bilden? Schreibt man die Projektion als $\rho(G)=V(G)$, so gilt

$$
\rho(G_1\cap G_2)=\rho(G_1)\cap\rho(G_2).
$$

Die Massen von Graphen mit derselben Knotenmenge werden addiert, und leerer Graph und leere Menge entsprechen einander ebenfalls. Ist daher die Gesamtmasse der nichtleeren Knotenergebnisse positiv, liefern die beiden Berechnungsreihenfolgen dieselbe normalisierte Mengenevidenz. Der Preis ist, dass Fragen nach Direktkanten nicht mehr beantwortet werden können.

**Forschungsübung 2.** Lassen sich nur die Auftretenswahrscheinlichkeiten der einzelnen Kanten speichern? Auf einer festen Knotenmenge seien die beiden Kanten $e_1,e_2$. Bei Verteilung A geht die Hälfte der Masse an den Graphen mit beiden Kanten und die Hälfte an den Graphen ohne diese beiden Kanten. Bei Verteilung B geht die Hälfte an den Graphen mit nur der ersten Kante und die Hälfte an den Graphen mit nur der zweiten Kante. In beiden Verteilungen hat jede Kante Auftretenswahrscheinlichkeit 0.5. Die Wahrscheinlichkeit, dass beide Kanten gemeinsam auftreten, beträgt bei A 0.5 und bei B 0.

```pycon
>>> first, second = ("A", "B"), ("B", "C")
>>> together = Evidence({Element(chain): 0.5, Element(Graph("ABC")): 0.5})
>>> apart = Evidence({Element(Graph("ABC", [edge])): 0.5 for edge in (first, second)})
>>> for source in (together, apart):
...     events = [{first}, {second}, {first, second}]
...     print([sum(w for g, w in source.items() if edges <= g.value.edges) for edges in events])
[0.5, 0.5, 0.5]
[0.5, 0.5, 0]

```

Diese Berechnung betrachtet jeden Graphen als vollständigen Kandidaten; das Ereignis lautet „der Kandidatengraph enthält die angegebenen Kanten“. Stammen die Aufzeichnungen von einem Scanner, der nur einen Teil der Strecken geprüft hat, wie sind dann fehlende Kanten zu verstehen?

## 13.4　Forschungsübung 3: Darf eine ungeprüfte Kante als nicht vorhanden gelten {#partial-graphs}

Die am Ende von 13.3 offen gelassene Frage, ob eine fehlende Kante als abwesend oder als ungeprüft zu lesen ist, wird in diesem Abschnitt als Bedingung in den Rahmen geschrieben. A, B und C bleiben fest, und nur die beiden obigen Kanten dürfen auftreten. Ein erster Scanner bestätigt A→B und prüft B→C nicht. Zuerst werden die mit seiner Aufzeichnung verträglichen vollständigen Netzwerke aufgelistet. Sowohl der Graph mit nur A→B als auch `chain` mit beiden Kanten erfüllen die Anforderung. Meldet der Scanner zusätzlich ausdrücklich, dass B→C nicht existiert, bleibt nur der erste Graph.

```pycon
>>> from dstz import bel, pl, ds_rule
>>> from dstz.evpiece import conflict_mass
>>> only_first = Graph("ABC", [first])
>>> only_second = Graph("ABC", [second])
>>> unchecked = Evidence({Element({only_first, chain}): 1.0})
>>> absent = Evidence({Element({only_first}): 1.0})
>>> has_second = Element({only_second, chain})
>>> [(float(bel(has_second, m)), float(pl(has_second, m))) for m in (unchecked, absent)]
[(0.0, 1.0), (0.0, 0.0)]

```

Ist B→C ungeprüft, enthält von den beiden Kandidatennetzen nur `chain` diese Kante. Das Fokalelement schneidet `has_second`, ist aber nicht vollständig in diesem Ereignis enthalten; daher ist die untere Schranke 0 und die obere Schranke 1. Ist B→C ausdrücklich ausgeschlossen, ist der Schnitt des Fokalelements mit dem Ereignis leer, und beide Schranken sind 0.

Ein zweiter Scanner bestätigt nur B→C. Mit der ersten Art von Aufzeichnung ist er verträglich, mit der zweiten völlig im Konflikt. Schneidet man die von den beiden Scannern gezeichneten Kanten direkt, erhält man drei isolierte Knoten.

```pycon
>>> seen_second = Evidence({has_second: 1.0})
>>> ds_rule(unchecked, seen_second)[Element({chain})]
1.0
>>> conflict_mass(absent, seen_second)
1.0
>>> only_first.intersection(only_second) == Graph("ABC")
True

```

Hier werden zwei Ebenen von Mengen verwendet. `Element(graph)` behandelt einen Graphen als Muster, und der Graphschnitt beantwortet „was wurde gemeinsam gezeichnet“. Die Atome des äußeren Rahmens sind vollständige Netzwerke; `Element({graph1, graph2})` ist ein Fokalelement mit zwei verträglichen Netzwerken, und der Mengenschnitt beantwortet, welche Netzwerke durch die beiden Bedingungen gemeinsam erlaubt sind. Das letzte ist das in dieser Übung konstruierte endliche Modell. Auf einer festen Knotenmenge gibt es $2^d$ Kandidatennetze, wenn jede Anwesenheits- oder Abwesenheitskombination von $d$ Kanten erlaubt ist. Man versuche stattdessen, Bedingungen mit zwei Mengen „bestätigte Kanten“ und „ausgeschlossene Kanten“ zu erfassen. Bei der Vereinigung werden bestätigte Kanten zur Vereinigung zusammengefasst und ausgeschlossene Kanten ebenfalls; sobald eine Kante zugleich in der bestätigten und der ausgeschlossenen Menge liegt, gibt es kein verträgliches Netzwerk. Bei zusätzlichen Konnektivitäts- oder Azyklizitätsbedingungen ist außerdem zu prüfen, ob es einen vollständig bestimmten Graphen gibt, der die Bedingungen erfüllt.

**Den Graphen zurück in Entscheidungen bringen.** Hat der Scanner die Nachrichtenquellenkennung verloren, können die beiden Graphen jeweils eine vollständige Weiterleitungsbeziehung darstellen. Zuerst werden in jedem Graphen unabhängige Quellen identifiziert, danach die Kosten beider Situationen gewichtet. Man versuche zu berechnen, [wann sich ein Umstieg lohnt](lab.md#uncertain-source).

Um zu sehen, wie dieselbe Kette als Matrix gespeichert wird, dient die [Permutationskodierung](ranking.md#adjacency). Um Schalter an einem Graphen einzeln zu bewerten, dient [Graphenmerkmale und Musterbegründung](patterns.md).

Zwei Arten von Fragen bleiben. Erstens der Umfang: 13.4 hat höchstens $2^d$ Kandidatennetze; bei vielen Kanten wird die Aufzählung unvollständig. Stichproben können die Paarung von Fokalelementen annähern (Einheit 18), doch Darstellung und Stichprobenziehung von Kandidatennetzen sind gesondert zu regeln. Zweitens die Umkehrbarkeit der Vereinigung: Will man nach der Vereinigung zweier Evidenzen eine davon zurücknehmen, ist die ursprüngliche aus dem Ergebnis zurückzuschließen; das übernimmt die kanonische Zerlegung in Einheit 14.

## 13.5　Verwandte Ressourcen {#resources}

Die am Ende von 13.2 erwähnte dritte Deutung liest Kanten nach Erreichbarkeit statt nach Direktheit; hier wird sie mit einem vorhandenen Algorithmus überprüft. Mit dem [transitiven Abschluss von NetworkX](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_closure.html) vergleicht man Direktheit und Erreichbarkeit. Zuerst bildet man den Abschluss von A → B → C und entfernt dann B, danach vertauscht man die Reihenfolge der beiden Schritte. Welches Verfahren lässt A → C übrig?

## 13.6　Literaturverzeichnis (References) {#references}

1. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).
2. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
3. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.

[Nächste Einheit　Kanonische Zerlegung, interner Konflikt und Evidenzrücknahme](decomposition.md) · [Lernpfad](index.md)
