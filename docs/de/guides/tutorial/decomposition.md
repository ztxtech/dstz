# 14　Kanonische Zerlegung, interner Konflikt und Evidenzrücknahme

!!! abstract "Kernpunkte dieses Kapitels"
    - **Frage**: Kann eine kombinierte Tabelle in eine eindeutige Menge einfacher Faktoren zerlegt werden, und in welchem Term landet die durch Normalisierung entfernte Konfliktmasse?
    - **Leitfragen**: Sind die Commonality-Funktionen zweier einfacher Faktoren multipliziert, wie rekonstruiert man die einzelnen Gewichte aus der kombinierten Tabelle? Weiß man nur, dass mindestens eine Quelle zuverlässig ist, wie vertauscht die disjunktive Richtung über Komplemente? Nachdem der Logarithmus Produkte in Summen verwandelt, wie trennt man jedes Gewicht Term für Term?
    - **Vorgehen**: Logarithmiere die Commonality-Funktion und löse die Gewichte $w(S)$ mit Obermengen-Möbius-Inversion Term für Term; in disjunktiver Richtung ersetzt man Teilmengen durch Komplemente.
    - **Grenzen**: Die Konjunktion verlangt $m(\Omega)>0$, die Disjunktion eine positive Masse der leeren Menge in der ursprünglichen Tabelle; Gewichte können 1 übersteigen; für die Rücknahme müssen die unnormalisierte Konjunktionstabelle und die Commonality-Funktion aufbewahrt werden.

**Aufbau dieses Kapitels**

```mermaid
mindmap
  root((Kanonische Zerlegung und Evidenzrücknahme))
    14.1 Einfache Stützfunktionen
      Teilmengen tragen Gewichte
      Faktor gibt w der Gesamtmenge
    14.2-14.3 Dualität und Inversion
      Teilmenge durch Komplement ersetzen
      Logarithmieren trennt Term für Term
    14.4 Spur der Normalisierung
      Gewicht der leeren Menge 1/0.7
    14.5-14.6 Gewichte und Rücknahme
      Gewicht nichtleerer Teilmenge 4/3
      Durch Commonality-Funktion teilen und invertieren
    Grenzen
      Masse von Ω muss größer 0 sein
      Unnormalisierte Tabelle nötig
```

### Rückblick auf die vorherigen Einheiten

Einheit 1 addiert die Massen der vollständig im Ereignis liegenden Fokalelemente zur unteren Schranke Bel und die Massen der das Ereignis schneidenden Fokalelemente zur oberen Schranke Pl. Einheit 2 wechselt von der Masse zur Commonality-Funktion $Q(S)=\sum_{T\supseteq S}m(T)$, die die Massen der $S$ enthaltenden Fokalelemente summiert; dadurch multipliziert sich die unnormalisierte Konjunktion in $Q$ gliedweise, und es entstehen Schritte, um aus den Schranken zurück auf Massen zu schließen. Einheit 4 multipliziert zwei Berichte paarweise und fasst sie nach Schnittmengen zusammen: Das Radar gibt Regen 0.6 und der Gesamtmenge 0.4, die Bodenstation Sonne 0.3 und der Gesamtmenge 0.7; nach der Paarung erhält die leere Menge 0.18, Regen 0.42, Sonne 0.12 und die Gesamtmenge 0.28; unter Verträglichkeit werden die nichtleeren Terme durch $1-K=0.82$ geteilt, die Masse von Regen wird $0.5122$. Einheit 5 vergleicht, wohin die Masse der leeren Menge geht, und zerlegt in Abschnitt 5.6 wiederholte Quellen in einfache Stützfaktoren, wobei für denselben Faktor das kleinere Gewicht genommen wird.

Diese Einheiten summieren bzw. invertieren eine einzelne Evidenz oder berechnen die kombinierte Tabelle vorwärts. In der kombinierten Tabelle sind die Produkte verschiedener Fokalelementpaare bereits in dieselbe Zelle addiert, und die Normalisierung hat die Masse der leeren Menge aus der Tabelle entfernt; aus der Tabelle lässt sich weder der Beitrag des einzelnen Berichts abtrennen noch erkennen, aus wie vielen Berichten sie entstanden ist. Um jeden Faktor Term für Term zu lösen und einen davon zurückzunehmen, braucht man noch ein Koordinatensystem, in dem die Konjunktion gliedweise abläuft und die Umkehrung definiert ist.

