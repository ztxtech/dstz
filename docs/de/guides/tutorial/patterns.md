# 22　Graphmerkmale und Musterinferenz

!!! abstract "Kernpunkte des Kapitels"
    - **Problem**: Zwei Prüfungen haben dieselben Ecken und Kanten, aber verschiedene Urteile; enthalten Fokalelemente nur Ecken und Kanten, so fallen beide auf denselben Graphen zurück, und weder Bestätigung noch offene Unterscheidung sind ablesbar.
    - **Leitfragen**: Haben Ecken nur die Werte wahr und falsch, lässt sich da „noch nicht entschieden“ ausdrücken? Wie bringt man Urteil und Graph gemeinsam in ein Fokalelement, sodass derselbe Graph verschiedene Urteile tragen kann? Nach welcher Regel werden Eckenurteile bei der Fusion zweier Graphen zusammengeführt?
    - **Vorgehen**: Der ganze Graph ist Fokalelement, Ecken tragen dreiwertige Merkmale: $-1$ für falsch, 0 für halb wahr, $+1$ für wahr; der Graphschnitt nimmt gemeinsame Ecken und gemeinsame Kanten, die Merkmale werden nach einer aufgabengegebenen Regel zusammengeführt (etwa Minimum oder Maximum).
    - **Grenzen**: Der Kodierungsraum hat $3^n$ Zeilen, bei $n=3$ also 27 Zeilen; zur Berechnung der maximalen Deng-Entropie werden die 8 Zeilen mit nur $\pm1$ ausgeschlossen, es bleiben 19 Zeilen.

**Kapitelstruktur**

```mermaid
mindmap
  root((Graphmerkmale und Musterinferenz))
    22.1 Ein Graph zwei Wahrheitstabellen
      Ecken tragen dreiwertige Merkmale
      Urteil wird in die Eckenmerkmale geschrieben
    22.2 Die Bedingung mindestens einer 0
      Einschränkung der maximalen Deng-Entropie
      27 Zeilen und 19 Zeilen
    22.3 Wie Merkmale an der Fusion teilnehmen
      Gemeinsame Kanten werden geschnitten
      Minimum- oder Maximumregel
    22.4 Aus Bewertungsintervallen den Rangfolgengraphen ableiten
      Zählung und Schichtung
      Nullnenner ist nicht definiert
    Grenzen
      Merkmalsregel nicht eindeutig
```

### Rückblick auf die vorherigen Einheiten

Einheit 13 nahm den ganzen gerichteten Graphen als Fokalelement und schnitt zwei Aufzeichnungen paarweise, wobei nur gemeinsame Ecken und gemeinsame direkte Kanten blieben: Die erste Aufzeichnung gab der Kette A → B → C die Masse 0,6 und der Verzweigung A → B, A → C die Masse 0,4, die zweite Aufzeichnung gab dem direkten Graphen mit nur A → C die Masse 0,75 und dem Graphen mit nur D die Masse 0,25. Nach der unnormalisierten Konjunktion erhält der direkte Graph $0.4\times0.75=0.30$, der Graph mit nur den zwei isolierten Ecken A, C $0.6\times0.75=0.45$ und der leere Graph 0,25; ohne den leeren Graphen ergeben sich nach der Normierung 0,40 und 0,60. Einheit 21 schrieb den Weg dann als Adjazenzmatrix auf der Gesamtmenge ABC, wobei die 1 auf der Diagonalen einen aufgetretenen Ort und die übrigen 1 direkte Kanten bezeichnen; B → C → A belegt nur diese feste Tabelle.

Beide Darstellungen behandeln Ecken und Kanten als die gesamte Information: Der Graphschnitt liest ab, was gemeinsam gezeichnet wurde, und die Diagonale der Adjazenzmatrix hält nur fest, ob ein Ort vorgekommen ist. Sind bei zwei Prüfungen Ecken und Kanten gleich und unterscheiden sich nur die Urteile über die Ecken (einmal ist bestätigt, dass beide offen sind, einmal ist noch zu unterscheiden), so sind beide Graphen ohne Eckenmerkmale dasselbe Graph-Fokalelement, die Massen 0,2 und 0,8 summieren sich zu 1,0, und das Urteil selbst hat in der Tabelle keinen Platz. Bei der Projektion nach dreiwertigen Merkmalen, die nur Werte 0 oder $+1$ behält, fallen beide Aufzeichnungen auf die Menge $\{A,B\}$, während C wegen des Wertes $-1$ ausgeschlossen wird. Urteil und Graph gemeinsam in ein Fokalelement zu legen und festzulegen, wie der Wert an einer Ecke einen Zwischenzustand ausdrückt und wie bei der Fusion zusammengeführt wird, ist die Frage dieses Kapitels.

