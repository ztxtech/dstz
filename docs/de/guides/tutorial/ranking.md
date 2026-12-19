# 21　Permutationskodierung und Rangentscheidungen

!!! abstract "Kernpunkte dieses Kapitels"
    - **Frage**: Die Besuchsreihenfolge dreier Stationen ist B → C → A, während der Rahmen fest als A, B, C vorgegeben ist. Wie lassen sich Reihenfolge und Mitglieder gemeinsam kodieren und das Löschen einer Station sowie die Wiederherstellung unterstützen, und auf welchen Eingaben sind die Vereinigung von Reihenfolgekonflikten und die Rangbildung durchzuführen?
    - **Wegweiser**: Können unter festem Rahmen das Auftreten jeder Station und die Direktverbindung von Station zu Station je eine Zelle belegen? Nach dem Löschen einer Station: Wo werden die neuen Nachbarschaftsbeziehungen abgelesen? Wie lassen sich zwei Berichte mit verschiedener Reihenfolge vergleichen?
    - **Vorgehen**: Der Pfad wird in Rahmenreihenfolge als Adjazenzmatrix geschrieben; Einsen auf der Diagonalen halten aufgetretene Stationen fest, die übrigen Einsen Direktkanten; die Dekodierung liest die Permutation entlang eindeutiger Nachfolger ab.
    - **Grenzen**: Die Matrix belegt stets $n^2$ Zellen, bei drei Stationen 9; ein Wechsel des Rahmens wechselt die Basis; nur gerichtete Pfade ohne Wiederholung werden akzeptiert.

**Aufbau dieses Kapitels**

```mermaid
mindmap
  root((Permutationskodierung und Rangentscheidungen))
    21.1 Zuerst Koordinaten festlegen, dann Nachbarschaft eintragen
      Rahmen legt Zeilen und Spalten fest
      Diagonale und Nichtdiagonale getrennt
    21.2 Eine Station löschen
      Zuerst dekodieren, dann neu kodieren
      Nachbarschaft wird neu bestimmt
    21.3 Berichte mit verschiedener Reihenfolge
      Links- und Rechtsschnitt
    21.4 Von Punktwerten zum Rang
      Stichprobenmittel und Standardfehler
      Zuverlässigkeit und Linksschnitt
    Grenzen
      Speicher wächst mit dem Quadrat der Stationszahl
      Die Matrix kann Knotenzustände nicht erfassen
```

### Rückblick auf das Vorherige

Einheit 13 ersetzt die Fokalelemente durch Permutationen und gerichtete Graphen: Permutationen der Länge $k$ ohne Wiederholung im Inneren gibt es $n!/(n-k)!$; bei der Vereinigung zweier Permutationen behält der Linksschnitt die Reihenfolge der ersten Aufzeichnung und der Rechtsschnitt die der zweiten, zum Beispiel ergibt der Linksschnitt von (A,B,C) und (C,A) den Wert (A,C), der Rechtsschnitt (C,A). Einheit 20 weist jedem Mengenfokalelement einen festen Binärindex zu, wobei A das niedrigste Bit belegt, und speichert in dieser Reihenfolge die leere Menge, A, B und AB; für jede Abfragemenge $S$ werden die Massen der Fokalelemente, die $S$ in einer ungeraden Zahl von Atomen überlappen, mit negativem Vorzeichen und die mit geradzahliger Überlappung mit positivem Vorzeichen addiert, woraus $W(S)=\sum_X(-1)^{|S\cap X|}m(X)$ folgt; zum Beispiel hat der Massenvektor [0.0, 0.3, 0.2, 0.5] das Spektrum [1.0, −0.6, −0.4, 0.0].

Den Permutationsfokalelementen und den Mengenindizes aus Einheit 20 fehlt jeweils ein Block fester Koordinatenbreite: Permutationsfokalelemente können unterschiedliche Längen haben, sodass die zweiseitige AB und die dreiseitige BCA nicht in dieselbe Tabelle fester Breite passen; Mengenindizes sind zwar fest, erkennen aber nur Mitglieder, sodass B → C → A und C → B → A beide zu {A,B,C} zusammenfallen und die Reihenfolge keinen Platz hat. Schreibt man die aufgetretenen Stationen und die Direktbeziehungen zwischen Stationen gemeinsam in eine Tabelle, deren Zeilen und Spalten durch den Rahmen festgelegt sind, lassen sich Reihenfolge wiederherstellen und Stationen löschen; die Vereinigung von Reihenfolgekonflikten und die Rangbildung aus Punktwerten werden zu berechenbaren Abläufen zusammengefasst, die zuvor nicht definiert waren.

