# 2　Massen, Commonality-Funktion und Inversion

!!! abstract "Kernpunkte dieses Kapitels"
    - **Frage**: Wie gewinnt man aus Schranken oder Superset-Summen, die durch Aufsummieren von Massen entstehen, die von jeder Menge einzeln erhaltene Masse zurück, und wie verwandelt man die Konjunktion zweier Evidenzen in eine gliedweise Operation?
    - **Wegweiser**: Die Teilmengensumme zerfällt nicht gliedweise mit der Schnittmenge; durch welche Größenmenge lässt sich die Konjunktion in gliedweise Multiplikation überführen? Und wie lassen sich diese neuen Koordinaten und die ursprünglichen Massen ineinander umrechnen?
    - **Vorgehen**: Die Möbius-Inversion führt von den Schranken zurück zu den Massen, die Commonality-Funktion von den Massen zu den Superset-Summen; die Konjunktion multipliziert in $Q$ gliedweise und invertiert danach.
    - **Grenzen**: Die Standardentwicklung setzt $m(\varnothing)=0$ voraus; Massen auf der leeren Menge werden nach Abschnitt 2.5 behandelt; die Umrechnung muss weiterhin $2^n$ Einträge durchlaufen.

**Aufbau dieses Kapitels**

```mermaid
mindmap
  root((Massen, Commonality-Funktion und Inversion))
    2.1 Teilmengen durch Supersets ersetzen
      Commonality-Funktion gliedweise multiplizieren
      Konjunktion wird zur Multiplikation
    2.2 Differenz zwischen Pl und Q
      Schnitt und Enthaltensein
      Differenz höchstens 1
    2.3 Kombinationsmatrizen
      Zwei Matrizen spaltenweise vergleichen
    2.4 Inversionsprüfung
      Negative Masse erkennen
      Monotonie reicht nicht aus
    2.5 Konvention mit leerer Menge
      Gesamtmasse und nichtleere Variante
    Grenzen und Kosten
      Konvention der leeren Menge
      Umfang der Traversierung
```

### Rückblick auf die vorherigen Einheiten

Die Einheit 1 ließ jede Aufzeichnung auf eine Menge verträglicher Wetterlagen verweisen und addierte die Wahrscheinlichkeiten der Aufzeichnungen, die auf dieselbe Menge abgebildet werden, zu einer Masse: 0.42 für $\{雨\}$, 0.18 für $\{晴\}$, 0.40 für $\{雨,晴\}$. Bei der Abfrage eines Ereignisses addiert man die Massen der vollständig im Ereignis liegenden Fokalelemente zur Glaubwürdigkeit und die Massen der das Ereignis schneidenden Fokalelemente zur Plausibilität; die untere und obere Schranke für Regen lauten daher $\operatorname{Bel}(雨)=0.42$ und $\operatorname{Pl}(雨)=0.82$.

Beide Schranken entstehen durch gliedweises Aufsummieren der gesamten Masstabelle; für jede Schranke muss man die Fokalelemente einmal durchgehen. In den aufsummierten Schranken ist nicht erkennbar, wie viel eine Menge selbst erhalten hat; um von den Schranken zu den Massen zurückzukehren, muss man erneut invertieren, und beim Zusammenführen zweier Evidenzen muss man wieder alle Paare schneiden, wobei die Zahl der Paare quadratisch mit der Zahl der Fokalelemente wächst. Dieses Kapitel beantwortet die Fragen, ob sich aus diesen Schranken die von jeder Menge einzeln erhaltene Masse zurückgewinnen lässt und ob sich eine andere Größenmenge finden lässt, mit der die Konjunktion zweier Evidenzen zu einer gliedweisen Operation wird.

### Bisherige Einschränkungen

Am Beispiel des binären Rahmens $\Omega=\{a,b\}$ stellt die folgende Tabelle die Massen der vier Mengen, die beiden Schranken und die Commonality-Funktion zusammen:

