---
title: Deng-Entropie in Formel und Python · Unsicherheit in der Evidenztheorie
description: Shannon-Entropie, gewichtete Hartley-Nichtspezifität und Deng-Entropie für dieselbe Menge von Fokalelementen berechnen, vergleichen, wie die drei Maße die Größe der Kandidatenmenge behandeln, und die Maximum-Entropie-Verteilung herleiten.
image: assets/entropy.png
---

# 12　Unsicherheit und Informationsgehalt

!!! abstract "Kernpunkte dieses Kapitels"
    - **Frage**: Wie unsicher ist eine Massenfunktion, gemessen durch eine einzige Zahl, die zugleich die Streuung der Fokalelement-Bezeichnungen und die Zahl der Kandidaten innerhalb der Fokalelemente erfasst?
    - **Leitfragen**: Wie lässt sich die Streuung der Fokalelement-Bezeichnungen und wie die Zahl der Kandidaten im Inneren eines Fokalelements je als Größe schreiben? Damit ein Term nur die Streuung der Bezeichnungen und der andere nur die interne Größe zählt, was soll im Logarithmus stehen? Wann wird die Zahl der inneren Zustände als Teilmengenzahl gezählt, wann als Permutationszahl?
    - **Vorgehen**: $H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$ addiert beide Terme in derselben Formel, wobei $g(A)$ von der Benutzerin oder dem Benutzer vorgegeben wird.
    - **Grenzen**: Fokalelemente sind nichtleer, die Massen sind normiert, summiert wird über Fokalelemente mit positiver Masse, Logarithmen zur Basis 2; die obere Schranke hängt zusätzlich von der Familie der Fokalelemente ab.

**Aufbau dieses Kapitels**

```mermaid
mindmap
  root((Unsicherheit und Informationsgehalt))
    12.1 Zwei Zufallsfragen
      Streuung der Bezeichnungen H
      Interne Größe N
    12.2 Zahl innerer Zustände
      Nichtleere Teilmengen zählen
      Geordnete Ereignisse über Permutationen
    12.3-12.4 Maximum und Schranke
      Masse proportional zur Zustandszahl
      Schranke variiert mit der Familie
    12.5 Varianz und Temperatur
      Informationsvarianz
      Temperaturtransformation
    Grenzen und Kosten
      Zählweise muss einheitlich sein
```

### Rückblick auf die vorherigen Einheiten

Die ersten elf Einheiten schreiben eine Evidenz als Massenfunktion $m$: Die Masse wird auf mehrere Kandidatenmengen (Fokalelemente) verteilt, und die Massen der Fokalelemente summieren sich zu 1. Bei der Abfrage eines Ereignisses $A$ addiert man die Massen der vollständig in $A$ liegenden Fokalelemente zur unteren Schranke $\operatorname{Bel}(A)$ und die Massen der $A$ schneidenden Fokalelemente zur oberen Schranke $\operatorname{Pl}(A)$ (Einheit 1); das Radar gibt Regen 0.6 und der Gesamtmenge 0.4, woraus man für Regen die untere Schranke 0.6 und die obere Schranke 1 abliest, während die Bodenstation Sonne 0.3 und der Gesamtmenge 0.7 gibt. Einheit 4 multipliziert die Fokalelemente zweier Berichte paarweise und fasst sie nach Schnittmengen zusammen; die Masse mit leerem Schnitt wird als $K=0.6\times0.3=0.18$ notiert, jeder nichtleere Term wird durch $1-K=0.82$ geteilt; die Einheiten 7 bis 11 erzeugen solche Tabellen dann aus Likelihoods, Regeln, Beziehungstabellen, nächsten Nachbarn und Netzausgaben.

All diese Ablesungen beziehen sich nur auf ein Ereignis oder ein Paar von Eingaben: Schranken durchlaufen die Teilmengentabelle je Ereignis, und die Konfliktmasse bemisst nur den Teil, dessen Schnitt nach der Paarung leer ist. Keine davon ist eine Zahl für die Unsicherheit der gesamten Evidenz. Ist die Masse auf mehrere Fokalelemente gestreut, ist es schwerer zu erraten, welches Fokalelement die Masse trägt; ist die Masse auf ein großes Fokalelement konzentriert, ist es schwerer zu erraten, welcher Kandidat darin der richtige ist; für diese beiden Unsicherheiten gab es bisher keine eigene Definition und keine Möglichkeit, sie in eine Formel zu schreiben, und auch wie viele Zustände in einem Fokalelement zu zählen sind, war nicht festgelegt.

