# 17　Hierarchische Hypothesen und spärliche Kombination

!!! abstract "Kernpunkte des Kapitels"
    - **Problem**: Lässt sich die Konjunktion vermeiden, paarweise zu summieren, wenn nur 7 Fokalelemente zugelassen sind?
    - **Leitfragen**: Welche Struktur müssen die zugelassenen Fokalelemente haben, damit kein Schnitt aus der Familie fällt? Wie viele Knoten (plus die leere Menge) decken alle Schnitte ab? Lässt sich die Schnittmasse in einem Durchlauf entlang des Baums summieren?
    - **Vorgehen**: Die zugelassene Familie wird als Knoten eines Baums geschrieben; je zwei Knoten sind entweder enthalten oder disjunkt, die Familie ist unter Schnitt abgeschlossen, und entlang der Ahnenkette summiert man $m_{\cap}(X)$ auf.
    - **Grenzen**: Jeder Bericht muss selbst ein Knoten sein; ein bereichsübergreifender Bericht macht die Knotenformel ungültig; fällt man auf paarweises Schneiden zurück, ist die Zahl der Paare das Quadrat der Knotenzahl, während die Knotenformel auf dem Baum selbst linear ist.

**Kapitelstruktur**

```mermaid
mindmap
  root((Hierarchische Hypothesen und spärliche Kombination))
    17.1 Schnittprüfung
      Abgeschlossen unter Schnitt
      16 Teilmengen zu 7 Knoten plus leerer Menge verdichtet
    17.2 Summe entlang der Ahnenkette
      Drei Multiplikationen zwei Additionen und Subtraktionen
      Kumulierte Werte im Baum nach unten weitergeben
    17.3 Bereichsübergreifender Bericht
      Schachtelungsbeziehung fehlt
      Formelbeitrag ist 0
    Grenzen und Kosten
      Bericht muss Knoten sein
      Bei Baumänderung neu berechnen
```

### Rückblick auf die vorherigen Einheiten

Einheit 16 registrierte Messwerte und Gerätezustände in einem Hinweismodell: funktionsfähig 0.8 entspricht der Antwortmenge $\{A,B\}$, blockiert 0.2 entspricht $\{A,B,C\}$. Addiert man die Wahrscheinlichkeiten der Zustände mit derselben Antwortmenge, erhält man die Masse; daraus folgt $\operatorname{Bel}(\text{Bereich Nord})=0.8$ und $\operatorname{Bel}(A)=0$. Einheit 4 multiplizierte die Fokalelemente zweier Berichte paarweise und fasste sie nach dem Schnitt zusammen: Das Radar gab Regen 0.6 und der Gesamtmenge 0.4, die Bodenstation gab klar 0.3 und der Gesamtmenge 0.7; die vier Produkte ergeben leere Menge 0.18, Regen 0.42, klar 0.12 und Gesamtmenge 0.28, unter Vereinbarkeit weiter durch $1-K=0.82$ geteilt. Die Gemeinsamkeitsfunktion $Q(S)=\sum_{T\supseteq S}m(T)$ aus Einheit 2 addiert die Massen der $S$ enthaltenden Fokalelemente und macht die unnormierte Konjunktion in $Q$ zur gliedweisen Multiplikation.

Diese Operationen verlangen definitionsgemäß, die Fokalelemente beider Seiten paarweise zu schneiden; die $Q$-Darstellung aus Einheit 2 macht die Konjunktion zwar zur gliedweisen Multiplikation, verlangt aber weiterhin, $2^n$ Teilmengen aufzulisten. Die Potenzmenge von vier Stationen hat $2^4=16$ Teilmengen. Selbst wenn nur die Gesamtmenge, der Nordbereich, der Südbereich und vier Einzelpunkte, insgesamt 7 Mengen, zugelassen sind, erzeugt direkte paarweise Paarung unter 7 Fokalelementen 49 Paare, ohne zu prüfen, ob jeder Schnitt in der zugelassenen Familie bleibt; das in Einheit 16 hinterlassene Skalierungsproblem wächst mit der Zahl der Geräte. Welche Struktur die zugelassene Familie haben muss, damit Schnitte sie nicht verlassen, und ob unter dieser Struktur jede Schnittmasse ohne paarweise Summierung berechnet werden kann, war bisher unbeantwortet.

### Grenzen des bisherigen Vorgehens

