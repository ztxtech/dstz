# 7　Möglichkeit, Plausibilität und Zählung

!!! abstract "Kernpunkte dieses Kapitels"
    - **Frage**: Lässt sich zu einer Spalte von Singleton-Plausibilitäten 1, 0.6, 0.2 die Masstabelle zurückgewinnen, die sie erzeugt hat?
    - **Wegweiser**: Warum führt das Addieren von Singleton-Plausibilitäten zu Doppelzählung? Welche Beziehung müssen die Fokalelemente erfüllen, um die Doppelzählung zu beseitigen? Welche der Zahlen bestimmt nach der Schachtelung die Plausibilität eines nichtleeren Ereignisses? Und welche Konvention gilt für die leere Menge?
    - **Vorgehen**: Bei geschachtelten Fokalelementen das Maximum nehmen; bei einer unscharfen Beschreibung zuerst je Interpretation das Maximum und dann nach Interpretationswahrscheinlichkeit gewichten; außerdem Produkt- und Zählungskonstruktionen (7.1 bis 7.4).
    - **Grenzen**: Verteilt sich die Stützung auf sich kreuzende Fokalelemente, liefert die Kontur nur ein Intervall.

**Aufbau des Kapitels**

```mermaid
mindmap
  root((Möglichkeit, Plausibilität und Zählung))
    7.1 Geschachtelte Fokalelemente
      Konsonante Glaubensfunktionen
      Maximum nehmen
      Rückgewinnung durch absteigende Differenzen
    7.2 Zufällige Fuzzy-Mengen
      Je Interpretation erst das Maximum, dann nach deren Wahrscheinlichkeit gewichten
      Zugehörigkeitsgrade behalten
    7.3 Verallgemeinertes Bayes
      Produktkonstruktion
      Masse der leeren Menge
    7.4 Stichprobenzählung
      Priorstärke s
      Vorhersageintervall
```

### Rückblick auf die vorherigen Einheiten

Die Einheiten 1 bis 6 behandeln vor allem eine bereits gegebene Masstabelle (und ihre Varianten: offene Welt, D-Zahlen und komplexe Massen) oder Fokalelemente und Massen, die aus Aufzeichnungen über eine mehrwertige Abbildung zusammengefasst wurden. Bei der Abfrage eines Ereignisses addiert man die Massen der vollständig im Ereignis liegenden Fokalelemente zur unteren Schranke $\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B)$ und die Massen der das Ereignis schneidenden Fokalelemente zur oberen Schranke $\operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B)$. Die Regenaufzeichnung aus Einheit 1 gibt den Mengen $\{雨\}$, $\{晴\}$ und $\{雨,晴\}$ die Massen 0.42, 0.18 und 0.40, daher gilt $\operatorname{Bel}(雨)=0.42$ und $\operatorname{Pl}(雨)=0.82$. Einheit 2 gewinnt mit der Inversion die ganze Masstabelle aus den Schranken zurück, Einheit 4 fasst zwei Tabellen nach Schnittmengen zusammen, und das BetP aus Einheit 6 verteilt die Masse nichtleerer Fokalelemente gleichmäßig auf die enthaltenen Atome und teilt danach durch die nichtleere Gesamtmasse.

Alle bisherigen Operationen nahmen eine vollständige Masstabelle als Eingabe. In der Praxis sind die Eingaben häufig nur die Singleton-Plausibilität $\pi(x)=\operatorname{Pl}(\{x\})$, die die Massen aller $x$ enthaltenden Fokalelemente zusammenaddiert, ohne zu vermerken, auf welches Fokalelement diese Massen entfallen; zur selben Spalte von Singleton-Werten 1, 0.6, 0.2 lassen sich unendlich viele Masstabellen angeben, und die später behandelten geschachtelten, gekreuzten und Produkttabellen liefern für $\{b,c\}$ die Plausibilitäten 0.6, 0.8 und 0.68, sodass die Rückgewinnung der Masstabelle aus der Kontur keine hinreichenden Bedingungen hat. Auch wie man Singleton-Werte aus statistischer Plausibilität, unscharfer Beschreibung oder Stichprobenzählung erhält, war bisher nicht definiert.