### Bisherige Einschränkungen

- **Massenkoordinaten**: Die Konjunktion läuft paarweise ab, Beiträge verschiedener Faktoren zur selben Zelle werden addiert; aus der Summe lässt sich der einzelne Term nicht isolieren.
- **Zahl der Berichte nicht ablesbar**: Ein Bericht mit 0.6 für A und 0.4 für die Gesamtmenge erzeugt dieselbe Tabelle wie zwei gleichgerichtete Berichte, die je $\sqrt{0.4}$ für die Gesamtmenge behalten; aus der Tabelle sieht man nicht, welche Berichte kombiniert wurden, und kann daher nicht entscheiden, welchen man zurücknimmt.
- **Konflikt hinterlässt keine Spur**: Einheit 4 teilt den unverträglichen Teil durch eine Normierungskonstante und notiert die Masse der leeren Menge als $K$, Einheit 5 vergleicht vier Ziele der Masse der leeren Menge; Radar und Bodenstation ergeben für die leere Menge 0.18, Regen 0.42, Sonne 0.12 und die Gesamtmenge 0.28; nach der Teilung durch 0.82 ist Regen 0.5122. Die normalisierte Tabelle enthält keine Masse der leeren Menge, der Konflikt lebt nur in der Skalierung der übrigen drei Zellen fort.
- **Nur vorwärts gerechnet**: Die Commonality-Multiplikation aus Einheit 2 und die Schnittmengenaggregation aus Einheit 4 berechnen die kombinierte Tabelle beide vorwärts aus bekannten Berichten; aus der kombinierten Tabelle die Faktoren der einzelnen Berichte zurückzurechnen, war noch nicht definiert. Einen veralteten Bericht zurückzunehmen verlangt, zuerst seinen Faktor zu teilen und dann zu invertieren (14.6); diesen Schritt gab es bisher nicht.

### Einsichten dieses Kapitels

- **Commonality-Funktion**: $Q(S)=\sum_{T\supseteq S}m(T)$ ist die Wahrscheinlichkeit, dass das zufällige Fokalelement $S$ enthält; ein Schnitt enthält $S$ genau dann, wenn beide Fokalelemente $S$ enthalten, daher multipliziert die unabhängige Konjunktion die Commonality-Funktionen gliedweise.
- **Warum der Logarithmus**: Ein einfacher Faktor mit Stützung $T$ trägt zu $Q(S)$ den Wert 1 bei, wenn $S\subseteq T$, sonst $w(T)$; der Logarithmus macht das Produkt zur Summe, und die Obermengen-Möbius-Inversion trennt die Terme, wobei jeder einem einzigen Teilmengen entspricht (14.3).
- **Disjunktion**: Die Komplementbildung vertauscht Konjunktion und Disjunktion und verlangt, dass die Masse der leeren Menge der ursprünglichen disjunktiven Tabelle positiv ist; nach der Komplementbildung wird sie zur Masse der Gesamtmenge der Konjunktionstabelle (14.2).
- **Spuren der Normalisierung**: Teilt man jedes nichtleere $S$ durch 0.7, wird $Q(S)$ nur um denselben Faktor vergrößert; $Q(\Omega)/Q(S)$ bleibt gleich, und nur das stets 1 bleibende $Q(\varnothing)$ ändert sich nicht mit; die Zerlegung erhält daher ein zusätzliches verallgemeinertes Gewicht, das Abschnitt 14.4 mit $K=0.3$ nachrechnet.

!!! important "Kernformel"
    $$\log w(S)=-\sum_{T\supseteq S}(-1)^{|T|-|S|}\log Q(T),\qquad S\subsetneq\Omega$$

### Grenzen und Kosten