- **Paarweise Paarung nötig**: Die Konjunktion ist auf der Potenzmenge definiert, ohne Prüfung der zugelassenen Familie; die Potenzmenge von vier Stationen hat $2^4=16$ Elemente, von denen nur 7 zugelassen sind: Gesamtmenge, Nordbereich, Südbereich und vier Einzelpunkte. Wendet man sie direkt an, paart man 7 Fokalelemente, also 49 Paare.
- **Auch das Nachschlagen erfordert Paarung**: Die Prüfung der Schnittabgeschlossenheit ist nur ein Tabellennachschlag, der Aufwand liegt aber weiterhin in der Paarung und wächst mit dem Quadrat der Fokalelementzahl; bei vier Stationen lassen sich 49 Paare noch zeilenweise prüfen, verdoppelt man die Fokalelementzahl, vervierfacht sich die Paarzahl.
- **Bedingungen ungeklärt**: Welche Struktur die zugelassene Familie haben muss, damit Schnitte sie nicht verlassen, hatte bisher kein Prüfverfahren; die 7 Knoten der vier Stationen ließen sich nur durch paarweise Prüfung von 49 Schnitten kontrollieren, und ob unter einer solchen Struktur jede Schnittmasse ohne paarweise Summierung auskommt, war nicht definiert.

### Einsichten aus dieser Einheit

- **Baumknoten**: Jede Menge der zugelassenen Familie wird als ein Knoten des Baums samt allen seinen Blättern geschrieben; zwei beliebige Knoten sind entweder ineinander enthalten oder disjunkt, im ersten Fall ist der Schnitt der kleinere Knoten, im zweiten die leere Menge (17.1).
- **Abgeschlossenheit**: Die Familie ist unter Schnitt innerhalb dieser 7 Knoten und der leeren Menge abgeschlossen; 16 Teilmengen verdichten sich zu 7 Knoten plus einer leeren Menge. Ein voller binärer Baum mit $n$ Blättern hat $2n-1$ Knoten (ein allgemeiner Baum, in dem jeder innere Knoten mindestens zwei Kinder hat, hat höchstens $2n-1$ Knoten), was linear zur Zahl der Stationen ist.
- **Summierung entlang der Kette**: $Q_i(X)$ bezeichnet die Masse des $i$-ten Berichts, entlang der Ahnenkette bis zur Wurzel aufsummiert und $X$ eingeschlossen; damit der Schnitt genau $X$ ist, muss mindestens eine Seite $X$ wählen; man zieht den doppelten Term ab, in dem beide Seiten es wählen.
- **Kosten pro Knoten**: Eine Berechnung sinkt auf drei Multiplikationen und zwei Additionen bzw. Subtraktionen; kumulierte Werte der Elternknoten werden im Baum nach unten weitergegeben, jede Kante wird einmal durchlaufen, und 49 Paare treten nicht mehr auf.

!!! important "Kernformel"
    $$m_{\cap}(X)=m_1(X)Q_2(X)+m_2(X)Q_1(X)-m_1(X)m_2(X)$$

### Grenzen und Kosten

- **Berichte müssen Knoten sein**: Berichtet man, das Paket liege in A oder C, so schneidet $\{A,C\}$ den Nordbereich, ohne dass eine Menge die andere enthält; für $X=\{A\}$ liefert die Formel aus 17.2 den Wert 0, während der tatsächliche Wert im Beispiel aus 17.3 $0.6\times1=0.6$ ist. Eine für den Baum geschriebene Formel kann das paarweise Schneiden nicht ersetzen.
- **Der Baum kann sich ändern**: Ein neues Gebiet oder eine bereichsübergreifende Verknüpfung ändert die Knotenmenge; Abgeschlossenheit und kumulierte Größen müssen neu berechnet werden.
- **Umfang**: Ein voller binärer Baum mit $n$ Blättern hat $2n-1$ Knoten (ein allgemeiner Baum höchstens $2n-1$, zuzüglich der leeren Menge); die Knotenformel auf dem Baum kumuliert pro Bericht einmal entlang jeder Kante, der Aufwand wächst linear mit der Knotenzahl; bei Rückkehr zum paarweisen Schneiden ist die Paarzahl das Quadrat der Knotenzahl, sodass Sampling nur bei bereichsübergreifenden Berichten oder sehr vielen Knoten nötig wird. 17.3 lokalisiert mit einem bereichsübergreifenden Bericht den genauen Schritt, in dem die Formel versagt, und Einheit 18 wechselt zum Sampling zur Schätzung von Schnitten und Konflikt.

!!! warning "Leicht in die Irre"
    Ein bereichsübergreifender Bericht wie $\{A,C\}$ ist mit dem Nordbereich nicht geschachtelt; für $X=\{A\}$ liefert die Formel aus 17.2 den Wert 0, während der tatsächliche Wert im Beispiel aus 17.3 $0.6\times1=0.6$ beträgt; ändert sich die Baumstruktur, müssen Abgeschlossenheit und kumulierte Größen neu berechnet werden.
