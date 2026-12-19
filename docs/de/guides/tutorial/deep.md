---
title: Evidenzbasiertes Deep Learning (Evidential Deep Learning) und Unsicherheitsschätzung
description: Zwei Klassifikatoren liefern dieselbe Wahrscheinlichkeit – wie beurteilt man, welcher mehr Evidenz hat? Mit DSTZ konstruieren Sie Dirichlet-Verteilungen aus Netzwerkausgaben und vergleichen EDL-Verlustfunktionen, Multi-View-Fusion und evidenzbasierte Regression.
image: assets/dirichlet.png
---

# 11　Evidenzbasiertes Deep Learning

!!! abstract "Kernpunkte dieses Kapitels"
    - **Problem**: Softmax wird nur von paarweisen Differenzen bestimmt; dasselbe Paar `[0.5,0.5]` kann aus völliger Unwissenheit oder aus reichlich Evidenz stammen, und der Wahrscheinlichkeitsvektor hat keinen Platz für die Gesamtevidenz.
    - **Wegweiser**: Um für jede Klasse eine Gesamtmenge zu behalten, durch welche nichtnegative Aktivierung sollte die letzte Schicht Softmax ersetzen? Wie gewinnt man aus nichtnegativen Ausgaben eine Klassenstützung, einen unentschiedenen Anteil und eine Gesamtkonzentration? Bevorzugt derselbe vorhergesagte Mittelwert nach dem Training mit einem anderen Verlust eine größere oder kleinere Konzentration?
    - **Vorgehen**: Gib jeder Klasse eine nichtnegative Evidenz $e_k$, setze $\alpha_k=e_k+1$ und $S=\sum_k\alpha_k$; dann gelten $b_k=e_k/S$ und $u=K/S$, wobei $K$ die Anzahl der Klassen ist.
    - **Grenzen**: Nichtnegative Ausgaben als Dirichlet-Parameter zu behandeln ist eine Modellierungsentscheidung; wie groß $e_k$ sein soll, wählt das Trainingsziel aus, und ein anderer Verlust ergibt eine andere Kalibrierung.

**Aufbau dieses Kapitels**

```mermaid
mindmap
  root((Evidenzbasiertes Deep Learning und Unsicherheit))
    11.1 Dirichlet-Verteilung
      Nichtnegative Ausgaben und Massezuweisung
    11.2 Verlust und Kalibrierung
      Quadratischer Fehler
      Rangfolge und Kalibrierung
    11.3-11.5 Fusion
      Konjunktion zweier Erkennungssysteme
      Evidenzverstärkung mit zwei Ansichten
      Andere Regel verschiebt den Konflikt
    11.6 Darstellbare Fokalelemente
      Schranken für Einzelpunkte und Gesamtmenge
      Mengenwertige Fokalelemente
    11.7 Zwei Varianzen der Regression
      Beobachtungsrauschen und Varianz des Mittelwerts
```

### Rückblick auf die vorherigen Einheiten

Bis Einheit 10 wurden Evidenzen als Masstabellen geschrieben, wobei die Masse an Kandidatenmengen (Fokalelementen) hängt und die Operationen auf diesen Tabellen ausgeführt werden. Einheit 10 verarbeitet den Abstand vom Abfragepunkt $x$ zu Prototypen (Repräsentanten) $v_i$ gemäß $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$ zu Stützung, wobei $\alpha_i$ die maximale Stützung und $\gamma_i$ die Abfallsstärke des Abstands ist; Klasse $k$ erhält entsprechend der Zugehörigkeit $u_{ik}$ des Prototyps $s_i u_{ik}$, und der Rest $1-s_i$ bleibt bei der Gesamtmenge. Liegt der Abfragepunkt in der Mitte 1 zwischen 0 und 2, liefern beide Prototypen ihrer eigenen Klasse je 0.5 und der Gesamtmenge je 0.5 zu; schneidet man wie in Einheit 4 paarweise und verwirft die leere Menge, erhalten A, B und die Gesamtmenge jeweils $0.25/0.75=1/3$. Einheit 5 legt die Masse leerer Schnitte auf die leere Menge, die Gesamtmenge, die Vereinigung oder anteilig auf beide Seiten zurück; BetP aus Einheit 6 teilt die Masse jedes nichtleeren Fokalelements gleichmäßig auf dessen Atome (einzelne Ergebnisse) auf und normalisiert mit der nichtleeren Gesamtmasse, wie etwa die Hälfte von 0.40 zu 0.42 addiert wird und 0.62 ergibt.