- **Logarithmen müssen definiert sein**: Die Konjunktion verlangt $m(\Omega)>0$, die Disjunktion eine positive Masse der leeren Menge in der ursprünglichen Tabelle; verteilt man die Masse nur auf die beiden Einzelpunkte A und B, so ist $Q(\Omega)=0$, und der Algorithmus für endliche Gewichte aus 14.3 stößt hier an seine Grenze.
- **Gewichte über 1**: Der Anteil $1-w$ dieser Teilmenge ist negativ, der Faktor entspricht keinem Bericht mehr; das Gewicht der leeren Menge in 14.4 ist $w(\varnothing)=1/0.7\approx1.4286$, und nach dem Hinzufügen der Station C in 14.5 gilt $w(A)=4/3$; ein verallgemeinerter Faktor trägt nur die Skalierung.
- **Rücknahme braucht ein Archiv**: Man muss die unnormalisierte Konjunktionstabelle und die Commonality-Funktion des zurückzunehmenden Berichts aufbewahren; jedes $Q_2(S)$ des zurückgenommenen Berichts muss positiv sein, sonst entsteht bei der gliedweisen Division $0/0$ (14.6). In 14.6 liefern zwei gleichgerichtete Berichte, die je $\sqrt{0.4}$ behalten, dieselbe Tabelle wie ein einzelner Bericht; die veraltete Aufzeichnung zu finden verlangt daher weiterhin den Blick auf die Quellennummer.
- **Punktwerte**: Die gesamten Gewichte sind Punktwerte, die aus einer Tabelle berechnet wurden; wie genau sie sind, wenn die Berichte aus Stichproben stammen, bleibt offen. Wie man Schranken angibt, wenn Parameter aus Stichproben bestimmt werden, übernimmt Einheit 15.

!!! warning "Leicht in die Irre"
    $w(\varnothing)=1.4286$ abzuschneiden oder als eigenen gewöhnlichen Bericht zu schreiben, geht schief: Die leere Menge erhielte negative Masse; dieses Gewicht ist bei der Rekonstruktion für die Skalierung zuständig, und wer es abschneidet, holt den ursprünglichen Konflikt zurück (14.4).
## 14.1　Zwei einfache Stützungen gemeinsam {#_1}

Was bei der Rücknahme entfernt wird, ist ein einzelner Bericht; sehen wir zuerst an, welche Tabelle zwei solche Berichte zusammen ergeben. Das Paket liegt in einer der beiden Stationen A und B, die Gesamtmenge sei $\Omega$. Der erste Sortierer gibt A die Stützung 0.6 und lässt den Rest für die Gesamtmenge. Der zweite gibt B die Stützung 0.5 und lässt den Rest ebenfalls für die Gesamtmenge. Ein Bericht, der Masse nur einem nichtleeren echten Teilmengen und der Gesamtmenge zuweist, heißt **einfache Stützfunktion**. Bezeichnet $w$ die für die Gesamtmenge verbleibende Masse, so betragen die $w$-Werte der beiden Faktoren 0.4 und 0.5.

[![Die beiden Stützungen weisen 0.30 dem Konflikt, 0.30 A, 0.20 B und 0.20 der Gesamtmenge zu.](../../assets/factors.png){ .lesson-figure }](../../assets/factors.png)

```pycon
>>> import numpy as np
>>> from dstz import Element, Evidence, ds_rule, mass_vector
>>> from dstz.evpiece import conjunctive_rule, canonical_weights, from_canonical_weights
>>> empty, a, b, whole = [Element(set(s)) for s in ('', 'A', 'B', 'AB')]
>>> first = Evidence({a: 0.6, whole: 0.4})
>>> second = Evidence({b: 0.5, whole: 0.5})
>>> raw = conjunctive_rule(first, second)
>>> m = mass_vector(raw, 'AB')
>>> m.round(4).tolist()
[0.3, 0.3, 0.2, 0.2]

```

Die vier Zellen sind der Reihe nach leere Menge, A, B und Gesamtmenge. Unter der Annahme, dass die beiden Berichte unabhängig sind, bildet man paarweise die Schnittmengen und multipliziert die entsprechenden Massen. A entsteht daraus, dass der erste Bericht A stützt und der zweite die Gesamtmenge behält, mit Masse $0.6\times0.5=0.3$. Stützt der erste Bericht A und der zweite B, so ist der Schnitt leer, und die Konfliktmasse beträgt ebenfalls $0.6\times0.5=0.3$.

