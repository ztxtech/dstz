# 1　Von mehrwertigen Abbildungen zu unteren und oberen Wahrscheinlichkeiten

!!! abstract "Kernpunkte dieses Kapitels"
    - **Problem**: Eine Aufzeichnung schränkt nur die Kandidatenmenge ein; wie liest man aus der Masse auf Mengen die untere und obere Schranke eines Ereignisses ab?
    - **Wegweiser**: Entspricht eine Kandidatenmenge, die ganz in A liegt, oder eine, die A nur schneidet, jeweils welcher Schranke von A? Reichen diese Schranken, um zu entscheiden, ob die oberen Schranken verschiedener Ereignisse gleichzeitig erreicht werden können?
    - **Vorgehen**: Die Wahrscheinlichkeit wandert mit $\Gamma$ auf die Kandidatenmenge; die untere Schranke nimmt die Masse, die vollständig im Ereignis liegt, die obere Schranke die Masse der Schnittmengen.
    - **Grenzen**: Die Kandidatenmenge muss den wahren Wert enthalten, und der Rahmen muss vorab gegeben sein; die beiden Schranken sind kein 90%-Konfidenzintervall aus Abschnitt 1.5.

**Aufbau dieses Kapitels**

```mermaid
mindmap
  root((Von mehrwertigen Abbildungen zu unteren und oberen Wahrscheinlichkeiten))
    1.1 Mehrwertige Abbildung
      Aufzeichnung verweist auf Kandidatenmenge
      Fokalelemente und Massenfunktion
    1.2 Zwei Schranken
      Bel summiert Teilmengen
      Pl summiert Schnittmengen
    1.3 Oberen Schranken gleichzeitig erreichen
      Dieselbe Massezuweisung
    1.4 Bereich kompatibler Wahrscheinlichkeiten
      Vier Eckpunkte
      Lineare Funktion
    Grenzen und Kosten
      Kandidatenmenge muss wahren Wert enthalten
      Keine wiederholte Stichprobenziehung
```

### Rückblick auf die vorherigen Einheiten

Die Seite zum Lernpfad beginnt mit dem Vergleich zweier Wetterstationen bei der Regenvorhersage; beide melden 50%. Die gewöhnliche Wahrscheinlichkeit drückt jede Aufzeichnung in eine Zahl zusammen: Die Aufzeichnung wird als Zeile geschrieben, die Summe der Werte in jeder Zeile ist 1, die drei Zahlen bedeuten der Reihe nach eindeutige Stützung für Regen, eindeutige Stützung für keinen Regen und die bloße Aussage, dass beides möglich ist; die letzte Spalte wird hälftig auf Regen und keinen Regen verteilt. Bei Station A lauten die drei Zahlen 0.5, 0.5, 0, was $0.5+0/2=0.5$ ergibt; bei Station B sind es 0, 0, 1, was $0+1/2=0.5$ ergibt. Weist man die gesamte letzte Spalte dem Nichtregen zu, erhält man die untere Schranke der Regenwahrscheinlichkeit, weist man sie ganz dem Regen zu, die obere Schranke: Bei Station A fallen die beiden Endpunkte zu $[0.5,0.5]$ zusammen, bei Station B zu $[0,1]$.

Eine solche Zahl bewahrt das Ergebnis jener gleichmäßigen Aufteilung, verliert aber, bis zu welcher Stufe die Aufzeichnung unterscheiden kann, also die Auflösung dieser Evidenz. Zwischen zwei 50%-Angaben hat es keinen Platz dafür, welche zuverlässiger ist und ob die Übereinstimmung beider sich gegenseitig bestätigt oder nur zufällig dieselbe Zahl aus der gleichmäßigen Aufteilung ergibt. Dieses Kapitel legt zuerst die Stützungsmasse auf Kandidatenmengen, um dann zu beantworten, warum eine Beobachtung eine ganze Menge stützen kann und wie man aus der Masse auf Mengen die untere und obere Schranke eines Ereignisses abliest.

