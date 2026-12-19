# Maximum-Entropie-Verteilungen konstruieren

[`dstz.math.stat.distribution` API](../../../../api/math/stat/distribution.md)

## Eine Maximum-Entropie-Referenz mit eigenen Ereignisregeln konstruieren {#usage-dstz.math.stat.distribution.max_entropy_distribution}

[`max_entropy_distribution` · Prinzip und Parameter ansehen](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution)

Wählen Sie zuerst den Atomraum und entscheiden Sie dann, ob Ereignisse die Reihenfolge unterscheiden. Das Beispiel erzeugt mit der Potenzmenge zwei Einzelklassen und eine Kombination, also drei Kandidatenereignisse.
Die beiden Einzelklassen haben je einen inneren Zustand, die Kombination drei; daher betragen die Massen der Reihe nach 0.2, 0.2 und 0.6.
Wenn Sie nur den Zählbereich der inneren Zustände einschränken möchten, können Sie eine Filterfunktion übergeben; die Kandidatenereignisse bleiben erhalten.

```pycon
>>> from dstz.element.combination import powerset, simple_space
>>> from dstz.math.stat.distribution import max_entropy_distribution
>>> len(max_entropy_distribution(2, simple_space, powerset))
3
>>> ev = max_entropy_distribution(2, simple_space, powerset)
>>> sorted(round(mass, 2) for mass in ev.values())
[0.2, 0.2, 0.6]

```

## Die Obergrenze der Deng-Entropie für kleine Identifikationsrahmen berechnen {#usage-dstz.math.stat.distribution.max_deng_entropy_distribution}

[`max_deng_entropy_distribution` · Prinzip und Parameter ansehen](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution)

Um zu beurteilen, wie weit die Deng-Entropie einer Verteilung von der Obergrenze entfernt ist, konstruieren Sie zuerst mit derselben Atomzahl eine Referenz und berechnen dann mit deng_entropy die Entropie der Referenz.
Bei zwei Atomen enthält die Gesamtmenge drei nichtleere Teilmengen und erhält daher Masse 0.6; die beiden Einzelklassen teilen sich die restlichen 0.4.
Bei null Atomen wird eine leere Abbildung zurückgegeben; vergleichen Sie erst, wenn Sie geprüft haben, dass der Rahmen wählbare Klassen enthält.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution
>>> round(max_deng_entropy_distribution(2)[Element({'A', 'B'})], 2)
0.6
>>> len(max_deng_entropy_distribution(0))
0

```

## Eine Maximum-Entropie-Referenz für geordnete Ereignisse aufstellen {#usage-dstz.math.stat.distribution.max_rps_entropy_distribution}

[`max_rps_entropy_distribution` · Prinzip und Parameter ansehen](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution)

Für den Vergleich der Permutationsentropie von Rangfolgeergebnissen erzeugen Sie eine Referenzverteilung nach der Zahl der sortierbaren Atome.
Im Beispiel entfallen auf A vor B und B vor A je 0.4, die beiden Einzelelement-Permutationen auf je 0.1.
Behalten Sie die Reihenfolge im Tupel, bevor Sie die Permutationsentropie berechnen; die Umwandlung in eine Menge würde umgekehrte Reihenfolgen zusammenführen.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_rps_entropy_distribution
>>> max_rps_entropy_distribution(2)[Element(('A', 'B'))]
0.4
>>> sorted(round(mass, 2) for mass in max_rps_entropy_distribution(2).values())
[0.1, 0.1, 0.4, 0.4]

```