Diese Lesarten setzen alle eine bereits auf einem festen Rahmen geschriebene Masstabelle voraus; die Stützung in Einheit 10 liefert direkt eine Abstandsfunktion, und jeder Parameter entspricht einer benennbaren Größe. Die Ausgabe der letzten Netzwerkschicht ist dagegen ein Softmax-Wahrscheinlichkeitsvektor, dessen Komponenten sich zu 1 summieren; dasselbe Paar `[0.5,0.5]` kann sowohl aus völliger Unwissenheit als auch aus reichlich Evidenz stammen, der Vektor hat keinen Platz für die Gesamtevidenz, und wenn zwei Netzwerke je einen Wahrscheinlichkeitsvektor liefern, gibt es keine fertige Konjunktionsoperation.

### Bisherige Einschränkungen

- **Antwortet nur relativ auf Klassen**: Softmax gibt nur relative Anteile ohne einen Gesamtterm aus und kann völlige Unwissenheit nicht von reichlich Evidenz unterscheiden (die beiden Fälle können $u=1$ und $u=0.1$ entsprechen).
- **Die Lesart aus Einheit 10 hängt von Prototypen ab**: Die Prototypenschicht liefert Stützung aus Prototypenpositionen und Zugehörigkeiten und lässt sich nicht direkt auf ein Netzwerk anwenden, das nur Softmax-Wahrscheinlichkeiten ausgibt.
- **Keine gemeinsame Skala für zwei Netzwerke**: Gibt jedes der beiden Netzwerke einen Wahrscheinlichkeitsvektor aus, lässt `[0.5, 0.5]` nicht erkennen, wie stark die jeweilige Stützung ist, und zwischen Wahrscheinlichkeitsvektoren gibt es keine Konjunktionsoperation; Abschnitte 11.3 und 11.4 lesen jeden Bericht als Masse und fusionieren ihn dann.

### Einsichten dieser Einheit

- **Ausgangspunkt**: Abschnitt 11.1 entfernt das Softmax der letzten Schicht, verwendet eine nichtnegative Aktivierung, gibt pro Klasse eine nichtnegative Zahl $e_k$ aus und nimmt $\alpha_k=e_k+1$ und $S=\sum_k\alpha_k$ als Dirichlet-Parameter.
- **Drei Größen aus einer Ausgabe**: $b_k=e_k/S$ erfasst die relative Stützung, $u=K/S$ erfasst, was noch nicht festgelegt ist, und $S$ erfasst die Gesamtmenge.
- **Gleichmäßig auf die Klassen verteilt**: Bei gleichmäßiger Basisrate und Anfangskonzentration 1 ergibt gleichmäßiges Verteilen der Gesamtmengenmasse den Dirichlet-Mittelwert: $b_k+u/K=(e_k+1)/S$.
- **Punktweise lesbar**: $b_k$ und $u$ lassen sich direkt auf Bel/Pl zurückführen, die Konjunktionsregeln gelten wie gewohnt, und auch die Konfliktmasse lässt sich berechnen.
- **Umrechnung ändert die Skala nicht**: Softmax verliert die Skala, auf der die Gesamtmenge liegt; eine Umrechnung, die nur von paarweisen Differenzen abhängt, kann sie nicht wiederherstellen.

!!! important "Kernformel"
    $$b_k=\frac{e_k}{S},\qquad u=\frac{K}{S},\qquad S=\sum_k\alpha_k,\quad \alpha_k=e_k+1$$

### Grenzen und Kosten

