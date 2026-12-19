# 20　Zwei Spektren des Massenvektors

!!! abstract "Kernpunkte des Kapitels"
    - **Problem**: Lassen sich Koordinaten finden, in denen eine Verknüpfung wie Konjunktion oder symmetrische Differenz komponentenweise verläuft, die Transformation umkehrbar ist und das Ergebnis wieder ein Massenvektor ist?
    - **Leitfragen**: Welche Koordinaten machen aus der Paarung der unnormalisierten Konjunktion eine punktweise Multiplikation? Ergibt die punktweise Multiplikation zweier Spektren mit anschließender Rücktransformation die symmetrische Differenz oder den Schnitt?
    - **Vorgehen**: Die Konjunktion multipliziert in den Koordinaten der Gemeinsamkeitsfunktion komponentenweise; die symmetrische Differenz nutzt die Walsh–Hadamard-Matrix, die zugleich ein Sonderfall der Fourier-Transformation an Standardfrequenzpunkten ist.
    - **Grenzen**: Beide Konstruktionen brauchen eine festgelegte Atomreihenfolge, um die Indizes zu ordnen; das Produkt der Walsh-Spektren (und das Fourier-Produkt an Standardfrequenzpunkten) entspricht der symmetrischen Differenz und nicht dem Schnitt.

**Kapitelstruktur**

```mermaid
mindmap
  root((Zwei Spektren des Massenvektors))
    20.1 Walsh–Hadamard-Transformation
      Atome erhalten feste Indizes
      Vorzeichenmatrix ist umkehrbar
    20.2 Fourier-Frequenzpunkte
      Ein Frequenzpunkt gibt zwei reelle Bedingungen
      Gitterpunkte entsprechen vier Zeilen
    20.3 Spektralprodukt
      Konjunktion über die Gemeinsamkeitsfunktion
      Walsh-Spektralprodukt liefert die symmetrische Differenz
    Grenzen
      Atomwechsel ordnet die Indizes um
      Kontinuierliche Fokalelemente bleiben offen
```

### Rückblick auf die vorherigen Einheiten

Einheit 2 übersetzte die Masse in die Gemeinsamkeitsfunktion $Q(A)=\sum_{B\supseteq A}m(B)$, also die Summe der Massen der $A$ enthaltenden Fokalelemente; die unnormalisierte Konjunktion wird auf ihr zur komponentenweisen Multiplikation $Q_{\cap}(S)=Q_1(S)Q_2(S)$. Im Rechenbeispiel aus Einheit 2 gelten $Q(\varnothing)=1$, $Q(\{a\})=0.9$, $Q(\{b\})=0.6$ und $Q(\{a,b\})=0.5$; zwei gleiche, voneinander unabhängige Massentabellen multiplizieren die $Q$-Werte komponentenweise und invertieren, woraus für $\{a\}$ die Masse $0.9^2-0.5^2=0.56$ und für die leere Menge $1-0.9^2-0.6^2+0.5^2=0.08$ folgt. Die Konjunktion aus Einheit 4 paart nach dem Schnitt: Zählt man alle $2^n$ Teilmengen (einschließlich der leeren Menge und der Terme mit Masse null), so sind bei zwei Atomen für 4 Terme 16 Paare und bei drei Atomen für 8 Terme 64 Paare zu rechnen; zählt man nach nichtleeren Fokalelementen, sind es 9 beziehungsweise 49 Paare. Einheit 17 wechselte auf Baumknoten, Einheit 18 auf Stichproben und tauschte den Umfang jeweils gegen Strukturannahmen beziehungsweise Zufallsfehler.

Alle diese Verfahren bleiben bei Koordinaten stehen, die nach Teilmengen geordnet sind. Hin- und Rücktransformation der Gemeinsamkeitsfunktion kosten je $O(n2^n)$ Operationen und stehen noch nicht neben einer weiteren umkehrbaren Koordinatenwahl; jedem Fokalelement einen festen Index zuzuweisen, mit einer Gruppe von Vorzeichenkoeffizienten eine Transformation zu bilden und zu prüfen, ob die komponentenweise Multiplikation in diesen Koordinaten den Schnitt oder die symmetrische Differenz zurückliefert, war bisher nicht definiert.

### Grenzen des bisherigen Vorgehens