### Bisherige Einschränkungen

- **Permutationsmengen fehlt ein Index fester Breite**: Einheit 13 ersetzt die Fokalelemente durch Permutationen, sodass AB und BA getrennt werden können, doch Permutationen können unterschiedliche Längen haben (etwa AB und BCA), und es fehlt ein gemeinsamer Index fester Breite, der den Positionen durch den Rahmen Plätze zuweist.
- **Spektren erkennen nur Mengen**: Einheit 20 weist jedem Fokalelement einen Binärindex zu, sodass {A,B,C} eine Zelle belegt; die Reihenfolge hat keinen Platz.
- **Reihenfolge geht verloren**: B → C → A und C → B → A fallen beide zu {A,B,C} zusammen, der Konflikt ist 0, und die beiden stimmen überein.
- **Keine Frage der Genauigkeit**: Die Darstellung enthält keinen Platz zur Speicherung von „B kommt vor C“, sodass diese bekannte Bedingung nicht genutzt werden kann.
- **Grenzen vorhandener Kodierungen**: Cheng et al. weisen darauf hin, dass Kodierungen, die Elemente Position für Position erfassen (etwa eine Permutation als Liste der Elemente an jeder Position), keine lokale Strukturbeziehung zwischen aufeinanderfolgenden Elementen enthalten.

### Einsichten dieses Kapitels

- **Zwei Informationsarten getrennt**: Zeilen und Spalten sind durch die Rahmenreihenfolge festgelegt; diagonale Einsen halten nur fest, dass die Station an dieser Position aufgetreten ist, die übrigen Einsen nur Direktbeziehungen.
- **Die Größe folgt aus den Koordinaten**: Die $n \times n$ Koordinaten bringen ihre Größe selbst mit; Pfade der Länge 2 und 3 teilen dieselbe Tabelle, ohne Platz nach Länge zu vergeben.
- **Wiederherstellung über eindeutige Nachfolger**: Die Diagonale liefert die aktiven Knoten; ein nichtleerer Pfad hat genau einen Startknoten mit Eingangsgrad 0, und entlang eindeutiger Nachfolger wird die Permutation abgelesen.
- **Diagonale und Nichtdiagonale zählen**: Ein Pfad der Länge $k$ belegt $k$ diagonale Einsen und $k-1$ Direkteinsen, bei drei Stationen 3 und 2.
- **Nach dem Löschen einer Station ist Neukodierung möglich**: `restrict_adjacency` in 21.2 dekodiert, löscht die Station und kodiert neu; die Vereinigung und Randrechnung in 21.3 und 21.4 arbeiten ebenfalls auf Permutationstupeln und Punktwerten.

!!! important "Kernaussage"
    Diagonale und Nichtdiagonale speichern zwei Arten von Information; die Dekodierung liest die Permutation entlang eindeutiger Nachfolger ab; die Größe ergibt sich aus den $n \times n$ Koordinaten selbst.

### Grenzen und Kosten

- **Der Rahmen muss gespeichert werden**: Die Rahmenreihenfolge ist Teil der Koordinaten; dieselbe Matrix wird unter BAC zu A → C → B; vor einem Wechsel des Rahmens ist auszurichten.
- **Speicher wächst quadratisch**: Die Matrix belegt stets $n^2$ Zellen; bei drei Stationen halten 4 der 9 Zellen „keine Direktkante“ fest, und die Spärlichkeit bleibt ungenutzt.
- **Pfadbeschränkungen**: Nur gerichtete Pfade ohne Wiederholung werden akzeptiert; Aufzeichnungen, in denen eine Station zweimal vorkommt oder die Route sich verzweigt, können nicht als nichtleere Permutation an Operationen teilnehmen.
- **Das Löschen einer Station erhält keine Direktkanten**: Im Beispiel von 21.2 sind BA in der reduzierten Matrix benachbart, im Kantensatz des ursprünglichen Graphen aber keine Direktkante.
- **Urteile und Zyklen liegen außerhalb der Kodierung**: Die Matrix kann den Zustand einer Station nicht erfassen; eine Adjazenzmatrix mit Zyklen, Verzweigungen oder wiederholten Knoten lässt sich nicht zu einer nichtleeren Permutation dekodieren; in Einheit 22 behandelt `ranking_pattern` Rückwärtskanten und Zyklen bei der Rangbildung von Graphenmustern; Knotenzustände sowie Gleichstände oder partielle Ordnungen, die eine einzelne lineare Permutation nicht ausdrücken kann, bleiben Einheit 22 überlassen; Permutationskoordinaten stellen nur lineare Pfade ohne Wiederholung dar.