### Bisherige Einschränkungen

- **Ablesung je Ereignis**: Das Radar gibt 0.6 dem Regen und 0.4 der Gesamtmenge; Bel/Pl aus Einheit 1 liest für Regen nur die untere Schranke 0.6 und die obere Schranke 1 ab, und jede Abfrage eines Ereignisses verlangt einen Durchlauf der Teilmengentabelle; nach der Kombination mit der Bodenstation in Einheit 4 beträgt die Masse der leeren Menge 0.18. Keine davon ist eine Ablesung der Unsicherheit der gesamten Evidenz.
- **Die beiden Terme laufen gegenläufig**: Geht die gesamte Masse an $\{甲,乙\}$, so ist die Streuung der Bezeichnungen 0 und die interne Größe 1; teilt man die Masse zu je 0.5 auf $\{甲\}$ und $\{乙\}$ auf, so sind die beiden Terme 1 und 0 (12.1). Die beiden Terme ordnen in entgegengesetzter Reihenfolge, und auch nebeneinander gelesen ergeben sie keine einzige Zahl.
- **Verschiedene Stichproben**: Die Streuung der Bezeichnungen zieht Fokalelement-Bezeichnungen, die interne Größe zieht zuerst ein Fokalelement und schaut dann, wie viele Kandidaten darin noch vorliegen; die beiden Experimente ziehen verschiedene Objekte, und eine feinere Schätzung des einen kann das andere nicht ersetzen. Im Beispiel von 12.1 ordnen die beiden Maße entgegengesetzt.
- **Kein Zählen im Inneren**: Der bisherige Text behandelte ein Fokalelement nur als Menge von Mitgliedern, und wie viele unterscheidbare Zustände ein Fokalelement der Größe $k$ im Inneren hat, war nicht definiert; 12.2 schreibt entweder die Zählung über Teilmengen ($2^k-1$) oder die Zählung über Permutationen in $g(A)$, und die beiden Zählweisen liefern verschiedene Zahlen.

### Einsichten dieses Kapitels

- **Zahl der inneren Zustände**: Eine Menge der Größe $k$ hat $2^k-1$ nichtleere Teilmengen; schreibt man diese Zahl als $g(A)$ als Zahl der inneren Zustände in den Logarithmusterm von $H_g$, dann bestimmt das $g(A)$ der einzelnen Fokalelemente die Größenordnung des zweiten Terms.
- **Beide Terme bestehen nebeneinander**: $H(m)$ zählt, wie die Bezeichnungen der Fokalelemente verteilt sind, und der innere Logarithmusterm $\sum_A m(A)\log_2 g(A)$ zählt, wie viele unterscheidbare Zustände jedes Fokalelement im Inneren hat; in $H_g$ geschrieben, werden die beiden Terme in derselben Formel addiert, ohne dass man eine weitere Zusammenführungsfunktion wählen müsste. $N(m)$ ist nur der innere Term bei $g(A)=|A|$ und nicht dasselbe wie der innere Term der Deng-Entropie.
- **Deng-Entropie**: Mit $g(A)=2^{|A|}-1$ erhält man, wenn die gesamte Masse auf $\{甲,乙\}$ liegt, $\log_2 3\approx1.585$ Bit; teilt man sie auf zwei Einzelpunkte auf, so ist $H=1$ und $N=0$, die beiden Terme ordnen entgegengesetzt.
- **Geordnete Ereignisse**: Stattdessen verwendet man die Zahl aller nichtleeren partiellen Permutationen in einem geordneten Ereignis der Länge $k$, $\sum_{j=1}^k k!/(k-j)!$; 甲, 乙, 甲乙, 乙甲 ergeben zusammen 4 innere Zustände, und dasselbe Atompaar liefert 2 Bit.
- **Optimale Verteilung**: Mit $Z=\sum_A g(A)$ und $p_g(A)=g(A)/Z$ über die zulässige Familie von Fokalelementen ist $H_g$ gleich $\log_2 Z$ minus der KL-Divergenz zwischen $m$ und $p_g$, das Maximum ist daher $\log_2 Z$.