| Ereignis | Masse $m$ | Glaubwürdigkeit Bel | Plausibilität Pl | Commonality-Funktion $Q$ |
| --- | ---: | ---: | ---: | ---: |
| Leere Menge | 0 | 0 | 0 | 1 |
| {a} | 0.4 | 0.4 | 0.9 | 0.9 |
| {b} | 0.1 | 0.1 | 0.6 | 0.6 |
| {a,b} | 0.5 | 1 | 1 | 0.5 |

- **Nicht-singuläre Massen müssen invertiert werden**: Die Bel-Spalte enthält nur 0, 0.4, 0.1 und 1; die Singletons lassen sich in diesem Beispiel direkt aus Bel ablesen, aber wie viel $\{a,b\}$ selbst erhalten hat, erhält man erst, wenn man von $\operatorname{Bel}(\{a,b\})=1$ die beiden Singletons abzieht, was 0.5 ergibt.
- **Umfang der gliedweisen Summierung**: Bei drei Atomen und 7 nichtleeren Teilmengen sind $3^3-2^3=19$ Gruppen von Additionen und Subtraktionen nötig.
- **Wachsende Atomzahl**: Bei vier Atomen 65 Gruppen, bei acht Atomen 6305 Gruppen, bei zwanzig Atomen etwa $3.5\times10^{9}$ Gruppen.
- **Monotonie garantiert keine nichtnegativen Massen**: In Abschnitt 2.4 ergeben die drei Singleton-Untergrenzen 0, die binären Mengen 0.6 und die Gesamtmenge 1 eine rückgerechnete Masse der Gesamtmenge von $1-3\times0.6=-0.8$.
- **Die Paarbildung bleibt bestehen**: Beim Zusammenführen zweier Evidenzen werden weiterhin paarweise Schnitte gebildet; bei $p$ bzw. $q$ Fokalelementen sind es $pq$ Paare, bei gleicher Größe also quadratisch viele (Einheit 4).

### Einsichten dieses Kapitels

- **Möbius-Inversion**: Zieht man von $\operatorname{Bel}(A)$ die Massen aller nichtleeren echten Teilmengen ab, bleibt $m(A)$ übrig; man rechnet in aufsteigender Mengengröße.
- **Rekursive Geschlossenheit**: Die echten Teilmengen von $A$ sind alle kleiner als $A$, jeder Schritt verwendet nur bereits berechnete Terme, und das Inversionsergebnis ist eindeutig.
- **Commonality-Funktion**: $Q(A)=\sum_{B\supseteq A}m(B)$ ersetzt die Summation durch Supersets; die Konjunktion wird zur gliedweisen Multiplikation mit anschließender Inversion.
- **Grund für Supersets**: Dass der Schnitt $A$ enthält, ist äquivalent dazu, dass beide Seiten jeweils $A$ enthalten; die Teilmengensumme liefert diese Schlussfolgerung nicht.

!!! important "Kernformel"
    $$m(A)=\sum_{B\subseteq A}(-1)^{|A|-|B|}\operatorname{Bel}(B).$$

### Grenzen und Kosten

- **Voraussetzung der Inversion**: Die Standardentwicklung setzt den Term der leeren Menge als null voraus; soll $m(\varnothing)$ wiederhergestellt werden, ist nach Abschnitt 2.5 die Gesamtmasse anzugeben, und wenn Konfliktmasse auf der leeren Menge bleibt, wird $Q(\varnothing)$ nach den beiden Konventionen getrennt behandelt.
- **Kosten der Teilmengentraversierung**: Der Wechsel zwischen den drei Darstellungen muss weiterhin $2^n$ Einträge durchlaufen; $n$ Atome benötigen $O(n2^n)$ Operationen; die Zahl der Terme der schnellen Transformation in Abschnitt 2.5 ist nicht verringert.
- **Eingabe bereits gegeben**: Die Inversion setzt voraus, dass sich die Masstabelle durch spätere Nachrichten nicht ändert; obere Schranke und Masse lassen sich auf einem endlichen Rahmen ineinander umrechnen, für eine gültige Massenfunktion müssen zusätzlich die Endpunkte korrekt sein und die Möbius-Koeffizienten nichtnegativ (Abschnitt 2.4).
- **Zuerst prüfen**: Das Gegenbeispiel mit negativem Wert in Abschnitt 2.4 zeigt, dass Monotonie nicht ausreicht; zuerst ist zu prüfen, ob die Möbius-Koeffizienten nichtnegativ sind.