### Bisherige Einschränkungen

- **Nur Tabellenoperationen**: Bel und Pl der Einheiten 1 bis 6 summieren über eine Tabelle; liegt nur eine Kontur vor, fehlt die Eingabe, und die Kontur reicht zur Bestimmung jener Tabelle nicht aus.
- **Doppelte Zählung**: Die Kontur vermerkt nicht, auf welches Fokalelement die Masse entfällt; addiert man 0.6 und 0.2, erhält man 0.8, die geschachtelte Tabelle liefert nur 0.6. Die Addition kann sich strukturell nicht selbst kontrollieren.
- **Herkunft unbestimmt**: Eine statistische Plausibilität lässt sich mit jeder positiven Zahl multiplizieren (7.3); Zählungen bestimmen nur einen Bereich (7.4); eine unscharfe Beschreibung liefert unter jeder Interpretation eine Zeile von Zugehörigkeitsgraden (7.2).

### Einsichten dieses Kapitels

- **Schachtelung vermeidet Doppelzählung**: Enthält jedes Fokalelement das vorherige, so ist $\operatorname{Pl}(A)$ gleich dem größten Singleton-Wert in $A$ (Abschnitt 7.1).
- **Rückgewinnungsalgorithmus**: Sortiert man die Singleton-Werte absteigend und subtrahiert jeweils den nächsten Wert, so ist die Differenz die Masse der Menge aus den ersten $i$ Atomen; nach dem letzten Term folgt eine Null.
- **Grund für das Maximum**: Bei Schachtelung wählt man ein Atom $x$ aus dem kleinsten Fokalelement, das $A$ schneidet; jedes danach mit $A$ schneidende Fokalelement enthält $x$, daher gilt $\operatorname{Pl}(A)=\pi(x)=\max_{y\in A}\pi(y)$.
- **Unscharfe Beschreibung**: Erst je Interpretation das maximale Zugehörigkeitsmaß nehmen, dann nach der Wahrscheinlichkeit der Interpretationen summieren; addiert werden die Maxima unter den einzelnen Interpretationen (Abschnitt 7.2).
- **Notwendigkeitsmaß**: $N(A)=1-\Pi(A^c)$, berechnet aus dem Komplement.

!!! important "Kernformel"
    $$\Pi(A)=\max_{x\in A}\pi(x)$$

    Gilt für geschachtelte (konsonante) Glaubensfunktionen (7.1); das Pl einer zufälligen Fuzzy-Menge gewichtet das maximale Zugehörigkeitsmaß je Interpretation mit der Interpretationswahrscheinlichkeit (7.2).

### Grenzen und Kosten

- **Konsonanz ist Voraussetzung**: Zur selben Spalte 1, 0.6, 0.2 lassen sich unendlich viele Tabellen angeben; zum Beispiel liefern die später behandelten geschachtelten, gekreuzten und Produkttabellen für $\{b,c\}$ die Plausibilitäten 0.6, 0.8 und 0.68, die nur zwischen 0.6 und 0.8 liegen: die untere Schranke ergibt sich aus $\max(0.6,0.2)=0.6$, die obere aus der Subadditivität $\operatorname{Pl}(\{b,c\})\le\operatorname{Pl}(\{b\})+\operatorname{Pl}(\{c\})=0.8$ (7.1, 7.3).
- **Unscharfe Fokalelemente**: Unter jeder Interpretation erst das maximale Zugehörigkeitsmaß nehmen, dann nach der Interpretationswahrscheinlichkeit gewichten; für die Produktschnittmenge müssen die ursprünglichen Zugehörigkeitsgrade erhalten bleiben (Abschnitt 7.2).
- **Verallgemeinertes Bayes**: Ob die einzelnen Hypothesen aufgenommen werden, ist voneinander unabhängig, und die Eingaben müssen Wahrscheinlichkeiten sein; eine stetige Dichte kann 1 überschreiten, daher zuerst das Beobachtungsereignis und die bedingten Wahrscheinlichkeiten festlegen (7.3).
- **Zählungskonstruktion**: Die Priorstärke $s$ muss vorgegeben werden, das Intervall ändert sich mit $s$ (7.4).
- **Weiteres Vorgehen**: Dieses Kapitel behandelt nur Evidenz über eine einzelne Variable (Rahmen der Unterscheidung); wie Massentabellen zu organisieren sind, wenn mehrere Attribute jeweils Gewichte und Quellenzuverlässigkeiten tragen, bleibt Einheit 8 vorbehalten.