### Bisherige Einschränkungen

- **Unentschiedenheit nur gleichmäßig geteilt**: 42% sicher Regen, 18% sicher kein Regen, 40% nur auf $\{雨,晴\}$ beschränkt; verteilt man diese Unentschiedenheit mit 0.5 gleichmäßig, erhält man $0.42\times1+0.18\times0+0.40\times0.5=0.62$ (Abschnitt 1.2); gibt man die gesamte unentschiedene Masse dem Regen, erhält man 0.82, gibt man sie ganz der Trockenheit, 0.42, und die gewöhnliche Wahrscheinlichkeit behält nur die eine Zahl 0.62.
- **Dieselben 50%**: Halb Regen, halb Trockenheit und eine gleichmäßig geteilte Kandidatenmenge liefern beide 0.5; der Bereich kompatibler Wahrscheinlichkeiten ist $[0.5,0.5]$ bzw. $[0,1]$ (der Vergleich der beiden Stationen zu Beginn der Lernpfadseite).
- **Auflösung nicht ablesbar**: Zwei Quellen werden je in eine Zahl zusammengedrückt; die Zusammenführung kann nur auf Zahlen operieren, und die Lücke tritt in Einheit 4 zutage.
- **Gleichzeitiges Erreichen nicht sichtbar**: Vergleicht man nur die Schranken mehrerer Ereignisse, ohne die Struktur der Fokalelemente zu prüfen, lässt sich nicht unterscheiden, ob diese Schranken durch dieselbe Massezuweisung gleichzeitig erreicht werden; in Abschnitt 1.3 können die obere Schranke 0.6 von A und die obere Schranke 1 von B nicht gleichzeitig erreicht werden, und die Stützungsmassen zweier Quellen lassen sich auch nicht direkt addieren.

### Einsichten dieser Einheit

- **Masse liegt auf der Kandidatenmenge**: $\Gamma$ verweist die Aufzeichnung auf kompatible Ergebnisse, $P$ wandert mit der Aufzeichnung auf $\Gamma(s)$ und führt keine neue Gesamtmenge ein.
- **Prüfung an der Kandidatenmenge**: Die Aufzeichnung verpflichtet sich nur bis zur Menge; eine Weitergabe an Atome würde Informationen hinzufügen, die die Aufzeichnung nicht hat.
- **Zwei Schranken aus derselben Tabelle**: Die untere Schranke zählt die Masse, die ganz in $A$ liegt; die obere Schranke zählt die Masse, die $A$ schneidet.

!!! important "Kernformel"
    $$\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B),\qquad \operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B)$$

### Grenzen und Kosten

- **Kandidatenmenge muss den wahren Wert enthalten**: Die beiden Schranken in den Abschnitten 1.1–1.2 setzen dies voraus; wird es verletzt, werden beide ungültig.
- **Rahmen vorab gegeben**: Fehlende Atome können sich nur als Masse auf der leeren Menge zeigen (Einheit 5).
- **Kein Konfidenzintervall**: Die beiden Schranken enthalten kein Modell wiederholter Stichproben; Abschnitt 1.5 vergleicht mit einer Überdeckung von 90%.
- **Beantwortet nur ein einzelnes Ereignis**: Abschnitt 1.2 liest zuerst die Schranken ab, Abschnitt 1.3 prüft dann, ob sie gleichzeitig erreicht werden können.

!!! warning "Leicht in die Irre zu führen"
    Hält man 0.62 für die einzige Wahrscheinlichkeit, verwischt man den Bereich $[0.42,0.82]$; übersieht man ein wahres Ergebnis außerhalb der Kandidatenmenge, versagen beide Schranken zugleich.

## 1.1　Von der Wahrscheinlichkeit der Aufzeichnung zur Masse auf Mengen {#_1}