!!! warning "Leicht in die Irre zu führen"
    Die Untergrenzen in Abschnitt 2.4 sind monoton, führen aber rückgerechnet auf $-0.8$; setzt man $m(\varnothing)=0$ in eine Masstabelle mit Konflikt ein, wird $Q(\varnothing)$ falsch berechnet.

## 2.1　Teilmengen durch Supersets ersetzen {#_1}

Die Inversion liefert die Massen, aber das Zusammenführen verlangt weiterhin paarweise Schnitte, und die Teilmengensumme zerlegt sich nicht gliedweise mit dem Schnitt: Dass der Schnitt in $A$ liegt, verlangt nicht, dass eine Seite allein in $A$ liegt. Die Commonality-Funktion (commonality) fragt: „Wie viel Masse wurde Kandidatenmengen zugewiesen, die $A$ vollständig enthalten?“ Mit $B$ wird ein an der Summation beteiligtes Fokalelement bezeichnet.

$$
Q(A)=\sum_{B\supseteq A}m(B).
$$

Bei einem Singleton fallen „schneiden“ und „enthalten“ zusammen. Bei zwei Atomen verlangt Pl, dass mindestens eines vorkommt, $Q$ verlangt, dass alle vorkommen. Bildet man die unnormalisierte Konjunktion unabhängiger Quellen, so ist die Tatsache, dass der Schnitt zweier Kandidatenmengen $A$ enthält, genau äquivalent dazu, dass beide Mengen jeweils $A$ enthalten. Damit lassen sich zwei Commonality-Funktionen gliedweise multiplizieren und anschließend einmal invertieren.

[![Bel summiert über Teilmengen von {a}, Q über Obermengen von {a}. Die beiden Summen sind 0.4 und 0.9.](../../assets/subset-sums.png){ .lesson-figure }](../../assets/subset-sums.png)

```pycon
>>> from dstz.math.matrix.transforms import belief_transform, powerset_transform
>>> mass = [0.0, 0.4, 0.1, 0.5]
>>> belief = belief_transform(mass)
>>> belief.tolist()
[0.0, 0.4, 0.1, 1.0]
>>> belief_transform(belief, inverse=True).round(4).tolist()
[0.0, 0.4, 0.1, 0.5]
>>> common = powerset_transform(mass)
>>> common.round(4).tolist()
[1.0, 0.9, 0.6, 0.5]
>>> powerset_transform(common * common, inverse=True).round(4).tolist()
[0.08, 0.56, 0.11, 0.25]

```

Die Vektorindizes folgen der binären Anordnung. Das niedrigste Bit steht für a, das zweite Bit für b, daher bezeichnet Index 3 die Gesamtmenge. Die letzte Zeile berechnet exakt die unnormalisierte Konjunktion zweier Evidenzen mit identischer Masstabelle, die voneinander unabhängig sind. Am Beispiel des Singletons a erhält man für die Masse, deren Schnitt a enthält, $0.9^2=0.81$; zieht man die Masse ab, deren Schnitt die Gesamtmenge ist, nämlich $0.5^2=0.25$, bleiben $0.56$. Die beiden Paare disjunkter Singletons tragen jeweils $0.4\times0.1$ bei, daher erhält die leere Menge die Masse 0.08. Haben beide Nachrichten dieselbe Quelle, siehe [redundante Evidenz](conflict.md).

## 2.2　Aufwärmübung: Wie stark können sich Pl und die Commonality-Funktion eines Ereignisses unterscheiden? {#pl}

