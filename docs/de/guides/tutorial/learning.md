# 10　Nachbarn, Prototypen und Clustering

!!! abstract "Kernpunkte dieses Kapitels"
    - **Problem**: Die Masstabelle liegt nicht im Voraus vor, sondern wird aus der Beziehung zwischen Abfragepunkt und Stichproben berechnet; Etiketten können vollständig oder gar nicht vorhanden sein.
    - **Wegweiser**: Je weiter ein Stichprobenpunkt vom Abfragepunkt entfernt liegt, wie viel Stützung kann er noch liefern? Wie lässt sich die Stützung eines Nachbarn in einen Anteil für seine Klasse und einen Anteil für die Gesamtmenge aufteilen? Ohne Etiketten: In welche Art von Mengen lassen sich die Stichproben noch gruppieren?
    - **Vorgehen**: Ein einzelner Nachbar gibt nur einen Teil seiner Stützung an seine eigene Klasse und überlässt den Rest der Gesamtmenge; werden die Repräsentanten durch trainierbare Prototypen ersetzt, können die Parameter durch Training aus den Stichproben gelernt werden; ohne Etiketten ist die Ausgabe eine mengenwertige credale Partition.
    - **Grenzen**: Die Gaußsche Exponentialform ist eine Entwurfsentscheidung; Nachbarzahl und Distanzskala werden am Trainingssatz gewählt und sind für einen anderen Datensatz neu zu wählen.

**Aufbau dieses Kapitels**

```mermaid
mindmap
  root((Nachbarn, Prototypen und Clustering))
    10.1 Evidenz aus Nachbarn
      Eine einzelne Klasse erhält Stützung
      Der Rest bleibt bei der Gesamtmenge
      Prototypen sind trainierbar
    10.1.1 Der Abfragepunkt wählt seine Nachbarn
      Distanzabfall
      Andere Nachbarn, anderes Ergebnis
    10.2 ECM und credale Partition
      Repräsentant je Teilmenge
      Nullkosten-Terme teilen die Masse gleichmäßig
    10.3 Varianten
      8 Spalten und 4 Spalten im Vergleich
    Grenzen
      Funktionsformen und einige Parameter vorab festgelegt
```

### Rückblick auf die vorherigen Einheiten

Die Berechnungen der ersten acht Einheiten finden sämtlich auf einer Masstabelle über einem festen Rahmen statt, wobei die Masse auf mehrere Kandidatenmengen (Fokalelemente) verteilt wird. Einheit 1 addiert die Massen der vollständig in Ereignis $A$ liegenden Fokalelemente zur unteren Schranke $\operatorname{Bel}(A)$ und die Massen der $A$ schneidenden Fokalelemente zur oberen Schranke $\operatorname{Pl}(A)$; die Aufzeichnung einer einzelnen Station liefert 0.42 und 0.82. Einheit 4 schneidet zwei Tabellen paarweise, schreibt die Masse mit leerem Schnitt als $K$ und teilt die nichtleeren Terme durch $1-K$. Einheit 6 verteilt die Masse jedes nichtleeren Fokalelements gleichmäßig auf jeden darin enthaltenen einzelnen Ausgang (Atom), normalisiert dann über die nichtleere Gesamtmasse und presst so die ganze Tabelle in eine Entscheidungswahrscheinlichkeit je Atom zusammen (in diesem Beispiel beträgt die Entscheidungswahrscheinlichkeit für Regen $0.42+0.40/2=0.62$). Die Tabelle selbst wird durch Berichte, Regeln oder die Konstruktion aus Einheit 7 geliefert; Einheit 9 schreibt dann jede Beziehung als zulässige Zeilen, verbindet sie über gemeinsame Variablen, eliminiert Variablen und erhält $m(\{慢\})=0.8$ und $m(\{快,慢\})=0.2$.