Eine Aufzeichnung mit unzureichender Auflösung liefert eine Menge kompatibler Wetterlagen, kein einzelnes Ergebnis; diese Information braucht zuerst ein Objekt, das sie aufnimmt. Die Aufzeichnung sagt nur, dass der wahre Wert in dieser Menge liegt, und nicht, welches Atom vorgezogen wird; verteilt man die Masse auf einzelne Atome, fügt man der Aufzeichnung eine Auflösung hinzu, die sie nicht hat. Sei $S$ die Menge der Aufzeichnungstypen und $P$ die Wahrscheinlichkeit, einen Typ zu ziehen. Sei $\Omega=\{雨,晴\}$ der **Identifikationsrahmen** der Wetterlagen, wobei das Atom für klares Wetter in diesem Beispiel für alle regenfreien Fälle steht. Ein Atom steht für ein sich gegenseitig ausschließendes Ergebnis. Die Abbildung $\Gamma$ verweist jeden Aufzeichnungstyp auf eine Menge kompatibler Wetterlagen.

| Aufzeichnung $s$ | Wahrscheinlichkeit $P(s)$ | Kandidatenmenge $\Gamma(s)$ | Sicher Regen | Möglicherweise Regen |
| --- | ---: | --- | --- | --- |
| Regentropfen sichtbar | 0.42 | {Regen} | Ja | Ja |
| Kein Regen bestätigt | 0.18 | {Trocken} | Nein | Nein |
| Unzureichende Auflösung | 0.40 | {Regen, Trocken} | Nein | Ja |

Ein Aufzeichnungstyp kann mehreren Wetterergebnissen entsprechen; daher heißt $\Gamma$ **mehrwertige Abbildung**. Zieht man zufällig eine Aufzeichnung $s$, ist $\Gamma(s)$ eine zufällige Menge. Addiert man die Wahrscheinlichkeiten aller Aufzeichnungstypen, die auf dieselbe Menge $B$ abgebildet werden, erhält man die **Basismassenwahrscheinlichkeitszuweisung** (basic probability assignment, BPA), auch Massenfunktion $m$ genannt.

$$
m(B)=P\{s:\Gamma(s)=B\}.
$$

Mengen mit positiver Masse heißen **Fokalelemente**. Die Kandidatenmengen sind hier alle nichtleer, also $m(\varnothing)=0$, und die Summe aller Massen ist 1. Berechnet man $m(\Omega)$, so entspricht nur die Kandidatenmenge der dritten Zeile genau der Gesamtmenge, was 0.40 ergibt. Berechnet man die Gesamtstützung des Ereignisses „das Wetter liegt in der Gesamtmenge“, so sind die Kandidatenmengen aller drei Zeilen in der Gesamtmenge enthalten, was 1 ergibt.

## 1.2　Die beiden Schranken aus der Tabelle ablesen {#_2}

Nachdem die Masse auf Kandidatenmengen gefallen ist, ist noch die Frage zu beantworten, „bis zu welchem Grad gestützt wird“. Gegeben ein Ereignis $A\subseteq\Omega$: Welche Aufzeichnungen können bestätigen, dass $A$ eintritt? Sobald die Kandidatenmenge vollständig in $A$ liegt, kann jedes darin enthaltene Ergebnis $A$ wahr machen. Summiert man die Massen dieser Fokalelemente, erhält man die Glaubwürdigkeit (belief). Verlangt man nur, dass $A$ möglich ist, genügt es, dass die Kandidatenmenge $A$ schneidet. Summiert man die Massen der letzteren Fokalelemente, erhält man die Plausibilität (plausibility, auch Möglichkeit im weiteren Sinn).

$$
\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B).
$$

$$
\operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B).
$$