Bel, Pl und $Q$ werden alle aus Massen aufsummiert, die Summationsbedingung unterscheidet sich nur geringfügig: Bel verlangt, dass das Fokalelement vollständig in $A$ liegt, Pl verlangt, dass es $A$ schneidet; die Differenz dieser beiden Schranken stammt von Fokalelementen, die Atome außerhalb von $A$ enthalten. $Q$ verlangt, dass das Fokalelement $A$ enthält; seine Differenz zu Pl stammt von Fokalelementen, die nur einen Teil von $A$ überdecken. Wie groß kann die Differenz zwischen Pl und $Q$ für ein nichtleeres Ereignis $A$ höchstens sein? Seien drei Atome in der Reihenfolge a, b, c gegeben, und die beiden Fokalelemente {a,b} und {a,c} tragen die Massen 0.3 bzw. 0.7. Setze $A=\{b,c\}$. Für jedes Fokalelement $B$ prüfe man nacheinander $B\subseteq A$, $B\cap A\ne\varnothing$ und $B\supseteq A$ und berechne daraus Bel, Pl und $Q$.

```pycon
>>> table = [0.0, 0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0]
>>> bc = 2 + 4
>>> lower_bc = belief_transform(table)[bc]
>>> upper_bc = belief_transform(table, domain="plausibility")[bc]
>>> common_bc = powerset_transform(table)[bc]
>>> [float(value) for value in (lower_bc, upper_bc, common_bc)]
[0.0, 1.0, 0.0]
>>> powerset_transform(table).round(3).tolist()
[1.0, 1.0, 0.3, 0.3, 0.7, 0.7, 0.0, 0.0]

```

**Lösung.** Beide Fokalelemente enthalten das Atom a außerhalb des Ereignisses $A$, daher $\operatorname{Bel}(A)=0$. Sie schneiden $A$ über b bzw. c, daher $\operatorname{Pl}(A)=0.3+0.7=1$. Beiden Fokalelementen fehlt ein Mitglied von $A$, daher $Q(A)=0$. In diesem Beispiel ist $A=\{b,c\}$ nichtleer, und die Differenz zwischen Pl und $Q$ erreicht ihr Maximum 1; für $A=\varnothing$ gilt eine gesonderte Berechnung nach der Konvention in Abschnitt 2.5.

Nun fügt man eine weitere Nachricht hinzu, die ihre gesamte Masse {b,c} zuweist. Man versuche getrennt die Konjunktion und die Disjunktion. Die erstere behält den Schnitt, die letztere die Vereinigung. Dass die Vereinigung zweier Mengen in einer Menge liegt, verlangt genau, dass beide Seiten darin liegen; bei der Disjunktion multipliziert man daher die Teilmengensummen (`implicability`), also $I(A)=\sum_{B\subseteq A}m(B)$. Sie schließt den Term der leeren Menge ein und stimmt nur bei $m(\varnothing)=0$ mit Bel überein.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> extra = [0.0] * 8
>>> extra[bc] = 1.0
>>> combine_vectors(table, extra).round(3).tolist()
[0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0, 0.0]
>>> combine_vectors(table, extra, rule="disjunctive").round(3).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0]