- **Paarungskosten**: Nach allen Teilmengen (einschließlich der leeren Menge und der Terme mit Masse null) gezählt: bei zwei Atomen 4 Terme und 16 Paare, bei drei Atomen 8 Terme und 64 Paare; mit jedem weiteren Atom vervierfacht sich die Zahl der Paare. Nach nichtleeren Fokalelementen gezählt sind es 9 beziehungsweise 49 Paare.
- **Teilmengensumme**: Um $\operatorname{Bel}(A)$ abzulesen, muss man noch einmal über die Teilmengen von $A$ summieren.
- **Konjunktion nicht faktorisierbar**: $m_{\cap}(S)$ ist durch beide Tabellen als Ganzes bestimmt; es gibt keine Formel, die nur von $m_1(S)$ und $m_2(S)$ abhängt.
- **Bisherige Umwege**: Einheit 17 wechselt auf Baumknoten, Einheit 18 nutzt Stichproben; der Preis sind Strukturannahmen oder Zufallsfehler.
- **Gemeinsamkeitskoordinaten nicht mit den Spektren verglichen**: Einheit 2 hat die Konjunktion bereits über die Gemeinsamkeitsfunktion in komponentenweise Multiplikation übersetzt; Hin- und Rücktransformation kosten je $O(n2^n)$ und wurden nicht neben die Spektraltransformation gestellt.

### Einsichten aus dieser Einheit

- **Konjunktion multipliziert koordinatenweise**: Bei unnormalisierter Konjunktion wird $S$ genau dann von beiden gestützt, wenn beide $S$ enthalten, daher $Q_{\cap}(S)=Q_1(S)Q_2(S)$.
- **Kosten der Konjunktion**: $Q$ und $m$ sind über die zeta-/Möbius-Transformation verbunden; nötig sind zwei Hintransformationen, eine Rücktransformation (je $O(n2^n)$) und $2^n$ Multiplikationen.
- **Symmetrische Differenz über eine Gruppenoperation**: Die Charaktere auf $(\mathbb{Z}_2)^n$ lauten $(-1)^{|S\cap X|}$; nach $(S,X)$ zur Walsh–Hadamard-Matrix geordnet, ist sie durch Orthogonalität umkehrbar, und die Faltung zur symmetrischen Differenz wird im Spektrum zur punktweisen Multiplikation.
- **Verschiedene Operanden**: Das Spektralprodukt liefert $X\triangle Y$ statt $X\cap Y$; stützen beide nur $A$, so liefert das Spektralprodukt die leere Menge, die Konjunktion dagegen $A$ (20.3).

!!! important "Kernformel"
    $$W(S)=\sum_X(-1)^{|S\cap X|}m(X),\qquad F(\omega)=\sum_X m(X)e^{-i\sum_{j\in X}\omega_j}$$

    $$Q_{\cap}(S)=Q_1(S)Q_2(S)\qquad(\text{unnormalisierte Konjunktion})$$

### Grenzen und Kosten

- **Atomreihenfolge**: Beide Transformationen brauchen eine festgelegte Atomreihenfolge, um die Eingabeindizes zu ordnen; ein Wechsel ordnet nur Indizes und Frequenzachse um, und das Ergebnis permutiert sich entsprechend.
- **Größenwachstum**: Mit jedem Atom steigt die Zahl der Frequenzpunkte von $2^n$ auf $2^{n+1}$, gleicher Herkunft wie die Umfangsprobleme der Einheiten 17 und 18.
- **Zahl der Frequenzpunkte**: Ein allgemeiner Frequenzpunkt liefert mit Real- und Imaginärteil zwei Bedingungen; zählt man unabhängige Frequenzpunkte, braucht die Rücktransformation von $2^n$ Komponenten mindestens $2^{n-1}$ Frequenzpunkte (bei reellen Massen sind negative und positive Frequenzen konjugiert und dürfen nicht doppelt gezählt werden). Das ist eine untere Schranke der Zählung; die Rücktransformationsschnittstelle dieser Seite verlangt je Achse mindestens zwei äquidistante Gitterpunkte, daher wird das Standardgitter $\{0,\pi\}^n$ mit allen $2^n$ Punkten belegt.
- **Nicht behandelt**: Die Diskretisierung kontinuierlicher Fokalelemente wird hier nicht behandelt; Reihenfolge und Struktur liegen nicht in Mengenkoordinaten und bleiben den Einheiten 21 und 22 vorbehalten.

!!! warning "Leicht in die Irre"
    Nur die komponentenweise Multiplikation der Gemeinsamkeitsfunktion ist die Konjunktion; das Produkt der Walsh-Spektren (sowie das Produkt der Fourier-Spektren an den Standardfrequenzpunkten $\{0,\pi\}^n$) liefert die Faltung zur symmetrischen Differenz (XOR), das Fourier-Produkt allgemeiner Frequenzpunkte ist keine XOR-Faltung. Stützen beide nur $A$, so legt das Walsh-Spektralprodukt die Masse $1$ auf die leere Menge, die Konjunktion die Masse $1$ auf $A$.

## 20.1　Was die Walsh–Hadamard-Transformation zählt {#walshhadamard}