Verteilt man diese 0.40 vollständig auf Trockenheit, beträgt die Regenwahrscheinlichkeit 0.42; verteilt man sie vollständig auf Regen, 0.82. Bezeichnet man den Anteil der unentschiedenen Masse, der tatsächlich auf Regen fällt, mit $t\in[0,1]$, so lässt sich jede kompatible Regenwahrscheinlichkeit als $0.42+0.40t$ schreiben. Das Intervall beschreibt die Freiheit bei der Wahl des tatsächlichen Wetters und stammt aus der Auflösung der Aufzeichnung. Um ein Konfidenzintervall für die Stichprobenfehler anzugeben, braucht man zusätzlich ein Modell wiederholter Stichproben.

[![Der unentschiedene Massenanteil überdeckt das Intervall von 0.42 bis 0.82. Gleichmäßige Aufteilung ergibt 0.62.](../../assets/rain-bounds.png){ .lesson-figure }](../../assets/rain-bounds.png)

Das BetP in der Abbildung entspricht $t=0.5$, also der gleichmäßigen Aufteilung der Aufzeichnung mit unzureichender Auflösung auf Regen und Trockenheit.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> records = [(rain, 0.42), (dry, 0.18), (sky, 0.25), (sky, 0.15)]
>>> m = Evidence()
>>> for candidates, probability in records:
...     m[candidates] = m.get(candidates, 0.0) + probability
>>> round(m[sky], 2), round(bel(sky, m), 2)
(0.4, 1.0)
>>> round(bel(rain, m), 2), round(pl(rain, m), 2)
(0.42, 0.82)
>>> round(1 - bel(dry, m), 2)
0.82

```

Der Code teilt die Aufzeichnung mit unzureichender Auflösung in zwei Teile mit 0.25 bzw. 0.15 auf. Sie verweisen auf dieselbe Menge und werden daher zuerst addiert. Schreibt man denselben Schlüssel zweimal direkt, behält das Python-Dictionary nur die letzte Zuweisung.

## 1.3　Können die Wahrscheinlichkeiten verschiedener Ereignisse gleichzeitig ihre obere Schranke erreichen? {#_3}

Beide Schranken lassen sich einzeln ablesen, was nicht bedeutet, dass sie gleichzeitig erreicht werden können. Wechseln wir zu drei Kandidatenorten. Bekannt ist nur, dass die Wahrscheinlichkeitsmasse dafür, dass das Paket in A oder B ist, 0.6 beträgt, und für B oder C 0.4. Die obere Schranke von A ist 0.6, die obere Schranke von B ist 1. Können sie gleichzeitig ihre jeweiligen oberen Schranken erreichen?

```pycon
>>> shipment = Evidence({Element({"甲", "乙"}): 0.6, Element({"乙", "丙"}): 0.4})
>>> [pl(Element({x}), shipment) for x in "甲乙丙"]
[0.6, 1.0, 0.4]
>>> bel(Element({"甲", "乙"}), shipment)
0.6

```

**Lösung.** Erreicht die Wahrscheinlichkeit von A den Wert 0.6, so ist die gesamte Masse des Fokalelements {A, B} auf A verteilt. Dann kann B aus {B, C} höchstens 0.4 erhalten. Die beiden oberen Schranken hängen von verschiedenen Verteilungen derselben Masse ab und können nicht gleichzeitig erreicht werden. Alle Wahrscheinlichkeitsverteilungen, die $P(A)\geq\operatorname{Bel}(A)$ (für jedes Ereignis $A$) erfüllen, bilden eine **Credal-Menge**.

## 1.4　Den Bereich kompatibler Wahrscheinlichkeiten als Fläche zeichnen {#credal-set}

Dass die oberen Schranken nicht gleichzeitig erreicht werden können, zeigt, dass es hinter diesen Schranken mehr als eine kompatible Wahrscheinlichkeit gibt. Bezeichne den Anteil der ersten Masse, der auf A fällt, mit $x$, und den Anteil der zweiten Masse, der auf C fällt, mit $z$. In der Reihenfolge A, B, C lautet das Verteilungsergebnis

$$
p=(x,1-x-z,z),\qquad 0\le x\le0.6,\quad 0\le z\le0.4.
$$

Zeichnet man nur die horizontale Achse $x$ und die vertikale Achse $z$, erhält man ein Rechteck. Schreibt man auch die Wahrscheinlichkeit von B aus, so liegen alle vier Eckpunkte in der Ebene, in der die Summe der drei Wahrscheinlichkeiten 1 ist. Versuchen Sie, die gesamte Masse jedes Fokalelements einem seiner Orte zuzuweisen, und listen Sie diese vier extremen Verteilungen auf.

[![Die vier Ecken zeigen die extremen Zuweisungen an A, B und C. Oben rechts erhält B null.](../../assets/corners.png){ .lesson-figure }](../../assets/corners.png)

```pycon
>>> corners = [(x, round(1 - x - z, 2), z) for x in (0.0, 0.6) for z in (0.0, 0.4)]
>>> corners
[(0.0, 1.0, 0.0), (0.0, 0.6, 0.4), (0.6, 0.4, 0.0), (0.6, 0.0, 0.4)]
>>> event = Element({"甲", "丙"})
>>> totals = [x + z for x, y, z in corners]
>>> (min(totals), max(totals)) == (bel(event, shipment), pl(event, shipment))
True