```

In der ersten Zeile gehen die beiden Terme getrennt an b und c. In der zweiten Zeile führt die Vereinigung unabhängig vom gewählten Fokalelement zur Gesamtmenge. Ändert man die Masse von `extra` auf das Singleton b, wie viel fällt nach der Konjunktion auf die leere Menge? Nur {a,c} ist zu ihm disjunkt, daher beträgt der Konflikt 0.7.

## 2.3　Die beiden Kombinationsmatrizen von Smets nachrechnen {#smets-table}

Die Gleichung, die die Konjunktion als gliedweise Multiplikation in $Q$ schreibt, braucht eine externe Kontrolle: Im Folgenden werden zwei Kombinationsmatrizen spaltenweise nachgerechnet. Die Diagonale der Konjunktionsmatrix soll gliedweise gleich $Q$ sein, die Diagonale der Disjunktionsmatrix gliedweise gleich der Teilmengensumme. Die Originaldaten stammen aus dem [Smets-Matrixaufsatz](https://doi.org/10.1016/S0888-613X%2802%2900066-X), verglichen mit den beiden Matrizen in [Tabelle 10, Abschnitt 10 des Autorenmanuskripts](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18). Die letzte Spalte der Konjunktionsmatrix $S$ ist gleich der ersten Spalte der Disjunktionsmatrix $G$. In aufsteigender Zeilenreihenfolge wird diese Spalte in `published` gespeichert und dient als Massevektor der ersten Evidenz. Die acht Positionen sind in dieser Reihenfolge: leere Menge, a, b, ab, c, ac, bc, abc, wobei bc die Menge {b,c} bezeichnet.

Warum liest man diese beiden Spalten? Die Spalte $j$ der Matrix gibt das Kombinationsergebnis an, wenn die zweite Evidenz ihre gesamte Masse auf die $j$-te Menge legt. Jede Menge, geschnitten mit der Gesamtmenge oder vereinigt mit der leeren Menge, ergibt sich selbst. Verwendet man die acht Zeilen der Einheitsmatrix nacheinander als zweite Evidenz, erhält man alle acht Ergebnisse auf einmal. Die Array-Schnittstelle gibt pro Zeile ein Ergebnis aus; transponiert kann man es Spalte für Spalte mit dem Original vergleichen.

```pycon
>>> import numpy as np
>>> published = [0.10, 0.05, 0.20, 0.15, 0.27, 0.08, 0.13, 0.02]
>>> basis = np.eye(8)
>>> S = combine_vectors([published] * 8, basis).T
>>> G = combine_vectors([published] * 8, basis, rule="disjunctive").T
>>> np.testing.assert_allclose(S[:, -1], published)
>>> np.testing.assert_allclose(G[:, 0], published)
>>> S[:, bc].round(2).tolist()
[0.15, 0.0, 0.35, 0.0, 0.35, 0.0, 0.15, 0.0]
>>> G[:, bc].round(2).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.7, 0.3]

```

**Die siebte Spalte von Hand.** Der Index 6 entspricht bc. Die nach der Konjunktion auf bc verbleibende Masse stammt von bc und abc, insgesamt $0.13+0.02=0.15$, gleich $Q(bc)$. Die nach der Disjunktion auf bc verbleibende Masse stammt von der leeren Menge, b, c und bc, insgesamt $0.10+0.20+0.27+0.13=0.70$. Erst nach Abzug der 0.10 der leeren Menge erhält man $\operatorname{Bel}(bc)=0.60$. Für die Masse, deren Schnitt bc trifft, sind zusätzlich ab, ac und abc zu addieren, daher $\operatorname{Pl}(bc)=0.85$.

```pycon
>>> round(float(belief_transform(published)[bc]), 2)
0.6
>>> round(float(belief_transform(published, domain="plausibility")[bc]), 2)
0.85
>>> np.testing.assert_allclose(np.diag(S), powerset_transform(published))
>>> np.testing.assert_allclose(np.diag(G), powerset_transform(published, domain="implicability"))

```

Die letzten beiden Prüfungen übertragen die soeben für bc angestellte Überlegung auf alle Mengen. Man vergleiche weiter Tabelle 11 und 12 des Originals oder [Matrixmethode und schnelle Kombination](../matrix.md) und den [Quelltext von combine_vectors](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors), um die Zeile zu finden, in der Konjunktion und Disjunktion unterschiedliche Transformationsrichtungen wählen.

## 2.4　Eine Tabelle umgekehrt prüfen {#_2}

Die Inversion hat eine weitere Anwendung: Gibt man eine Gruppe von Untergrenzen vor und die rückgerechnete Masse wird negativ, so können diese Zahlen nicht aus einer nichtnegativen Verteilung stammen. Seien die Untergrenzen der drei Singletons jeweils null, die Untergrenze jeder beliebigen Paarmenge 0.6 und die Untergrenze der Gesamtmenge 1. Diese Gruppe von Untergrenzen ist mit wachsender Menge monoton; kann sie aus nichtnegativen Massen erzeugt werden?

```pycon
>>> lower = [0.0, 0.0, 0.0, 0.6, 0.0, 0.6, 0.6, 1.0]
>>> recovered = belief_transform(lower, inverse=True)
>>> round(float(recovered[-1]), 2)
-0.8