!!! important "Kernformel"
    $$H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$$

    Die Deng-Entropie nimmt $g(A)=2^{|A|}-1$; die RPS-Entropie nimmt die Zahl der nichtleeren partiellen Permutationen.

### Grenzen und Kosten

- **Konventionen**: Summiert wird nur über Fokalelemente mit positiver Masse; Shannon-Entropie, Nichtspezifität und Permutationsmengen-Entropie überspringen automatisch Terme mit Masse null, während `deng_entropy` und `information_var` verlangen, dass Platzhalter mit Masse null vor der Eingabe entfernt werden, sonst lösen sie `ValueError` aus; Logarithmen zur Basis 2, Einheit Bit; $g(A)$ wird von der Benutzerin oder dem Benutzer vorgegeben.
- **Zählweise**: Dasselbe binäre Fokalelement ergibt bei vollständig konzentrierter Masse nach Teilmengenzählung 1.585 Bit und nach Permutationszählung 2 Bit; zwei Evidenzen lassen sich nur unter derselben Zählweise vergleichen.
- **Die obere Schranke hängt von der Familie der Fokalelemente ab**: Bei drei Atomen gibt es auf der Mengenseite insgesamt 19 innere Zustände und auf der Permutationsseite 117, die oberen Schranken betragen 4.2479 Bit und 6.8704 Bit; verwendet man nur die einzelne dreielementige Menge, erhält man $\log_2 7$, was um 1.4406 Bit unter der mengenseitigen Schranke $\log_2 19$ liegt. Treten tatsächlich nur einige Fokalelemente auf, rechnet man $Z$ über die zulässigen Fokalelemente neu.
- **Die drei Maße haben verschiedene Schwerpunkte**: Sie sind keine drei Näherungen derselben Größe; im Beispiel von 12.1 ordnen Streuung der Bezeichnungen und interne Größe entgegengesetzt, und nach dem Wechsel geordneter Ereignisse auf die Permutationszählung ändert sich die Entropie desselben binären Fokalelements von 1.585 Bit auf 2 Bit (12.2). Das Zusammenführen zwischen Permutationen und die Graphenfokalelemente bleiben der nächsten Einheit vorbehalten.

!!! warning "Leicht in die Irre"
    Teilmengen- oder Permutationszählung verändert die Entropie: Dasselbe binäre Fokalelement ergibt bei vollständig konzentrierter Masse nach Mengenzählung 1.585 Bit und nach Permutationszählung 2 Bit; man vereinheitliche die Zählweise vor dem Vergleich.
## 12.1　Zwei verschiedene Zufallsfragen {#_1}

Die beiden Maße entsprechen je einem Zufallsexperiment; dieser Abschnitt trennt sie zunächst: Das eine zieht die Bezeichnung eines Fokalelements, das andere zieht zuerst ein Fokalelement und schaut dann, wie viele Kandidaten darin noch verbleiben. Angenommen, die Fokalelemente sind nichtleer und die Massen normiert. Logarithmen zur Basis 2, Einheit Bit. Summiert wird nur über Fokalelemente mit positiver Masse. Betrachtet man die Bezeichnung des Fokalelements selbst als Ergebnis einer Ziehung, so misst die Shannon-Entropie die Streuung der Bezeichnungen.

$$
H(m)=-\sum_A m(A)\log_2 m(A).
$$

Die gewichtete Hartley-Nichtspezifität berechnet dagegen die logarithmische Größe, die nach Erhalt eines Fokalelements zur Unterscheidung seiner Kandidaten nötig ist.

$$
N(m)=\sum_A m(A)\log_2 |A|.
$$

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.stat.moment import shannon_entropy, nonspecificity, deng_entropy, rps_entropy
>>> pair = Evidence({Element({"甲", "乙"}): 1.0})
>>> split = Evidence({Element({"甲"}): 0.5, Element({"乙"}): 0.5})
>>> for item in (pair, split):
...     print([round(float(f(item)), 3) for f in (shannon_entropy, nonspecificity, deng_entropy)])
[0.0, 1.0, 1.585]
[1.0, 0.0, 1.0]