```

Warum genügt es, nur die vier Eckpunkte zu betrachten? Die Ereigniswahrscheinlichkeit ist eine lineare Funktion der Koordinaten, und jeder innere Punkt lässt sich als gewichtetes Mittel der vier Eckpunkte schreiben. Versuchen Sie es noch einmal und setzen Sie die Kosten für die Lieferung nach A, B, C der Reihe nach auf 2, 5, 1. Die erwarteten Kosten sind $5-3x-4z$, das Minimum 1.6, das Maximum 5. Rechnet man nur die Schranken jedes Ortes aus, ersetzt man leicht alle drei unteren Schranken gleichzeitig und erhält eine Verteilung mit Gesamtwahrscheinlichkeit null. [Cuzzolin, Geometrie der Glaubensfunktionen](https://doi.org/10.1007/978-3-030-63153-6_7)

## 1.5　Wahlpflicht: Wann kann man von 90% Überdeckung sprechen? {#calibration}

Kehren wir zu den Regenaufzeichnungen zurück. 0.42 und 0.82 sind zwei Wahrscheinlichkeitsschranken desselben Ereignisses. Sie geben den Bereich kompatibler Werte an und enthalten kein Modell wiederholter Stichproben. Um ein Intervall für einen unbekannten Parameter zu zeichnen, muss man noch klären, wie sich die Daten bei wiederholten Messungen ändern. Lesen Sie als Einstieg das Gaußsche Beispiel von Martin und Liu. Sei der Messwert $X$ normalverteilt mit Mittelwert $\theta$ und Varianz 1, beobachtet sei $x=5$. Mit $\Phi$ sei die Verteilungsfunktion der Standardnormalverteilung bezeichnet.

Am wahren Parameter ist $U=\Phi(X-\theta)$ gleichmäßig auf 0 bis 1 verteilt. Zieht man zusätzlich eine unabhängige gleichmäßige Zufallszahl $V$ und überdeckt das unbekannte $U$ mit einem zufälligen Intervall um 0.5 mit Radius $|V-0.5|$, so ist, wenn man den Kandidatenwert $t$ einsetzt, die Wahrscheinlichkeit, dass das Intervall $\Phi(x-t)$ enthält, sein Einzelpunkt-Pl. [Original Gl. (2.7), (2.12), (3.4)](https://arxiv.org/abs/1206.4091)

$$
\operatorname{Pl}_x(t)=1-|2\Phi(x-t)-1|.
$$

```pycon
>>> from statistics import NormalDist
>>> normal = NormalDist()
>>> observed = 5.0
>>> [round(1 - abs(2 * normal.cdf(observed - t) - 1), 4) for t in (3, 5, 7)]
[0.0455, 1.0, 0.0455]
>>> radius = normal.inv_cdf(0.95)
>>> round(observed - radius, 4), round(observed + radius, 4)
(3.3551, 6.6449)

