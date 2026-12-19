---
title: Dempster–Shafer-Regeln zur Evidenzkombination und ein Python-Beispiel
description: Rechnen Sie mit Radar- und Bodenstationsvorhersagen die Konfliktmasse 0.18 von Hand nach und vergleichen Sie mit DSTZ die konjunktive Regel, die Dempster-Normalisierung und die disjunktive Regel, um zu sehen, wie hoher Konflikt das fusionierte Ergebnis verändert.
image: assets/intersection.png
---

# 4　Zwei Nachrichten zusammenführen

!!! abstract "Kernpunkte"
    - **Frage**: Wie werden zwei Berichte zu einer Massenfunktion kombiniert, und unter welchen Bedingungen liefern eine Vertauschung der Reihenfolge oder ein schrittweises Zusammenführen dasselbe Ergebnis?
    - **Leitfaden**: Wenn beide Berichte gleichzeitig gelten, in welcher Menge muss der Kandidat liegen? Woher kommt die Wahrscheinlichkeit, mit der jedes Kandidatenpaar gemeinsam auftritt? Wie wird der Teil mit leerer Schnittmenge unter Verträglichkeit behandelt?
    - **Vorgehen**: Paarweise multiplizieren → nach Schnittmenge zusammenfassen → die Konfliktmasse $K$ gesondert behandeln; unter Verträglichkeit durch $1-K$ teilen.
    - **Grenzen**: Unabhängigkeit ist Voraussetzung; für $K=1$ ist die Regel undefiniert; $1-K$ muss zusammen mit dem Ergebnis angegeben werden.

**Aufbau des Kapitels**

```mermaid
mindmap
  root((Zwei Nachrichten zusammenführen))
    4.1 Konstruktion in drei Schritten
      Paarweise multiplizieren
      Nach Schnittmenge zusammenfassen
      Konfliktterm K
    4.2 Minimale kompatible Masse
      1-K mit dem Ergebnis angeben
    4.3 Varianten
      c streichen und normalisieren
      Für K=1 undefiniert
    Grenzen
      Unabhängigkeit ist Voraussetzung
      Normalisierung verlangt K kleiner als 1
```

### Rückblick

Einheit 1 addierte die Wahrscheinlichkeit jeder Aufzeichnung zu der Kandidatenmenge, auf die sie zeigt, und erhielt so Massen; anschließend summierte sie die Massen der vollständig in einem Ereignis liegenden Fokalelemente zur unteren Schranke und die Massen der ein Ereignis schneidenden Fokalelemente zur oberen Schranke; die Regenaufzeichnung liefert daraus die untere Schranke 0.42 und die obere Schranke 0.82. Einheit 2 ersetzte die Summationsbedingung durch „Fokalelement $B$ enthält $A$“ und definierte die Commonality-Funktion $Q(A)=\sum_{B\supseteq A}m(B)$, wodurch die unnormalisierte Konjunktion in $Q$ zu gliedweiser Multiplikation wird; zwei gleiche, voneinander unabhängige Massentabellen werden multipliziert und danach invertiert, und die unnormalisierte Konjunktion liefert 0.08 für die leere Menge und 0.56 für den Einzelpunkt a. Einheit 3 schrieb eine neue Nachricht als Einheitsmasse $m_E(E)=1$ auf dem Ereignis $E$, kombinierte sie konjunktiv mit der ursprünglichen Evidenz und normalisierte mit $\operatorname{Pl}(E)$.

Die Konjunktion in Einheit 3 hatte nur auf einer Seite Einheitsmasse und bedeutete daher lediglich das Hinzufügen einer Behauptung; nach der Normalisierung wurde die Masse der leeren Menge aus dem Nenner entfernt, ohne weitere Rechenschaft. Treffen zwei Berichte mit mehreren Fokalelementen aufeinander, war bisher nicht definiert, wie sich Kandidatenmengen paaren, wie Produkte nach Schnittmengen zusammengefasst werden und wohin die Masse einer leeren Schnittmenge außer aus dem Nenner gelangen kann; die Konstruktion in drei Schritten dieses Kapitels dient genau dazu.

### Frühere Einschränkungen