All diese Methoden setzen zunächst eine Aufzeichnung darüber voraus, auf welche Kandidatenmengen Masse fällt; der Abstand zwischen Stichproben und Abfragepunkt spielt darin keine Rolle. Stehen nur Stichproben zur Verfügung, muss man zuerst aus der Distanz entscheiden, wie viel Stützung jeder Nachbar liefert, und den Rest bei der Gesamtmenge belassen, bevor eine Tabelle entsteht; ohne Etiketten lässt sich nicht einmal die Zugehörigkeit $u_{ik}$ jeder Klasse aufschreiben, geschweige denn „welchen Clustern dieser Punkt angehört“ als Ganzes zum Gegenstand der Massenzuweisung machen.

### Bisherige Einschränkungen

- **Die Tabelle muss vorab vorliegen**: Die ersten acht Einheiten schreiben die Masse zunächst in eine Tabelle, die durch Berichte, Regeln oder die Konstruktion aus Einheit 7 geliefert wird (7.3, 7.4); Einheit 9 schreibt eine Relationstabelle, die nur die beteiligten Variablen deklariert, die Operationen nehmen aber weiterhin eine Tabelle als Eingabe.
- **Die Normalisierung verliert zweierlei**: Punktwahrscheinlichkeiten normalisieren die Ähnlichkeiten der Nachbarn auf 1; weder wie stark die Stützung ist noch wie viel Stützung unbestimmt bleibt, ist daraus abzulesen.
- **Zwei Situationen liefern dieselben Zahlen**: Liegen Stichproben bei 0 und 2 mit den Etiketten 甲 und 乙, so liefert der Abfragepunkt 1 von jeder Seite 0.5; nach der Normalisierung sind es je 0.5 — dasselbe Ergebnis wie bei einer hälftigen Aufteilung auf zwei Klassen bei völliger Unkenntnis.
- **Das Ausmaß der Festlegung gibt der Mensch vor**: Werden Distanzabfall, maximale Stützung, Lage der Repräsentanten und Zugehörigkeiten sämtlich von Hand vorgegeben, ist die Formel nur eine von Hand abgestimmte empirische Formel.
- **Ohne Etiketten fehlt eine Ebene**: Die Prototypenebene muss für jede Klasse $u_{ik}$ schreiben, was ohne Etiketten nicht möglich ist; die Ebene „welchen Clustern dieser Punkt angehört“ war zuvor nicht konstruiert.

### Einsichten dieses Kapitels

- **Die Stützung bleibt bei der Gesamtmenge**: Die Prototypenebene berechnet $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$; eine einzelne Klasse erhält $s_i u_{ik}$, das Übrige $1-s_i$ wird der Gesamtmenge zugeordnet.
- **Schnitt im Mittelpunkt**: Im Mittelpunkt stützt jeder Prototyp zur Hälfte; paarweises Schneiden ergibt je 0.25 für die leere Menge, 甲, 乙 und die Gesamtmenge; nach Ausschluss der leeren Menge sind die drei Terme je $0.25/0.75=1/3$.
- **Die Normalisierung entfernt die leere Menge**: Was diese Normalisierung entfernt, sind die 0.25 der leeren Menge; erst die Normalisierung der Punktwahrscheinlichkeiten verteilt den Term der Gesamtmenge auf die einzelnen Klassen.
- **Trainierbare Parameter**: $\alpha_i$, $\gamma_i$, $v_i$ und $u_{ik}$ können alle als Modellparameter durch Training aus Stichproben gelernt werden; diese Seite zeigt nur die Vorwärtsberechnung bei gegebenen Parametern. An Position 12 betragen die Stützungen der beiden Prototypen $2^{-144}$ und $2^{-100}$, die Masse der Gesamtmenge ist auf vier Nachkommastellen 1.
- **Ohne Etiketten**: ECM gibt jeder nichtleeren Teilmenge $A$ einen Repräsentanten $\bar v_A$; im Mittelpunkt fällt der Repräsentant des zusammengesetzten Clusters genau auf 1, die Kosten sind null, und die gesamte Masse geht an $\{甲,乙\}$.

!!! important "Kernformel"
    $$s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$$

### Grenzen und Kosten