```

Behält man Kandidaten mit Pl größer als 0.1, erhält man das offene Intervall zwischen den beiden Endpunkten oben. Warum ist die Überdeckung genau 90%? Am wahren Parameter vereinfacht sich die Bedingung zu $0.05<U<0.95$; die Wahrscheinlichkeit, dass eine wiederholte Messung in diesen Bereich fällt, ist 0.9. Die beiden Endpunkte hier sind in Einheiten des Messwerts angegeben; 90% beschreibt die Häufigkeit, mit der die wiederholt konstruierten Intervalle den festen Parameter überdecken.

## 1.6　Originaltext und Implementierung {#_4}

Die beiden Schranken stammen eigentlich aus derselben Konstruktion. Dempster leitet obere und untere Wahrscheinlichkeiten aus einem bestehenden Wahrscheinlichkeitsraum und einer mehrwertigen Abbildung ab. Shafer beschreibt die Evidenzstützung direkt mit Massen auf Mengen und erörtert, wie man Evidenz aus verschiedenen Quellen zusammenführt. Nguyen untersucht den Zusammenhang zwischen Zufallsmengen und Glaubensfunktionen gesondert. Beim vergleichenden Lesen markiert man zuerst das Objekt, das in jedem Beitrag die Wahrscheinlichkeit trägt, und findet dann heraus, woher die Mengen stammen. [Dempster 1967](https://doi.org/10.1214/aoms/1177698950) · [Shafer 1976](https://doi.org/10.1515/9780691214696) · [Nguyen, Kapitel 5 der Anthologie](https://doi.org/10.1007/978-3-540-44792-4_5)

Öffnen Sie die [Implementierung von bel](../../api/math/func.md#dstz.math.func.bel) und finden Sie `focal.issubset(hypothesis)`. Lesen Sie dann die [Implementierung von pl](../../api/math/func.md#dstz.math.func.pl) und sehen Sie, wie `isdisjoint` die disjunkten Mengen herausfiltert. Prüfen Sie die beiden Endpunkte mit der [Wettergrafik](../evidence.md).

Bel und Pl sind beide kumulierte Summen über Teilmengen, wobei die Leserichtung einseitig ist: Aus gegebenen Massen lassen sich die beiden Schranken berechnen; will man aus den Schranken ablesen, wie viel eine Menge selbst erhalten hat, muss man die Kumulation umkehren. Die nächste Einheit kehrt diese Kumulation um und löst aus Bel und Pl die Masse der einzelnen Fokalelemente.

## 1.7　Verwandte Ressourcen {#resources}

Die Handrechnung mit vier Eckpunkten ist nur bei zwei Variablen machbar; bei mehr Variablen muss man sie einem Solver überlassen. Prüfen Sie die oberen und unteren Schranken der Versandkosten mit dem [linearen Programmierlöser von SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html). Nehmen Sie die Variablen $(x,z)$, setzen Sie `bounds=[(0, 0.6), (0, 0.4)]` und die Zielfunktionskoeffizienten auf `[-3, -4]` und addieren Sie zum Minimalwert die Konstante 5. Für das Maximum negiert man die Zielfunktionskoeffizienten und zieht den berechneten Minimalwert von 5 ab.

## 1.8　Literaturverzeichnis (References) {#references}

1. Fabio Cuzzolin (2021). [The geometry of belief functions](https://doi.org/10.1007/978-3-030-63153-6_7). *The Geometry of Uncertainty*, 323–349.
2. Ryan Martin, Chuanhai Liu (2012). [Inferential models: A framework for prior-free posterior probabilistic inference](https://arxiv.org/abs/1206.4091). *arXiv*, 1206.4091.
3. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
4. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
5. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.

[Nächste Einheit　Massen aus Glaubwürdigkeit zurückrechnen](transforms.md) · [Lernpfad](index.md)
