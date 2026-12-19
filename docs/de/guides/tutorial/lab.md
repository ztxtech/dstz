# Gesamtexperiment　Eine weitergeleitete Vorhersage

Morgen findet eine Lieferung im Freien statt. Ein Fahrzeug mit Dach kostet 7.5 Kosteneinheiten mehr. Ein offenes Fahrzeug verliert bei Regen 10 und bei keinem Regen 0. Die Entscheiderin oder der Entscheider berechnet die erwarteten Kosten mit BetP. Radar und Bodenstation liefern je eine Beobachtung, und die Plattform leitet zusätzlich die Rohaufzeichnung des Radars weiter. Wie wirkt es auf die Fahrzeugwahl, wenn man alle drei Nachrichten als unabhängige Beobachtungen behandelt?

[![Der Radarbericht R7 trifft zweimal ein, direkt und über die Plattform. Der Stationsbericht S3 trifft einmal ein.](../../assets/forwarded.png){ .lesson-figure }](../../assets/forwarded.png)

Dieses Experiment prüft in drei Aufgaben, wie doppelte Beobachtungen die Entscheidung beeinflussen.

1. Aus zwei unabhängigen Aufzeichnungen Konflikt, untere und obere Schranke für Regen sowie die erwarteten Kosten berechnen.
2. Ändert sich die Fahrzeugwahl, wenn die Weiterleitung als dritte unabhängige Quelle zählt?
3. Lässt sich allein aus dem endgültigen Massenvektor erkennen, welche Nachricht eine Kopie ist?

## Erster Schritt　Quellen und Rahmen zuerst festlegen

Hier gelten die beiden ursprünglichen Beobachtungen als unabhängig erzeugt; der Rahmen besteht aus Regen und kein Regen. Jede Nachricht zeichnet der Reihe nach Kanal, ursprüngliche Beobachtungsnummer und Masstabelle auf. Beim Deduplizieren nach ursprünglicher Beobachtungsnummer prüft man zuerst, ob die Masstabellen unter derselben Nummer übereinstimmen.

```pycon
>>> from functools import reduce
>>> from dstz import Element, Evidence, Graph, bel, pl, ds_rule
>>> from dstz.evpiece import conjunctive_rule, conflict_mass
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> messages = [("雷达", "R7", radar), ("地面站", "S3", station), ("平台", "R7", radar)]
>>> unique = {}
>>> for channel, origin, observation in messages:
...     if origin in unique and unique[origin] != observation:
...         raise ValueError("同一观测出现两个版本")
...     unique[origin] = observation
>>> len(messages), len(unique)
(3, 2)
>>> raw = reduce(conjunctive_rule, unique.values())
>>> valid = reduce(ds_rule, unique.values())
>>> round(raw[Element(set())], 3), round(bel(rain, valid), 4), round(pl(rain, valid), 4)
(0.18, 0.5122, 0.8537)

```

## Zweiter Schritt　Das Ergebnis auf einem anderen Rechenweg prüfen

Der sparsame Weg schneidet Fokalelemente. Der Vektorweg ordnet nach Binärindizes und führt die Konjunktion über die Multiplikation von Commonality-Funktionen aus. Die drei Kombinationsfunktionen hier nehmen jeweils zwei Eingaben. `reduce` kombiniert zuerst die ersten beiden und fügt dann die übrigen Beobachtungen nacheinander hinzu. Beim Term-für-Term-Vergleich sind alle vier Komponenten einschließlich der leeren Menge zu vergleichen.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors, mass_vector
>>> frame = ["雨", "晴"]
>>> arrays = [mass_vector(m, frame) for m in unique.values()]
>>> via_vector = reduce(combine_vectors, arrays)
>>> via_vector.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> float(abs(via_vector - mass_vector(raw, frame)).max()) < 1e-12
True

```

Die beiden Vektoren sind gleich lang; zusätzlich ist zu prüfen, welche Wetterlage jede Stelle vertritt. Behält man die Reihenfolge des Radars als Regen, kein Regen bei und ändert nur die Reihenfolge der Bodenstation zu kein Regen, Regen, erhält man die Konjunktion neu.

```pycon
>>> wrong_order = mass_vector(station, ["晴", "雨"])
>>> combine_vectors(arrays[0], wrong_order).round(4).tolist()
[0.0, 0.72, 0.0, 0.28]

