# 6　Von der Überzeugung zum Handeln

!!! abstract "Kernpunkte dieses Kapitels"
    - **Frage**: Wie verdichtet man bei gegebener Masstabelle und gegebenen Handlungskandidaten das Intervall zu einer Entscheidung, und wohin gehört die Masse der leeren Menge?
    - **Wegweiser**: Wie verteilt man die Masse der Fokalelemente auf die Atome, und zählt die Masse der leeren Menge zum Nenner? Das Intervall kann nur ausschließen; was tut man, wenn beide Kandidaten übrig bleiben? Wie ändern sich die Anteile, wenn man Regen in zwei Kandidaten aufteilt?
    - **Vorgehen**: BetP verteilt die Masse nichtleerer Fokalelemente gleichmäßig auf die enthaltenen Atome und teilt dann durch die nichtleere Gesamtmasse; Regen erhält 0.6829, über dem Schwellenwert 0.6; oder man behält das Intervall für eine Dominanzfilterung.
    - **Grenzen**: Die Gleichverteilung ist eine Konvention, die Atomzerlegung muss vorher festgelegt werden; Behalten oder Weglassen der leeren Menge kehrt die Schlussfolgerung um, das Kriterium muss zusammen mit der Wahrscheinlichkeit genannt werden.

**Aufbau dieses Kapitels**

```mermaid
mindmap
  root((Von der Überzeugung zum Handeln))
    6.1 Zwei Ebenen
      Überzeugungsebene behält leere Menge
      Entscheidungsebene verteilt Masse gleichmäßig
    6.2 Entscheidungskriterien
      Minimaler erwarteter Verlust unter BetP
      Schlechtester Fall und Dominanzfilterung
    6.3 Regen in zwei Teile zerlegen
      Gleichverteilung bezieht sich auf Atome
      Erst verfeinern, dann gleichmäßig verteilen
    Grenzen und Kosten
      Atomzerlegung zuerst festlegen
      Kriterien nicht durch Daten bestimmt
```

### Rückblick auf die vorherigen Einheiten

Die Einheit 1 addiert die Massen der vollständig im Ereignis liegenden Fokalelemente zur unteren Schranke und die Massen der das Ereignis schneidenden Fokalelemente zur oberen Schranke; die Regenaufzeichnung einer einzelnen Station ergibt $\operatorname{Bel}(雨)=0.42$ und $\operatorname{Pl}(雨)=0.82$, die verträgliche Regenwahrscheinlichkeit nimmt alle Werte von 0.42 bis 0.82 an. Die Einheit 4 multipliziert die Kandidatenmengen von Radar und Bodenstation paarweise und fasst sie nach Schnittmenge zusammen; das Paar mit leerem Schnitt hinterlässt Masse 0.18, Regen, Sonne und Gesamtmenge erhalten 0.42, 0.12, 0.28, der nichtleere Teil zusammen 0.82. Die Einheit 5 verglich vier Ziele für die Masse der leeren Menge: Die unnormalisierte Konjunktion lässt sie auf der leeren Menge, Yager gibt sie der Gesamtmenge, Dubois–Prade der Vereinigung, PCR5 verteilt sie proportional auf beide Seiten zurück.

Diese Ergebnisse liefern Schranken und eine vollständige Masstabelle, aber keinen Vergleich zwischen Handlungen: Rechnet man mit einem Verlust ohne Schirm von $10p$ ($p$ ist die Regenwahrscheinlichkeit) und Schirmkosten von 6, beträgt die kritische Wahrscheinlichkeit $p=0.6$, und das Intervall $[0.42,0.82]$ überschreitet 0.6, die beiden Endpunkte entscheiden nicht, ob man einen Schirm mitnehmen soll; behält man die Masse der leeren Menge aus dem Konjunktionsergebnis in der Tabelle und nimmt die Gesamtmasse 1 als Nenner, erhält Regen 0.56, teilt man durch die nichtleere Gesamtmasse 0.82, erhält man 0.6829, genau auf den beiden Seiten von 0.6. Eine Masstabelle zu einer vergleichbaren Zahl zu verdichten und bei der Entscheidung zu klären, ob die Masse der leeren Menge in den Nenner eingeht, war bisher nicht festgelegt.