- **Arithmetisches Mittel**: Mittelt man Radar (Regen 0.6, Gesamtmenge 0.4) und Bodenstation (kein Regen 0.3, Gesamtmenge 0.7) an jeder Position, erhält man 0.3, 0.15 und 0.55, ohne die Kandidatenmengen zu vergleichen.
- **Konservativer Wert**: Nimmt man die Likelihood beider Quellen punktweise als Minimum, ergibt sich für Regen $\min(1,0.7)=0.7$, dasselbe wie bei ausschließlicher Verwendung der Bodenstation; die 0.6 des Radars hinterlässt im kombinierten Ergebnis keine Spur.
- **Gliedweises Addieren**: Die Summe wird 2 und ist keine Massenfunktion mehr.
- **Punktweises Schneiden**: Die Konditionierung in Einheit 3 absorbiert nur eine Einschränkung; für das Eintreffen eines zweiten Berichts gibt es keine entsprechende Operation.
- **Fehlende Voraussetzung**: $m_1(B)m_2(C)$ gilt nur bei unabhängiger Ziehung; nach der Berechnung der Masse der leeren Menge gibt es für sie kein Ziel mehr.

### Erkenntnisse dieses Kapitels

- **Konstruktion in drei Schritten**: ① Paare bestimmen die Wahrscheinlichkeit $m_1(B)m_2(C)$ (gleicher Ort, gleiche Zeit, voneinander unabhängig); ② Zusammenfassen nach Schnittmenge ergibt $m_{\cap}(A)$; ③ Leermengenterme gesondert behandeln, unter Verträglichkeit die nichtleeren Terme durch $1-K$ teilen.
- **Warum durch $1-K$ teilen**: Unter Verträglichkeit beträgt die Gesamtmasse genau $1-K$; die relativen Gewichte der nichtleeren Terme bleiben unverändert, Regen und Trockenheit stehen weiterhin im Verhältnis $0.42:0.12$.
- **Schnitt oder Vereinigung**: Die Schnittmenge entspricht dem Zutreffen beider Berichte, die Vereinigung dem Fall, dass mindestens ein Bericht mit seiner Kandidatenmenge den wahren Wert enthält; die Vereinigung der vier Zellen ist die Gesamtmenge.
- **Drei Ausgaben**: Die Konjunktion beantwortet, was beide gemeinsam zulassen; die Normalisierung, was unter Verträglichkeit übrig bleibt; die Disjunktion, was ausgeschlossen werden kann, wenn mindestens ein Bericht zutrifft; die Disjunktion ersetzt nur die Schnittmenge im zweiten Schritt durch eine Vereinigung.

!!! important "Kernformel"
    $$m_D(A)=\frac{\sum_{B\cap C=A}m_1(B)m_2(C)}{1-K},\qquad K=\sum_{B\cap C=\varnothing}m_1(B)m_2(C)$$

### Grenzen und Kosten

- **Unabhängigkeit**: Sie steht nicht in der Tabelle und folgt nicht aus der Definition; zwei Berichte desselben Sensors zählen dieselbe Quelle doppelt.
- **Normalisierung verlangt $K<1$**: In 4.3 wird das gemeinsame c gestrichen und die verbleibende Masse normalisiert, dann gilt $1-K=0$, sodass die Dempster-Regel nicht normalisieren kann; können a und b tatsächlich gleichzeitig zutreffen, sollte der Rahmen neu definiert werden.
- **$1-K$ steckt nicht im Ergebnis**: In 4.2 ist die kompatible Masse $0.01^2=0.0001$; nach der Normalisierung gilt $m_D(\{c\})=1$, bei der Berichterstattung muss daher zugleich $1-K=0.0001$ angegeben werden.
- **Weiteres Vorgehen**: Wohin die Konfliktmasse gehört und wie wiederholte Quellen und Zuverlässigkeit berücksichtigt werden, bleibt Einheit 5 vorbehalten.

!!! warning "Typischer Fehler"
    Wer $1-K$ aus 4.2 als frei verschiebbaren Normalisierungsfaktor behandelt, liegt falsch: Wird in 4.3 das gemeinsame c gestrichen, normalisiert und dann gepaart, gilt $1-K=0$, und die Regel ist nicht definiert.

## 4.1　Eine Kombination in drei Schritte zerlegen {#_1}

Die beiden Berichte verteilen ihre Masse jeweils auf mehrere Kandidatenmengen; eine Paarung besteht aus einer Kandidatenmenge des einen Geräts und einer Kandidatenmenge des anderen Geräts. Um „beide gelten“ einen Zahlenwert zu geben, muss zunächst jeder Paarung eine Wahrscheinlichkeit zugeordnet und dann entschieden werden, welche Paarungen in das Ergebnis eingehen und was mit der restlichen Masse geschieht. Für eine Paarung gilt zudem eine Voraussetzung: Beide Berichte beziehen sich auf dieselbe Definition von Zeit, Ort und Wetter.

**Erster Schritt: die Wahrscheinlichkeit jedes Paars von Kandidatenmengen berechnen.** Das Radar liefere die Kandidatenmenge $B$, die Bodenstation die Kandidatenmenge $C$. Unter der Unabhängigkeitsannahme beträgt die Wahrscheinlichkeit, dass dieses Paar von Kandidatenmengen auftritt, $m_1(B)m_2(C)$.

