---
title: Kontinuierliche Evidenztheorie · Integration, Konflikt und Fusion zufälliger Intervalle
description: Konstruiere aus zwei zufälligen Endpunkten ein abgeschlossenes Intervall, berechne in der Endpunkt-Ebene die Wahrscheinlichkeiten dafür, dass ein Intervall in ein Zielintervall fällt, es schneidet oder es überdeckt, und prüfe mit Python nach, warum die Konfliktmasse zweier unabhängiger Instrumente ein Drittel beträgt.
image: assets/intervals.png
---

# 19　Kontinuierliche Evidenz und Intervallüberlappung

!!! abstract "Kernpunkte dieses Kapitels"
    - **Frage**: Wie lassen sich abgeschlossene Intervalle $[l,r]$ mit kontinuierlichen Endpunkten, die ein Instrument meldet, darstellen und kombinieren?
    - **Wegweiser**: Lassen sich die Fokalelemente noch einzeln aufzählen, wenn die Endpunkte kontinuierliche Werte annehmen? Welchem Bereich der Endpunkt-Ebene entspricht es, wenn ein Intervall in $[a,b]$ fällt, $[a,b]$ schneidet oder $[a,b]$ überdeckt? Wie lässt sich der Konflikt zweier Instrumente anhand ihrer Endpunkte vergleichen?
    - **Vorgehen**: Durch Sortieren die Dichte $f(l,r)=2$ konstruieren, über drei Bereiche integrieren und Bel, Pl und Q erhalten; vier Endpunkte sortieren und den Konflikt berechnen.
    - **Grenzen**: Die Endpunktdichte muss vorab vorgegeben werden, und ein Konflikt von $1/3$ verlangt, dass die vier ursprünglichen Endpunkte kontinuierliche, unabhängig identisch verteilte Zufallsvariablen sind (Endpunkte fallen mit Wahrscheinlichkeit null zusammen); beschränkt man die Endpunkte auf ein endliches Gitter, ändert sich die Schlussfolgerung mit der Gitterdichte und konvergiert erst bei unendlicher Verfeinerung gegen $1/3$.

**Aufbau des Kapitels**

```mermaid
mindmap
  root((Kontinuierliche Evidenz und Intervallüberlappung))
    19.1 Intervalle und drei Bereiche
      Dichte in der Endpunkt-Ebene
      Enthaltensein, Schnitt und Überdeckung
    19.2 Konflikt zweier Instrumente
      Vier Endpunkte sortieren
      Gitterverfeinerung und Grenzwert
    Grenzen
      Dichte ist eine zusätzliche Voraussetzung
      Kontinuierliche Fokalelemente haben keinen endlichen Index
```

### Rückblick auf die vorherigen Einheiten

Einheit 1 addiert die Massen der vollständig im Ereignis liegenden Fokalelemente zur unteren Schranke $\operatorname{Bel}$ und die Massen der das Ereignis schneidenden Fokalelemente zur oberen Schranke $\operatorname{Pl}$; die Commonality-Funktion aus Einheit 2, $Q(S)=\sum_{T\supseteq S}m(T)$, addiert die Massen der $S$ enthaltenden Fokalelemente. Einheit 4 multipliziert die Fokalelemente zweier Berichte paarweise und fasst sie nach Schnittmengen zusammen: Das Radar gibt Regen 0.6 und der Gesamtmenge 0.4, die Bodenstation gibt Trockenheit 0.3 und der Gesamtmenge 0.7, die vier Paarprodukte ergeben 0.18 für die leere Menge, 0.42 für Regen, 0.12 für Trockenheit und 0.28 für die Gesamtmenge, unter Verträglichkeit wird anschließend durch $1-K=0.82$ geteilt. Einheit 18 zeigt mit der Vierfeldertafel aus Einheit 14 (links A 0.6, AB 0.4; rechts B 0.5, AB 0.5; exakt $K=0.3$), wie man das Durchlaufen durch Stichproben ersetzt: Nach der Masse wird auf jeder Seite ein Fokalelement gezogen und der Schnitt gezählt; von zehntausend Ziehungen waren 2946 Konflikte, was $\hat K=0.2946$ ergibt.

