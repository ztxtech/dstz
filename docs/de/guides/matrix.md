# Smets' Matrixkalkül und schnelle Kombination

Das Radar sagt Regen, die Bodenstation sagt trocken. In der [Schnitttabelle zweier Vorhersagen](evidence.md#forecast-conflict) haben wir den Konflikt 0,18 berechnet. Bei nur vier Zellen ist das Zell-für-Zell-Ausfüllen bequem. Hätten beide Berichte je 1.024 Fokalelemente, wären über eine Million Zellen zu füllen. Lässt sich jeder Term des Ergebnisses direkt berechnen?

Smets' Verfahren stellt eine andere Frage. Für jede Menge $A$ wird zuerst gefragt, ob der Schnitt $A$ **enthält**, und danach die Masse zurückgewonnen, bei der der Schnitt **genau gleich** $A$ ist. Die erste Frage lässt sich für beide Quellen getrennt beantworten, und schließlich werden die Zahlen an derselben Stelle multipliziert.

## Zuerst eine überprüfbare Antwort festhalten

Nehmen wir an, die beiden Quellen sind unabhängig und meinen dasselbe Wetter zur selben Zeit am selben Ort. Das Radar gibt Regen 0,6, die Bodenstation gibt trocken 0,3, und die restliche Masse bleibt jeweils bei der Gesamtmenge. $R$ stehe für Regen, $D$ für trocken, $\Omega=\{R,D\}$. Führen Sie die Codeabschnitte der Reihe nach mit dem Standard-NumPy-Backend aus.

```pycon
>>> import numpy as np
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule, disjunctive_rule
>>> from dstz.math.matrix.transforms import mass_vector, powerset_transform, combine_vectors
>>> frame = ["雨", "晴"]
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element(set(frame))
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> left, right = mass_vector(radar, frame), mass_vector(station, frame)
>>> left.tolist(), right.tolist()
([0.0, 0.6, 0.0, 0.4], [0.0, 0.0, 0.3, 0.7])
>>> reference = mass_vector(conjunctive_rule(radar, station), frame)
>>> reference.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

Die vier Stellen sind der Reihe nach leere Menge, Regen, trocken, Gesamtmenge. `conjunctive_rule` bildet paarweise den Schnitt und addiert die Produkte mit gleichem Schnitt. Nur das Paar „Regen trifft trocken“ hat keinen gemeinsamen Schnitt, daher ist der erste Term $0.6\times0.3=0.18$. Beide Massenvektoren müssen dasselbe `frame` verwenden, sonst geraten die Stellen von Regen und trocken durcheinander.

## Warum sich mit der Gemeinsamkeitsfunktion unmittelbar multiplizieren lässt

[![Zeilenweises Multiplizieren der Gemeinsamkeiten und Invertieren liefert die Massen 0,18, 0,42, 0,12 und 0,28.](../assets/vectors.png){ .lesson-figure }](../assets/vectors.png)

$B$ und $C$ seien die Kandidatenmengen der beiden Berichte. Damit der Schnitt eine vorgegebene Menge $A$ enthält, müssen beide $A$ enthalten.

$$
B\cap C\supseteq A
\quad\Longleftrightarrow\quad
(B\supseteq A)\land(C\supseteq A).
$$

Addiert man die Massen aller $A$ enthaltenden Fokalelemente eines Berichts, erhält man die Gemeinsamkeitsfunktion $q(A)$. Die Unabhängigkeit macht die gemeinsame Masse eines Fokalpaars zum Produkt der beiden Terme. Daher lässt sich die Summe über alle Paare aufspalten.

$$
\begin{aligned}
q_{\cap}(A)&=\sum_{B\cap C\supseteq A}m_1(B)m_2(C)\\
&=\left(\sum_{B\supseteq A}m_1(B)\right)
  \left(\sum_{C\supseteq A}m_2(C)\right)\\
&=q_1(A)q_2(A).
\end{aligned}
$$

Beispielsweise lassen beim Radar beide Fokalelemente Regen zu, bei der Bodenstation nur die Gesamtmenge. Die Masse, die nach der Konjunktion Regen zulässt, ist $1\times0.7=0.7$. Darin sind auch die 0,28 enthalten, die beide Wetter zulassen.

| Zu enthaltende Menge | Radar $q_1$ | Bodenstation $q_2$ | Beide enthalten $q_{\cap}$ |
| --- | ---: | ---: | ---: |
| Leere Menge | 1 | 1 | 1 |
| Regen | 1 | 0,7 | 0,7 |
| Trocken | 0,4 | 1 | 0,4 |
| Gesamtmenge | 0,4 | 0,7 | 0,28 |

## Diese Tabelle als Matrix schreiben

Die Masse $m$ werde als Spaltenvektor betrachtet. Die Zeilen der Matrix $M_q$ bezeichnen die gefragte Menge, die Spalten das Fokalelement, das die Masse liefert. Enthält die Spaltenmenge die Zeilenmenge, steht dort 1, sonst 0. Die zweite Zeile wählt Regen und Gesamtmenge aus und berechnet genau das eben genannte „lässt Regen zu“.

$$
q=M_qm,\qquad
M_q=
\begin{pmatrix}
1&1&1&1\\
0&1&0&1\\
0&0&1&1\\
0&0&0&1
\end{pmatrix}.
$$

```pycon
>>> from dstz.math.matrix.const import get_qfrm, get_bfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> Mq = get_qfrm(len(frame))
>>> q1, q2 = Mq @ left, Mq @ right
>>> q1.tolist(), q2.tolist()
([1.0, 1.0, 0.4, 0.4], [1.0, 0.7, 1.0, 0.7])
>>> product = q1 * q2
>>> product.round(4).tolist()
[1.0, 0.7, 0.4, 0.28]
>>> round(float(q1 @ q2), 4)
2.38

```

`Mq @ left` bildet mit jeder Zeile der Matrix das Skalarprodukt mit dem Massenvektor. Bei der Kombination wird `q1 * q2` als **elementweise Multiplikation** (Hadamard-Produkt, geschrieben $\odot$) verwendet, sodass jede Menge eine Antwort behält. Das Skalarprodukt zweier eindimensionaler Vektoren `q1 @ q2` addiert die vier Terme, und die erhaltenen 2,38 lassen Regen und trocken nicht mehr unterscheiden.

### Die Masse aus der Gemeinsamkeitsfunktion zurückgewinnen

Wir rechnen von unten nach oben. Die Gesamtmenge hat keine größere Obermenge, ihre Masse ist also 0,28. Die Masse, die nur Regen stützt, beträgt $0.7-0.28=0.42$, die nur trocken stützt $0.4-0.28=0.12$. Zieht man diese drei Terme von der Gesamtmasse 1 ab, bleiben für die leere Menge 0,18. Dieser Schritt heißt Möbius-Inversion.

$$
m_{\cap}=M_q^{-1}\big((M_qm_1)\odot(M_qm_2)\big).
$$

Im Code wird direkt die Gleichung $M_qm_{\cap}=q_{\cap}$ gelöst. `matrix_rule` vereint Transformation, Multiplikation und Lösung in einem Aufruf.

```pycon
>>> raw = np.linalg.solve(Mq, product)
>>> raw.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> via_matrix = matrix_rule(radar, station, Mq, frame)
>>> np.testing.assert_allclose(raw, reference, atol=1e-12)
>>> np.testing.assert_allclose(mass_vector(via_matrix, frame), reference, atol=1e-12)
>>> normalized = raw[1:] / raw[1:].sum()
>>> normalized.round(4).tolist()
[0.5122, 0.1463, 0.3415]
>>> np.testing.assert_allclose(normalized, mass_vector(ds_rule(radar, station), frame)[1:])

```

Die Konjunktion behält zuerst den Konflikt. Soll nach der Dempster-Regel normiert werden, teilt man die nichtleere Masse durch die nichtleere Gesamtmasse 0,82 und setzt die leere Menge auf null. Bei vollem Konflikt ist die nichtleere Gesamtmasse null, und `ds_rule` wirft einen `ValueError`.

Beachten Sie die erste Zeile der Tabelle. Alle Mengen enthalten die leere Menge, daher ist $q(\varnothing)$ der Vektortransformation die **Gesamtmasse** und auch nach der Konjunktion gleich 1. Den Konflikt liest man aus `raw[0]`. Die skalare Abfrage [`q`](../api/math/func.md#dstz.math.func.q) von DSTZ addiert nur nichtleere Fokalelemente; in diesem Beispiel ergibt eine Abfrage der leeren Menge 0,82.

### Wie Smets' Kombinationsmatrix zur Diagonalmatrix wird

Hält man den Radarsbericht fest, so bezeichne „mit dem Radar konjugieren“ die Matrix $S_1$. Smets nennt sie Dempster-Spezialisierungsmatrix (specialization matrix). Gibt die Bodenstation ihre ganze Masse dem $j$-ten Element, wohin geht diese Masse nach der Konjunktion? Die $j$-te Spalte gibt die Antwort. $\operatorname{diag}(q_1)$ in der Formel setzt die Terme von $q_1$ auf die Diagonale und füllt die übrigen Stellen mit null.

$$
S_1=M_q^{-1}\operatorname{diag}(q_1)M_q.
$$

```pycon
>>> S1 = np.linalg.solve(Mq, np.diag(q1) @ Mq)
>>> S1[:, 2].round(4).tolist()
[0.6, 0.0, 0.4, 0.0]
>>> np.testing.assert_allclose(S1 @ right, reference, atol=1e-12)
>>> np.testing.assert_allclose(Mq @ S1, np.diag(q1) @ Mq, atol=1e-12)

```

Der Index 2 gehört zu trocken. Die 0,6, mit der das Radar nur Regen stützt, fällt beim Schnitt mit trocken in die leere Menge, und die restlichen 0,4 bleiben bei trocken. Die Bodenstation gibt trocken tatsächlich 0,3, daher trägt diese Spalte $0.3\times0.6=0.18$ Konflikt bei.

In Massenkoordinaten kann eine Spalte die Masse auf mehrere Stellen verteilen. Wechselt man in Gemeinsamkeitskoordinaten, so hat $M_q S_1 M_q^{-1}$ nur auf der Diagonalen Werte. Die $j$-te Komponente wird nur mit ihrem eigenen Koeffizienten $q_1[j]$ multipliziert. Das ist die Matrixdeutung der elementweisen Multiplikation.

## Welche Matrix bei der Vereinigung an die Stelle tritt

Die Disjunktionsregel gibt jedem Paar von Fokalelementen die Vereinigung. Damit die Vereinigung in $A$ bleibt, müssen beide in $A$ liegen. Daher wird die Teilmengensumme $b$ (implicability) verwendet, die auch die Masse der leeren Menge mitzählt. Bei gleicher Teilmengenreihenfolge ist die Teilmengensummenmatrix $M_b$ genau die Transponierte von $M_q$.

$$
b(A)=\sum_{B\subseteq A}m(B),\qquad b_{\cup}=b_1\odot b_2.
$$

```pycon
>>> Mb = get_bfrm(len(frame))
>>> np.testing.assert_array_equal(Mb, Mq.T)
>>> b1, b2 = Mb @ left, Mb @ right
>>> b1.tolist(), b2.tolist()
([0.0, 0.6, 0.0, 1.0], [0.0, 0.0, 0.3, 1.0])
>>> union = np.linalg.solve(Mb, b1 * b2)
>>> union.round(4).tolist()
[0.0, 0.0, 0.0, 1.0]
>>> np.testing.assert_allclose(union, mass_vector(disjunctive_rule(radar, station), frame))
>>> np.testing.assert_allclose(union, combine_vectors(left, right, rule="disjunctive"))

```

Diesmal ist die Vereinigung aller vier Paare die Gesamtmenge. Bei einer Eingabe mit Konflikt sind $b(A)$ und der Glaubensgrad $\operatorname{Bel}(A)$ zu unterscheiden; sie differieren um $m(\varnothing)$. Mit `powerset_transform(..., domain="implicability")` lässt sich dieser Term erhalten.

## Wo die Beschleunigung einspart

Die ausdrückliche Matrix erlaubt es, jeden Koeffizienten zu prüfen. Bei der eigentlichen Massenrechnung nutzt `powerset_transform` die wiederkehrende Struktur der Matrix aus und addiert bzw. subtrahiert nach Binärbits. Am Radarvektor wird zuerst das Bit für Regen bearbeitet, dann das Bit für trocken. Jede Runde paart nur zwei Stellen, die sich in diesem Bit unterscheiden.

| Schritt | Leere Menge | Regen | Trocken | Gesamtmenge |
| --- | ---: | ---: | ---: | ---: |
| Anfängliche Masse | 0 | 0,6 | 0 | 0,4 |
| Die Regen enthaltende Komponente zur Regen-freien addieren | 0,6 | 0,6 | 0,4 | 0,4 |
| Die trocken enthaltende Komponente zur trocken-freien addieren | 1 | 1 | 0,4 | 0,4 |

Nach der zweiten Runde sind die vier Stellen genau das Ergebnis von `Mq @ left`. Die Inversion ersetzt die Addition jedes Paars durch eine Subtraktion. Um mehrere Berichte zugleich zu behandeln, werden die Teilmengen in die letzte Dimension gelegt. Im Folgenden belegt jeder Bericht eine Zeile; zur Prüfung der Matrixmultiplikation wird daher rechts mit der Transponierten `Mq.T` multipliziert.

```pycon
>>> reports = np.stack([left, right])
>>> common = powerset_transform(reports, domain="commonality")
>>> np.testing.assert_allclose(common, reports @ Mq.T)
>>> fast = powerset_transform(common[0] * common[1], inverse=True)
>>> np.testing.assert_allclose(fast, reference, atol=1e-12)
>>> combine_vectors(left, right).round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

Bei $n$ Atomen macht eine schnelle Transformation $n$ Runden und aktualisiert in jeder Runde $2^{n-1}$ Stellen. Zwei Hintransformationen, eine Rücktransformation und dazwischen $2^n$ Multiplikationen ergeben zusammen eine Zeit von $O(n2^n)$, und jeder Vektor belegt $O(2^n)$ Speicher.

Bei 10 Atomen wären bei paarweiser Aufzählung zweier vollständiger Massentabellen $4^{10}=1\,048\,576$ Paare zu prüfen. Nach den mathematischen Schritten gezählt, leisten drei Transformationen zusammen 15.360 Additionen und Subtraktionen, und zwischen den beiden Gemeinsamkeitsfunktionen sind nur 1.024 Multiplikationen entsprechender Komponenten nötig. Die tatsächliche Laufzeit hängt zusätzlich vom Backend, vom Lesen und Schreiben der Felder und von der Stapelgröße ab. In der NumPy-Implementierung kommt je Runde etwa eine Multiplikation mit dem Vorzeichenfaktor hinzu. Die beiden Vorhersagen vom Anfang haben je zwei Fokalelemente; dort sind vier Schnitte unmittelbar bequem.

### Übung　Wenn ein dritter unabhängiger Bericht hinzukommt

Eine dritte Quelle gibt Regen 0,5 und der Gesamtmenge 0,5. Sagen Sie zuerst den Konflikt voraus. Die bisherigen 0,18 bleiben in der leeren Menge, und von den bisherigen 0,12, die nur trocken stützten, trifft die Hälfte auf Regen; der Konflikt sollte auf 0,24 steigen. Interessiert nur das Endergebnis, so lässt sich durchgehend im Raum der Gemeinsamkeitsfunktionen multiplizieren und zuletzt einmal invertieren.

```pycon
>>> third = np.array([0.0, 0.5, 0.0, 0.5])
>>> all_reports = np.stack([left, right, third])
>>> joint = powerset_transform(all_reports).prod(axis=0)
>>> final = powerset_transform(joint, inverse=True)
>>> final.round(4).tolist()
[0.24, 0.56, 0.06, 0.14]
>>> np.testing.assert_allclose(final, combine_vectors(reference, third), atol=1e-12)

```

Hier multipliziert `axis=0` entlang der Quellen und behält alle Teilmengen. Wird dieselbe Vorhersage weitergeleitet, so wird die Stützung derselben Quelle doppelt gerechnet; vor diesem Vorgehen ist die Herkunft der Nachricht zu prüfen.

## Was sich bei Frequenzen null und π ablesen lässt

Es bleibt bei der Teilmengenreihenfolge `∅, A, B, AB`. Im Ursprung haben alle Massen dasselbe Vorzeichen, daher ist der Spektralwert 1.
Stellt man die Frequenz von A auf π, wechseln die beiden A enthaltenden Terme das Vorzeichen. Im folgenden Beispiel beträgt die Masse, die A enthält,
`0.3 + 0.5 = 0.8`, und der Wert dieses Frequenzpunkts ist `0.2 - 0.8 = -0.6`.

```pycon
>>> import numpy as np
>>> from dstz import fourier_transform, inverse_fourier_transform, walsh_hadamard_transform
>>> m = [0, .3, .2, .5]
>>> corners = np.pi * np.array([[0, 0], [1, 0], [0, 1], [1, 1]])
>>> spectrum = walsh_hadamard_transform(m)
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> np.testing.assert_allclose(fourier_transform(m, corners), spectrum, atol=1e-12)
>>> np.testing.assert_allclose(walsh_hadamard_transform(spectrum, inverse=True), m, atol=1e-12)

```

Schon diese Eckpunkte genügen, um alle Massen zurückzugewinnen. Wer zusätzlich die Phase mittlerer Frequenzen sehen möchte, spannt das Gitter in der Atomreihenfolge auf, beginnt jede Achse bei 0 und füllt äquidistant eine volle Periode, wobei das wiederholte 2π entfällt. `indexing="ij"` sorgt dafür, dass die erste Achse A und die zweite Achse B entspricht.

```pycon
>>> axis = np.arange(4) * np.pi / 2
>>> grid = np.stack(np.meshgrid(axis, axis, indexing="ij"), axis=-1)
>>> sampled = fourier_transform(m, grid)
>>> np.testing.assert_allclose(inverse_fourier_transform(sampled, 2), m, atol=1e-12)

```

Die gemischte partielle Ableitung der Fourier-Transformation im Ursprung, multipliziert mit $i^{|S|}$, liefert genau die Summe der Massen der $S$ enthaltenden Fokalelemente, also $q(S)$.
Daher lassen sich mit `powerset_transform(m)` alle gemischten Momente im Ursprung auf einmal berechnen. Multipliziert man die Walsh–Hadamard-Spektren zweier Evidenzen und invertiert, erhält man die symmetrische Differenz. Stützen beide nur A, so legt XOR die Masse auf die leere Menge und XNOR auf die Gesamtmenge.

```pycon
>>> from dstz import combine_vectors
>>> certain_a = [0, 1, 0, 0]
>>> combine_vectors(certain_a, certain_a, rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors(certain_a, certain_a, rule="xnor").tolist()
[0.0, 0.0, 0.0, 1.0]

```

Siehe [Fourier transform of basic probability assignment, Gleichungen (22)–(24), (28)–(37)](https://doi.org/10.1016/j.ins.2025.122818) und [Walsh-Hadamard Transform of Basic Probability Assignment, Beispiel 2, Proposition 8](https://doi.org/10.1007/978-3-032-41960-6_30).

## Schnittstelle wählen und Originale lesen

| Vorliegende Daten | Wo beginnen |
| --- | --- |
| Ein Wörterbuch mit wenigen Fokalelementen | Mit [paarweisem Schnitt](functions/evpiece/dual.md#usage-dstz.evpiece.dual.conjunctive_rule) den Konflikt behalten |
| Die Matrix Zeile für Zeile prüfen | Die [Transformationsmatrizen konstruieren](functions/math/matrix/const.md) und [`matrix_rule`](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.matrix_rule) verwenden |
| Zwei bereits kodierte Vektorbündel | Mit [`combine_vectors`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.combine_vectors) Konjunktion oder Disjunktion rechnen |
| Mehrere unabhängige Berichte, nur die endgültige Masse gesucht | Mit [`powerset_transform`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.powerset_transform) transformieren, entlang der Quellen multiplizieren und einmal invertieren |

- P. Smets (2002), [The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). Abschnitt 3 des [öffentlichen Manuskripts des Autors](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18) behandelt schnelle Transformationen; die Tabellen 11 und 12 in Abschnitt 10.1 geben die Diagonalisierungen der Konjunktions- bzw. Disjunktionsmatrix. `QfrM` und `BfrM` in der Arbeit entsprechen hier $M_q$ und $M_b$.
- R. Kennes und P. Smets (UAI 1990), [Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122). Vergleichen Sie die schnelle Transformation mit der [Implementierung von `powerset_transform`](../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform) und beobachten Sie, wie in jeder Runde Teilmengen gepaart werden.