### Bisherige Einschränkungen

- **Schranken können nur ausschließen**: In Einheit 1 betragen Bel und Pl 0.42 und 0.82; der Schwellenwert ergibt sich aus $10p=6$ und Verlust 0 ohne Regen zu 0.6; ohne Schirm kosten $p=0.42$ gleich 4.2 und $p=0.82$ gleich 8.2.
- **Die leere Menge ändert die Handlung**: Nach der Konjunktion macht die leere Menge 0.18 aus; behält man sie in der Tabelle mit Nenner Gesamtmasse 1, beträgt der Regenanteil 0.56, unter dem Schwellenwert; teilt man durch die nichtleere Gesamtmasse 0.82, erhält man 0.6829, über dem Schwellenwert.
- **Regel nicht festgelegt**: Die Einheiten 4 und 5 verglichen Ziele und Maße für die in der Tabelle belassene Masse der leeren Menge, entschieden aber nicht, welches in der Praxis verwendet wird; ob die Gleichverteilung auf der Entscheidungsebene noch einmal durch die nichtleere Gesamtmasse teilt, war ebenfalls nicht festgelegt.
- **Objekt der Gleichverteilung nicht festgelegt**: Nachdem Regen in schwachen und starken Regen aufgeteilt wurde, ändert sich der Wahrscheinlichkeitsanteil des Regens (BetP) von 0.62 auf 0.6867; der Grund für dieselbe Handlung ändert sich mit der Zerlegung (6.3).

[![Bei einer Regenwahrscheinlichkeit von 0.6 beträgt der erwartete Verlust für beide Entscheidungen 6.](../../assets/umbrella.png){ .lesson-figure }](../../assets/umbrella.png)

### Einsichten dieses Kapitels

- **Eine Wahrscheinlichkeitstransformation**: BetP verteilt die Masse nichtleerer Fokalelemente gleichmäßig auf die enthaltenen Atome und teilt dann durch die nichtleere Gesamtmasse; eine Tabelle liefert einen vergleichbaren Einzelwert (6.1).
- **Radar und Bodenstation**: Leere Menge, Regen, Sonne, Gesamtmenge betragen der Reihe nach 0.18, 0.42, 0.12, 0.28; Regen erhält 0.6829, über dem Schwellenwert (6.1).
- **Konvention und Kriterium**: Die Aufzeichnung einer einzelnen Station ergibt für BetP 0.62, während man mit der direkten Behandlung der 0.42 von Bel als Wahrscheinlichkeit auf die andere Seite des Schwellenwerts gerät; die drei Kriterien der Tabelle in 6.2 verwenden dieselbe Evidenz, minimaler erwarteter Verlust und minimaler Verlust im schlechtesten Fall wählen beide den Schirm, die Dominanzfilterung lässt zwei Kandidaten übrig; der letzte Abschnitt von 6.2 vergleicht außerdem die normalisierte Singleton-Pl-Transformation, die eine andere Schlussfolgerung liefert.

!!! important "Kernformel"
    $$\operatorname{BetP}(x)=\frac{1}{1-m(\varnothing)}\sum_{B\ni x}\frac{m(B)}{|B|}.$$

### Grenzen und Kosten