```

Die erste Zeile hat nur ein Fokalelement, daher $H=0$. Dieses Fokalelement enthält zwei Atome, daher $N=\log_2 2=1$. In der zweiten Zeile treten die beiden Fokalelemente mit gleicher Wahrscheinlichkeit auf, daher $H=1$. Jedes Fokalelement enthält nur ein Atom, daher $N=0$. Die dritte Spalte ist die Deng-Entropie des nächsten Abschnitts. [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) · [Dubois und Prade 1987](https://doi.org/10.1016/0165-0114%2887%2990088-1)

[![Shannon-Entropie und Nichtspezifität ordnen das Paar und die beiden Einzelpunkte entgegengesetzt.](../../assets/entropy.png){ .lesson-figure }](../../assets/entropy.png)

## 12.2　Die innere Struktur in die Formel aufnehmen {#_2}

Sind die beiden Terme getrennt, muss man beim Bewerten einer Evidenz noch selbst ein Experiment auswählen; schreibt man sie in dieselbe Formel, muss man zuerst angeben, woher die Zahl der inneren Zustände stammt. Eine Menge der Größe $k$ hat $2^k-1$ nichtleere Teilmengen. Die Deng-Entropie setzt diese Zahl in die Definition des Informationsgehalts ein. Bezeichnet man mit $g(A)$ die gewählte Zahl der inneren Zustände, so zeigt die Entwicklung der folgenden Formel den Shannon-Term von eben und die mit der Masse gewichteten Logarithmen der Zahl der inneren Zustände: Hier ist der innere Term $\sum_A m(A)\log_2 g(A)$ bei $g(A)=|A|$ gleich $N(m)$; die Deng-Entropie nimmt $g(A)=2^{|A|}-1$, deren innerer Term sich von $N(m)$ unterscheidet.

$$
H_g(m)=-\sum_A m(A)\log_2\frac{m(A)}{g(A)}
=H(m)+\sum_A m(A)\log_2 g(A).
$$

Mit $g(A)=2^{|A|}-1$ sind die drei nichtleeren Teilmengen einer zwei-elementigen Menge die beiden Einzelpunkte 甲 und 乙 sowie die Menge selbst. Ist die gesamte Masse auf diese Menge konzentriert, so beträgt die Deng-Entropie $\log_2 3\approx1.585$ Bit. Für geordnete Ereignisse ohne wiederholte Atome ergibt ein Ereignis der Länge $k$, wenn man alle nichtleeren partiellen Permutationen mitzählt, $\sum_{j=1}^k k!/(k-j)!$ Zustände. 甲, 乙, 甲乙, 乙甲 sind zusammen vier, also 2 Bit. Diese Wahl zeigt, wie das Maß die Struktur im Inneren eines Fokalelements betrachtet. [Deng 2016](https://doi.org/10.1016/j.chaos.2016.07.014) · [Chen und Deng, Permutationsmengen-Entropie](https://doi.org/10.1080/03610926.2023.2173975)

```pycon
>>> ordered = Evidence({Element(("甲", "乙")): 1.0})
>>> round(rps_entropy(ordered), 3)
2.0
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution, max_rps_entropy_distribution
>>> unordered_max = max_deng_entropy_distribution(2)
>>> ordered_max = max_rps_entropy_distribution(2)
>>> sorted(round(v, 3) for v in unordered_max.values())
[0.2, 0.2, 0.6]
>>> sorted(round(v, 3) for v in ordered_max.values())
[0.1, 0.1, 0.4, 0.4]