!!! warning "Leicht in die Irre zu führen"
    Addiert man die Singleton-Werte 0.6 und 0.2 von b und c, erhält man 0.8, während die geschachtelte Tabelle nur 0.6 liefert; die fehlenden 0.2 stammen daher, dass die Gesamtmenge zweimal gezählt wurde.

## 7.1　Geschachtelte Fokalelemente und Möglichkeit {#_1}

Das Addieren von Singleton-Werten zählt Fokalelemente doppelt, die mehrere Atome gleichzeitig enthalten; um diese Doppelzählung zu beseitigen, muss man zuerst die Enthaltenseinsbeziehungen zwischen den Fokalelementen einschränken. Seien die drei nichtleeren Fokalelemente der Reihe nach {a}, {a,b} und {a,b,c}. Jede Menge enthält die vorherige; eine solche Glaubensfunktion heißt konsonante Glaubensfunktion (consonant belief function). Schreibe $\pi(x)=\operatorname{Pl}(\{x\})$. In diesem endlichen normalisierten Rahmen ist die Plausibilität jedes nichtleeren Ereignisses $A$ gleich dem größten darin enthaltenen Singleton-Wert, und der Glaube ergibt sich aus dem Komplement. Mit der Konvention $\Pi(\varnothing)=0$ gilt dann $N(\Omega)=1$.

$$
\Pi(A)=\max_{x\in A}\pi(x).
$$

$$
N(A)=1-\Pi(A^c).
$$

Dabei heißt $\Pi$ Möglichkeitsmaß und $N$ Notwendigkeitsmaß. Ist $A\ne\varnothing$, aber alle Singleton-Werte in $A$ sind null, so gilt $\Pi(A)=0$; für $A=\varnothing$ gilt $\Pi(\varnothing)=0$ per Konvention. Warum darf man das Maximum nehmen? Ordnet man die geschachtelten Fokalelemente nach aufsteigender Inklusion und sucht das erste Fokalelement, das $A$ schneidet, so wähle man ein beliebiges Atom $x$ aus dem Schnitt. Von diesem Fokalelement an (einschließlich) enthält jedes Fokalelement $x$, also sind die Fokalelemente, die $A$ schneiden, genau diejenigen, die $x$ enthalten; einerseits summieren ihre Massen zu $\operatorname{Pl}(A)$, andererseits summieren die Massen der $x$ enthaltenden Fokalelemente zu $\pi(x)$, daher gilt $\Pi(A)=\pi(x)$. Außerdem ist $x\in A$, und für jedes $y\in A$ gilt $\pi(y)\le\operatorname{Pl}(A)=\pi(x)$, also $\pi(x)=\max_{y\in A}\pi(y)$.