- **Drei Voraussetzungen**: BetP verlangt einen festen Entscheidungsrahmen, Gesamtmasse 1 und $0\le m(\varnothing)<1$; ist die nichtleere Masse null, ist der Nenner null und BetP nicht definiert (6.1).
- **Verbleib der leeren Menge**: `normalize_conflict=True` zeigt nur an, dass die nichtleere Gesamtmasse verwendet wird; in der ursprünglichen Tabelle lässt sich der Konflikt noch abfragen.
- **Atome und Kriterium**: Erst gleichmäßig verteilen und dann verfeinern liefert andere Werte als erst verfeinern und dann gleichmäßig verteilen, daraus erklärt sich der Unterschied zwischen 0.62 und 0.6867 (6.3); steigen die Schirmkosten auf 7, kippt die Wahl von BetP, der schlechteste Fall bleibt unverändert, und die Schätzungen der beiden Kriterien für den Verzicht auf den Schirm, 6.2 und 8.2, unterscheiden sich um 2 (6.2).
- **Urteilsverweigerung und Gleichstand**: Die Schlussfolgerung muss nicht aus einer einzigen Handlung bestehen; Urteilsverweigerung gibt die leere Menge zurück, ein Gleichstand behält mehrere Kandidaten (6.3).
- **Eingabe im geschlossenen Weltbild**: `decide` akzeptiert nur Evidenz im geschlossenen Weltbild; enthält sie Masse auf der leeren Menge, muss man sie zuerst nach der gewählten Konvention in eine Tabelle im geschlossenen Weltbild überführen (zum Beispiel den Term der leeren Menge streichen und neu normalisieren oder BetP mit `normalize_conflict=True` verwenden); die ursprüngliche Tabelle darf nicht direkt übergeben werden.

!!! warning "Leicht in die Irre zu führen"
    Steigen die Schirmkosten auf 7, kippt die Wahl von BetP zum Verzicht auf den Schirm, das Kriterium des schlechtesten Falles wählt weiterhin den Schirm; behandelt man ein Intervall oder eine Punktwahrscheinlichkeit als exakten Wert, wählt man die Handlung direkt falsch.

## 6.1　Die beiden Ebenen von Smets und Kennes {#smets-kennes}

Die beiden bisherigen Schwierigkeiten – aus den Endpunkten keine Rangordnung ablesen zu können und dass Behalten oder Weglassen der leeren Menge die Schlussfolgerung umkehrt – beantwortet eine eigene Übersetzungsebene. Das transferierbare Glaubensmodell (Transferable Belief Model, TBM) teilt das Urteil in zwei Ebenen. Auf der **Überzeugungsebene** behält man Unterstützung und ihre Übertragung, die leere Menge darf Masse tragen. Auf der **Entscheidungsebene** wird erst dann jeder nichtleere Fokalelement-Masse gleichmäßig auf seine Atome verteilt, wenn konkrete Optionen bewertet werden müssen. Das liefert die Spielerwahrscheinlichkeit BetP. Man halte den Entscheidungsrahmen fest und nehme Gesamtmasse 1 sowie Masse der leeren Menge kleiner als 1 an. Für ein Atom $x$ gilt

$$
\operatorname{BetP}(x)=\frac{1}{1-m(\varnothing)}
\sum_{B\ni x}\frac{m(B)}{|B|}.
$$

Man verwendet die Radardaten und die Daten der Bodenstation aus Einheit 4 weiter. Die Massen von leerer Menge, Regen, Sonne und Gesamtmenge nach der Konjunktion sind der Reihe nach 0.18, 0.42, 0.12, 0.28. Regen erhält $0.42+0.28/2=0.56$. Der nichtleere Teil beträgt zusammen 0.82, daher liegt die Entscheidungswahrscheinlichkeit bei etwa 0.6829.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> raw = Evidence({Element(set()): 0.18, rain: 0.42, dry: 0.12, sky: 0.28})
>>> round(bel(rain, raw) + pl(dry, raw), 2)
0.82
>>> p = betp(raw, normalize_conflict=True)[Element("雨")]
>>> round(p, 4), round(10 * p, 2), 6 < 10 * p
(0.6829, 6.83, True)