- **Die Form ist eine Entwurfsentscheidung**: Das Gaußsche Exponential ist eine Entwurfsentscheidung; Distanzskala und Nachbarzahl werden am Trainingssatz gewählt. Verschiebt man in 10.1.1 den Abfragepunkt auf 4, wechseln die Nachbarn zu 5 und 2, und die Masse der Klasse 乙 beträgt 0.53125 (auf vier Stellen 0.5312).
- **Drei weitere Festlegungen**: $\alpha$, $\beta$ und $\delta$ des ECM werden vorab festgelegt; $\beta>1$ steuert die Streuung der Masse, $\delta$ bestimmt die Größenordnung der Ausreißerkosten.
- **Gleichverteilung ist eine Konvention**: Die gleichmäßige Aufteilung der Masse auf Terme mit Kosten null ist eine algorithmische Konvention; Spaltenzahl und Spaltenreihenfolge der Ausgabe unterscheiden sich zwischen den beiden Abschnitten, daher ist vor dem Vergleich die Klassenzahl zu prüfen.
- **Bekannte Etiketten sind nötig**: Die Prototypenebene benötigt zuerst bekannte Etiketten, um $u_{ik}$ schreiben zu können; ohne Etiketten verwendet man ECM (10.2).

!!! warning "Leicht in die Irre zu führen"
    Punktwahrscheinlichkeiten normalisieren die Ähnlichkeiten der Nachbarn auf 1; die Stützung von je 0.5 auf beiden Seiten des Mittelpunkts liefert dieselben Zahlen wie völlige Unkenntnis. Beim Ausschluss der leeren Menge wird deren 0.25 entfernt.

## 10.1　Evidenz aus Nachbarn {#_1}

Punktwahrscheinlichkeiten falten zunächst die Distanz zu einer Zahl zusammen und normalisieren sie dann auf 1; Stärke der Stützung und verbleibende Unkenntnis gehen in diesem Schritt verloren. Um sie zu bewahren, muss jeder Nachbar nur einen Teil seiner Stützung liefern und der Rest der Gesamtmenge zugeordnet werden. Denœux gab 1995 eine Methode der Nächste-Nachbar-Klassifikation an. Jeder ausgewählte Nachbar mit Etikett liefert beschränkte Stützung für seine eigene Klasse; je weiter er vom Abfragepunkt entfernt ist, desto schwächer ist die Stützung meist. Die verbleibende Masse bleibt bei der Gesamtmenge. Kombiniert man mehrere solcher Stützungen, wird sichtbar, wie viel Klassenevidenz und wie viel bewahrte Unkenntnis vorhanden ist; hier wird jeder Nachbar (oder Prototyp) als unabhängige Quelle behandelt und nach der Konjunktionsregel aus Einheit 4 kombiniert; bei gemeinsamen Trainingsaufzeichnungen oder Merkmalsextraktoren ist die Abhängigkeit gesondert zu behandeln. Werden die Nachbarn durch trainierbare Repräsentanten ersetzt, so können Prototypenposition, Zuverlässigkeit und Zugehörigkeit zu den Klassen zu Modellparametern werden. [Originalarbeit zu nächsten Nachbarn](https://doi.org/10.1109/21.376493) · [Prototypennetz](https://doi.org/10.1109/3468.833094)

Es bezeichne $x$ die Eingabemerkmale, $v_i$ die Prototypenposition, $\alpha_i\in[0,1]$ die maximale Stützung und $\gamma_i\ge0$ die Stärke des Distanzabfalls. Die Prototypenebene von DSTZ berechnet

$$
s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2).
$$

$u_{ik}$ bezeichne die Zugehörigkeit von Prototyp $i$ zu Klasse $k$, wobei die Werte über alle Klassen 1 summieren. Eine einzelne Klasse erhält $s_i u_{ik}$, die Gesamtmenge erhält $1-s_i$. Die maximale Stützung wird auf beiden Seiten auf 1 gesetzt, die Abfallstärke auf $\ln 2$. Der Mittelpunkt hat von beiden Seiten den Abstand 1, daher gibt jeder Prototyp seiner eigenen Klasse die Hälfte seiner Masse.