## 14.2　Zerlegungsrichtungen für Konjunktion und Disjunktion {#dual}

Die konjunktive Zerlegung setzt voraus, dass beide Berichte gelten; weiß man nur, dass mindestens einer von ihnen zuverlässig ist, wechselt die Kombination zur disjunktiven Regel, und die Faktoren sind in disjunktiver Richtung neu zu berechnen. Die disjunktive Regel bildet von jedem Fokalelementpaar die Vereinigung, und die beiden Richtungen tauschen über die Komplementbildung. Um die Dualität zwischen Disjunktion und Konjunktion zu prüfen, bildet man zuerst von den Fokalelementen der beiden einfachen Stützungen im obigen Beispiel das Komplement; die Gesamtmenge wird dann zur leeren Menge. Die neuen Faktoren weisen Masse nur einem echten Teilmengen und der leeren Menge zu. Nach den De-Morganschen Regeln ist Konjunktion und danach Komplement gleichbedeutend mit Komplement und danach Disjunktion. Erst der Term der leeren Menge macht diese Prüfung möglich.

```pycon
>>> from dstz.evpiece import disjunctive_rule
>>> dual_first = Evidence({b: 0.6, empty: 0.4})
>>> dual_second = Evidence({a: 0.5, empty: 0.5})
>>> union = disjunctive_rule(dual_first, dual_second)
>>> mass_vector(union, 'AB').round(4).tolist()
[0.2, 0.2, 0.3, 0.3]
>>> np.testing.assert_allclose(mass_vector(union, 'AB'), m[::-1], atol=1e-12)

```