Diese Berechnungen verlangen alle, dass die Fokalelemente einzeln aufgelistet und nummeriert werden können: Bel, Pl und Q sind Summen endlich vieler Fokalmasse, die Konjunktion paart die Fokalelemente beider Seiten, und auch die Stichproben entnehmen nach der Massenverteilung einzeln Fokalelemente. Meldet ein Instrument abgeschlossene Intervalle mit kontinuierlichen Endpunkten, gibt es unendlich viele Fokalelemente ohne Zeilennummern, und die Paare lassen sich nicht erschöpfend bilden; untere Schranke, obere Schranke und Konfliktmasse lassen sich nicht durch endlich viele Additionen ablesen. Wie man in der Endpunkt-Ebene die Wahrscheinlichkeiten dafür definiert, dass ein Intervall in ein Ziel fällt, es schneidet oder überdeckt, und wie groß die Konfliktmasse zweier unabhängiger Instrumente ist, war bisher nicht behandelt.

### Bisherige Einschränkungen

- **Endliche Fokalelementliste**: Die Fokalelemente der vorherigen achtzehn Einheiten sind alle endlich; bei je zehntausend entstehen etwa hundert Millionen Paare, und auch die Stichproben in [Einheit 18](sampling.md) sind auf endliche Fokalelemente beschränkt.
- **Überabzählbare Intervalle**: Intervalle haben keine Zeilennummern und lassen sich nicht einzeln auflisten, die Paare sind unendlich viele, und Bel lässt sich nicht durch endlich viele Additionen ablesen; auch eine Regel, kontinuierliche Ablesungen als Endpunktdichte zu schreiben, gab es bisher nicht.
- **Kontinuierliche Bereiche undefiniert**: Welchem Bereich der Endpunkt-Ebene es entspricht, wenn ein Intervall in $[a,b]$ fällt, $[a,b]$ schneidet oder $[a,b]$ überdeckt, und wie man darüber integriert, war bisher nicht definiert.

### Einsichten dieses Kapitels

- **Zufälliges Intervall**: Ziehe unabhängig zwei Zahlen gleichverteilt aus $[0,1]$; die kleinere sei $L$, die größere $R$, dann ist das abgeschlossene Intervall $[L,R]$ das Fokalelement.
- **Endpunktdichte**: Für $l<r$ ergeben die ursprünglichen Paare $(l,r)$ und $(r,l)$ nach dem Sortieren dasselbe Endpunktpaar, daher gilt $f(l,r)=2$ mit Träger $0\le l\le r\le1$ und Fläche $1/2$.
- **Drei Bereiche** ($0\le a\le b\le1$): Über $a\le l\le r\le b$ integriert ergibt $(b-a)^2$; über $l\le b,\ r\ge a$ ergibt $1-a^2-(1-b)^2$; über $l\le a,\ r\ge b$ ergibt $2a(1-b)$.
- **Konfliktmasse**: Nach dem Sortieren der vier Stichprobenwerte gibt es für die Lage des ersten Instruments $\binom{4}{2}=6$ gleich wahrscheinliche Kombinationen; nur die beiden vorderen oder die beiden hinteren sind getrennt, der Konflikt beträgt $2/6=1/3$.
- **Das Gitter ändert das Ergebnis**: Auf einem endlichen Gitter können Endpunkte zusammenfallen, und Berührung zählt als Schnitt; die Konfliktmasse verschiebt sich mit der Gitterdichte (19.2).
- **Gültigkeitsbedingungen**: Jedes Instrument bildet sein Intervall durch Sortieren zweier kontinuierlicher, unabhängig identisch verteilter ursprünglicher Ablesungen; die beiden Quellen sind voneinander unabhängig und verwenden dieselbe stetige Verteilung (sodass die vier ursprünglichen Ablesungen unabhängig identisch verteilt sind). Dann ist der Konflikt allein durch die Ordnungsstruktur bestimmt und beträgt $1/3$. Gibt man dagegen eine beliebige stetige Intervalldichte vor (etwa $f(l,r)=6(1-r)$), kann der Konflikt selbst bei unabhängig identisch verteilten Quellen von $1/3$ abweichen.

!!! important "Kernformel"
    $$f(l,r)=2,\quad 0\le l\le r\le1;\qquad \operatorname{Bel}=(b-a)^2,\ \operatorname{Pl}=1-a^2-(1-b)^2,\ Q=2a(1-b),\quad 0\le a\le b\le1$$

### Grenzen und Kosten