[![Die beiden Stützungskurven der Prototypen treffen sich bei Position 1 mit je 0.5 Stützung.](../../assets/prototypes.png){ .lesson-figure }](../../assets/prototypes.png)

```pycon
>>> from math import log
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.enn import prototype_masses
>>> centers = [[0], [2]]
>>> labels = [[1, 0], [0, 1]]
>>> out = prototype_masses([[1], [12]], centers, labels, [1, 1], [log(2), log(2)])
>>> out.round(4).tolist()
[[0.3333, 0.3333, 0.3333], [0.0, 0.0, 1.0]]
>>> left, right, both = Element({"甲"}), Element({"乙"}), Element({"甲", "乙"})
>>> a = Evidence({left: 0.5, both: 0.5})
>>> b = Evidence({right: 0.5, both: 0.5})
>>> merged = ds_rule(a, b)
>>> [round(merged[key], 4) for key in (left, right, both)]
[0.3333, 0.3333, 0.3333]

```

Die drei Ausgabespalten stehen der Reihe nach für 甲, 乙 und die Gesamtmenge. Im Mittelpunkt hat jede der beiden Evidenzen zwei Fokalelemente mit Masse 0.5. Paarweises Schneiden liefert die leere Menge, 甲, 乙 und die Gesamtmenge mit je Masse 0.25. Nach Ausschluss der leeren Menge beträgt die Masse jedes Terms $0.25/0.75=1/3$. An Position 12 betragen die Stützungen der beiden Prototypen $2^{-144}$ bzw. $2^{-100}$, die Masse der Gesamtmenge ist auf vier Nachkommastellen 1. Die Prototypen sind hier vorgegeben; zur Reproduktion eines Experiments zur Nächste-Nachbar-Klassifikation müssten zusätzlich Nachbarn aus dem Trainingssatz ausgewählt, die Distanzskala geschätzt und die Nachbarzahl festgelegt werden.

### 10.1.1　Der Abfragepunkt wählt seine Nachbarn selbst {#knn}

Der dritte Trainingspunkt liege bei 5 mit Etikett 乙. Liegt der Abfragepunkt bei 1, sind die beiden nächsten Trainingspunkte weiterhin 0 und 2. Verschiebt man ihn nach rechts auf 4, wechseln die Nachbarn zu 5 und 2. Mit dem bisherigen Distanzabfall werden jedes Mal nur die beiden ausgewählten einfachen Stützungen kombiniert.

```pycon
>>> samples = [(0, left), (2, right), (5, right)]
>>> for query in (1, 4):
...     neighbors = sorted(samples, key=lambda row: abs(row[0] - query))[:2]
...     result = Evidence({both: 1.0})
...     for position, label in neighbors:
...         support = 2.0 ** (-(position - query)**2)
...         result = ds_rule(result, Evidence({label: support, both: 1 - support}))
...     print([row[0] for row in neighbors], round(result[right], 4))
[0, 2] 0.3333
[5, 2] 0.5312

```