Im binären Rahmen vertauscht die Komplementbildung die Indizes 0 und 3 sowie 1 und 2. Um die Faktoren dieser disjunktiven Tabelle zu finden, kann man zuerst jedes Fokalelement durch sein Komplement ersetzen, die konjunktive Zerlegung des nächsten Abschnitts durchführen und dann von den Mengen der Faktoren das Komplement bilden. Hier verlangt man, dass die Masse der leeren Menge der ursprünglichen disjunktiven Tabelle positiv ist; sie wird gerade zur Masse der Gesamtmenge der Konjunktionstabelle. [Smets' disjunktive Regel](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 14.3　Kanonische Faktoren aus einem Konjunktionsergebnis zurückrechnen {#_2}

Der vorige Abschnitt zeigte nur, dass sich die beiden Richtungen vertauschen lassen; einen Algorithmus, aus einer Tabelle die Gewichte zu lösen, gab es noch nicht. Man wechsle zu den Koordinaten der [Commonality-Funktion](transforms.md). Die Gesamtmenge sei $\Omega$. Hier wird die Summe über Obermengen einschließlich der Masse der leeren Menge verwendet, mit $Q(\varnothing)=1$. Die Commonality-Funktion $Q(S)=\sum_{T\supseteq S}m(T)$ ist die Wahrscheinlichkeit, dass das zufällige Fokalelement $S$ enthält. Ein Schnitt enthält $S$ genau dann, wenn beide Fokalelemente $S$ enthalten, daher multipliziert die unabhängige Konjunktion die Commonality-Funktionen gliedweise. Im Beispiel gilt $Q(A)=m(A)+m(AB)=0.5$, ebenso $Q(B)=0.4$.

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform(m).round(4).tolist()
[1.0, 0.5, 0.4, 0.2]
>>> weights = canonical_weights(raw, 'AB')
>>> [round(weights.get(key, 1.0), 4) for key in (empty, a, b)]
[1.0, 0.4, 0.5]
>>> restored = from_canonical_weights(weights, 'AB')
>>> np.testing.assert_allclose(mass_vector(restored, 'AB'), m, atol=1e-12)

```

Warum verwendet der Faktor für A $Q(A)$ als Nenner? Auf den beiden Koordinaten Gesamtmenge und A trägt der B stützende Faktor an beiden Stellen 0.5 bei; durch die Division fällt er heraus. Der A stützende Faktor trägt an beiden Stellen 0.4 bzw. 1 bei, daher $w(A)=Q(\Omega)/Q(A)=0.2/0.5$. Ebenso $w(B)=0.2/0.4$. Ein Faktor mit Gewicht 1 lässt seine ganze Masse bei der Gesamtmenge; die zurückgegebene Tabelle darf ihn weglassen.

Allgemein trägt ein einfacher Faktor mit Stützung $T$ zu $Q(S)$ den Wert 1 bei, wenn $S\subseteq T$, sonst trägt er $w(T)$ bei. Daher ist $Q(S)$ das Produkt der Gewichte aller Faktoren, deren Stützmenge $T$ das $S$ nicht enthält (also $S\not\subseteq T$). Der Logarithmus macht das Produkt zur Summe, und danach trennt die Obermengen-Möbius-Inversion die einzelnen Terme. Für jede echte Teilmenge $S$ (einschließlich der leeren Menge; mit $S=\varnothing$ erhält man $w(\varnothing)$) gilt

$$
\log w(S)=-\sum_{T\supseteq S}(-1)^{|T|-|S|}\log Q(T).
$$

Ist der Rahmen fest, so sichert $m(\Omega)>0$, dass jeder Logarithmus definiert ist. Die Basis des Logarithmus kann beliebig festgelegt werden; ein Basiswechsel ändert nur Zwischengrößen, nicht $w$, und Code und Text unten verwenden den natürlichen Logarithmus $\ln$. Die Gewichte sind durch $Q(S)$ eindeutig bestimmt (bis auf neutrale Faktoren mit Gewicht 1); die kanonischen Faktoren sind eindeutig, die Zahl der ursprünglichen Berichte lässt sich aus der Tabelle jedoch weiterhin nicht bestimmen (14.6). Weist man Masse nur den beiden Einzelpunkten A und B zu, so ist $Q(\Omega)=0$, und dieser Algorithmus für endliche Gewichte erreicht seine Grenze. Man vergleiche `log` und `inverse=True` im [Quelltext von `canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights). [Denœux, Kombination nicht unabhängiger Evidenz](https://doi.org/10.1016/j.artint.2007.05.008)

## 14.4　Wohin der interne Konflikt nach der Normalisierung geht {#internal}

Die Inversion in 14.3 verwendet die Konjunktionstabelle aus 14.1, die noch die Masse 0.3 der leeren Menge trägt; gespeichert wird vom System jedoch die normalisierte Fassung: Der Term der leeren Menge wird entfernt, die übrigen drei Zellen werden durch 0.7 geteilt. Ändern sich die gelösten Gewichte durch diese Division?

```pycon
>>> import math
>>> normalized = ds_rule(first, second)
>>> mass_vector(normalized, 'AB').round(4).tolist()
[0.0, 0.4286, 0.2857, 0.2857]
>>> factors = canonical_weights(normalized, 'AB')
>>> [round(factors[key], 4) for key in (empty, a, b)]
[1.4286, 0.4, 0.5]
>>> round(math.log(factors[empty]), 6), round(-math.log1p(-raw[empty]), 6)
(0.356675, 0.356675)

```

Für nichtleeres $S$ wird $Q(S)$ zugleich auf das $1/0.7$-fache vergrößert, daher bleiben $Q(\Omega)/Q(A)$ und $Q(\Omega)/Q(B)$ gleich. $Q(\varnothing)$ bleibt 1, und so erhält die Zerlegung einen zusätzlichen verallgemeinerten Faktor $w(\varnothing)=1/0.7$. Schreibt man ihn als eigenen gewöhnlichen Bericht, so erhielte die leere Menge eine negative Masse. Dieses Gewicht über 1 trägt bei der Rekonstruktion die Skalierung; wer es abschneidet, holt den ursprünglichen Konflikt zurück.

Für die hier durch Konjunktion (mit Normalisierung nach der Dempster-Regel) zweier gewöhnlicher einfacher Stützungen konstruierte trennbare Stützfunktion (eine aus mehreren einfachen Stützfaktoren zusammengesetzte Stützfunktion) beträgt das logarithmierte Gewicht des Faktors der leeren Menge $\ln w(\varnothing)=-\ln(1-K)$ (in der Literatur oft Konfliktgewicht genannt), wobei $K=0.3$ aus den beiden Faktoren stammt, die sie erzeugt haben. Behandelt man zwei Kopien des normalisierten Ergebnisses als unabhängige Berichte, so erzeugen nur die beiden Kreuzpaarungen von A mit B Konflikt, und die Masse der leeren Menge beträgt $2\times(3/7)\times(2/7)=12/49\approx0.244898$. Achten Sie beim Lesen von [Zhang, Kapitel 15 der Anthologie](https://doi.org/10.1007/978-3-540-44792-4_15) darauf, welche Bedingungen nötig sind, um diese Definition auf allgemeine Stützfunktionen auszudehnen.

```pycon
>>> from dstz.evpiece import conflict_mass
>>> round(conflict_mass(normalized, normalized), 6)
0.244898
>>> rebuilt = from_canonical_weights(factors, 'AB')
>>> np.testing.assert_allclose(mass_vector(rebuilt, 'AB'), mass_vector(normalized, 'AB'), atol=1e-12)

```

## 14.5　Können Gewichte auch ohne Masse der leeren Menge 1 übersteigen? {#1}

Das Gewicht über 1 im vorigen Abschnitt fiel auf die leere Menge und lässt sich noch als Ort des Konflikts lesen. Wenn die Tabelle keine Masse der leeren Menge enthält, können Gewichte dann noch 1 übersteigen? Man füge die Station C hinzu und teile die Masse gleichmäßig auf AB, AC und ABC auf. Alle Fokalelemente enthalten A und schneiden sich gegenseitig. Man versuche, dies allein mit gewöhnlichen Faktoren zu erklären, die AB und AC stützen. Sobald zwei Faktoren AB bzw. AC stützen, fällt Masse auf den Einzelpunkt A, doch in der ursprünglichen Tabelle hat das Einzelpunkt-Fokalelement $\{A\}$ die Masse $m(\{A\})=0$ (obwohl alle drei Fokalelemente A enthalten, ist $\operatorname{Pl}(\{A\})=1$, während $\operatorname{Bel}(\{A\})=0$).

```pycon
>>> crossing = Evidence({Element(set(s)): 1 / 3 for s in ('AB', 'AC', 'ABC')})
>>> parts = canonical_weights(crossing, 'ABC')
>>> [round(parts[Element(set(s))], 4) for s in ('AB', 'AC', 'A')]
[0.5, 0.5, 1.3333]
>>> original = from_canonical_weights(parts, 'ABC')
>>> np.testing.assert_allclose(mass_vector(original, 'ABC'), mass_vector(crossing, 'ABC'), atol=1e-12)

```

Setzt man in die Inversionsformel ein, erhält man $w(A)=Q(AB)Q(AC)/(Q(A)Q(ABC))=4/3$. Nimmt man die beiden gewöhnlichen Faktoren aus 14.5 mit Gewicht $1/2$, die AB bzw. AC stützen, so bleibt nach ihrer Konjunktion $1/4$ auf A. Multipliziert man den verallgemeinerten Faktor mit Stützung A und Gewicht $w(A)=4/3$ in die Commonality-Funktion ein, so wird jedes $Q(S)$ mit $S\not\subseteq A$ mit $4/3$ multipliziert (einschließlich $Q(B)$, $Q(C)$, $Q(BC)$ sowie der in der Inversion tatsächlich verwendeten $Q(AB)$, $Q(AC)$, $Q(ABC)$). Nach der Inversion gehen die Massen von $AB$, $AC$ und $ABC$ jeweils von $1/4$ auf $1/3$ über, $A$ fällt von $1/4$ auf 0, und $B$, $C$, $BC$ sowie die leere Menge bleiben 0. In diesem Beispiel erscheint ein Gewicht über 1 direkt an einer nichtleeren Teilmenge.

## 14.6　Einen bekannten Bericht zurücknehmen und eine Kopie versuchen {#_3}

Einen veralteten Bericht zurückzunehmen heißt, seinen Faktor aus dem Kombinationsergebnis zu teilen, was verlangt, dass man die unnormalisierte Konjunktionstabelle noch zur Hand hat. Behält man die ursprüngliche Konjunktion, kann man Term für Term durch die Commonality-Funktion des bekannten Berichts teilen und dann invertieren. Die Masse der Gesamtmenge beim zweiten Sortierer beträgt 0.5, alle Divisoren sind also positiv. Nimmt man zum Beispiel den zweiten Bericht zurück, so ist $Q_1(A)=0.5/0.5=1$ und $Q_1(AB)=0.2/0.5=0.4$, daher $m_1(A)=1-0.4=0.6$. Ändert man den zweiten Bericht so, dass er die ganze Masse B zuweist, so ist $Q_2(A)=Q_2(AB)=0$: Das A des ersten Berichts und das B des zweiten schneiden sich zur leeren Menge, das AB des ersten und das B des zweiten schneiden sich zu B. Enthielte der erste Bericht zusätzlich Masse, die B stützt, so fiele auch sie in die Zelle B, daher lässt sich allein aus der Konjunktionstabelle nicht unterscheiden, welche Anteile ursprünglich auf B und AB entfielen. In diesem extremen Beispiel tritt an beiden Stellen $0/0$ auf, und das Ergebnis, das der Code nach dem Setzen auf 0 zurückgibt, ist nicht der erste Bericht. Der Code unten verwendet weiterhin die ursprüngliche Tabelle `raw` aus 14.1 und den zweiten Bericht `second` (Masse der Gesamtmenge 0.5), daher lässt sich der zweite Bericht normal zurücknehmen und der erste Bericht wiederherstellen.

```pycon
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> from dstz.evpiece import cautious_rule
>>> remaining = de_conjunctive_rule(raw, second)
>>> mass_vector(remaining, 'AB').round(4).tolist()
[0.0, 0.6, 0.0, 0.4]
>>> repeated = cautious_rule(raw, first)
>>> np.testing.assert_allclose(mass_vector(repeated, 'AB'), m, atol=1e-12)
>>> round(conjunctive_rule(raw, first)[empty], 4)
0.42

```

Die vorsichtige Konjunktion nimmt für denselben Faktor das kleinere Gewicht; ein vorhandenes 0.4 bleibt bei einem weiteren 0.4 also 0.4. Zählt man den ersten Bericht unter unabhängiger Konjunktion erneut mit, so wandern $0.2\times0.6=0.12$ der ursprünglich B stützenden Masse in die leere Menge, und die Konfliktmasse wächst auf $0.3+0.12=0.42$. **Lässt sich an der Zerlegung ablesen, welche Aufzeichnung die doppelte ist?** Zwei gleichgerichtete Berichte, die je $\sqrt{0.4}$ für die Gesamtmenge behalten, hinterlassen nach der Konjunktion ebenfalls 0.4. Um festzustellen, welche Aufzeichnung veraltet ist, muss man weiterhin die Quellennummer prüfen.

Zwei Lücken bleiben: Man erkennt nicht, welche Berichte kombiniert wurden, und muss die Quellennummer nachschlagen; und die Gewichte sind Punktwerte, die aus einer Tabelle berechnet wurden, die nichts darüber aussagt, wie genau sie sind, wenn die Berichte aus Stichproben stammen. Wie man Schranken angibt, wenn Parameter aus Stichproben bestimmt werden, übernimmt das nächste Kapitel.

## 14.7　Verwandte Quellen {#resources}

[BFTA 2025, Vorlesung 3 · Belief-Funktionen kombinieren](https://www.bfasociety.org/BFTA2025/index.html#programme) bietet öffentliche Vorlesungsunterlagen. Vergleichen Sie an zwei Kopien desselben Berichts die vorsichtige Konjunktion und die unabhängige Konjunktion.

## 14.8　Literatur (References) {#references}

1. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
2. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
3. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
4. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.

[Matriximplementierung der Rücknahme](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule) · [Nächste Einheit　Parameter aus Stichproben schätzen](inference.md) · [Lernpfad](index.md)