- **Die Dichte ist eine Wahl**: Die Gleichverteilung ist nur die Wahl dieser Seite; hat die Endpunktverteilung des Instruments eine andere Herkunft, muss man die Dichte zuerst aus dem Ablesemodell gewinnen. Ersetzt man die Dichte auf demselben Träger, bleiben die Prüfbedingungen der Bereiche in 19.1 unverändert, nur der Integrand ändert sich; lässt sich die neue Dichte nicht als $2g(l)g(r)$ zerlegen (also nicht als Sortierung zweier unabhängiger Ablesungen derselben stetigen Verteilung), ändert sich die Konfliktwahrscheinlichkeit in 19.2 im Allgemeinen.
- **Exakte Punktmasse**: Meldet das Instrument exakte Punkte mit positiver Wahrscheinlichkeit, muss die Masse auf der Diagonale gesondert berücksichtigt werden.
- **Einzelpunkt-Ablesung**: Im Modell ohne exakte Punktmasse gilt für $a=b=0.5$: $\operatorname{Pl}=Q=0.5$, und die Wahrscheinlichkeit vollständigen Enthaltenseins ist null.
- **Keine Größenverteilung**: Die Dichte beschreibt, welche Intervalle das Instrument meldet, nicht die Verteilung einer Größe innerhalb des Intervalls; eine Verwechslung führt zu einer falschen Deutung von Bel und Pl.
- **Paarbildung ohne endlichen Index**: Abschnitt 19.2 dieser Seite leitet nur den Konflikt zweier unabhängiger Beobachtungen desselben Modells und das Pl eines Einzelpunkts her; die Fusiondichte einer allgemeinen kontinuierlichen Konjunktion ergibt sich aus dem Produkt der Commonality-Funktion und gemischten partiellen Ableitungen, siehe Implementierung und API-Dokumentation, hier wird sie nicht hergeleitet; wer Matrix- oder Spektralverfahren des endlichen Rahmens anwenden will, muss die Endpunkte zuerst diskretisieren.

!!! warning "Leicht in die Irre zu führen"
    Bei einem Gitter von 101 Punkten beträgt der Konflikt noch etwa 0.327 statt $1/3$; zählt man Berührung als Schnitt, wird der Konflikt nach unten gedrückt, und erst unendliche Verfeinerung konvergiert.

## 19.1　Enthaltensein, Schnitt und Überdeckung von Intervallen {#_1}

Diese Seite verwendet abgeschlossene Intervalle, die zwei Instrumente für dieselbe Größe melden, als Fokalelemente. Ein einzelnes Instrument zieht jedes Mal zwei Zahlen unabhängig gleichverteilt aus $[0,1]$; die kleinere sei $L$, die größere $R$, und das Intervall $[L,R]$ ist eine Meldung. Die gemeinsame Dichte der Endpunkte ist $f(l,r)=2$ ($0\le l\le r\le1$), der Träger ist ein Dreieck mit Fläche $1/2$, und nach der Integration beträgt die Gesamtmasse 1.

Die Intervalle lassen sich nicht einzeln aufzählen, aufzählen lassen sich die Bereiche in der Endpunkt-Ebene: Um zu bestimmen, ob ein gemeldetes Intervall vollständig in $[a,b]$ fällt, ob es $[a,b]$ schneidet und ob es $[a,b]$ überdeckt, werden zuerst drei Bereiche abgegrenzt. Setze $0\le a\le b\le1$; die Integrationsvariablen sind der linke Endpunkt $l$ und der rechte Endpunkt $r$.

| Frage | Bedingung | Ergebnis |
| --- | --- | --- |
| Ganz innen enthalten, Bel | $a\le l\le r\le b$ | $(b-a)^2$ |
| Mindestens einen Punkt gemeinsam, Pl | $l\le b,\ r\ge a$ | $1-a^2-(1-b)^2$ |
| Überdeckt das ganze Ziel, Q | $l\le a,\ r\ge b$ | $2a(1-b)$ |