```

Nach dem Vertauschen wird die 0.3, die die Bodenstation für kein Regen vergab, als Stützung für Regen gedeutet. Die beiden zuvor unvereinbaren Terme zeigen nun auf dasselbe Ergebnis, und der Konflikt sinkt von 0.18 auf 0. Die Masse für Regen beträgt dann $1-0.4\times0.7=0.72$. Dies zeigt, dass die Vektoroperation für alle Quellen dieselbe Atomreihenfolge verlangt.

## Dritter Schritt　Die Nachricht aufspüren, die die Entscheidung ändert

```pycon
>>> counted_twice = ds_rule(valid, radar)
>>> for fused in (valid, counted_twice):
...     probability = betp(fused)[Element("雨")]
...     cost = probability * 10
...     print(round(probability, 4), round(cost, 2), "带顶棚" if cost > 7.5 else "敞篷")
0.6829 6.83 敞篷
0.861 8.61 带顶棚
>>> duplicate_pair = ds_rule(radar, radar)
>>> round(duplicate_pair[rain], 2), round(conflict_mass(duplicate_pair, station), 3)
(0.84, 0.252)

```

Wird dieselbe Radaraufzeichnung als zwei unabhängige Evidenzen kombiniert, steigt die Masse für Regen von 0.6 auf $1-0.4^2=0.84$. Nach der weiteren Kombination mit der Beobachtung der Bodenstation ändert sich der Konflikt von 0.18 auf 0.252. Die unnormalisierte Masse für Regen beträgt $0.84\times0.7=0.588$, die der Gesamtmenge $0.16\times0.7=0.112$. BetP ist $(0.588+0.112/2)/0.748$. Dass dieselbe Aufzeichnung einmal zu viel gezählt wird, treibt die erwarteten Kosten über 7.5.

## Vierter Schritt　Evidenz und Quellenaufzeichnung gemeinsam lesen

```pycon
>>> provenance = Graph({"R7", "S3", "雷达", "地面站", "平台"},
...                    [(origin, channel) for channel, origin, _ in messages])
>>> sorted(target for origin, target in provenance.edges if origin == "R7")
['平台', '雷达']

```

Die Kanten des Graphen halten hier fest, „welche Rohaufzeichnung welche Nachricht erzeugt hat“. Zwei wirklich unabhängige Geräte können zufällig genau dieselben Zahlen melden; der endgültige Vektor kann die beiden Fälle nicht unterscheiden. Die Grundlage für das Deduplizieren sind die Beobachtungskennungen. Ist sogar die Quellenbeziehung selbst unsicher, kann man wie im [Graphmengen-Experiment](graphset.md) den Kandidaten-Quellengraphen Masse zuweisen; dann ist zusätzlich anzugeben, wie in jedem Graphen mit Abhängigkeiten umgegangen wird.

## Variante　Ein anderes Radar liefert zufällig dieselben Werte

Nun übermittelt die Plattform die unabhängige Beobachtung eines anderen Radars R8. Ihre Masse ist zufällig dieselbe wie die von R7. Mit den Variablen der ersten vier Schritte sind die vier Komponenten und die Fahrzeugwahl vorherzusagen.

```pycon
>>> independent = {**unique, "R8": Evidence({rain: 0.6, sky: 0.4})}
>>> raw_three = reduce(conjunctive_rule, independent.values())
>>> vectors = [mass_vector(m, frame) for m in independent.values()]
>>> vector_three = reduce(combine_vectors, vectors)
>>> len(independent), vector_three.round(4).tolist()
(3, [0.252, 0.588, 0.048, 0.112])
>>> float(abs(vector_three - mass_vector(raw_three, frame)).max()) < 1e-12
True
>>> fused_three = reduce(ds_rule, independent.values())
>>> cost_three = 10 * betp(fused_three)[Element("雨")]
>>> round(cost_three, 2), "带顶棚" if cost_three > 7.5 else "敞篷"
(8.61, '带顶棚')