```

Beachte, dass `betp` skalarwertige Atome als Schlüssel zurückgibt; bei der Abfrage verwendet man `Element("雨")`, während die Schlüssel der Evidenztabelle mengenförmige `Element({"雨"})` sind; standardmäßig wirft es bei Masse auf der leeren Menge einen Fehler, daher wird hier ausdrücklich `normalize_conflict=True` übergeben. Für eine Massenfunktion mit Gesamtmasse 1 erfüllen komplementäre Ereignisse $\operatorname{Bel}(A)+\operatorname{Pl}(A^c)=1-m(\varnothing)$; in der ursprünglichen Tabelle lässt sich der Konflikt noch abfragen. Ist die nichtleere Masse null, lässt sich BetP nicht definieren. [Smets und Kennes 1994](https://doi.org/10.1016/0004-3702%2894%2990026-4)

## 6.2　Wie verschiedene Entscheidungskriterien dieselbe Evidenz nutzen {#_1}

Die 0.6829 des vorigen Abschnitts ist nicht nur eine Zahl, in ihr steckt bereits eine Transformationskonvention; sie direkt als Regenwahrscheinlichkeit zu behandeln, heißt die Transformationskonvention zu verbergen. Man kehrt zur Aufzeichnung der einzelnen Station aus Einheit 1 zurück. Jetzt kann die Regenwahrscheinlichkeit Werte zwischen 0.42 und 0.82 annehmen. Der erwartete Verlust ohne Schirm liegt damit zwischen 4.2 und 8.2. Die Entscheidungsträgerin kann verschiedene Kriterien wählen.

| Kriterium | Rechnung | Handlung |
| --- | --- | --- |
| Minimaler erwarteter Verlust unter BetP | $10\times0.62=6.2$ mit 6 vergleichen | Schirm mitnehmen |
| Minimaler Verlust im schlechtesten Fall | 8.2 mit 6 vergleichen | Schirm mitnehmen |
| Nur Handlungen ausschließen, die bei allen verträglichen Wahrscheinlichkeiten schlechter sind | Intervall überschreitet 6 | beide Handlungen behalten |

Ändert sich der Preis des Schirms auf 7, wählt die erste Zeile den Verzicht auf den Schirm, die zweite Zeile wählt weiterhin den Schirm. Die erste teilt die 0.40 der Gesamtmenge gleichmäßig auf und berechnet den Verlust mit $p=0.62$. Die zweite betrachtet beim Verzicht auf den Schirm den ungünstigsten Fall und berechnet den Verlust mit $p=0.82$. Die Schätzungen der beiden Kriterien für dieselbe Handlung unterscheiden sich um 2 Verlusteinheiten. [Übersicht von Denœux zur Entscheidung](https://arxiv.org/abs/1808.05322) · [Yager, Kapitel 24 der Anthologie](https://doi.org/10.1007/978-3-540-44792-4_24)

```pycon
>>> from dstz.evpiece import decide, plausibility_transformation
>>> station = Evidence({rain: 0.42, dry: 0.18, sky: 0.40})
>>> round(betp(station)[Element("雨")], 3)
0.62
>>> round(plausibility_transformation(station)[Element("雨")], 3)
0.586
>>> decide(station) == {rain}
True
>>> uniform = Evidence({sky: 1.0})
>>> decide(uniform) == {rain, dry}
True