- **Verluste zweier Evidenzgruppen**: Abschnitt 11.2 berechnet für die beiden Evidenzausgaben $(0,0)$ und $(9,9)$ (beide Vorhersagewahrscheinlichkeiten `[0.5,0.5]`) den quadratischen Fehlerverlust und erhält 0.6667 bzw. 0.5238.
- **Kleineres $u$ ist ungewiss**: Ob ein kleineres $u$ zuverlässiger ist, muss auf einer Holdout-Menge anhand von Rangfolge und Kalibrierung gesondert geprüft werden (Abschnitt 11.2).
- **Präferenz des quadratischen Fehlers**: Bei gleichem Mittelwert belohnt der quadratische Fehlerverlust eine größere Konzentration; Trainingsregularisierung, Evidenzaktivierungsfunktion und Verschiebung der Testmenge können das beobachtete $u$ beeinflussen (Abschnitt 11.2).
- **Umfang und Training**: Wenn der Klassifikationskopf nur Einzelpunkte und die Gesamtmenge zulässt, kann man die Masse nicht direkt $\{甲,乙\}$ zuweisen; soll die gleiche Vorhersagewahrscheinlichkeit erhalten bleiben, lässt sich die Masse nur wieder auf Einzelpunkte aufteilen, wodurch die Schranken der Einzelpunkte enger werden (Abschnitt 11.6); bei gemeinsamem Merkmalsextraktor benötigt die Verstärkung eine Datengrundlage (Abschnitt 11.4).

!!! warning "Leicht in die Irre zu führen"
    Dasselbe Paar `[0.5,0.5]` kann aus $u=1$ und aus $u=0.1$ stammen; bevor Sie anhand von $u$ eine Rangfolge für die Nachprüfung anfordern, prüfen Sie zuerst, ob die Fehlerrate auf der Holdout-Menge tatsächlich mit $u$ variiert.

## 11.1　Von nichtnegativen Ausgaben zur Dirichlet-Verteilung {#dirichlet}

Im Wahrscheinlichkeitsvektor gibt es keine Gesamtmenge; deshalb entfernt die letzte Schicht Softmax und verwendet stattdessen nichtnegative Aktivierungen wie ReLU oder Softplus, sodass jede Klasse eine nichtnegative Zahl ausgibt. Im Klassifikationsmodell von Sensoy et al. gibt das Netzwerk für $K$ Klassen je eine nichtnegative Zahl $e_k$ aus. Hier bezeichnet $K$ die Anzahl der Klassen. Mit gleichmäßiger Basisrate und Anfangskonzentration eins lautet der Dirichlet-Parameter jeder Klasse $\alpha_k=e_k+1$, und die Gesamtkonzentration ist $S=\sum_k\alpha_k$. Die Dirichlet-Verteilung beschreibt die Verteilung des gesamten Klassenwahrscheinlichkeitsvektors. Ihr Mittelwert ist

$$
\mathbb{E}[p_k]=\frac{\alpha_k}{S}.
$$

Schreibt man die Einzelklassenmasse als $b_k=e_k/S$ und die Gesamtmengenmasse als $u=K/S$, so ergibt gleichmäßiges Verteilen der Gesamtmengenmasse genau denselben Mittelwert.

$$
b_k+\frac{u}{K}=\frac{e_k+1}{S}.
$$

```pycon
>>> from dstz import Element, edl
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> opinions = edl.dirichlet([[0, 0], [9, 9]])
>>> opinions.probability.tolist(), opinions.uncertainty.tolist()
([[0.5, 0.5], [0.5, 0.5]], [[1.0], [0.1]])
>>> m = edl.to_evidence([9, 9], ["甲", "乙"])
>>> m[Element({"甲"})], m[Element({"甲", "乙"})], betp(m)[Element("甲")]
(0.45, 0.1, 0.5)

```