```

## 12.3　Bei maximaler Entropie: Wie ändert sich die Fokalelementmasse mit der Zahl der inneren Zustände {#_3}

Über den Vergleich zweier Evidenzen hinaus bleibt in diesem Kapitel noch ein Optimierungsproblem offen: Welche Massenverteilung ist am unsichersten, wenn die Familie der Fokalelemente festliegt? Man fixiere die endliche Familie zulässiger Fokalelemente und positive Zahlen $g(A)$. Mit $Z=\sum_A g(A)$ setze man $p_g(A)=g(A)/Z$. Setzt man $g(A)=Zp_g(A)$ zurück ein, so erhält man

$$
H_g(m)=\log_2 Z-D_{\mathrm{KL}}(m\Vert p_g).
$$

wobei

$$
D_{\mathrm{KL}}(m\Vert p_g)=\sum_{A:\,m(A)>0}m(A)\log_2\frac{m(A)}{p_g(A)}.
$$

Die KL-Divergenz hat hier die Basis 2, ist nichtnegativ und nur dann null, wenn die beiden Verteilungen übereinstimmen. Das Maximum ist daher $\log_2 Z$, und die optimale Masse ist proportional zur Zahl der Zustände. Bei zwei Atomen haben die drei nichtleeren Mengenfokalelemente die $g$-Werte $1$, $1$, $3$ der Reihe nach, also $Z=5$; die Gewichte der Permutationen sind $1$, $1$, $4$, $4$, also $Z=10$. Der Normierungsnenner der Mengenverteilung ist daher 5, der der Permutationsverteilung 10. [Maximum der Permutationsmengen-Entropie](https://arxiv.org/abs/2203.11941) · [Zhan et al. zu verallgemeinerter Informationsentropie und Informationsdimension](https://doi.org/10.1016/j.chaos.2024.114976)

## 12.4　Die Entropie eines Fokalelements und die obere Schranke des gesamten Rahmens {#maximum}

Die optimale Verteilung des vorigen Abschnitts setzt eine feste Familie von Fokalelementen voraus; öffnet man die Familie, wird die obere Schranke zu einer Funktion der Rahmengröße. Drei Atome bilden ein Fokalelement mit Masse 1. Dieses Fokalelement hat 7 nichtleere Teilmengen, die Deng-Entropie beträgt $\log_2 7$. Wie viel höher kann die obere Schranke noch gehen, wenn man die Masse auf beliebige nichtleere Teilmengen des Rahmens verteilen darf?

| Fokalelementgröße | Zahl der Mengen × Zustände je Menge | Zahl der Permutationen × Zustände je Permutation |
| --- | ---: | ---: |
| 1 | 3 × 1 | 3 × 1 |
| 2 | 3 × 3 | 6 × 4 |
| 3 | 1 × 7 | 6 × 15 |
| Summe | 19 | 117 |

Die Spalte der Mengen lässt sich auch auf andere Weise zählen. Man wähle ein Fokalelement $S$ und darin eine nichtleere Teilmenge $T$. Jedes Atom hat drei mögliche Orte: außerhalb von $S$, innerhalb von $S$ aber außerhalb von $T$, sowie innerhalb von $T$. Zieht man den Fall ab, dass $T$ leer ist, erhält man $3^n-2^n$. Schreibt man „außerhalb von $S$“ als $-1$ (falsch), „innerhalb von $S$ aber außerhalb von $T$“ als $1$ (wahr) und „innerhalb von $T$“ als $0$ (halbst wahr), so erkennt man, warum [die dreiwertige Kodierung der maximalen Deng-Entropie](../structure.md) in jeder Zeile mindestens eine 0 hat. Diese Einschränkung stammt aus dem hiesigen Zählproblem; beim Aufzeichnen alltäglicher Beobachtungen darf man weiterhin vollständig wahre oder vollständig falsche Urteile behalten.

Man vergleiche drei Prüfarten. Zuerst nimmt man den Logarithmus der Summen in der Tabelle, dann übergibt man nur die Atomzahl und erhält die obere Schranke, schließlich erzeugt man Verteilungen, die die obere Schranke erreichen, und berechnet die Entropie Term für Term.

```pycon
>>> import math
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> [round(math.log2(count), 4) for count in (19, 117)]
[4.2479, 6.8704]
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(deng_entropy(max_deng_entropy_distribution(3)), max_deng_entropy(3))
True
>>> math.isclose(rps_entropy(max_rps_entropy_distribution(3)), max_rps_entropy(3))
True
>>> round(max_deng_entropy(3) - math.log2(7), 4)
1.4406