## 17.1　Zuerst prüfen, welche Schnitte auftreten können {#_1}

Bevor man den Baum nutzt, muss man bestätigen: Bleibt das Ergebnis im Rahmen der Familie, wenn man zwei beliebige zugelassene Fokalelemente schneidet? Jeder Baumknoten wird als die Menge aller Blätter des Teilbaums mit diesem Knoten als Wurzel dargestellt. Zwei beliebige Knoten sind entweder ineinander enthalten oder disjunkt. Im ersten Fall ist der Schnitt die kleinere Menge, im zweiten die leere Menge. Vier Stationen haben insgesamt $2^4=16$ Teilmengen; bei der Konjunktion müssen nur sieben Knoten und die leere Menge für den Konflikt festgehalten werden.

[![The root covers all depots. The north branch contains A and B, the south branch C and D.](../../assets/depots.png){ .lesson-figure }](../../assets/depots.png)

```pycon
>>> from itertools import product
>>> nodes = [frozenset(s) for s in ('ABCD', 'AB', 'CD', 'A', 'B', 'C', 'D')]
>>> intersections = {x & y for x, y in product(nodes, repeat=2)}
>>> len(intersections), intersections == set(nodes) | {frozenset()}
(8, True)

```

Diese Eigenschaft hält die exakte Konjunktion stets innerhalb der ursprünglichen Tabelle. Beim Vergleich von [Kapitel 12 der Anthologie](https://doi.org/10.1007/978-3-540-44792-4_12) und [Kapitel 18](https://doi.org/10.1007/978-3-540-44792-4_18) kann man zuerst die von den Autoren zugelassene Hypothesenfamilie bestimmen und dann untersuchen, wie der Baum zur Beschleunigung genutzt wird. Im Folgenden prüft man die Handrechnung auf dem Baum mit der allgemeinen spärlichen Konjunktion.

## 17.2　Masse entlang der Ahnenkette aufsummieren {#_2}

Die Abgeschlossenheit garantiert nur, dass jeder Schnitt in der Tabelle bleibt; sie sagt nicht, wie viel Masse er erhalten soll: Die paarweise Paarung der 7 Knoten ergibt weiterhin 49 Paare. Angenommen, zwei Scanner liefern unabhängig Evidenz. Der erste weist dem Nordbereich 0.6 und der Wurzel 0.4 zu. Der zweite weist Station A 0.5, dem Südbereich 0.2 und der Wurzel 0.3 zu. Man berechnet den Beitrag jedes Fokalelementpaares als Produkt der Massen beider Seiten.

- A gehört sowohl zum Nordbereich als auch zur Wurzel, daher beträgt die Masse von A $(0.6+0.4)\times0.5=0.5$.
- Der Südbereich schneidet die Wurzel und ergibt den Südbereich mit der Masse $0.4\times0.2=0.08$. Der Südbereich ist disjunkt zum Nordbereich und liefert die Konfliktmasse $0.6\times0.2=0.12$.
- Die 0.3, die der zweite Scanner der Wurzel zuweist, schneidet den Nordbereich und die Wurzel des ersten Scanners und ergibt $0.6\times0.3=0.18$ für den Nordbereich und $0.4\times0.3=0.12$ für die Wurzel.

Bei der Normierung beträgt die Gesamtmasse der nichtleeren Schnitte $1-0.12=0.88$, daher beträgt die Masse von A $0.5/0.88\approx0.5682$.

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule
>>> root, north, south, a, b, c, d = [Element(set(s)) for s in nodes]
>>> first = Evidence({north: 0.6, root: 0.4})
>>> second = Evidence({a: 0.5, south: 0.2, root: 0.3})
>>> raw = conjunctive_rule(first, second)
>>> [round(raw[k], 3) for k in (a, north, south, root, Element(set()))]
[0.5, 0.18, 0.08, 0.12, 0.12]
>>> round(ds_rule(first, second)[a], 4)
0.5682

```

Für jeden nichtleeren Knoten $X$ schreibt man $Q_i(X)$ für die Masse des $i$-ten Berichts, entlang der Ahnenkette bis zur Wurzel aufsummiert und $X$ selbst eingeschlossen. Damit der Schnitt genau $X$ ist, muss mindestens eine Seite die Masse direkt auf $X$ schreiben, während die andere Seite sie auf $X$ oder einen seiner Ahnen schreibt ($Q$ enthält Letzteres bereits). Zieht man die Dopplung ab, in der beide Seiten es wählen, erhält man

$$
m_{\cap}(X)=m_1(X)Q_2(X)+m_2(X)Q_1(X)-m_1(X)m_2(X).
$$

Hier werden nur nichtleere Knoten berechnet; die Konfliktmasse der leeren Menge muss getrennt berechnet werden, und bei Gesamtmasse 1 gilt $m_{\cap}(\varnothing)=1-\sum_{X \text{Knoten}}m_{\cap}(X)$.

```pycon
>>> from dstz import q
>>> for x in (root, north, south, a, b, c, d):
...     u, v = first.get(x, 0.0), second.get(x, 0.0)
...     predicted = u * q(x, second) + v * q(x, first) - u * v
...     assert abs(predicted - raw.get(x, 0.0)) < 1e-12

```

Man gibt die kumulierten Werte der Elternknoten von der Wurzel nach unten weiter; jede Kante wird nur einmal durchlaufen. Die obigen `q`-Abfragen sind zum zeilenweisen Nachrechnen praktisch; um die Geschwindigkeit des Baums zu nutzen, kann man das Ergebnis des Elternknotens speichern. [Das Rechenproblem aus Kapitel 8](https://doi.org/10.1007/978-3-540-44792-4_8) lässt sich ebenfalls so lesen: Zuerst bestimmt man die Eingabestruktur und schätzt dann, wie viele Terme tatsächlich berechnet werden müssen.

## 17.3　Welchen Schritt zerstört ein bereichsübergreifender Bericht? {#_3}

Die Schlussfolgerung aus 17.1 beruht darauf, dass Knoten geschachtelt oder disjunkt sind, und die Formel aus 17.2 schreibt dies in jeden Term hinein. Ein dritter Scanner berichtet, das Paket liege in A oder C, und weist die gesamte Masse $\{A,C\}$ zu. Diese Menge schneidet den Nordbereich, aber keine Menge enthält die andere. Der Schnitt ist genau $\{A\}$, und keiner der beiden Berichte weist ihm direkt Masse zu. Setzt man in die obige Formel ein, sind die direkten Massen beider Berichte auf A null, daher liefert die Formel ebenfalls null, während der tatsächliche Beitrag $0.6\times1=0.6$ beträgt. Daher genügt es nicht, nur zu prüfen, dass Schnitte in der zugelassenen Familie bleiben (Schnittabgeschlossenheit); alle Fokalelemente müssen Knoten desselben Baums sein, das heißt paarweise geschachtelt oder disjunkt. Nimmt man $\{A,C\}$ und die leere Menge zu den ursprünglichen 7 Knoten hinzu, erhält man zwar eine schnittabgeschlossene Familie aus 9 Mengen, aber keine geschachtelte Struktur, und die Formel versagt weiterhin.

```pycon
>>> across = Evidence({Element(set('AC')): 1.0})
>>> first.get(a, 0.0), across.get(a, 0.0), conjunctive_rule(first, across)[a]
(0.0, 0.0, 0.6)

```

In diesem Fall kann man zum [paarweisen Schneiden](../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule) zurückkehren. Stellen die Knoten verschiedene Variablen wie Wetter und Straßenzustand dar, liest man stattdessen [lokale Elimination](networks.md), die nutzt, welche Variablen die Faktoren gemeinsam haben.

Ungelöst bleiben Umfang und Bedingungen: Die Abgeschlossenheit garantiert der Baum, doch sobald ein bereichsübergreifender Bericht auftritt, muss die Knotenformel auf paarweises Schneiden zurückfallen; auch die Knotenzahl selbst kann so groß werden, dass paarweise Fusion nicht abgeschlossen werden kann. Das nächste Kapitel verwendet Sampling zur Schätzung von Schnitten und Konflikt.

## 17.4　Verwandte Ressourcen {#resources}

[BFTA 2025 Vorlesung 4 · Graphische Modelle und lokale Berechnung](https://www.bfasociety.org/BFTA2025/index.html#programme) bietet öffentliche Vorlesungsunterlagen. Man vergleicht den Hypothesenbaum mit dem Variablengraphen und schreibt jeweils auf, welches Objekt ein Knoten darstellt.

## 17.5　Literaturverzeichnis (References) {#references}

1. Jean Gordon, Edward H. Shortliffe (2008). [A Method for Managing Evidential Reasoning in a Hierarchical Hypothesis Space](https://doi.org/10.1007/978-3-540-44792-4_12). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 311–344.
2. Glenn Shafer, Roger Logan (2008). [Implementing Dempster’s Rule for Hierarchical Evidence](https://doi.org/10.1007/978-3-540-44792-4_18). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 449–476.
3. Jeffrey A. Barnett (2008). [Computational Methods for A Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_8). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 197–216.

[Nächste Einheit　Näherungsrechnung und Stichproben bei hohem Konflikt](sampling.md) · [Lernpfad](index.md)