```

Die Kosten betragen diesmal genau die 8.61, die im dritten Schritt beim fälschlichen Doppelzählen der Kopie herauskamen. Der Unterschied ist in den Erfassungsaufzeichnungen zu suchen. R8 hat einen eigenen Messvorgang; bei der Weiterleitung von R7 durch die Plattform kommt nur ein Übertragungskanal hinzu. Auch wenn die Nummern verschieden sind, ist in der Praxis zu prüfen, ob zwei Geräte gemeinsame vorgelagerte Daten nutzen.

## Fortgeschritten　Wann man das Fahrzeug wechselt, wenn auch die Quellengraphen unsicher sind {#uncertain-source}

Der Plattform ist die Beobachtungsnummer verloren gegangen. Das Protokoll lässt nur zwei Deutungen zu: entweder ist R7 weitergeleitet, oder es liegt eine unabhängige Beobachtung von R8 vor. Für die Entscheidung ist die Wahrscheinlichkeit zu schätzen, dass die Plattformnachricht von R8 stammt, und außerdem die kritische Wahrscheinlichkeit zu bestimmen, bei der die Fahrzeugwahl umschlägt.

Die Schätzung der Quellenwahrscheinlichkeit braucht zusätzliche Erfassungsaufzeichnungen oder ein Modell. Zunächst wird die kritische Wahrscheinlichkeit berechnet. Der obige `provenance` stehe für den Fall der Weiterleitung; ein zweiter Graph stehe für R8. Vereinbart wird, dass die beiden Graphen sich gegenseitig ausschließende und erschöpfende vollständige Fälle sind; ihre jeweilige Masse ist die Wahrscheinlichkeit, die nach Einsicht in die Aufzeichnungen diesem Fall zugewiesen wird. Unter jedem Graphen gelten die zuvor berechneten bedingten erwarteten Kosten.

```pycon
>>> independent_graph = Graph({"R7", "S3", "R8", "雷达", "地面站", "平台"},
...                           [("R7", "雷达"), ("S3", "地面站"), ("R8", "平台")])
>>> copy_case, new_case = Element(provenance), Element(independent_graph)
>>> cost_two = 10 * betp(valid)[Element("雨")]
>>> costs = {copy_case: cost_two, new_case: cost_three}
>>> for p in (0.3, 0.4):
...     scenarios = Evidence({copy_case: 1 - p, new_case: p})
...     expected = sum(weight * costs[case] for case, weight in scenarios.items())
...     print(p, round(expected, 2), "带顶棚" if expected > 7.5 else "敞篷")
0.3 7.36 敞篷
0.4 7.54 带顶棚

```

$p$ bezeichne die Wahrscheinlichkeit des R8-Falls. Die erwarteten Kosten des offenen Fahrzeugs sind $(1-p)C_2+pC_3$, wobei $C_2$ und $C_3$ aus zwei bzw. drei unabhängigen Beobachtungen stammen. Setzt man diesen Ausdruck gleich 7.5, erhält man mit den ungerundeten Kosten den kritischen Punkt.

[![Die erwarteten Kosten schneiden sich bei einer Wahrscheinlichkeit von 0.3767 dafür, dass die Plattform eine unabhängige Beobachtung vorliegen hat.](../../assets/vehicle-cost.png){ .lesson-figure }](../../assets/vehicle-cost.png)

```pycon
>>> threshold = (7.5 - cost_two) / (cost_three - cost_two)
>>> round(threshold, 4)
0.3767

```

Ist $p$ genau gleich dem ungerundeten kritischen Wert, haben beide Fahrzeuge dieselben erwarteten Kosten. Der obige Code behält bei Gleichheit das offene Fahrzeug bei.

**Intervallentscheidung.** Kann das Protokoll $p$ nur auf $[0.3,0.4]$ beschränken, so überspannt dieser Bereich den kritischen Punkt. Jedes der beiden Fahrzeuge ist auf einem Teil der verträglichen Wahrscheinlichkeiten günstiger. Legt man das Kriterium des [kleinsten schlechtesten erwarteten Verlusts](decisions.md) zugrunde, betragen die schlechtesten Kosten des offenen Fahrzeugs etwa 7.54, während das Fahrzeug mit Dach durchgehend bei 7.5 liegt; also wählt man das Fahrzeug mit Dach. Lässt sich danach bestätigen, dass $p$ höchstens 0.3 beträgt, ist das offene Fahrzeug im gesamten Intervall günstiger.

Hier werden die Kosten unter den beiden Graphen gewichtet gemittelt. Bildet man dagegen direkt den [Schnitt der beiden Graphen](graphset.md#partial-graphs), verschwinden beide Kanten zur Plattform und es bleiben nur die gemeinsamen Aufzeichnungen übrig; daraus lässt sich nicht ablesen, welche Kosten anzuwenden sind.

**Beim Lesen des Quelltexts sind drei Punkte zu prüfen.** [Wie die Konjunktion akkumuliert](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals), [wie Vektoren multipliziert und invertiert werden](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors), [wie BetP die leere Menge behandelt](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation). Wer Implementierungen anderer Arbeiten nachvollziehen will, kann bei den [Originalarbeiten und Reproduktionsexperimenten](../../development/validation.md) weiterlesen.

## Verwandte Ressourcen {#resources}

[BFTA 2025 Vorlesung 2 · Messung der Uneinigkeit](https://www.bfasociety.org/BFTA2025/index.html#programme) bietet öffentliche Vorlesungsunterlagen. Zählen Sie den von der Plattform weitergeleiteten Bericht einmal und dann zweimal. Vergleichen Sie die Masse der leeren Menge und die Änderung der endgültigen Handlung.

## Literaturverzeichnis (References) {#references}

1. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
2. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
3. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.

[Forschungslinien entlang der Kontroversen lesen](traditions.md) · [Kapitel-für-Kapitel-Leitfaden der klassischen Anthologie](classics.md) · [Lernpfad](index.md)