**Zweiter Schritt: die Masse nach Schnittmengen zusammenfassen.** Wetter, das beide Berichte zugleich erfüllt, muss zu $B\cap C$ gehören. Mehrere Paare von Kandidatenmengen können dieselbe Schnittmenge $A$ erzeugen, daher sind die Massen dieser Paare zu addieren.

$$
m_{\cap}(A)=\sum_{B\cap C=A}m_1(B)m_2(C).
$$

Dabei steht „kein Regen“ für alle regenfreien Fälle, und die Gesamtmenge ist $\Omega$.

| Radar und Bodenstation | kein Regen, 0.3 | Gesamtmenge, 0.7 |
| --- | --- | --- |
| Regen, 0.6 | leere Menge, 0.18 | Regen, 0.42 |
| Gesamtmenge, 0.4 | kein Regen, 0.12 | Gesamtmenge, 0.28 |

[![Vier Schnittmengen haben die Massen 0.18, 0.42, 0.12 und 0.28.](../../assets/intersection.png){ .lesson-figure }](../../assets/intersection.png)

Die Zeilenhöhe gibt die vom Radar vergebene Masse wieder, die Spaltenbreite die von der Bodenstation vergebene Masse. Die Fläche oben links ist die Konfliktmasse $0.6\times0.3=0.18$.

**Dritter Schritt: festlegen, wie der Konflikt behandelt wird.** Es sei $K=m_{\cap}(\varnothing)$. Unter der Bedingung, dass beide Seiten verträglich sind, bleibt die Gesamtmasse $1-K$ erhalten und wird auf 1 skaliert. Dies ist die normalisierte Dempster-Regel; sie verlangt $K<1$.

$$
m_D(A)=\frac{m_{\cap}(A)}{1-K},\qquad A\ne\varnothing.
$$

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule, disjunctive_rule
>>> empty = Element(set())
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> for rule in (conjunctive_rule, ds_rule, disjunctive_rule):
...     out = rule(radar, station)
...     print([round(out.get(key, 0.0), 4) for key in (empty, rain, dry, sky)])
[0.18, 0.42, 0.12, 0.28]
[0.0, 0.5122, 0.1463, 0.3415]
[0.0, 0.0, 0.0, 1.0]

```

Die vier ausgegebenen Spalten entsprechen der Reihe nach der leeren Menge, Regen, kein Regen und der Gesamtmenge. Die erste Zeile behält den Konflikt 0.18. Die zweite Zeile teilt die nichtleeren Terme durch $0.82$, die Masse für Regen ändert sich von $0.42$ auf $0.42/0.82\approx0.5122$. Das Verhältnis der Massen von Regen und kein Regen bleibt $0.42:0.12$, die Normalisierung erhält also die relativen Gewichte der nichtleeren Terme.

Das Vertauschen der beiden Berichte ändert nur die Reihenfolge der paarweisen Summierung; Konjunktion und Normalisierung bleiben unverändert. Bei mehr als drei Berichten liefern schrittweise Normalisierung und Normalisierung erst nach dem Paaren aller Berichte dieselbe Tabelle, solange in jedem Schritt $1-K>0$ gilt.

Die dritte Zeile verwendet die disjunktive Regel. Weiß man nur, dass mindestens eine Kandidatenmenge den wahren Wert enthält, so überdeckt die Vereinigung beider Mengen diesen Wert. Die Vereinigung der vier Zellen ist gerade durchweg die Gesamtmenge. Konjunktion, Normalisierung und Disjunktion beantworten die drei Fragen, was beide gemeinsam zulassen, was unter Verträglichkeit übrig bleibt und was ausgeschlossen werden kann, wenn mindestens ein Bericht zutrifft. [Dempster 1967](https://doi.org/10.1214/aoms/1177698950) · [Smets 1993](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 4.2　Wie das normalisierte Ergebnis bei minimaler kompatibler Masse zu deuten ist {#_2}

Der dritte Schritt teilt alle nichtleeren Terme durch $1-K$; unabhängig davon, ob die kompatible Masse 0.82 oder 0.0001 beträgt, ist das Ergebnis wieder eine Massenfunktion, und die Größe von $1-K$ ist darin nicht ablesbar. Dieser Abschnitt betrachtet den Fall eines sehr kleinen $1-K$ und bedient sich der Struktur von Zadehs Gegenbeispiel. Der erste Bericht vergibt 0.99 an a und 0.01 an c, der zweite 0.99 an b und 0.01 an c. Nur c ist mit c verträglich. Sagen Sie zuerst das normalisierte Ergebnis voraus, führen Sie dann den folgenden Code aus und prüfen Sie anschließend mit den letzten beiden Abfragen der Reihe nach das unnormalisierte und das normalisierte Ergebnis.

```pycon
>>> a, b, c = (Element({key}) for key in "abc")
>>> first = Evidence({a: 0.99, c: 0.01})
>>> second = Evidence({b: 0.99, c: 0.01})
>>> raw = conjunctive_rule(first, second)
>>> round(raw[empty], 4), round(raw[c], 4)
(0.9999, 0.0001)
>>> ds_rule(first, second)[c]
1.0