Die beiden Eingabezeilen enthalten die Evidenzen $(0,0)$ und $(9,9)$; nach Addition der Anfangskonzentration eins erhält man $(1,1)$ und $(10,10)$. Die Gesamtkonzentrationen der beiden Zeilen betragen 2 und 20, daher betragen die Gesamtmengenmassen $2/2=1$ bzw. $2/20=0.1$. Die Wahrscheinlichkeitsverteilung der ersten Zeile ist auf der Strecke der Zweiklassenentscheidung gleichmäßig, die zweite Zeile konzentriert sich um den Mittelpunkt. Beide geben Klasse A eine Vorhersagewahrscheinlichkeit von 50%. Erhält man nur ein Klassenlabel, bewertet man beide Vorhersagen mit der Rand-Likelihood $p(y\mid\alpha)=\alpha_y/S$; bei beiden beträgt sie $1/2$, die Bewertung ist also gleich. Ein kleineres $u$ als zuverlässiger zu deuten erfordert noch eine unabhängige Prüfung. [Sensoy, Kaplan und Kandemir 2018, Gl. (1)–(5)](https://arxiv.org/abs/1806.01768v3)

[![Beta(1, 1) ist gleichmäßig. Beta(10, 10) konzentriert sich um denselben Mittelwert 0.5.](../../assets/dirichlet.png){ .lesson-figure }](../../assets/dirichlet.png)

Die horizontale Achse zeigt die vom Modell vergebene Wahrscheinlichkeit für Klasse A, die vertikale die Wahrscheinlichkeitsdichte. Bei zwei Klassen ist die Randverteilung der Wahrscheinlichkeit der Klasse A die Beta-Verteilung in der Abbildung.

### 11.1.1　Die Basisrate in der subjektiven Logik {#opinion}

Eine binäre Meinung schreibt Stützung, Gegenstützung und Unentschiedenheit als $(b,d,u)$, deren Summe 1 ist. Verteilt man den unentschiedenen Anteil nach der Basisrate $a$ auf A, so lautet die projizierte Wahrscheinlichkeit $b+au$. Vergleichen Sie zwei Meinungen, die nach gleichmäßiger Aufteilung beide 0.5 für A ergeben. Ändert man die Basisrate für A von 0.5 auf 0.8, welche wird stärker beeinflusst? [Jøsang, Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1)

```pycon
>>> for support, unknown in [(0.0, 1.0), (0.45, 0.1)]:
...     print([round(support + base * unknown, 2) for base in (0.5, 0.8)])
[0.5, 0.8]
[0.5, 0.53]

```

Die Änderung der projizierten Wahrscheinlichkeit beträgt $(0.8-0.5)u$. Die unentschiedenen Anteile der beiden Meinungen sind 1 bzw. 0.1, daher betragen die Änderungen 0.3 bzw. 0.03. Hier wird nur die Projektionsfestlegung geändert, während die Meinung fest bleibt. Das obige `edl.dirichlet` verwendet die gleichmäßige Anfangskonzentration, bei der jede Klasse 1 hinzugefügt bekommt ($\alpha_k=e_k+1$).

## 11.2　Was geschieht mit einem anderen Verlust {#loss}

Abschnitt 11.1 liest $u$ als Grad der unzureichenden Evidenz, aber wie groß $e_k$ sein soll, bestimmt das Trainingsziel; ein anderer Verlust ergibt eine andere Kalibrierung, daher sollte man mit einer anderen Zielfunktion vergleichen. Angenommen, die wahre Klasse ist A und der Labelvektor $y=(1,0)$. Bei der erwarteten quadratischen Abweichung der Vorhersagewahrscheinlichkeit enthält der Beitrag jeder Klasse das Quadrat der Mittelwertabweichung und die Dirichlet-Varianz. Setze $\mu_k=\alpha_k/S$.

$$
\mathcal L=\sum_k (y_k-\mu_k)^2+\sum_k\frac{\mu_k(1-\mu_k)}{S+1}.
$$

Bei beiden Vorhersagen ist der erste Term 0.5, der zweite Term beträgt $0.5/3$ bzw. $0.5/21$. Hier wird `mse` verwendet und die KL-Regularisierung ausgeschaltet.

```pycon
>>> outputs = [[0, 0], [9, 9]]
>>> labels = [[1, 0], [1, 0]]
>>> edl.classification_loss(outputs, labels, kind="mse", kl_weight=0).round(4).tolist()
[0.6667, 0.5238]

```

Bei gleichem Mittelwert belohnt dieses Ziel eine größere Konzentration. Welche Regularisierung beim Training hinzukommt, wie die Evidenzaktivierungsfunktion gewählt wird und wie sich die Testmenge verschiebt, kann das beobachtete $u$ beeinflussen. Um zu prüfen, ob es Fehler erkennen kann, fixiert man Trainingsmenge und Modell, sortiert nach $u$ von klein nach groß, zeichnet auf der Holdout-Menge den Zusammenhang zwischen dem Anteil der behaltenen Stichproben und der Fehlerrate und vergleicht ihn mit der Sortierung nach maximaler Vorhersagewahrscheinlichkeit von groß nach klein. Für die Wahrscheinlichkeitskalibrierung prüft man zusätzlich die Trefferquote im selben Wahrscheinlichkeitsintervall. [Shen et al., Analyse von EDL](https://arxiv.org/abs/2402.06160) · [Juergens et al., Analyse der Verluste zweiter Ordnung](https://proceedings.mlr.press/v235/juergens24a.html)

## 11.3　Wie zwei Erkennungssysteme ein gemeinsames Urteil abgeben {#classifiers}

Die Evidenz eines einzelnen Modells ist vorhanden, aber zwei Berichte müssen zu einem zusammengeführt werden, und zwischen Wahrscheinlichkeitsvektoren gibt es keine Konjunktionsoperation. [Kapitel 27 der Anthologie](https://doi.org/10.1007/978-3-540-44792-4_27) behandelt die Kombination von Klassifikatoren in der Zeichenerkennung. Angenommen, beide Erkennungssysteme lesen das Zeichen A und drücken ihre beiden Berichte durch einfache Stützungsfunktionen mit Stützung 0.8 bzw. 0.6 aus. Sind die Quellen unabhängig, behalten beide Berichte der Gesamtmenge Massen von $0.2\times0.4=0.08$. Die übrigen drei Schnitte sind A, daher beträgt die Masse von A $1-0.08=0.92$.

```pycon
>>> from dstz import Evidence, ds_rule
>>> character, alphabet = Element({'甲'}), Element({'甲', '乙'})
>>> reader1 = Evidence({character: 0.8, alphabet: 0.2})
>>> reader2 = Evidence({character: 0.6, alphabet: 0.4})
>>> round(ds_rule(reader1, reader2)[character], 2)
0.92

```

Teilen beide Erkennungssysteme dieselbe Vorverarbeitung, kann ein Fleck sie gleichzeitig irren lassen. Vergleicht man zunächst auf fleckigen Stichproben die gemeinsame Fehlentscheidungshäufigkeit mit dem Produkt der beiden Fehlentscheidungshäufigkeiten, lässt sich beurteilen, ob die Unabhängigkeitsannahme sinnvoll ist. Im nächsten Abschnitt werden moderne Multi-View-Modelle verwendet, die die Masse direkt aus der Evidenzmenge jeder Ansicht konstruieren.

## 11.4　Wie zwei Ansichten zusammengeführt werden {#tmc}

Paarweises Schneiden funktioniert ebenfalls, kostet aber ein Produkt der Fokalelementzahlen beider Seiten; bei vielen Klassen muss man alles aufzählen. Behält man Einzelpunkte und Gesamtmenge, lässt sich die fusionierte Evidenz direkt in einem Tensor berechnen. Seien $e_k$ und $f_k$ die Evidenz der Klasse $k$ in den beiden Ansichten. Die Einzelklassenmasse nach der Konjunktion stammt aus drei Termen: „Einzelklasse mit derselben Einzelklasse“, „Einzelklasse mit Gesamtmenge“ und „Gesamtmenge mit Einzelklasse“. Aus $b_k=e_k/S$ und $u=K/S$ erkennt man, dass sich die Evidenz aus dem Massenverhältnis $K b_k/u$ zurückgewinnen lässt. Teilt man die Summe dieser drei Terme durch das Produkt der beiden Gesamtmengenmassen, kürzt sich der Normierungsfaktor. Multipliziert man noch mit der Klassenzahl, erhält man

$$
e_k^{\mathrm{fused}}=e_k+f_k+\frac{e_k f_k}{K}.
$$

```pycon
>>> views, classes = [[2, 0], [0, 2]], ["甲", "乙"]
>>> fused = edl.fuse_views(views)
>>> fused.tolist()
[2.0, 2.0]
>>> first, second = (edl.to_evidence(v, classes) for v in views)
>>> edl.to_evidence(fused, classes) == ds_rule(first, second)
True
>>> edl.fuse_views([[2, 0], [2, 0]]).tolist()
[6.0, 0.0]

```

Wenn die beiden Ansichten A bzw. B stützen, sind die Kreuzterme $e_k f_k/K$ jeder Klasse null, und die fusionierte Evidenz ist $(2,2)$. In der letzten Zeile wird dieselbe Ansicht wiederholt eingegeben, und die Evidenz von A steigt auf $2+2+2\times2/2=6$. Teilen sich die beiden Ansichten einen Merkmalsextraktor, ist zu prüfen, ob diese Verstärkung eine Datengrundlage hat. Man kann eine kopierte Ansicht als Kontrolle verwenden und den Gewinn der echten zweiten Ansicht vergleichen. [TMC von Han et al.](https://arxiv.org/abs/2102.02051) · [Sechs-Ansichten-Daten und Trainingsimplementierung](../learning.md)

### 11.4.1　Was fehlt, wenn man beim Training nur das Fusionsergebnis betrachtet {#joint-loss}

Die beiden Meinungen oben stützen A bzw. B. Addiert man gemäß dem Evidenzvektor des vorigen Abschnitts $[2,0]$ bzw. $[0,2]$ jeweils 1, lauten die Konzentrationsvektoren der beiden Ansichten $\alpha=[3,1]$ und $[1,3]$; die fusionierte Evidenz $[2,2]$ plus 1 ergibt $\alpha=[3,3]$. Angenommen, der wahre Wert ist A, und gemäß [Han et al., Gl. (8)–(11)](https://arxiv.org/abs/2102.02051v1) wird die KL-Regularisierung vorübergehend ausgeschaltet. Der Verlust jeder Meinung ist $\psi(S)-\psi(\alpha_{\text{A}})$. Für positive ganzzahlige Parameter nutzt man $\psi(i+1)-\psi(i)=1/i$ und muss nur die Kehrwerte von $\alpha_{\text{A}}$ bis $S-1$ addieren.

```pycon
>>> alphas = [[3, 1], [1, 3], [3, 3]]
>>> losses = [sum(1/i for i in range(a, a+b)) for a, b in alphas]
>>> [round(value, 4) for value in losses]
[0.3333, 1.8333, 0.7833]
>>> round(sum(losses), 4)
2.95

```

Betrachtet man nur den Fusionsverlust 0.7833, lässt sich nicht erkennen, welche Ansicht die Evidenz der falschen Klasse zugewiesen hat. Das gemeinsame Training bezieht alle drei Verluste ein; die zweite Ansicht trägt am meisten bei. Im [Multi-View-Trainingsbeispiel](../learning.md) kann man mit `multiview_loss` die KL-Regularisierung wieder hinzufügen.

## 11.5　Ändert eine andere Fusionsregel die Klassifikationswahrscheinlichkeiten? {#view-conflict}

Eine andere Fusionsregel ändert, wohin die Konfliktmasse fällt, während die Entscheidungswahrscheinlichkeit nach gleichmäßigem Verteilen der Gesamtmengenmasse darauf möglicherweise nicht reagiert. Kehren wir zu den beiden gegensätzlichen Ansichten zurück. Jede Ansicht gibt die Hälfte ihrer Masse der von ihr gestützten Klasse und behält die andere Hälfte in der Gesamtmenge. Von den vier Schnittpaaren ist eines leer, die Konfliktmasse beträgt 0.25. Verwendet man die Yager-Regel, die diesen Teil auf die Gesamtmenge überträgt, und betrachtet die Ausgaben der beiden Modelle.

```pycon
>>> from dstz.evpiece import yager_rule
>>> normalized = ds_rule(first, second)
>>> transferred = yager_rule(first, second, frame=set(classes))
>>> for result in (normalized, transferred):
...     print(betp(result)[Element("甲")], round(result[Element(set(classes))], 4))
0.5 0.3333
0.5 0.5

```

Die Dempster-Regel teilt die drei nichtleeren Massen jeweils durch 0.75, die Gesamtmengenmasse ist $0.25/0.75=1/3$. Die Yager-Regel addiert den Konflikt zur Gesamtmenge, die Gesamtmengenmasse beträgt $0.25+0.25=0.5$. In beiden Ergebnissen sind die Massen von A und B symmetrisch; nach gleichmäßigem Verteilen der Gesamtmengenmasse beträgt die Entscheidungswahrscheinlichkeit von A in beiden Fällen 0.5. Fordert das System eine manuelle Prüfung an, wenn die Gesamtmengenmasse 0.4 überschreitet, gelangt nur das zweite Ergebnis in die Prüfung. Diese Schwelle ist eine Annahme der Übung. Siehe zurück zu den [Kombinationsregeln in Einheit 5](conflict.md) und finden Sie, wohin die Konfliktmasse von 0.25 jeweils gelangt.

## 11.6　Kann das Netzwerk in der Drei-Klassen-Klassifikation „A oder B“ allein ausdrücken? {#power-set}

Mit einer Evidenz pro Klasse plus der Gesamtmenge lässt sich Masse nur auf Einzelpunkte und die Gesamtmenge legen; um „A oder B“ zu modellieren, muss man Fokalelemente zulassen, die keine Einzelpunkte sind. Kommt die dritte Klasse C hinzu und möchte man „A oder B“ eine Masse von 0.6 geben, während der Rest 0.4 in der Gesamtmenge bleibt: Kann ein Klassifikationskopf, der nur Einzelklassen und die Gesamtmenge zulässt, die ursprünglichen Schranken bewahren und gleichzeitig die Vorhersagewahrscheinlichkeiten erhalten?

```pycon
>>> from dstz import Evidence, bel, pl
>>> pair = Element({"甲", "乙"})
>>> group = Evidence({pair: 0.6, Element({"甲", "乙", "丙"}): 0.4})
>>> restricted = edl.to_evidence([2.25, 2.25, 0], ["甲", "乙", "丙"])
>>> class_a = Element({"甲"})
>>> for result in (group, restricted):
...     print([round(betp(result)[Element(k)], 4) for k in "甲乙丙"])
...     print(round(float(bel(class_a, result)), 2), round(float(pl(class_a, result)), 2))
[0.4333, 0.4333, 0.1333]
0.0 1.0
[0.4333, 0.4333, 0.1333]
0.3 0.7

```

Die zweite Methode teilt 0.6 gleichmäßig auf A und B auf und lässt die Gesamtmengenmasse bei 0.4. Aus $e_k=K b_k/u$ zurückgerechnet beträgt die Evidenz beider Klassen $3\times0.3/0.4=2.25$. Die Entscheidungswahrscheinlichkeit von A bleibt $0.3+0.4/3\approx0.4333$, aber die untere Schranke von A steigt auf 0.3 und die obere Schranke sinkt auf $0.3+0.4=0.7$. Will man die drei Einzelpunktschranken der ersten Methode bewahren, müssen die drei Einzelpunktmassen der zweiten Methode alle null sein, und man kann nur 1 der Gesamtmenge geben, was die Vorhersagewahrscheinlichkeit von C auf ein Drittel treibt. Dieser Widerspruch entsteht durch die zulässigen Fokalelemente der Ausgabe. Lesen Sie mit diesem Beispiel das Power-Set Network von Zhou et al. auf der BELIEF 2026 und prüfen Sie, wie die Klassifikationskanäle auf ineinandergreifende Fokalelemente abgebildet werden und wie die Autoren die Unsicherheitsfilterung beurteilen. [Zusammenfassung und Original](https://doi.org/10.1007/978-3-032-41960-6_9)

## 11.7　Regressionsvariante: Lässt sich dieselbe Vorhersageverteilung in zwei Varianzen zerlegen? {#regression}

Kontinuierliche Ausgaben haben keine Klassen, denen man Evidenz zuweisen kann, und die Vorhersagevarianz mischt Beobachtungsrauschen mit der Unsicherheit des Mittelwerts. Im normal-inversen Gamma-Modell sind die Parameter der Reihe nach Position $\gamma$, Präzisionsgewicht des Mittelwerts $\nu$, Form $\alpha$ und Skala $\beta$. Die Vorhersageverteilung ist eine Student-t-Verteilung mit $2\alpha$ Freiheitsgraden, Position $\gamma$ und quadrierter Skala $\beta(1+\nu)/(\nu\alpha)$. Setze $\gamma=0,\alpha=2$ und probiere zwei verschiedene Paare von $\nu,\beta$.

```pycon
>>> for params in ([0, 1, 2, 1], [0, 3, 2, 1.5]):
...     prediction = edl.regression_prediction(params)
...     print(float(prediction.aleatoric), float(prediction.epistemic))
1.0 1.0
1.5 0.5

```

**Lösung.** Beide Gruppen haben 4 Freiheitsgrade und quadrierte Skala 1. Bei $d>2$ Freiheitsgraden ist die Varianz der Student-t-Verteilung gleich der quadrierten Skala mal $d/(d-2)$, daher beträgt die Gesamtvarianz in diesem Beispiel jeweils 2. Die Zerlegung in Datenrauschvarianz $\beta/(\alpha-1)$ und Mittelwertvarianz $\beta/[\nu(\alpha-1)]$ unterscheidet sich jedoch. Die beiden Parametersätze liefern dieselbe Vorhersageverteilung, aber eine unterschiedliche Zerlegung; das zeigt, dass allein aus der Vorhersageverteilung oder der Likelihood derselben Beobachtung die Varianzzerlegung nicht eindeutig bestimmt ist, sondern wiederholte Messungen, eine Änderung des Trainingsstichprobenumfangs oder zusätzliche Annahmen erfordert. Um die Zerlegung zu prüfen, kann man bei fester Eingabe Wiederholungsmessungen durchführen und dann die Trainingsstichprobenzahl variieren, um die Reaktion beider Terme zu beobachten. [Amini et al. 2020](https://arxiv.org/abs/1910.02600)

### 11.7.1　Gleiche Vorhersageverteilung, gleicher Regressionsverlust? {#der-loss}

Man verwende die beiden Parametersätze von oben. Die Vorhersagedichte ist gleich, und auch die negative Log-Likelihood für dieselbe Beobachtung ist gleich. [Amini et al., Gl. (8)–(10)](https://arxiv.org/abs/1910.02600v2) fügt zusätzlich $\lambda |y-\gamma|(2\nu+\alpha)$ hinzu. Setze $\lambda=1$ und prüfe, ob der Regularisierungsterm die beiden unterscheiden kann.

```pycon
>>> for y in (0, 1):
...     print([abs(y - gamma)*(2*nu + alpha)
...            for gamma, nu, alpha, beta in ([0, 1, 2, 1], [0, 3, 2, 1.5])])
[0, 0]
[4, 8]

```

Trifft die Vorhersage genau, ist der Verlust bei beiden Parametersätzen gleich. Bei einer absoluten Abweichung von 1 beträgt der Regularisierungsterm 4 bzw. 8, und der Gesamtverlust der zweiten Gruppe ist um 4 höher. Im [Regressions-Trainingsbeispiel](../learning.md) kann man mit `regression_loss` die Gesamtverluste bei Regularisierungskoeffizient 0 und 1 vergleichen.

Von der [Verwendung der Klassifikationsausgabe](../functions/edl.md#usage-dstz.edl.dirichlet) aus gelangen Sie zu [dirichlet](../../api/edl.md#dstz.edl.dirichlet), [classification_loss](../../api/edl.md#dstz.edl.classification_loss) und [fuse_views](../../api/edl.md#dstz.edl.fuse_views). Während des Trainings bleiben die Backend-Tensoren erhalten. `to_evidence` wandelt eine einzelne Stichprobe in Python-Floats um und eignet sich für Abfragen nach der Inferenz. Die beiden Varianzterme der Regressionsparameter lassen sich bei [regression_prediction](../../api/edl.md#dstz.edl.regression_prediction) prüfen.

Zwei Kosten: Die Größenordnung der Evidenz wird durch den Verlust bestimmt, und $u$ muss auf einer Holdout-Menge anhand von Rangfolge und Kalibrierung geprüft werden; wenn der Klassifikationskopf nur Einzelpunkte und die Gesamtmenge annimmt, kann er „A oder B“ nicht direkt darstellen, und bei gleicher Vorhersagewahrscheinlichkeit werden die Schranken der Einzelpunkte enger. Das nächste Kapitel behandelt Maße: wie die Streuung der Masse über Fokalelementbezeichnungen und die Zahl der Kandidaten innerhalb eines Fokalelements zu einer Unsicherheitszahl zusammengesetzt werden.

## 11.8　Verwandte Ressourcen {#resources}

Verwenden Sie [die Dirichlet-Verteilung von PyTorch](https://docs.pytorch.org/docs/stable/distributions.html#dirichlet) als Kontrolle. Geben Sie den Konzentrationsvektor und sein Zehnfaches an `Dirichlet` und vergleichen Sie `mean` und `variance` der beiden Objekte. Der Mittelwert ist gleich; welche Gruppe ist stärker konzentriert?

## 11.9　Literaturverzeichnis (References) {#references}

1. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
2. Audun Jøsang (2016). [Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1). *Springer*.
3. Maohao Shen et al. (2024). [Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160). *arXiv*, 2402.06160.
4. Mira Juergens et al. (2024). [Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html). *Proceedings of Machine Learning Research*, 235, 22624–22642.
5. Galina Rogova (2008). [Combining the Results of Several Neural Network Classifiers](https://doi.org/10.1007/978-3-540-44792-4_27). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 683–692.
6. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
7. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
8. Alexander Amini et al. (2020). [Deep Evidential Regression](https://arxiv.org/abs/1910.02600v2). *arXiv*, 1910.02600v2.
9. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
10. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.

[Nächste Einheit　Unsicherheit und Informationsgehalt](information.md) · [Lernpfad](index.md)