```

**Lösung.** Die drei binären Mengen benötigen jeweils 0.6, für die Gesamtmenge bleibt $1-3\times0.6=-0.8$. Monotonie reicht nicht aus, um zu garantieren, dass die Tabelle durch eine Massenfunktion dargestellt werden kann. Auf einem endlichen Rahmen erhält man erst dann eine normalisierte Glaubensfunktion, wenn die Endpunkte korrekt und alle Möbius-Koeffizienten nichtnegativ sind. Man kann die Singleton-Untergrenzen weiter auf 0.2 ändern; dann benötigt jede binäre Menge zusätzlich 0.2 für sich allein, und der Gesamtmenge fehlen weiterhin 0.2.

## 2.5　Zwei Konventionen für die leere Menge {#_3}

Die Entwicklung der Inversion setzt standardmäßig $m(\varnothing)=0$ voraus, in tatsächlichen Daten trägt die leere Menge jedoch häufig Konfliktmasse; welcher Konvention der Term der leeren Menge folgt, muss zuerst geklärt werden. Die Vektorschnittstelle `powerset_transform` behält alle Terme, daher ist $Q(\varnothing)$ gleich der Gesamtmasse. Das spärliche [q](../../api/math/func.md#dstz.math.func.q) in DSTZ summiert nur nichtleere Fokalelemente. Im folgenden Beispiel ist die Differenz zwischen beiden genau der Konflikt. `belief_transform` stellt den Term der leeren Menge mit der angegebenen Gesamtmasse wieder her; die Gesamtmasse ist standardmäßig 1, ist sie nicht 1, muss sie über `total_mass=` übergeben werden.

```pycon
>>> from dstz import Element, q
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> raw = [0.25, 0.5, 0.0, 0.25]
>>> q(Element(set()), from_mass_vector(raw, ["a", "b"])), float(powerset_transform(raw)[0])
(0.75, 1.0)
>>> belief_transform(belief_transform(raw), inverse=True).tolist()
[0.25, 0.5, 0.0, 0.25]

```

Man folge von [belief_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform) zu [powerset_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform). Jede Runde behandelt genau ein Bit: vorwärts wird addiert, rückwärts subtrahiert. $n$ Atome benötigen $O(n2^n)$ Operationen und speichern weiterhin $2^n$ Zahlen. Bei wenigen Fokalelementen kann man die spärliche Tabelle direkt durchlaufen. [Chateauneuf und Jaffray, Kapitel 19 der Anthologie](https://doi.org/10.1007/978-3-540-44792-4_19) · [Original zur schnellen Transformation](https://arxiv.org/abs/1304.1122)

Ungelöst bleiben Umfang und Voraussetzungen: Der Wechsel zwischen den drei Darstellungen muss weiterhin auf $2^n$ Termen gliedweise erfolgen, und der Term der leeren Menge muss weiterhin nach der jeweiligen Konvention gesondert behandelt werden. Alle diese Ergebnisse setzen voraus, dass die Evidenz bereits gegeben ist; wie die Massen beim Eintreffen neuer Nachrichten aktualisiert werden, übernimmt das nächste Kapitel.

## 2.6　Verwandte Ressourcen {#resources}

Das [BFAS-Softwareverzeichnis](https://www.bfasociety.org/#software) listet mehrere Implementierungen von Glaubensfunktionen. Bevor man mit der TBM-Toolbox daraus Tabelle 10 nachrechnet, müssen die Position der leeren Menge, die Reihenfolge der Teilmengen und die Richtung von Zeilen und Spalten abgeglichen werden.

## 2.7　Literaturverzeichnis (References) {#references}

1. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
2. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
3. Robert Kennes, Philippe Smets (1990). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1122, 2013.

[Nächste Einheit　Nach Bekanntwerden eines Ereignisses](conditioning.md) · [Lernpfad](index.md)