```

Die Masse, die beide Berichte gleichzeitig für c stützen, beträgt $0.01^2=0.0001$. Nach der Normalisierung gilt $m_D(\{c\})=1$, weil c unter Verträglichkeit der einzige Kandidat ist. Bei der Angabe dieses Ergebnisses sollte zugleich $1-K=0.0001$ genannt werden. So können Leser beurteilen, wie klein die kompatible Masse ist, auf der die Schlussfolgerung beruht, und daran prüfen, ob der Identifikationsrahmen vollständig ist und ob die beiden Quellen dasselbe Objekt beschreiben. [Zadehs Diskussion](https://doi.org/10.1142/9789814261302_0033) · [Smets' Analyse der Konfliktsituation](https://doi.org/10.1016/j.inffus.2006.04.003)

## 4.3　Variante: c auf beiden Seiten streichen und normalisieren {#c}

Die Normalisierung in 4.2 erfolgt nach dem Paaren; die Konfliktmasse wird zuerst berechnet und dann entfernt. Streicht man dagegen vor dem Zusammenführen die kleine, beiden Berichten gemeinsame Masse für c als Rauschen und normalisiert die jeweils verbleibende Masse auf 1, so werden aus den beiden Berichten $m_1'(\{a\})=1$ und $m_2'(\{b\})=1$. Dann bleibt nur das Paar a und b übrig, dessen Schnittmenge leer ist; der Konflikt umfasst die gesamte Masse, es gilt $K=1$ und $1-K=0$, und die Dempster-Regel kann nicht normalisieren. Diese Variante zeigt, dass sowohl das Behalten oder Streichen kleiner Massen als auch die Stelle der Normalisierung die Schlussfolgerung beeinflusst.

```pycon
>>> left, right = Evidence({a: 1.0}), Evidence({b: 1.0})
>>> conjunctive_rule(left, right)[empty]
1.0
>>> try:
...     ds_rule(left, right)
... except ValueError:
...     print("相容质量为零")
相容质量为零

```

**Antwort.** Bei vollständigem Konflikt ist der Nenner null. Addiert man nur einen positiven Wert zum Nenner, bleiben die Zähler aller nichtleeren Terme null, und die normalisierte Gesamtmasse ist ebenfalls null. Kann in der tatsächlichen Fragestellung sowohl a als auch b zugleich gelten, ist der Rahmen so neu zu definieren, dass er den Zustand gleichzeitigen Geltens beider enthält.

Von der [Verwendung der Konjunktion](../functions/evpiece/dual.md#usage-dstz.evpiece.dual.conjunctive_rule) gelangen Sie zu [combine_focals](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) und finden dort die beiden Schritte paarweises Multiplizieren und Aufsummieren gleicher Schlüssel. Betrachten Sie dann [ds_rule](../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule). DSTZ summiert die nichtleeren Massen direkt; bei einem Konflikt nahe 1 kann das Präzisionsverluste durch Subtraktion verringern.

Wohin $K$ gelangt, wie das doppelte Zählen derselben Quelle bei gemeinsam genutztem Sensor zu behandeln ist und wie vorzugehen ist, wenn die Zuverlässigkeit einer Quelle nicht absolut gesichert ist, bleibt der nächsten Einheit vorbehalten.

## 4.4　Weiterführende Ressourcen {#resources}

[BFTA 2025, Vorlesung 3 · Belief-Funktionen kombinieren](https://www.bfasociety.org/BFTA2025/index.html#programme) bietet öffentliche Vorlesungsunterlagen. Vergleichen Sie Konjunktion und Disjunktion an derselben Paarungstabelle und suchen Sie die Zelle, in der die beiden Regeln auseinandergehen.

## 4.5　Literatur (References) {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
3. Lotfi A. Zadeh (1996). [A Simple View of the Dempster-Shafer Theory of Evidence and its Implication for the Rule of Combination](https://doi.org/10.1142/9789814261302_0033). *Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems*, 674–679.
4. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.

[Einheit 5　Konflikt, Zuverlässigkeit und mehrfache Quellen](conflict.md) · [Lernpfad](index.md)