Bel verlangt, dass beide Stichproben in $[a,b]$ fallen, die Wahrscheinlichkeit beträgt $(b-a)^2$. Bei Pl sind nur dann beide Zahlen kleiner als $a$ oder beide größer als $b$, wenn kein Schnitt vorliegt, daher zieht man $a^2$ und $(1-b)^2$ von 1 ab. Die Commonality-Funktion $Q$ verlangt, dass der linke Endpunkt höchstens $a$ und der rechte mindestens $b$ ist; die Integration über das Rechteck ergibt $\int_0^a\int_b^1 2\,dr\,dl=2a(1-b)$. Mit einer anderen Endpunktdichte integriert man weiterhin über die entsprechenden Bereiche der Tabelle. [Smets 2005, Gl. (5)–(7)](https://doi.org/10.1016/j.ijar.2005.04.001)

[![Für das Intervall von 0.25 bis 0.75 liefern die drei schattierten Bereiche Bel 0.25, Pl 0.875 und Q 0.125.](../../assets/intervals.png){ .lesson-figure }](../../assets/intervals.png)

In der Abbildung sind $a=0.25$ und $b=0.75$. Die waagerechte Achse ist der linke, die senkrechte der rechte Endpunkt. Im Dreieck des Trägers beträgt die Dichte überall 2, daher erhält man die Zahlen in der Abbildung, indem man die Fläche des dunklen Teils mit 2 multipliziert.

```pycon
>>> from dstz import IntervalEvidence
>>> sensor = IntervalEvidence(0, 1, lambda l, r: 2.0)
>>> for a, b in [(0.25, 0.75), (0.5, 0.5), (0, 1)]:
...     print([round(f(a, b), 6) for f in (sensor.bel, sensor.pl, sensor.q)])
[0.25, 0.875, 0.125]
[0.0, 0.5, 0.5]
[1.0, 1.0, 0.0]

```

Für $a=b=0.5$ verlangen Schnitt und Überdeckung beide, dass das Intervall den Mittelpunkt enthält, daher gilt $\operatorname{Pl}=Q=0.5$. Vollständiges Enthaltensein in einem Einzelpunkt verlangt $L=R=0.5$, die Wahrscheinlichkeit ist null. Erweitert man das Ziel auf $[0,1]$, fällt jedes Intervall hinein; auf dem Träger $[0,1]$ kann es nur dann überdeckt werden, wenn $L=0,R=1$, dieses Ereignis hat Wahrscheinlichkeit null, daher $Q=0$. Meldet das Instrument exakte Punkte mit positiver Wahrscheinlichkeit, liegt auf der Diagonale der Endpunkt-Ebene Wahrscheinlichkeitsmasse, die neben dem zweidimensionalen Dichteintegral gesondert berücksichtigt werden muss.

## 19.2　Wann zwei unabhängige Instrumente in Konflikt geraten {#_2}

Die drei Bereiche oben beantworten nur, wohin die Ablesung eines Instruments fällt; beim Zusammenführen zweier Ablesungen entsteht Konflikt daraus, dass die beiden Intervalle sich nicht schneiden, dazu müssen zwei Endpunktpaare gleichzeitig gezogen werden. Angenommen, beide Instrumente erzeugen ihre Ablesungen unabhängig nach dem Modell aus 19.1 (beide Quellen gleich verteilt und voneinander unabhängig). Setze $L_{\ast}=\max(L_1,L_2)$ und $R_{\ast}=\min(R_1,R_2)$. Ist $L_{\ast}\le R_{\ast}$, so ist der Schnitt das abgeschlossene Intervall $[L_{\ast},R_{\ast}]$, andernfalls entsteht Konflikt. Auch bloße Berührung zählt als Schnitt, sie hat in diesem Modell Wahrscheinlichkeit null.

Die vier ursprünglichen Stichprobenwerte sind unabhängig identisch verteilt; nach dem Sortieren gibt es für die Positionen der beiden Zahlen des ersten Instruments $\binom{4}{2}=6$ gleich wahrscheinliche Kombinationen. Nur wenn sie die beiden ersten oder die beiden letzten Plätze belegen, sind die Intervalle getrennt, daher beträgt die Konfliktmasse $2/6=1/3$. Beschränkt man die Endpunkte auf $n$ äquidistante Gitterpunkte (Nummern $0,\ldots,n-1$) und zieht jedes Instrument unabhängig mit Zurücklegen zwei Endpunkte aus diesen $n$ Gitterpunkten (Endpunkte desselben Instruments dürfen zusammenfallen) und sortiert sie, so zählt Berührung weiterhin als Schnitt. Unter den beiden geordneten Ziehungen gibt es $(k+1)^2-k^2=2k+1$ Fälle, in denen die größte Nummer $k$ ist; für die beiden geordneten Ziehungen des anderen Intervalls gibt es $(n-1-k)^2$ Fälle, in denen beide Endpunkte strikt größer als $k$ sind; der Faktor 2 vertritt den Tausch der beiden Quellen oben und unten, damit beträgt die Konfliktwahrscheinlichkeit nach Sortieren der vier Endpunkte $\frac{2}{n^4}\sum_{k=0}^{n-1}(2k+1)(n-1-k)^2$. Für $n=11$ ergibt sich $370/1331\approx0.278$, für $n=101$ etwa 0.327, für $n=1001$ etwa 0.333; erst unendliche Verfeinerung erreicht $1/3$. `raw.bel(0, 1)` summiert die Massen aller nichtleeren Schnittmengen und ergibt $1-1/3=2/3$. Dass hier zweimal dasselbe `sensor`-Objekt übergeben wird, bedeutet nur, dass zwei unabhängige Instrumente dieselbe Dichte haben, nicht, dass dieselbe Ablesung zweimal weitergeleitet wurde; die Implementierung rechnet das Produkt zweier unabhängiger Quellen.

```pycon
>>> raw = sensor.combine(sensor, normalize=False)
>>> normalized = sensor.combine(sensor)
>>> round(raw.conflict, 6), round(raw.bel(0, 1), 6)
(0.333333, 0.666667)
>>> for source in (sensor, raw, normalized):
...     print(round(source.pl(0.5, 0.5), 6))
0.5
0.25
0.375

```

Der Schnitt enthält den Mittelpunkt genau dann, wenn beide Intervalle den Mittelpunkt enthalten. Wegen der Unabhängigkeit beträgt das Pl eines Einzelpunkts vor der Normalisierung $0.5^2=0.25$. Enthält der Schnitt den Mittelpunkt, so ist er bereits nichtleer; bedingt man daher auf einen nichtleeren Schnitt, braucht man nur durch die Verträglichkeitswahrscheinlichkeit $2/3$ zu teilen und erhält 0.375.

**Variante.** Ersetzt man den Mittelpunkt durch $x\in[0,1]$, so beträgt die Wahrscheinlichkeit, dass ein einzelnes Instrument ihn überdeckt, $2x(1-x)$. Das normalisierte Pl eines Einzelpunkts lautet $[2x(1-x)]^2/(2/3)$; an den Endpunkten $x=0,1$ ist es 0, beim Mittelpunkt $x=0.5$ beträgt es $0.375$. Prüfe dieses Ergebnis mit $x=0.25$.

```pycon
>>> x = 0.25
>>> expected = (2*x*(1-x))**2 / (2/3)
>>> expected, abs(normalized.pl(x, x) - expected) < 1e-12
(0.2109375, True)

```

Ist eine der beiden Ablesungen lediglich eine Weiterleitung der ersten Ablesung, sind die beiden Aufzeichnungen vollständig korreliert und keine unabhängige zweite Quelle; dann ist der Schnitt das ursprüngliche Intervall, das Pl eines einzelnen Instruments beträgt $\operatorname{Pl}(0.5)=0.5$, und die Formel für unabhängige Quellen von `combine` darf nicht angewendet werden (sonst erhält man 0.375); siehe die wiederholten Quellen in Einheit 5. Siehe weiter den [bedingten Konflikt eines dritten Instruments](../evidence.md#interval-evidence) und den [Quelltext der Intervallfusion](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine).

Ungeklärt bleibt die Struktur der Kombination: Der Schnitt kontinuierlicher Fokalelemente ist wieder ein Intervall; Abschnitt 19.2 dieser Seite leitet nur den Konflikt zweier unabhängiger Beobachtungen desselben Modells und das Pl eines Einzelpunkts her; die Fusiondichte einer allgemeinen kontinuierlichen Konjunktion ergibt sich aus dem Produkt der Commonality-Funktion und gemischten partiellen Ableitungen, ohne dass sich ein endlicher Index angeben ließe, sie wird auf dieser Seite nicht hergeleitet; wer Matrix- oder Spektralverfahren des endlichen Rahmens anwenden will, muss die Endpunkte zuerst diskretisieren.

## 19.3　Verwandte Ressourcen {#resources}

Prüfe die Commonality-Funktion mit dem [Doppelintegral von SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.dblquad.html) nach. Die äußere Integration läuft über den linken Endpunkt, die innere über den rechten. `dblquad(lambda r, l: 2, 0, 0.25, 0.75, 1)[0]` ergibt 0.125. Beachte, dass der Integrand zuerst die innere Variable `r` entgegennimmt.

## 19.4　Literatur (References) {#references}

1. Philippe Smets (2005). [Belief functions on real numbers](https://doi.org/10.1016/j.ijar.2005.04.001). *International Journal of Approximate Reasoning*, 40(3), 181–223.

[Nächste Einheit　Zwei Spektren des Massenvektors](spectral.md) · [Lernpfad](index.md)