Dieses Beispiel verwendet die Spalte von Singleton-Werten vom Kapitelanfang: $\pi(a)=1$, $\pi(b)=0.6$, $\pi(c)=0.2$. Nur die Gesamtmenge enthält c, daher hat die Gesamtmenge die Masse 0.2. Die b enthaltenden Fokalelemente umfassen auch $\{a,b\}$, dessen Masse $0.6-0.2=0.4$ ist. Die a enthaltenden Fokalelemente umfassen außerdem $\{a,b\}$ und die Gesamtmenge, daher hat $\{a\}$ die Masse $1-0.6=0.4$. Allgemein sortiert man die Singleton-Werte absteigend und zieht vom $i$-ten Wert den nächsten ab; die Differenz ist die Masse der Menge aus den ersten $i$ Atomen. Nach dem letzten Term folgt eine Null, und bei gleichen Nachbarwerten ist die Differenz null. [Zadeh 1978](https://doi.org/10.1016/0165-0114%2878%2990029-5) · [Dubois und Prade, Kapitel 14 der Anthologie](https://doi.org/10.1007/978-3-540-44792-4_14)

[![Die Säulenhöhen geben die Plausibilitäten 1, 0.6 und 0.2; die drei Schichten haben die Massen 0.4, 0.4 und 0.2.](../../assets/nested.png){ .lesson-figure }](../../assets/nested.png)

Waagerecht gelesen stellt jede Farbe ein Fokalelement dar, und die Schichtdicke gibt die Masse an. Senkrecht gelesen addiert man die Dicken der Schichten, die durch dieselbe Spalte laufen, und erhält so das Pl dieses Atoms.

```pycon
>>> from dstz import Element, Evidence, pl
>>> from dstz.evpiece import contour_transformation
>>> a, ab, ac, abc = Element({"a"}), Element({"a", "b"}), Element({"a", "c"}), Element({"a", "b", "c"})
>>> nested = Evidence({a: 0.4, ab: 0.4, abc: 0.2})
>>> crossed = Evidence({a: 0.2, ab: 0.6, ac: 0.2})
>>> for source in (nested, crossed):
...     contour = contour_transformation(source)
...     print([round(contour[Element({x})], 2) for x in "abc"], round(pl(Element({"b", "c"}), source), 2))
[1.0, 0.6, 0.2] 0.6
[1.0, 0.6, 0.2] 0.8

```

Addiert man die Singleton-Plausibilitäten von b und c, so werden Fokalelemente doppelt gezählt, die beide zugleich enthalten. In der ersten Evidenz wird die Gesamtmenge zweimal gezählt, daher beträgt die Plausibilität der Vereinigung $0.6+0.2-0.2=0.6$. In der zweiten Evidenz enthält kein Fokalelement b und c zugleich, die Plausibilität der Vereinigung beträgt $0.6+0.2=0.8$. Die Singleton-Kontur kann nicht anzeigen, wie viel Masse doppelt gezählt wurde.

## 7.2　Eine unscharfe Beschreibung hat zwei Lesarten {#random-fuzzy}

Die Maximum-Regel verlangt geschachtelte Fokalelemente, doch eine unscharfe Beschreibung liefert für jede Interpretation eine ganze Zeile von Zugehörigkeitsgraden, ohne fertige Fokalelemente. Von einer alten Aufzeichnung sind nur die Worte „nah am Start“ übrig. Die Route kann bei a beginnen oder bei c, und die beiden Interpretationen haben je die Hälfte. In der Reihenfolge a, b, c beträgt der Grad von „nah“ unter den beiden Interpretationen $(1,0.6,0.2)$ bzw. $(0.2,0.6,1)$. Hier beschreibt 0.5 die zufällige Wahl einer Interpretation, und 0.6 beschreibt den Zugehörigkeitsgrad von b zu „nah“.

Das Modell der zufälligen Fuzzy-Mengen von Denœux ordnet jedem unscharfen Fokalelement $F_i$ eine Masse $m_i$ zu. Für ein gewöhnliches nichtleeres Ereignis $A$ nimmt man zuerst je Interpretation das maximale Zugehörigkeitsmaß und gewichtet dann mit der Wahrscheinlichkeit der Interpretation. [Original v2, Gl. (40)](https://arxiv.org/abs/2004.11638v2)

$$
\operatorname{Pl}(A)=\sum_i m_i\max_{x\in A} F_i(x).
$$

Nimm $A=\{a,c\}$. Unter beiden Interpretationen passt jeweils ein Endpunkt vollständig zur Beschreibung. Um wie viel weicht das Ergebnis ab, wenn man zuerst die Zugehörigkeitsgrade der Punkte mittelt und dann das Maximum über die Endpunkte nimmt?

```pycon
>>> readings = [(1.0, 0.6, 0.2), (0.2, 0.6, 1.0)]
>>> sum(0.5 * max(row[0], row[2]) for row in readings)
1.0
>>> mean_profile = [sum(column) / 2 for column in zip(*readings)]
>>> max(mean_profile[0], mean_profile[2])
0.6
>>> from dstz import bel
>>> c, bc = Element({"c"}), Element({"b", "c"})
>>> mixture = Evidence({a: 0.2, ab: 0.2, c: 0.2, bc: 0.2, abc: 0.2})
>>> round(bel(ac, mixture), 2), round(pl(ac, mixture), 2)
(0.4, 1.0)

```

Die beiden Interpretationen erreichen das Maximum 1 jeweils bei a bzw. c. Mittelt man zuerst punktweise, sinken die Werte beider Endpunkte auf 0.6, was um 0.4 vom direkten Maximum 1.0 abweicht. Sortiert man die beiden Zeilen jeweils absteigend nach Zugehörigkeitsgrad (die zweite Zeile lautet c:1.0, b:0.6, a:0.2) und bildet mit den Differenzen benachbarter Höhen geschachtelte Massen, multipliziert jede mit 0.5 und fasst gleiche Mengen zusammen, so erhält man `mixture`. Davon sind nur die beiden Singletons $\{a\}$ und $\{c\}$ in $A$ enthalten, daher gilt $\operatorname{Bel}(A)=0.2+0.2=0.4$. Alle fünf Fokalelemente schneiden $A$, daher gilt $\operatorname{Pl}(A)=1$. Diese Umwandlung erhält Bel und Pl für gewöhnliche Ereignisse: Allgemein gilt $\operatorname{Bel}(A)=\sum_i m_i\bigl(1-\max_{x\notin A}F_i(x)\bigr)$; in diesem Beispiel ist $1-\max_{x\notin A}F_i(x)$ unter beiden Interpretationen gleich $0.4$, und je mit 0.5 multipliziert und addiert ergibt sich $0.4$. Will man anschließend die Produktschnittmenge zweier unscharfer Fokalelemente bilden, müssen auch die ursprünglichen Zugehörigkeitsgrade erhalten bleiben. Versucht man, die beiden Zeilen punktweise zu multiplizieren, erhält man $(0.2,0.36,0.2)$. Gl. (48) des Originals justiert die Gewichte dieses Paars von Fokalelementen mit dem Maximum 0.36. Vergleiche die [Monte-Carlo-Kombination](https://doi.org/10.1007/978-3-032-41960-6_3) und überlege, warum die Prüfung allein auf einen nichtleeren Schnitt Informationen verwirft.

## 7.3　Wie man Mengen aus der Plausibilität erzeugt {#_2}

Differenzen können eine geschachtelte Kontur in Massen zurückverwandeln, doch die Kontur selbst ist möglicherweise nur die relative Stützung jeder Hypothese, und dann gibt es noch nicht einmal Mengen. Die statistische Plausibilität $L(x)$ gibt die relative Stützung dafür an, unter den einzelnen Hypothesen gerade diese Daten zu beobachten, und darf üblicherweise mit einer gemeinsamen positiven Zahl multipliziert werden. Ist die maximale Plausibilität positiv, kann man durch das Maximum teilen und mit den Höhendifferenzen von oben geschachtelte Fokalelemente konstruieren. Ein anderes Modell geht von der bedingten Beobachtungswahrscheinlichkeit $p_x$ je Hypothese aus und verwendet Smets' verallgemeinerte Bayes-Konstruktion. In diesem Modell ist die Aufnahme der einzelnen Hypothesen in die zufällige Menge voneinander unabhängig. Damit das Ergebnis genau $B$ ist, muss jede Hypothese in $B$ aufgenommen und jede Hypothese außerhalb von $B$ nicht aufgenommen werden.

$$
m(B)=\prod_{x\in B}p_x\prod_{x\notin B}(1-p_x).
$$

```pycon
>>> from dstz.evpiece import generalized_bayes
>>> values = {"a": 1.0, "b": 0.6, "c": 0.2}
>>> product = generalized_bayes(values, normalize=False)
>>> [round(product[key], 3) for key in (a, ab, ac, abc)]
[0.32, 0.48, 0.08, 0.12]
>>> round(pl(Element({"b", "c"}), product), 2)
0.68
>>> half = generalized_bayes({"a": 0.5, "b": 0.3, "c": 0.1}, normalize=False)
>>> round(half[Element(set())], 3)
0.315

```

Zum Beispiel beträgt die Masse dafür, dass genau a und b aufgenommen werden, $1\times0.6\times(1-0.2)=0.48$. Die Wahrscheinlichkeit, dass mindestens eines von b oder c aufgenommen wird, ist $1-(1-0.6)(1-0.2)=0.68$. Die drei Konstruktionen geschachtelt, gekreuzt und Produkt haben dieselbe Singleton-Kontur; für $\{b,c\}$ liefern sie ein Pl von 0.6, 0.8 bzw. 0.68. Bei der Lesart als Plausibilität halbiert man alle drei Eingaben gemeinsam und normalisiert dann auf das Maximum; die Kontur bleibt $(1,0.6,0.2)$. Für das Produktmodell sind die $p_x$ jedoch selbst Aufnahmewahrscheinlichkeiten: Bei $(0.5,0.3,0.1)$ beträgt die Wahrscheinlichkeit, dass alle drei Hypothesen nicht aufgenommen werden, $0.5\times0.7\times0.9=0.315$, und das ist die verwahrte Masse der leeren Menge. Gibt man $(1,0.6,0.2)$ direkt in das Produktmodell, beträgt die Masse der leeren Menge 0. Die Eingaben brauchen eine klare Zahlenskala: Man integriert stetige Dichten zunächst über das gewählte Beobachtungsereignis zu bedingten Wahrscheinlichkeiten und übergibt diese; Dichtewerte dürfen nicht direkt als $p_x$ eingesetzt werden. [Smets 1993](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [Denœux: Zufällige Fuzzy-Mengen und statistische Inferenz](https://arxiv.org/abs/2004.11638)

## 7.4　Wenn nur Stichprobenzählungen vorliegen {#_3}

Die bisherigen Konstruktionen verlangen, dass die Singleton-Werte bereits vorgegeben sind; liegen nur Stichprobenzählungen vor, sind diese Zahlen selbst nur bis auf einen Bereich bestimmt. Aus einem Beutel wurde zweimal mit Zurücklegen gezogen, beide Male eine rote Kugel. Bekanntlich darf der Beutel rote und blaue Kugeln enthalten. Das imprecise Dirichlet model von Walley lässt die bedingten Anteile der Klassen im Simplex variieren und hält die Priorstärke $s$ fest. Sei $n$ die Zahl der Beobachtungen, davon $n_r$ rote Kugeln; verteilt man die Stärke $s$ als $st$ auf rote und $s(1-t)$ auf blaue Kugeln, wobei $t\in[0,1]$ der Anteil der roten Kugeln im Prior ist, so beträgt der nachträgliche Vorhersagemittelwert $(n_r+st)/(n+s)$. Lässt man $t$ von 0 bis 1 laufen, so ergeben sich für die vorhergesagte Wahrscheinlichkeit, beim nächsten Zug eine rote Kugel zu ziehen, die Grenzen

$$
\left[\frac{n_r}{n+s},\frac{n_r+s}{n+s}\right].
$$

```pycon
>>> from dstz.evpiece import from_histogram, inverse_pignistic
>>> records = from_histogram({"红": 2, "蓝": 0}, strength=2)
>>> red = Element({"红"})
>>> bel(red, records), pl(red, records)
(0.5, 1.0)
>>> inverse_pignistic({"红": 0.75, "蓝": 0.25}) == records
True

```

Hier wird die Stärke $s$ in die Priorstärken der roten und blauen Klasse zerlegt (rote Kugeln $st$, blaue Kugeln $s(1-t)$), daher beträgt der nachträgliche Vorhersagemittelwert $(n_r+st)/(n+s)$, und lässt man $t$ von 0 bis 1 laufen, erhält man die obigen oberen und unteren Schranken. In diesem Beispiel wird $2/(2+2)=0.5$ dem Singleton der roten Kugel zugeteilt, die restlichen 0.5 bleiben der Gesamtmenge. Bei der Berechnung von BetP erhält die rote Kugel noch einmal die Hälfte der Masse der Gesamtmenge, das Ergebnis ist 0.75.

**Variante.** Was ändert sich, wenn man die blaue Kugel mit Zählung null streicht? Die blaue Kugel zu streichen heißt den Rahmen zu ändern: Übrig bleibt nur ein Atom, der Prioranteil kann nur 1 sein, das Intervall schrumpft auf $[1,1]$; nur wenn man die Klasse mit Zählung null behält, bleibt die Unsicherheit $[0.5,1]$ erhalten. Das inverse BetP von `inverse_pignistic` sortiert zuerst die Wahrscheinlichkeiten absteigend und multipliziert dann die Differenz benachbarter Werte der $k$-ten Schicht mit $k$ als Masse der Menge dieser Schicht, $m(A_k)=k(p_k-p_{k+1})$, wobei $A_k$ die Menge aus den $k$ Atomen mit den größten Wahrscheinlichkeiten und $p_{n+1}=0$ ist; in diesem Beispiel gilt $m(\{红\})=1\times(0.75-0.25)=0.5$ und $m(\{红,蓝\})=2\times(0.25-0)=0.5$. Man kann 0.75 und 0.25 auch direkt den beiden Singletons geben, was dasselbe BetP liefert, aber Bel/Pl ändert und das IDM-Intervall nicht mehr erhält. In diesem Beispiel ist bekannt, dass der Beutel blaue Kugeln enthalten darf; auch wenn bei den beiden Ziehungen keine blaue Kugel erschien, muss dieser Kandidat beibehalten werden. [Walley 1996](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) · [Dubois, Prade und Smets 2008](https://doi.org/10.1016/j.ijar.2007.01.005)

Vergleiche die [Verwendung der bedingten Plausibilitätseingabe](../functions/evpiece/sampling.md#usage-dstz.evpiece.sampling.generalized_bayes) und den [Quelltext von generalized_bayes](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes) und finde heraus, wie jede Hypothese die Kandidatentabelle in zwei Zweige teilt. Vergleiche anschließend [from_histogram](../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram) und [inverse_pignistic](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic), um zu sehen, wie sie die Masse der Gesamtmenge bestimmen.

Ohne eine zusätzliche Schachtelungs- (Konsonanz-) Einschränkung lassen sich zur selben Spalte 1, 0.6, 0.2 unendlich viele Masstabellen angeben; so liefern zum Beispiel die geschachtelte, die gekreuzte und die Produkttabelle für $\{b,c\}$ Plausibilitäten von 0.6, 0.8 und 0.68, die Kontur wahrt nur den Abschnitt von 0.6 bis 0.8 und bestimmt jene Tabelle nicht eindeutig.

## 7.5　Verwandte Ressourcen {#resources}

[BFTA 2025, Vorlesung 7 · Zufällige Mengen und zufällige Fuzzy-Mengen](https://www.bfasociety.org/BFTA2025/index.html#programme) bietet öffentliche Lehrmaterialien. Vergleiche mit den beiden Zugehörigkeitszeilen dieses Kapitels die Ergebnisse, die man erhält, wenn man zuerst das Maximum nimmt bzw. zuerst mittelt.

## 7.6　Literaturverzeichnis (References) {#references}

1. L. A. Zadeh (1978). [Fuzzy sets as a basis for a theory of possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5). *Fuzzy Sets and Systems*, 1(1), 3–28.
2. Didier Dubois, Henri Prade (2008). [A Set-Theoretic View of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_14). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 375–410.
3. Thierry Denœux (2020). [Belief functions induced by random fuzzy sets: A general framework for representing uncertain and fuzzy evidence](https://arxiv.org/abs/2004.11638v2). *arXiv*, 2004.11638v2.
4. Thierry Denœux (2026). [Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3). *BELIEF 2026*, 21–28.
5. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
6. Peter Walley (1996). [Inferences from Multinomial Data: Learning About a Bag of Marbles](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 58(1), 3–34.
7. Didier Dubois, Henri Prade, Philippe Smets (2008). [A definition of subjective possibility](https://doi.org/10.1016/j.ijar.2007.01.005). *International Journal of Approximate Reasoning*, 48(2), 352–364.

[Nächste Einheit　Mehrattributive Bewertung und Glaubensregelbasis (BRB)](reasoning.md) · [Lernpfad](index.md)