Beim Abfragepunkt 4 haben die beiden Nachbarn der Klasse 乙 die Abstände 1 und 2, ihre Stützungen betragen $2^{-1}=0.5$ und $2^{-4}=1/16$. Die beiden stehen nicht im Konflikt; die Masse der Gesamtmenge ist $(1-0.5)(1-1/16)=0.46875$, folglich beträgt die Masse von 乙 0.53125. Eine Mehrheitsabstimmung hält nur fest, dass beide Stimmen zu 乙 gehören; der Distanzabfall spiegelt zusätzlich wider, wie nah oder fern die beiden Nachbarn vom Abfragepunkt liegen. [Kapitel 29 der Anthologie](https://doi.org/10.1007/978-3-540-44792-4_29)

## 10.2　Mengen von Clustern als Kandidaten {#_2}

Die Prototypen des vorigen Abschnitts benötigen zuerst ein bekanntes Etikett, um $u_{ik}$ schreiben zu können; ohne Etiketten ist dieser Schritt nicht ausführbar, und man kann nur „welchen Clustern dieser Punkt angehört“ als Ganzes als unbestimmte Menge behandeln. Das evidential c-means (ECM) von Masson und Denœux weist jedem Sample Masse auf Teilmengen von Clustern zu; zusammen heißt dies **credale Partition** (credal partition). Der Repräsentant $\bar v_A$ jeder nichtleeren Teilmenge $A$ ist der Mittelwert der Clusterzentren darin. Mit $\alpha$ werden zu große Mengen bestraft, $\beta>1$ steuert die Streuung der Masse, und $\delta$ ist die Distanz, die den Ausreißerkosten entspricht. Für ein Sample lautet sein Beitrag in der Zielfunktion

$$
J_x=\sum_{A\ne\varnothing}|A|^\alpha m_x(A)^\beta\lVert x-\bar v_A\rVert^2
+\delta^2 m_x(\varnothing)^\beta.
$$

ECM aktualisiert abwechselnd die Sample-Massen und die Clusterzentren. Bei festen Zentren sind die Massen jedes Samples auf allen Teilmengen der vollen Potenzmenge (einschließlich der leeren Menge) nichtnegativ und summieren zu 1; die Masse der leeren Menge gibt den Grad der Ausreißerhaftigkeit an. Sind alle Kostenkoeffizienten $c_A$ positiv, so verlangt die Minimierung von $\sum_A c_A m_x(A)^\beta$, dass $c_A m_x(A)^{\beta-1}$ für alle $A$ gleich ist; die Masse ist daher proportional zu $c_A^{-1/(\beta-1)}$. Gibt es Terme mit Kosten null, so teilt das Programm die Masse gleichmäßig auf diese Terme auf.

Man nehme die Samples 0, 1, 2 mit Anfangszentren bei 0 und 2. Die Standardparameter lauten $\alpha=1,\beta=2,\delta=10$. Für den Mittelpunkt 1 ergeben sich in der Reihenfolge leere Menge, 甲, 乙, 甲乙 die vier Kostenkoeffizienten 100, 1, 1, 0; das Zentrum des zusammengesetzten Clusters ist $(0+2)/2=1$, sein Kostenkoeffizient $|A|^\alpha\lVert x-\bar v_A\rVert^2=2\times0=0$, und nur bei ihm sind die Kosten null.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> result = evidential_cmeans([[0], [1], [2]], centers)
>>> result.converged, result.masses[1].tolist()
(True, [0.0, 0.0, 0.0, 1.0])
>>> from_mass_vector(result.masses[1], ["甲", "乙"])[both]
1.0

```

Am selben Mittelpunkt behält die Prototypenebene ein Drittel der Masse auf der Gesamtmenge, während ECM die Masse 1 an $\{甲,乙\}$ vergibt; bei zwei Clustern fällt sie zugleich mit der Gesamtmenge des Rahmens zusammen. Die Prototypenebene kombiniert die Stützungen zweier etikettierter Repräsentanten, während ECM die Abstände der Repräsentanten jeder Teilmenge zum Sample vergleicht. Die leere Menge des ECM trägt außerdem die Ausreißerkosten; dies hat eine andere Ursache als der leere Schnitt zweier Sensoren. [Originalarbeit zu ECM](https://doi.org/10.1016/j.patcog.2007.08.014)

## 10.3　Variante: ein entfernter Cluster kommt hinzu {#_3}

Die beiden vorigen Abschnitte ordnen ihre Ausgabespalten jeweils nach dem Bezugsrahmen; die Prototypenebene listet nur die Einzelklassen und die Gesamtmenge, ECM listet die leere Menge und alle nichtleeren Teilmengen. Vergleicht man dieselben Daten zwischen beiden Ausgaben, stimmen Spaltenzahl und Spaltenreihenfolge nicht überein. Liegt ein dritter Cluster 丙 weit vom Mittelpunkt entfernt, kann das Modell dann Masse nur der Menge aus 甲 und 乙 zuweisen?

**Lösung.** Bei drei Clustern hat das Voll-Potenzmengen-ECM 8 Spalten und kann die Masse dennoch gezielt {甲,乙} zuweisen und 丙 ausschließen. Die Prototypenebene gibt dann nur 4 Spalten aus, deren letzte zugleich 甲, 乙 und 丙 enthält. Diese 4 Spalten stehen der Reihe nach für 甲, 乙, 丙 und die Gesamtmenge. Der Potenzmengenvektor eines binären Rahmens hat ebenfalls 4 Spalten, seine erste Spalte ist jedoch die leere Menge. Vor dem Auslesen sind Klassenzahl und Spaltenreihenfolge zu prüfen.

Über die [Verwendung der Prototypenebene](../functions/enn.md#usage-dstz.enn.prototype_masses) gelangt man zum API-Quelltext von [prototype_masses](../../api/enn.md#dstz.enn.prototype_masses) und kann die beiden internen Variablen `single` und `whole` ansehen. Im API-Quelltext von [evidential_cmeans](../../api/clustering.md#dstz.clustering.evidential_cmeans) sind dann die Teilmengenkosten und der Zweig bei Distanz null zu prüfen. Wer nur paarweise Abstände zur Verfügung hat, kann sich über [EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) und [NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) über eine andere Konstruktion informieren.

Das Training kann Parameter wie maximale Stützung, Abfall, Prototypenposition und Zugehörigkeiten festlegen; die Gaußsche Exponentialform und die ECM-Kostenfunktion sind Entwurfsentscheidungen, und Distanzskala, Nachbarzahl sowie $\alpha$, $\beta$, $\delta$ des ECM sind je nach Datensatz neu zu wählen. Hinter jedem Parameter der Prototypenebene steht eine benennbare Größe; die Eingaben des nächsten Kapitels stammen dagegen aus einem Netz, und ob die dort ausgegebenen Zahlen als Evidenz taugen und wie weit sie stützen, verlangt eigene Prüfverfahren.

## 10.4　Verwandte Ressourcen {#resources}

[BFTA 2025 Vorlesung 11 · Evidentielles maschinelles Lernen](https://www.bfasociety.org/BFTA2025/index.html#programme) bietet öffentliche Vorlesungsunterlagen. Vergleichen Sie das Verfahren der nächsten Nachbarn mit dem Prototypenverfahren und finden Sie heraus, welche Masse bei wachsendem Abstand auf die Gesamtmenge übergeht.

## 10.5　Literaturverzeichnis (References) {#references}

1. T. Denœux (1995). [A k-nearest neighbor classification rule based on Dempster-Shafer theory](https://doi.org/10.1109/21.376493). *IEEE Transactions on Systems, Man, and Cybernetics*, 25(5), 804–813.
2. T. Denœux (2000). [A neural network classifier based on Dempster-Shafer theory](https://doi.org/10.1109/3468.833094). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 30(2), 131–150.
3. Thierry Denœux (2008). [A k-Nearest Neighbor Classification Rule Based on Dempster-Shafer Theory](https://doi.org/10.1007/978-3-540-44792-4_29). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 737–760.
4. Marie-Hélène Masson, T. Denœux (2008). [ECM: An evidential version of the fuzzy c-means algorithm](https://doi.org/10.1016/j.patcog.2007.08.014). *Pattern Recognition*, 41(4), 1384–1397.
5. T. Denœux, M.-H. Masson (2004). [EVCLUS: Evidential Clustering of Proximity Data](https://doi.org/10.1109/TSMCB.2002.806496). *IEEE Transactions on Systems, Man and Cybernetics, Part B (Cybernetics)*, 34(1), 95–109.
6. Thierry Denœux (2021). [NN-EVCLUS: Neural network-based evidential clustering](https://doi.org/10.1016/j.ins.2021.05.011). *Information Sciences*, 572, 297–330.
7. Zheng Tong, Philippe Xu, Thierry Denœux (2021). [An evidential classifier based on Dempster-Shafer theory and deep learning](https://arxiv.org/abs/2103.13549). *arXiv*, 2103.13549.

[Nächste Einheit　Evidentielles Deep Learning](deep.md) · [Lernpfad](index.md)