```

Nur die eine dreielementige Menge zu verwenden bleibt um etwa 1.44 Bit unter der mengenseitigen Schranke. Man vergleiche [max_deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy) und [max_rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy) und sehe nach, welche Funktion die Differenz von Potenzen verwendet und welche nach der Länge rekursiv rechnet. Können tatsächlich nur ein Teil der Fokalelemente der Tabelle auftreten, so berechnet man $Z$ über die zulässigen Fokalelemente neu.

## 12.5　Informationsvarianz und Temperaturtransformation {#temperature}

Die Deng-Entropie ist der mit der Masse gewichtete Mittelwert des Informationsgehalts der einzelnen Fokalelemente, und derselbe Mittelwert kann aus sehr unterschiedlichen Einzelwerten stammen. A und AB haben je die Hälfte der Masse. Verteilt man gleichmäßig auf die nichtleeren Teilmengen, so beträgt die Einheitsmasse von A $1/2$ und die von AB $1/6$. Nimmt man von beiden den negativen Logarithmus, unterscheidet sich der Informationsgehalt um $\log_2 3$ Bit. Bei gleichem Gewicht ist die Informationsvarianz genau das Quadrat dieser Differenz geteilt durch vier.

```pycon
>>> from dstz.math.stat.moment import information_var
>>> from dstz.evpiece import temperature_transformation
>>> single, pair = Element({'A'}), Element({'A', 'B'})
>>> source = Evidence({single: 0.5, pair: 0.5})
>>> round(information_var(source), 4)
0.628
>>> for exponent in (0, 1, 2):
...     changed = temperature_transformation(source, exponent)
...     print(exponent, round(changed[single], 3), round(information_var(changed), 4))
0 0.25 0.0
1 0.5 0.628
2 0.75 1.8841

```

`temperature_transformation` potenziert zuerst die Masse jedes inneren Zustands mit $t$, multipliziert dann mit der Zahl der Zustände und normiert. Daher gilt in diesem Beispiel

$$
m_t(\{A\})=\frac{(1/2)^t}{(1/2)^t+3(1/6)^t}=\frac{3^t}{3^t+3}.
$$

Bei $t=2$ betragen die Massen der beiden Fokalelemente 0.75 und 0.25, das Verhältnis der Einheitsmassen ist $0.75/(0.25/3)=9$. Die Informationsvarianz ist $0.75\times0.25\times(\log_2 9)^2\approx1.8841$. Bei $t=0$ sind die vier inneren Auswahlen gleichgewichtig, die Informationsvarianz sinkt auf null. Um die Maximum-Entropie-Verteilung des gesamten binären Rahmens von oben zurückzugewinnen, muss man noch das Einzelpunkt-Fokalelement $\{B\}$ hinzufügen. Man versuche, es mit positiver Masse in die Eingabe aufzunehmen und dann die nullte Potenz zu bilden. [Paper zur Temperaturtransformation](https://doi.org/10.1016/j.physa.2026.131662) · [Quelltext der Informationsvarianz](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

## 12.6　Übung　Was erhält man, wenn man zuerst die maximale Entropie bestimmt und dann die Reihenfolge vergisst {#forget-order}

Wie die inneren Zustände gezählt werden, bestimmt $g(A)$ und damit auch die oben berechneten oberen Schranken; eine geordnete Verteilung auf Mengen zu projizieren prüft gerade, ob die beiden Zählweisen dieselbe Zahl ergeben. Man kehre zu den zwei Atomen zurück. Wandeln Sie jede Permutation aus dem obigen `ordered_max` in eine Menge um. Gehen zwei Reihenfolgen in dieselbe Menge über, addiert man zuerst ihre Massen und berechnet dann die Deng-Entropie. Erwarten Sie, dass das Ergebnis der Entropie von `unordered_max` entspricht?

```pycon
>>> projected = Evidence()
>>> for order, weight in ordered_max.items():
...     key = Element(set(order.value))
...     projected[key] = projected.get(key, 0.0) + weight
>>> sorted(round(weight, 3) for weight in projected.values())
[0.1, 0.1, 0.8]
>>> round(deng_entropy(projected), 4), round(deng_entropy(unordered_max), 4)
(2.1899, 2.3219)