Damit jede Menge auf einen Index fällt, wird zuerst die Atomreihenfolge A, B festgelegt. A belegt das niedrigste Bit, B das nächste. In der Reihenfolge der ganzzahligen Indizes 0, 1, 2, 3 stehen die leere Menge, A, B, AB. Für jede Abfragemenge $S$ erhalten Fokalelemente, die mit ihr eine ungerade Zahl von Atomen gemeinsam haben, ein negatives Vorzeichen, bei gerader Zahl ein positives.

$$
W(S)=\sum_X(-1)^{|S\cap X|}m(X).
$$

| Abfrage | leere Menge | A | B | AB | gewichtete Summe |
| --- | ---: | ---: | ---: | ---: | ---: |
| leere Menge | +1 | +1 | +1 | +1 | 1 |
| A | +1 | −1 | +1 | −1 | −0,6 |
| B | +1 | +1 | −1 | −1 | −0,4 |
| AB | +1 | −1 | −1 | +1 | 0 |

```pycon
>>> import numpy as np
>>> import dstz
>>> m = [0.0, 0.3, 0.2, 0.5]
>>> spectrum = dstz.walsh_hadamard_transform(m)
>>> np.round(spectrum.tolist(), 4).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> recovered = dstz.walsh_hadamard_transform(spectrum, inverse=True)
>>> np.testing.assert_allclose(recovered.tolist(), m, rtol=0, atol=1e-12)
>>> np.round(recovered.tolist(), 4).tolist()
[0.0, 0.3, 0.2, 0.5]

```

Bei Abfrage A erhalten die A enthaltenden Fokalelemente ein negatives Vorzeichen, die übrigen ein positives, daher $W(A)=0.2-(0.3+0.5)=-0.6$. Bei Abfrage AB ist die Gesamtmasse der beiden Singletons gleich der Masse von AB, daher $W(AB)=0$. Die Koeffizienten geben hier die Massendifferenz zwischen der Gruppe mit gerader und der Gruppe mit ungerader Überdeckung an.