### Grenzen des bisherigen Vorgehens

- **Darstellung ohne Urteil**: Einheit 13 ließ das Fokalelement den Graphen aufnehmen, der Graphschnitt nahm gemeinsame Ecken und gemeinsame Kanten; Einheit 21 speicherte den Weg als Adjazenzmatrix. Beide ließen den Ecken keinen Platz für ein Urteil.
- **Urteil ohne Platz**: Sind Ecken und Kanten zweier Prüfungen gleich, so fallen sie ohne Merkmale auf dasselbe Graph-Fokalelement, und die Massen 0,2 und 0,8 summieren sich zu 1,0; bei der Projektion nach dreiwertigen Merkmalen wird C wegen des Wertes $-1$ ausgeschlossen, und beide fallen auf $\{A,B\}$ (Massen siehe 22.1).
- **Urteil nicht wiederherstellbar**: Ändert man in 22.1 die 0,8 in 0,3 und die andere in 0,7, so bleibt die Masse der projizierten Menge gleich; der Unterschied ist nicht zurückzugewinnen.
- **Binäre Aufzeichnung genügt nicht**: Der Zwischenzustand kann nur zwischen falsch und wahr wählen und teilt dieselbe Kodierung mit echtem Falsch oder Wahr.

### Einsichten aus dieser Einheit

- **Urteil wird mit dem Fokalelement registriert**: Das Fokalelement ist durch den Graphen und eine Gruppe von Eckenmerkmalen gemeinsam bestimmt; die beiden Aufzeichnungen werden zu zwei verschiedenen Fokalelementen, die je einen Teil der Masse tragen.
- **Drei Werte fassen den Zwischenzustand**: $-1$ ist falsch, 0 halb wahr, $+1$ wahr; in der Reihenfolge A, B, C sind $(0,0,-1)$ und $(1,1,-1)$ in der Kodierung getrennt.
- **Arbeitsteilung bei der Fusion**: Der Graphschnitt nimmt fest gemeinsame Ecken und gemeinsame Kanten; die Merkmale der gemeinsamen Ecken folgen einer eigens gegebenen Regel.
- **Schwelle ablesbar**: In 22.3 entsprechen Minimum und Maximum den Fällen, dass beide Geräte oder ein beliebiges Gerät die Schwelle erreichen; die Schwelle $t$ ist an den Merkmalswerten unmittelbar ablesbar.
- **Innerer Zählaufbau**: Ein nichtleeres Fokalelement $S$ hat $2^{|S|}-1$ innere Auswahlen; die Summe ergibt die 19 Zeilen aus 22.2, also $3^3$ minus $2^3$.

!!! important "Kernsatz"
    Dreiwertige Merkmale machen $(0,0,-1)$ und $(1,1,-1)$ zu zwei Fokalelementen, die je einen Teil der Masse tragen; bei der Fusion nimmt der Graphschnitt gemeinsame Ecken und gemeinsame Kanten, und die Eckenmerkmale folgen der aufgabengegebenen Regel.

### Grenzen und Kosten

- **Regel nicht eindeutig**: Bei den Messwerten 0 und 0,6 ergibt das Minimum 0 und das Maximum 0,6; an der Schwelle 0,5 wird damit einmal „nicht erreicht“ und einmal „erreicht“ geurteilt.
- **Numerische Bewertung und Intervallmodell sind verschieden**: Hier gelten die Merkmalswerte als tatsächliche Bewertungen, die Regel muss die Aufgabe vorgeben; um zufällige Endpunktbereiche darzustellen, braucht es ein eigenes Intervall-Evidenzmodell.
- **Intervallvergleich über Zählung**: Liegt die Bewertung nur als Intervall vor, wird die Ordnung aus Zählung und Schichtung gewonnen; die Masse des Rangfolgengraphen stammt aus dem Anteil der Gruppenzählung an der Gesamtzählung (22.4).
- **Nullzählung nicht definiert**: In 22.4 haben beide Kandidaten das Intervall $[2,2]$, alle Beobachtungen werden übersprungen, der Normierungsnenner ist null, und der Code wirft `ValueError`.