```

**Lösung.** Die beiden Reihenfolgen haben je vier innere Zustände, nach dem Zusammenführen enthält die zweielementige Menge $8/10$. Bei direkter Mengenzählung enthält sie nur $3/5$. Die Differenz von 0.1320 Bit ist genau die KL-Divergenz der projizierten Verteilung relativ zur optimalen Mengenverteilung. Um diesen Gedanken auf Graphen auszudehnen, muss man zuerst festlegen, ob Knotenbezeichnungen unterschieden werden, ob Kanten gerichtet sind und ob isomorphe Graphen zusammengeführt werden. Verschiedene Festlegungen ändern $g(A)$.

Von [der Verwendung von Informationsmaßen](../functions/math/stat/moment.md) zu [deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy) und [rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) vergleiche man, wie innere Zustände gezählt werden. Lesen Sie dann [max_entropy_distribution](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution) und finden Sie heraus, wie der Ereignisgenerator die Gewichte bestimmt.

Shannon-Entropie, Nichtspezifität, Deng-Entropie und RPS-Entropie lassen sich hier vergleichen, aber nicht gegenseitig ersetzen. Offen bleibt die Frage nach dem Fokalelement selbst: Die Mengenzählung behandelt ein Fokalelement noch als Menge, deren Mitglieder weder Reihenfolge noch Verbindungsbeziehung haben; die Permutationszählung dient nur inneren Zuständen und der Entropie, und das Zusammenführen zwischen Permutationen sowie Graphenfokalelemente bleiben der nächsten Einheit vorbehalten.

## 12.7　Verwandte Quellen {#resources}

- **Vorlesung**　[MIT 6.441 Informationstheorie-Vorlesungsnotizen](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/pages/lecture-notes/) Kapitel 1 führt von der Entropie zur Divergenz. Nach dem Lesen der Ungleichung in Abschnitt 2.1 kehre man zur Herleitung des Maximums zurück und suche die Bedingung für die Gleichheit.
- **Freies Buch**　Kapitel 2 von MacKays [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html) beginnt bei der Wahrscheinlichkeit. Betrachten Sie die beiden Evidenzen am Anfang als zwei Quellen und überlegen Sie, wie viele Bit jede braucht, um die Bezeichnung eines in einer Ziehung erhaltenen Fokalelements zu protokollieren.
- **Lehrbuch**　Lesen Sie Kapitel 2 „Entropie, relative Entropie und gegenseitige Information“ des [Informationstheorie-Lehrbuchs von Cover und Thomas](https://doi.org/10.1002/047174882X.ch2). Ziehen Sie zuerst gemäß den Massen ein Fokalelement und dann gleichverteilt einen seiner inneren Zustände. Leiten Sie es mit der Kettenregel der Entropie her und sehen Sie nach, welchem Term von $H_g$ die beiden Ziehungen entsprechen.
- **Nachrechnen in Python**　Prüfen Sie die letzte Aufgabe mit [SciPys `entropy`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.entropy.html). Ordnen Sie die beiden Verteilungen in der Reihenfolge 甲, 乙, 甲乙 an, zuerst die projizierte Verteilung, dann die Maximum-Entropie-Verteilung. Mit `base=2` ist das Ergebnis in Bit.

```python
from scipy.stats import entropy

print(entropy([0.5, 0.5], base=2))  # 1.0
print(round(entropy([0.1, 0.1, 0.8], [0.2, 0.2, 0.6], base=2), 4))  # 0.132
```

## 12.8　Literatur (References) {#references}

1. C. E. Shannon (1948). [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal*, 27(3), 379–423.
2. Didier Dubois, Henri Prade (1987). [Properties of measures of information in evidence and possibility theories](https://doi.org/10.1016/0165-0114%2887%2990088-1). *Fuzzy Sets and Systems*, 24(2), 161–182.
3. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
4. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
5. Jixiang Deng, Yong Deng (2022). [Maximum entropy of random permutation set](https://doi.org/10.1007/s00500-022-07351-x). *Soft Computing*, 26(21), 11265–11275. [arXiv:2203.11941v1](https://arxiv.org/abs/2203.11941v1).
6. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
7. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
8. Xingyuan Chen, Tianxiang Zhan, Yong Deng (2026). [Temperature-controlled power normalization of belief function](https://doi.org/10.1016/j.physa.2026.131662). *Physica A: Statistical Mechanics and its Applications*, 696, 131662.
9. David J. C. MacKay (2003). [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html). *Cambridge University Press*, 22–40.
10. Thomas M. Cover, Joy A. Thomas (2005). [Entropy, Relative Entropy, and Mutual Information](https://doi.org/10.1002/047174882X.ch2). *Wiley*, 13–55.

[Nächste Einheit　Von Mengen zu Permutationen und Graphenmengen](graphset.md) · [Lernpfad](index.md)