Die Vorzeichenmatrix $H$ ist symmetrisch, jede Zeile hat mit sich selbst das innere Produkt 4, verschiedene Zeilen haben das innere Produkt 0, daher $H^2=4I$. Die Rücktransformation nimmt dieselbe Addition und Subtraktion noch einmal vor und teilt durch 4; bei allgemeinem $n$ gilt $H^2=2^n I$, die Rücktransformation teilt durch $2^n$, und auch die Fourier-Umkehrung beruht auf der diskreten Orthogonalität äquidistanter Gitterpunkte über eine volle Periode je Achse. Gleitkomma-Auslöschung kann Mantissen von etwa $10^{-17}$ hinterlassen; der Code prüft die zurückgewonnene Masse vor dem Runden mit absoluter Toleranz. [Cheng und Deng, Walsh–Hadamard-Transformation](https://doi.org/10.1007/978-3-032-41960-6_30)

[![Gerade Überdeckung trägt 0,2 bei und ungerade Überdeckung −0,8, woraus der Walsh-Koeffizient −0,6 folgt.](../../assets/parity.png){ .lesson-figure }](../../assets/parity.png)

## 20.2　Was ein Frequenzpunkt der Fourier-Transformation festlegt {#fourier}

Die Vorzeichentabelle des vorigen Abschnitts wurde für jede Abfrage von Hand gerechnet; hier ist zu fragen, wie viele Unbekannte ein Frequenzpunkt festlegt. $u$ und $v$ seien die Kreisfrequenzen von A und B im Bogenmaß. Jedes Atom, das ein Fokalelement enthält, fügt dem Exponenten den zugehörigen Phasenwinkel hinzu. AB enthält beide Atome, sein Phasenwinkel ist $u+v$. Setzt man die Massen dieses Beispiels ein, erhält man

$$
F(u,v)=0.3e^{-iu}+0.2e^{-iv}+0.5e^{-i(u+v)}.
$$

```pycon
>>> value = dstz.fourier_transform(m, [0.5, 1.0])
>>> print(f'{complex(value.item()):.4f}')
0.4067-0.8109j
>>> expected = 0.3*np.exp(-0.5j) + 0.2*np.exp(-1j) + 0.5*np.exp(-1.5j)
>>> np.testing.assert_allclose(value.item(), expected, atol=1e-12)

```

Eine komplexe Zahl liefert nur mit Real- und Imaginärteil zwei reelle Bedingungen. Sind alle vier Gitterwerte unbekannt, lassen sie sich in der Regel selbst bei gegebener Gesamtmasse 1 nicht aus einem Frequenzpunkt eindeutig zurückgewinnen. Lässt man $u$ und $v$ jeweils 0 oder $\pi$ annehmen, erhält man vier Frequenzpunkte. Wegen $e^{-i\pi}=-1$ liefert jedes Atom, das mit $\pi$ angesetzt wird und in einem Fokalelement vorkommt, einen negativen Faktor, daher entsprechen diese vier Frequenzpunkte genau den vier Zeilen der obigen Tabelle.

Die erste Achse des Gitters ist A, die zweite B. Bei zeilenweiser Abflachung liest man nach dem Nullfrequenzpunkt zuerst $(0,\pi)$, also den Koeffizienten von B, und erst danach den Koeffizienten von A. Erst nach der Transponierung ergibt sich die Reihenfolge leere Menge, A, B, AB. `inverse_fourier_transform` nimmt das ursprüngliche Gitter direkt entgegen.

```pycon
>>> grid = [[[0, 0], [0, np.pi]], [[np.pi, 0], [np.pi, np.pi]]]
>>> samples = dstz.fourier_transform(m, grid)
>>> samples.real.round(4).tolist()
[[1.0, -0.4], [-0.6, 0.0]]
>>> np.testing.assert_allclose(samples.T.reshape(-1), spectrum, atol=1e-12)
>>> back = dstz.inverse_fourier_transform(samples, 2)
>>> np.testing.assert_allclose(back, m, rtol=0, atol=1e-12)

```

## 20.3　Welche Verknüpfung liefert das Produkt der Spektren {#_1}

Das punktweise Produkt im Spektrum ist nicht notwendig die Konjunktion; zuerst ist zu prüfen, welche Verknüpfung seine Rücktransformation liefert. Für unabhängig gezogene Fokalelemente $X,Y$ müssen beide $S$ enthalten, damit ihr Schnitt eine nichtleere Menge $S$ enthält. Daher erfüllt die Gemeinsamkeitsfunktion der unnormalisierten Konjunktion $Q_{\cap}(S)=Q_1(S)Q_2(S)$. Beim Produkt der Walsh-Spektren ist das Produkt der beiden Vorzeichen

$$
(-1)^{|S\cap X|+|S\cap Y|}=(-1)^{|S\cap(X\triangle Y)|}.
$$

Atome, die sowohl in $X$ als auch in $Y$ vorkommen, tragen 0 oder 2 zum Exponenten bei und ändern die Parität nicht. Daher ergibt die Rücktransformation des Walsh-Spektralprodukts die Massenverteilung der symmetrischen Differenz $X\triangle Y$. Stützen beide Evidenzen nur A, so ist der Schnitt A und die symmetrische Differenz die leere Menge.

```pycon
>>> certain = [0.0, 1.0, 0.0, 0.0]
>>> w = dstz.walsh_hadamard_transform(certain)
>>> dstz.walsh_hadamard_transform(w*w, inverse=True).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> dstz.combine_vectors(certain, certain).tolist()
[0.0, 1.0, 0.0, 0.0]

```

Das erste Ergebnis hat die Masse 1 auf der leeren Menge, weil die symmetrische Differenz zweier gleicher Mengen leer ist. `combine_vectors` rechnet standardmäßig die unnormalisierte Konjunktion, beim zweiten Ergebnis liegt die ganze Masse auf A. Wird die zweite Evidenz auf B beschränkt, welcher Menge geben dann die symmetrische Differenz und der Schnitt jeweils die Masse 1? Lesen Sie weiter im [Original zur Fourier-Transformation](https://doi.org/10.1016/j.ins.2025.122818), im [Quelltext der Spektren](../../api/math/matrix/spectral.md) und im [Beispiel mit dichterem Gitter](../matrix.md).

Der Preis ist, dass das Spektrum nur Mengen kennt, nicht das Innere einer Menge. Die Permutationen $(A,B)$ und $(B,A)$ fallen nach der Projektion auf die Trägermenge beide auf die Menge $\{A,B\}$ und damit auf denselben Massenterm; die Wege „erst B, dann A“ und „erst A, dann B“ liefern denselben Term, und weder Konflikt noch Kombination können die Reihenfolge ablesen. Einheit 21 schreibt die Reihenfolge in die Kodierung, Einheit 22 lässt dieselbe Graphstruktur jeweils eigene Urteile tragen; sie übernehmen genau die hier verlorene Komponente.

## 20.4　Verwandte Quellen {#resources}

Mit [SciPys `hadamard`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.hadamard.html) lässt sich die Vorzeichenmatrix vierter Ordnung als `H = hadamard(4)` erzeugen. Ordnen Sie die Massen dieses Kapitels als Vektor `m` in der Reihenfolge leere Menge, A, B, AB an, vergleichen Sie `H @ m` mit der Handrechnung und stellen Sie den Originalvektor mit `H @ (H @ m) / 4` wieder her.

## 20.5　Literatur (References) {#references}

1. Ruolan Cheng, Yong Deng (2026). [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30). *BELIEF 2026*, 291–299.
2. Ruolan Cheng, Yong Deng (2026). [Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818). *Information Sciences*, 728, 122818.

[Nächste Einheit　Permutationskodierung und Rangfolgeentscheidung](ranking.md) · [Lernpfad](index.md)