!!! warning "Leicht in die Irre zu führen"
    Dieselbe Matrix wird unter dem Rahmen BAC zu A → C → B; die Matrix muss zusammen mit dem Rahmen gespeichert werden, und vor einem Vergleich über Rahmen hinweg sind die Rahmen auszurichten.

## 21.1　Zuerst Koordinaten festlegen, dann Nachbarschaft eintragen {#adjacency}

Eine Menge kennt keine Zeilen und Spalten; damit B → C → A in ein Array fester Größe gelangt, muss zuerst jeder Station eine Zeilen- und Spaltenposition zugewiesen werden. Zeilen und Spalten sind nach dem Rahmen `ABC` geordnet. Eine 1 auf der Diagonalen bedeutet, dass die Station aufgetreten ist. Eine 1 an einer anderen Stelle bedeutet den direkten Übergang von der Station der Zeile zur Station der Spalte. Auf B folgt C, also wird in Zeile 2, Spalte 3 eine 1 eingetragen. Auf C folgt A, also wird in Zeile 3, Spalte 1 eine 1 eingetragen.

[![Die Route B nach C nach A besitzt zwei Nichtdiagonaleinträge in Zeile B Spalte C und Zeile C Spalte A.](../../assets/adjacency.png){ .lesson-figure }](../../assets/adjacency.png)

```pycon
>>> import dstz
>>> frame = ('A', 'B', 'C')
>>> matrix = dstz.encode_adjacency('BCA', frame)
>>> matrix.tolist()
[[1.0, 0.0, 0.0], [0.0, 1.0, 1.0], [1.0, 0.0, 1.0]]
>>> event = dstz.decode_adjacency(matrix, frame)
>>> isinstance(event, dstz.Element), event.value
(True, ('B', 'C', 'A'))
>>> ''.join(event.value)
'BCA'
>>> dstz.decode_adjacency(matrix, 'BAC').value
('A', 'C', 'B')

```

Bei der Dekodierung werden zuerst aus der Diagonalen die aufgetretenen Stationen bestimmt, dann wird die Diagonale ignoriert und nach einer Station ohne eingehende Kante gesucht. In diesem Beispiel hat nur B keine eingehende Kante; entlang eindeutiger Nachfolger erhält man nacheinander C und A. Eine nichtleere Permutation verlangt, dass alle aufgetretenen Stationen einen gerichteten Pfad ohne Wiederholung bilden. Ändert man den Rahmen zu `BAC`, stehen die Positionen 2, 3 und 1 für A, C und B; dieselbe Matrix dekodiert daher zu A → C → B. Beim Speichern der Matrix ist auch die Rahmenreihenfolge zu speichern.