```

Die normalisierte Singleton-Pl summiert zuerst für jedes Atom die Massen aller Fokalelemente, die es enthalten (Singleton-Pl), und teilt dann durch die Summe der Singleton-Pl-Werte. Für Regen erhält man $0.82/(0.82+0.58)\approx0.586$. Bei Schirmkosten von 6 beträgt der mit dieser Wahrscheinlichkeit berechnete erwartete Verlust ohne Schirm etwa 5.86, man sollte den Verzicht auf den Schirm wählen. Die 6.2 von BetP lassen dagegen den Schirm günstiger erscheinen. `decide` wählt standardmäßig mit `criterion='betp'` die Kandidatenklasse mit dem größten BetP-Wert aus; bei Gleichstand werden mehrere behalten; die Kosten des Mitnehmens eines Schirms muss die aufrufende Stelle gesondert berechnen, die Dominanzfilterung in der Tabelle ist ein konzeptioneller Vergleich, kein Standardverhalten dieser Funktion. `decide` gibt eine `set` aus mengenförmigen Kandidaten zurück; `raw` mit Masse auf der leeren Menge muss zuerst in eine Tabelle im geschlossenen Weltbild überführt werden, bevor man sie übergibt. [Cobb und Shenoy 2006](https://doi.org/10.1016/j.ijar.2005.06.008)

## 6.3　Variante: Regen in zwei Teile zerlegen {#_2}

Die Gleichverteilung erfolgt zwischen den Atomen; wie man die Atome einteilt, so werden die Anteile verteilt, dadurch entsteht eine zusätzliche, bisher nicht erklärte Wahl. Man verfeinert Regen in schwachen und starken Regen; in beiden Fällen beträgt der Verlust ohne Schirm 10. Ist es dasselbe, zuerst im binären Rahmen gleichmäßig zu verteilen und dann die Gesamtwahrscheinlichkeit des Regens zu betrachten, oder zuerst zu verfeinern und dann gleichmäßig zu verteilen?

```pycon
>>> from dstz.evpiece import refinement
>>> fine = refinement(station, {"雨": {"小雨", "大雨"}, "晴": {"晴"}})
>>> probabilities = betp(fine)
>>> round(sum(probabilities[Element(x)] for x in ("小雨", "大雨")), 4)
0.6867

```

**Lösung.** Früher ging die Hälfte der Masse der Gesamtmenge an Regen, jetzt gehen zwei Drittel an die beiden Regenarten, zusammen $0.42+0.40\times2/3=0.6867$; teilt man zuerst im binären Rahmen gleichmäßig auf und verfeinert dann, beträgt die Wahrscheinlichkeit des Regens $0.42+0.40/2=0.62$, was sich vom vorigen unterscheidet. Erst BetP berechnen und dann verfeinern behält 0.62, erst verfeinern und dann BetP berechnen ergibt 0.6867; daher muss man zuerst die Entscheidungsatome festlegen und dann über die Gleichverteilung sprechen.

Man vergleiche die [Verwendung von BetP](../functions/evpiece/single.md#usage-dstz.evpiece.single.pignistic_probability_transformation), den [Quelltext der Verteilung](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation) und den [Quelltext der Kandidatenentscheidung](../../api/evpiece/decision.md#dstz.evpiece.decision.decide). Beachte, dass `decide(ev, criterion='bel_reject')` eine leere Menge für Urteilsverweigerung zurückgibt, bei Gleichstand werden mehrere Kandidaten behalten.

Die Schlussfolgerung muss zusammen mit Kriterium und Konvention angegeben werden, sonst lässt sich aus derselben Evidenz die entgegengesetzte Handlung ablesen. Die nächste Einheit übernimmt einen weiter vorn liegenden Schritt: Wenn keine vollständige Masstabelle vorliegt, sondern nur ein Singleton-Plausibilitätsprofil, lässt sich das Urteil dann noch rekonstruieren?

## 6.4　Verwandte Ressourcen {#resources}

[BFTA 2025, Vorlesung 8 · Entscheiden unter Unsicherheit](https://www.bfasociety.org/BFTA2025/index.html#programme) bietet öffentliche Lehrmaterialien. Man wende die Entscheidungskriterien der Vorlesung auf das Schirmproblem an, erhöhe die Schirmkosten schrittweise und beobachte, wann sich die Handlung ändert.

## 6.5　Literaturverzeichnis (References) {#references}

1. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
2. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
3. Ronald R. Yager (2008). [Decision Making Under Dempster–Shafer Uncertainties](https://doi.org/10.1007/978-3-540-44792-4_24). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 619–632.
4. Barry R. Cobb, Prakash P. Shenoy (2006). [On the plausibility transformation method for translating belief function models to probability models](https://doi.org/10.1016/j.ijar.2005.06.008). *International Journal of Approximate Reasoning*, 41(3), 314–330.

[Nächste Einheit　Möglichkeit, Plausibilität und Zählung](possibility.md) · [Lernpfad](index.md)