!!! warning "Leicht in die Irre"
    Die Fusionsregel legt sich nicht von selbst aus den Daten fest: Minimum oder Maximum ändert die Schlussfolgerung und muss daher zuerst von der Aufgabe vereinbart werden.

## 22.1　Derselbe Graph, zwei Wahrheitstabellen {#truth}

Um „noch zu unterscheiden“ und „bestätigt“ in zwei Fokalelemente zu trennen, muss zuerst jede Ecke eine Koordinate erhalten, die einen Zwischenwert aufnehmen kann. In der Reihenfolge A, B, C steht $-1$ für falsch, 0 für halb wahr und $+1$ für wahr. In der ersten Aufzeichnung ist noch zu unterscheiden, welche von A und B offen ist; jedes Mitglied des mehrelementigen Fokalelements wird als halb wahr 0 notiert, außerhalb des Fokalelements gilt $-1$, und die Kodierung lautet $(0,0,-1)$. Die zweite Aufzeichnung bestätigt, dass beide offen sind, ihre Kodierung lautet $(1,1,-1)$. Ecken und Kanten beider Graphen sind gleich, die Eckenmerkmale verschieden, daher lassen sie sich als zwei Fokalelemente getrennt speichern. 0,2 und 0,8 sind die Massen dieser beiden Fokalelemente.

[![Dieselben drei Ecken tragen zwei Merkmalsvektoren, (0, 0, −1) und (+1, +1, −1).](../../assets/features.png){ .lesson-figure }](../../assets/features.png)

```pycon
>>> from dstz import Element, Evidence, Graph, ternary_features, graph_rule
>>> from dstz.evpiece import ternary_mass
>>> pending = Graph('ABC', features=ternary_features('ABC', {'A', 'B'}))
>>> confirmed = Graph('ABC', features={'A': 1, 'B': 1, 'C': -1})
>>> reports = Evidence({Element(pending): 0.2, Element(confirmed): 0.8})
>>> for key, mass in reports.items():
...     print(tuple(dict(key.value.features)[x] for x in 'ABC'), mass)
(0, 0, -1) 0.2
(1, 1, -1) 0.8
>>> ternary_mass(reports) == {Element(set('AB')): 1.0}
True

```

`ternary_mass` behält die Ecken mit Wert 0 oder $+1$ und addiert dann die Massen, die auf dieselbe Menge projiziert werden. Beide Aufzeichnungen projizieren auf AB, die Gesamtmasse beträgt $0.2+0.8=1$. Vor der Projektion lässt sich ablesen, dass die Masse 0,8 die Bestätigung stützt, dass beide offen sind. Ändert man sie in 0,3 und die andere in 0,7, so bleibt das Projektionsergebnis gleich; dieses Urteil ist aus den Massen der Mengen daher nicht wiederherzustellen.

## 22.2　Wann mindestens eine 0 verlangt wird {#0}

```pycon
>>> from dstz import ternary_codes, max_deng_codes
>>> all_rows = set(ternary_codes(3))
>>> entropy_rows = set(max_deng_codes(3))
>>> len(all_rows), len(entropy_rows), (1, 1, -1) in entropy_rows
(27, 19, False)
>>> entropy_rows == {row for row in all_rows if 0 in row}
True

```