`event` kann direkt als Schlüssel von `Evidence` verwendet werden; `.value` liefert das Permutationstupel. Enthalten Stationsnamen mehrere Zeichen, übergibt man als Eingabe eine Sequenz wie `('Nordbahnhof', 'Westbahnhof', 'Ostbahnhof')`. [Quellcode für Kodierung und Dekodierung](../../api/element/adjacency.md) · [Cheng et al., Adjazenzmatrixdarstellung](https://doi.org/10.1016/j.cja.2026.104569)

## 21.2　C löschen: Sind B und A noch benachbart? {#cb-a}

Das Löschen einer Station aus dem Rahmen beeinflusst die übrigen Bezeichnungen nicht, doch der ursprüngliche Pfad führte durch sie hindurch, sodass neu bestimmt werden muss, ob die beiden verbleibenden Stationen noch benachbart sind. Man wählt die Matrix `diag([1, 1, 0])`, um A und B in Rahmenreihenfolge zu behalten. `restrict_adjacency` dekodiert zuerst, löscht dann C aus der Permutation BCA und kodiert schließlich die Teilsequenz BA in eine Matrix derselben Ordnung wie die Eingabe um, wobei die Zeilen und Spalten für das nicht gewählte C sämtlich 0 bleiben. Das B → A in dieser neuen Matrix drückt die Reihenfolgebeziehung zwischen den erhaltenen Stationen aus. Will man wissen, ob die ursprüngliche Route eine Direktkante B → A besaß, ist der Kantensatz des ursprünglichen Graphen abzufragen.

```pycon
>>> from dstz.element.adjacency import restrict_adjacency
>>> import numpy as np
>>> reduced = restrict_adjacency(matrix, np.diag([1, 1, 0]))
>>> reduced.tolist()
[[1.0, 0.0, 0.0], [1.0, 1.0, 0.0], [0.0, 0.0, 0.0]]
>>> dstz.decode_adjacency(reduced, frame).value
('B', 'A')
>>> ('B', 'A') in dstz.Graph.from_order(event.value).edges
False

```

## 21.3　Einig über Mitglieder, uneinig über die Reihenfolge {#_1}

Unten wird auf den dekodierten Permutationstupeln vereinigt. `adjacency_rule` nimmt ebenfalls `Evidence` mit einer Verteilung über Permutationen entgegen: Zuerst wird in Adjazenzmatrizen kodiert, dann der Link- oder Rechtsschnitt gebildet, schließlich in Permutationen zurückdekodiert und die Masse zusammengefasst; liegt die Evidenz bereits als Adjazenzmatrix gespeichert vor, muss sie zuerst in Permutationstupel dekodiert werden. Bei zwei Berichten mit denselben Mitgliedern in umgekehrter Reihenfolge ist vor der Vereinigung zu entscheiden, wessen Reihenfolge gilt. Die beiden Berichte weisen AB bzw. BA die gesamte Masse zu. Der Linksschnitt ordnet die gemeinsamen Mitglieder in der linken Reihenfolge an, der Rechtsschnitt in der rechten. Die orthogonale Summe von Wang berechnet zunächst einen Positionscode für die gemeinsamen Mitglieder. Die Indizes beginnen bei 0: Der kombinierte Positionscode für A ist $\max(0,1)=1$, für B ist er $\max(1,0)=1$. Die Regel verlangt, aus jeder Positionscodegruppe ein Mitglied auszuwählen. Hier gibt es nur eine Gruppe; die Wahl von A oder B erzeugt zwei Singleton-Permutationen und teilt die Masse des Berichtspaares $1\times1$ gleichmäßig auf. [Wang, Li und Deng 2024](https://doi.org/10.1016/j.fss.2024.109034)

```pycon
>>> from dstz import Element, Evidence, rps_left_rule, rps_right_rule
>>> from dstz.evpiece import wang_orthogonal_rule, rps_marginal
>>> ab, ba = Element(('A', 'B')), Element(('B', 'A'))
>>> left, right = Evidence({ab: 1.0}), Evidence({ba: 1.0})
>>> for rule in (rps_left_rule, rps_right_rule, wang_orthogonal_rule):
...     print(sorted((''.join(k.value), p) for k, p in rule(left, right).items()))
[('AB', 1.0)]
[('BA', 1.0)]
[('A', 0.5), ('B', 0.5)]

```

Nun wird eine Menge von Berichten durch eine Massenverteilung dargestellt, wobei 70 % AB und 30 % BA anordnen. Bei der Abfrage von AB addiert `pl_sup` die Massen der Permutationen, die mit der Abfrage mindestens ein Mitglied teilen, und ergibt daher $0.7+0.3=1$. `pl_oc` verlangt zusätzlich, dass die relative Reihenfolge der gemeinsamen Mitglieder übereinstimmt; nur AB erfüllt dies, also ergibt sich 0.7.

Wie wird die Permutationsmasse auf einzelne Kandidaten verteilt? Bei einer Permutation der Länge 2 ist `orness` das Gewicht des ersten Platzes. Bei 0.5 teilen beide Plätze die Masse gleichmäßig. Bei 0.7 steht A in AB an erster und in BA an zweiter Stelle; der erhaltene Wert ist $0.7\times0.7+0.3\times0.3=0.58$. Hier stimmen Berichtsanteile und Positionsgewichte zufällig überein; Erstere stammen aus den Daten, Letztere werden vom Entscheidungsträger festgelegt.

```pycon
>>> reports = Evidence({ab: 0.7, ba: 0.3})
>>> scores = dstz.rps_measures('AB', reports)
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.7)
>>> [round(rps_marginal(reports, orness=t)[Element('A')], 2) for t in (0.5, 0.7)]
[0.5, 0.58]

```

## 21.4　Von wiederholten Bewertungen zum Rang {#scores}

Die Eingaben der vorigen Abschnitte sind bereits geordnete Permutationen; in diesem Abschnitt ist die Eingabe eine Liste von Punktwerten, sodass die Reihenfolge zuerst aus den Daten erzeugt werden muss und jeder Kandidat unterschiedlich oft bewertet wird. `sample_rankings` berechnet für jeden Kandidaten, der mindestens zweimal bewertet wurde, das Stichprobenmittel und den Standardfehler $s/\sqrt n$, wobei $s$ die Stichprobenstandardabweichung und $n$ die Zahl der Bewertungen ist. Mit dem Mittel als Zentrum und dem Standardfehler als Standardabweichung werden für jeden Kandidaten unabhängig normale Punktwerte gezogen, die Kandidaten absteigend nach Punktwert sortiert und die Masse über die Häufigkeit jeder Permutation geschätzt; bei Gleichstand bleibt die Iterationsreihenfolge des Punktwertwörterbuchs erhalten. Standardmäßig gilt `samples=1000`; verschiedene `seed`-Werte erzeugen verschiedene Stichprobenfolgen, die die Häufigkeitsschätzung bei von null verschiedenem Standardfehler ändern können; mit gegebenem `seed` ist das Ergebnis reproduzierbar. Zurückgegeben wird das Tupel `(Permutationsevidenz, Wörterbuch der Standardfehler)`. In diesem Beispiel sind die wiederholten Bewertungen völlig identisch, die Standardfehler sind null, und der erste Bewerter erhält jedes Mal AB. Der zweite Bewerter hat B nur einmal bewertet; der Standardfehler von B lässt sich nicht schätzen, daher wird nur die Singleton-Permutation A erzeugt.

```pycon
>>> from dstz.evpiece import sample_rankings, fuse_rankings
>>> one = sample_rankings({'A': [9, 9], 'B': [6, 6]}, seed=1)
>>> two = sample_rankings({'A': [8, 8], 'B': [10]}, seed=2)
>>> combined, reliability = fuse_rankings([one, two], 'AB')
>>> reliability, next(iter(combined)).value
({0: 1.0, 1: 0.75}, ('A',))

```

`fuse_rankings` gibt standardmäßig Abdeckung und Genauigkeit je die Hälfte des Gewichts: Die Abdeckung ist die Zahl gültiger Kandidaten geteilt durch die Zahl der Rahmenkandidaten, wobei ein gültiger Kandidat mindestens zweimal bewertet wurde. Zuerst wird für jede Quelle das arithmetische Mittel der Standardfehler ihrer gültigen Kandidaten gebildet und als $\bar e_i$ bezeichnet; dann werden über die Quellen $e_{\max}=\max_i\bar e_i$ und $e_{\min}=\min_i\bar e_i$ gebildet. Ist $e_{\max}=e_{\min}$, erhalten alle Quellen Genauigkeit 1; andernfalls gilt $p_i=(e_{\max}-\bar e_i)/(e_{\max}-e_{\min})$ (der niedrigste mittlere Standardfehler erhält Genauigkeit 1, der höchste 0). Beide Bewerter haben denselben mittleren Standardfehler, sodass beide Genauigkeit 1 erhalten. Der erste deckt zwei Kandidaten ab, die Zuverlässigkeit ist 1. Der zweite deckt nur einen ab, die Zuverlässigkeit beträgt $(1/2+1)/2=0.75$. Bei absteigender Zuverlässigkeit wird der Linksschnitt gebildet; AB und A haben nur das Mitglied A gemeinsam, sodass das Ergebnis A ist.

**Übung.** Man gibt dem B des zweiten Bewerters eine weitere Bewertung mit 10 hinzu. Nun lauten die beiden Rangfolgen AB und BA, die Zuverlässigkeit beträgt jeweils 1. Nach Vertauschen der Eingabereihenfolge läuft das Verfahren erneut und prüft, wie der Linksschnitt bei gleichstehender Zuverlässigkeit die Reihenfolge des zuerst eingegebenen Bewerters beibehält. [Quellcode der Punktefusion](../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

Ungelöst bleibt das Urteil selbst: Die Matrix hält fest, welche zwei Stationen verbunden sind, nicht aber, in welchem Zustand sich eine Station befindet; zwei Aufzeichnungen auf demselben Graphen können in Knoten und Kanten völlig übereinstimmen und sich doch im Urteil unterscheiden; das ist die Frage, die Einheit 22 übernimmt.

## 21.5　Verwandte Ressourcen {#resources}

Mit [Pythons `itertools.permutations`](https://docs.python.org/3/library/itertools.html#itertools.permutations) zählt man `permutations("ABC", 2)` auf. Man kodiert die sechs Ergebnisse jeweils und dekodiert sie wieder, um die Unterschiede von AB und BA in der Matrix zu prüfen.

## 21.6　Literaturverzeichnis (References) {#references}

1. Ruolan Cheng et al. (2026). [Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569). *Chinese Journal of Aeronautics*, 104569.
2. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
3. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).

[Nächste Einheit　Graphenmerkmale und Musterbegründung](patterns.md) · [Lernpfad](index.md)