Werden Schaltzustände aufgezeichnet, sind alle Kodierungszeilen verwendbar; bei der Berechnung der maximalen Deng-Entropie zählt nur ein Teil von ihnen mit, und der Unterschied ist zuerst auszuzählen. Für den Kodierungsraum der maximalen Deng-Entropie gehört zu jedem nichtleeren Fokalelement $S$ eine der $2^{|S|}-1$ inneren Auswahlen. Ist $S$ fest, so setze man für jede nichtleere Teilmenge $T\subseteq S$ die Bits von $S\setminus T$ auf $+1$, die Bits von $T$ auf 0 und die Bits außerhalb von $S$ auf $-1$ und erhält genau $2^{|S|}-1$ Zeilen; für $T=\varnothing$ sind alle Bits innerhalb von $S$ gleich $+1$ und die außerhalb weiterhin $-1$. Diese Zeilen bilden zusammen mit der Zeile aus lauter $-1$ ($S=\varnothing$) genau die $2^n$ Zeilen, die nur $-1$ und $+1$ enthalten, und werden daher ausgeschlossen. Für $S=\{A,B\}$ bleiben $(0,0,-1)$, $(0,1,-1)$ und $(1,0,-1)$. Auf der ganzen Gesamtmenge mit drei Atomen werden von $3^3$ Zeilen die $2^3$ Zeilen abgezogen, die nur $-1$ und $+1$ enthalten; es bleiben 19 Zeilen. Werden Schaltzustände aufgezeichnet, lassen sich alle 27 Zeilen verwenden, einschließlich $(1,1,-1)$. Siehe [das Paper zur dreiwertigen Kodierung mit Tabellenbeispielen](../structure.md) und die [Herleitung der maximalen Entropie](information.md#maximum).

## 22.3　Wie Merkmale an der Fusion teilnehmen {#_1}

Ist der Schnitt der Graphstruktur (gemeinsame Ecken und gemeinsame Kanten) festgelegt, brauchen die Merkmale der gemeinsamen Ecken noch eine eigens vereinbarte Zusammenführungsregel. Hier werden Gleitkomma-Bewertungen verwendet; 0,0 ist der tatsächliche Messwert 0 und nicht die Halb-wahr-Kodierung aus 22.1. Zwei Geräte bewerten A auf derselben Skala mit 0 und 0,6. Die Entscheidungsbedingung sei, dass die Bewertung mindestens die Schwelle $t$ erreicht. Sollen beide Geräte die Schwelle erreichen, so ist die äquivalente Bedingung $\min(x,y)\ge t$. Genügt ein beliebiges Gerät, so ist die äquivalente Bedingung $\max(x,y)\ge t$. Im Folgenden bleibt der Graphschnitt fest, nur die Merkmalsregel der gemeinsamen Ecken ändert sich.

```pycon
>>> from functools import partial
>>> first = Evidence({Element(Graph('A', features={'A': 0.0})): 1.0})
>>> second = Evidence({Element(Graph('A', features={'A': 0.6})): 1.0})
>>> for rule in (min, max):
...     operation = partial(Graph.intersection, feature_rule=lambda node, x, y: rule(x, y))
...     fused = graph_rule(first, second, operation)
...     key = next(iter(fused))
...     print(dict(key.value.features)['A'], fused[key])
0.0 1.0
0.6 1.0

```

Mit $t=0.5$ etwa urteilt das Minimum, dass A die Schwelle nicht erreicht, das Maximum dagegen, dass A sie erreicht. Beide Fusionen haben nur ein Paar von Graph-Fokalelementen mit Masse 1, und beide Schnittgraphen enthalten A, daher beträgt die Graphmasse des Ergebnisses jeweils 1. Der Merkmalswert 0 ist hier eine tatsächliche Bewertung. Um einen Messbereich mit zufälligen Endpunkten darzustellen, braucht es ein eigenes [Intervall-Evidenzmodell](continuous.md).

## 22.4　Aus Bewertungsintervallen den Rangfolgengraphen ableiten {#eprm}

Liegt eine Bewertung als einzelne Zahl vor, so ergibt sich die Reihenfolge unmittelbar aus der Größe; hat jeder Kandidat nur ein Bereichsintervall, so muss die Ordnung aus Zählung und Schichtung abgelesen werden. Das Evidenzmuster-Schlussfolgerungsmodell (EPRM) legt getrennt die Fusionsregel der Fokalelemente und die auf dem Fusionsergebnis beruhende Entscheidungsregel fest. Zuerst werden aus Minimum und Maximum jeder Bewertung abgeschlossene Intervalle gebildet, für A $[1,2]$, für B $[2,3]$ und für C $[4,4]$.

Für jede Beobachtung werden alle Intervalle bestimmt, die den Punkt enthalten, und jeder nichtleeren Teilmenge des zugehörigen Kandidaten wird je einmal gezählt. Fällt der Punkt in die Intervalle aller Kandidaten, so wird die Beobachtung übersprungen. Der Punkt 2 liegt auf der gemeinsamen Grenze von A und B, und sein zweimaliges Auftreten trägt je einmal zu A, B und AB bei. Die Punkte 1, 3, 4 tragen je einmal zu A, B, C bei; die fünf Beobachtungen ergeben daher zusammen neun Zählungen.

```pycon
>>> from dstz import pattern_fusion, eprm
>>> from dstz.evpiece import score_interval_counts, score_evidence, ranking_pattern, ranking_decision
>>> scores = {'A': [1, 2], 'B': [2, 3], 'C': [4]}
>>> counts = score_interval_counts(scores)
>>> sorted((''.join(sorted(k)), v) for k, v in counts.items())
[('A', 3), ('AB', 2), ('B', 3), ('C', 1)]
>>> group = score_evidence(scores)
>>> sorted((round(p, 4), sorted(k.value.edges)) for k, p in group.items())
[(0.2222, [('A', 'C'), ('B', 'C')]), (0.7778, [('A', 'B'), ('B', 'C')])]

```

Die Kandidaten einer Gruppe teilen sich den Mittelwert aller Beobachtungen der Gruppe; Kandidaten außerhalb der Gruppe behalten ihren eigenen Mittelwert. Nach dem Mittelwert werden Schichten von niedrig nach hoch gebildet, und Kanten laufen nur zwischen benachbarten Schichten vom niedrigen zum höheren Wert.

- Die Einzelgruppen A, B, C behalten ihre Mittelwerte 1,5, 2,5, 4 und erzeugen dieselbe Kette A → B → C mit zusammen $(3+3+1)/9=7/9$ Masse.
- Die zusammengefasste Gruppe AB hat den Mittelwert $(1+2+2+3)/4=2$. A und B stehen gleichauf und zeigen beide auf C; dieser Graph hat die Masse $2/9$.

Voraussetzung dafür, aus den Zählungen Massen zu gewinnen, ist eine Gesamtzählung größer als null. Gibt es nur die Kandidaten A und B und erhält jeder nur einmal die Bewertung 2, so sind beide abgeschlossenen Intervalle $[2,2]$. Beide Beobachtungen fallen in alle Intervalle und werden nach der Regel übersprungen. Dann wirft `score_evidence` einen `ValueError`, weil der Normierungsnenner null ist.

Fügt man eine weitere Evidenz hinzu, die die ganze Masse auf A → B → C legt, lassen sich die Masse des fusionierten Graphen und der Entscheidungsweg prüfen.

```pycon
>>> clear = score_evidence({'A': [1], 'B': [2], 'C': [3]})
>>> result = pattern_fusion([group, clear], ranking_pattern)
>>> list(result.values())
[1.0]
>>> sorted(eprm([group, clear], ranking_pattern, ranking_decision))
[('A', 'B', 'C')]

```

`ranking_pattern` vergleicht zuerst die Auftretenshäufigkeit jeder Kante mit der ihrer Gegenrichtung und behält die Richtung, die streng häufiger vorkommt. Paart man zwei Ketten, so bleibt die ursprüngliche Kette. Paart man den Gleichstandsgraphen mit der Kette, so haben A → B, B → C und A → C keine Gegenkante. In diesem azyklischen Graphen ist der längste Weg vom Start A zum Ende C gleich A → B → C, daher lässt der Rangfolgeoperator die direkte Kante A → C weg. Beide Paarungen ergeben denselben Graphen mit Masse $(7/9)\times1+(2/9)\times1=1$. `ranking_decision` liest aus diesem einzigen Graphen höchster Masse den Weg vom niedrigen zum hohen Wert ab. Welche Kanten verschwinden, wenn man den Gleichstandsgraphen und die Kette mit einem gewöhnlichen Graphschnitt paart? Siehe [Preprint v2, Algorithmen 1–5](https://arxiv.org/abs/2402.13058v2), den [Quelltext des Rangfolgeoperators](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern) und die [Übung zum Graphschnitt](graphset.md).

Offen bleibt die Frage auf beiden Seiten, bei der Zählung und bei der Bedeutung: $3^n$ wächst exponentiell mit der Zahl der Ecken, und die Aufzeichnungszählung (27 Zeilen) und die Zählung für die Entropie (19 Zeilen) müssen getrennt vereinbart werden; bei Minimum und Maximum betragen die Messwerte an der gemeinsamen Ecke 0 und 0,6, und die Regel selbst hat keine eindeutige Antwort. Der Hauptteil des Kapitels endet hier; die integrierte Übung auf der nächsten Seite kombiniert nur vorhandene Darstellungen und setzt die bereits vorhandenen Massen, Konflikte und Entscheidungen für eine weitergeleitete Vorhersage ein.

## 22.5　Verwandte Quellen {#resources}

Mit der [transitiven Reduktion von NetworkX](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_reduction.html) lässt sich der gerichtete azyklische Graph mit drei Punkten aus diesem Kapitel prüfen. Fügen Sie A → B, B → C und A → C hinzu und beobachten Sie, welche Kante gestrichen werden kann, ohne die Erreichbarkeit zwischen beliebigen zwei Punkten zu verändern.

## 22.6　Literatur (References) {#references}

1. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
2. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.

[Integriertes Experiment　Eine weitergeleitete Vorhersage](lab.md) · [Lernpfad](index.md)
