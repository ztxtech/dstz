# 15　Parameter aus Stichproben ableiten

!!! abstract "Kernpunkte des Kapitels"
    - **Problem**: Wie lässt sich Stützung angeben, wenn die Parameter unbekannt sind und nur eine Beobachtung vorliegt, ohne zusätzlich eine Prior-Verteilung einzuführen?
    - **Leitfragen**: Bei welchen Zufallszahlen erzeugt eine Maschine die beobachtete Ausgabe? Welche Maschinen sind mit derselben Beobachtung vereinbar? Ohne Prior: Wie werden die Gewichte unter diesen vereinbaren Möglichkeiten verteilt?
    - **Vorgehen**: Die Mechanismen werden als Abbildung von einer latenten Zufallszahl $U$ auf Beobachtungen geschrieben; man behält nur die mit der Beobachtung vereinbaren Werte von $U$, normiert sie gleichmäßig und fasst sie zu Parametermengen zusammen.
    - **Grenzen**: Die Gleichwahrscheinlichkeit bleibt ein Modellierungseingang; die Ausgabe ist eine Masse über Parametermengen, die für einen einzelnen Parameter als Intervall gelesen wird; zwischen Messwert und Zustand liegt noch eine weitere Schicht.

**Kapitelstruktur**

```mermaid
mindmap
  root((Parameter aus Stichproben ableiten))
    15.1 Vereinbare Parametermengen
      Zeilenweise vereinbare Zeilen filtern
      Differenz zwischen Bel und Pl
    15.2 Erzeugungsmechanismus wechseln
      Disjunkte und unabhängige Zufallszahlen
      Drei verschiedene Massengruppen
    15.3 Prior hinzufügen
      Prior bestimmt Posterior
    Grenzen und Kosten
      Gleichverteilung ist eine Annahme
      Auch der Mechanismus ist ein Eingang
      Idealisierter Messwert
```

### Rückblick auf die vorherigen Einheiten

Einheit 1 addierte die Massen der vollständig in einem Ereignis liegenden Fokalelemente zur unteren Schranke $\operatorname{Bel}(A)$ und die Massen der das Ereignis schneidenden Fokalelemente zur oberen Schranke $\operatorname{Pl}(A)$, sodass die Regenaufzeichnung als 0.42 und 0.82 gelesen wird. Einheit 4 führte zwei Massentabellen nach dem Schnitt zusammen; $K$ ist die Masse mit leerem Schnitt, und die nichtleeren Terme werden durch $1-K$ geteilt. Einheit 7 erstellt bei nur gegebenen bedingten Beobachtungswahrscheinlichkeiten $p_x$ eine Tabelle über das Produkt $m(B)=\prod_{x\in B}p_x\prod_{x\notin B}(1-p_x)$; die Eingaben 1, 0.6 und 0.2 ergeben für $\{b,c\}$ eine Likelihood von 0.68. Einheit 10 berechnet aus Prototypenposition $v_i$, maximaler Stützung $\alpha_i$ und Abklingstärke $\gamma_i$ die Stützung $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$ nach dem Abstand und überlässt die Differenz der Gesamtmenge; Einheit 14 löst aus der zusammengeführten Tabelle das Gewicht zurück, das jeder einfache Stützfaktor auf der Gesamtmenge lässt, und erhält nur einen Punktwert.

Diese Schritte gehen alle von einer bereits bestimmten Massentabelle aus: Die Tabelle ist entweder vorab geschrieben oder wird aus einem gegebenen Mechanismus, einer Regel oder Parametern berechnet, und die Stichprobe bestimmt nur die Zahlen in der Tabelle. Steht nur die Likelihood zur Verfügung, gibt sie für jeden Kandidatenparameter die Wahrscheinlichkeit der beobachteten Ausgabe an; sie sagt aber nicht, welche Parameter bei demselben Zufallszug mit der Beobachtung vereinbar sind, und liefert auch keine Regel, wie nach der Beobachtung Gewichte auf Parametermengen zu verteilen sind. Das Produktmodell aus Einheit 7 ist nur eine solche Erzeugungskonvention. Dieses Kapitel behandelt die Frage, wie man ohne zusätzlichen Prior aus einer Beobachtung eine Masse über Parametermengen konstruiert und Unter- und Obergrenzen abliest.

### Grenzen des bisherigen Vorgehens

- **Nur innerhalb der Tabelle**: Die Operationen der Einheiten 1 bis 14 gehen von einer bereits bestimmten Massentabelle aus; die Tabelle wird aus Berichten, Regeln, Stichproben oder gegebenen Parametern berechnet (Einheit 7 aus Likelihoods und Zählungen, Einheit 10 aus Abständen). Unbekannte Parameter sind das neue Problem dieses Kapitels.
- **Unbekannte Parameter**: Bei der Parameterinferenz ist nicht einmal bekannt, ob heute die alte oder die neue Maschine läuft; die alte Maschine schickt ein Paket mit Wahrscheinlichkeit 0.25 nach A, die neue mit 0.75. Heute läuft nur eine Maschine, und die Beobachtung ist, dass das erste Paket nach A ging.
- **Der Prior bestimmt die Antwort**: Mit Prior 0.8 für die alte und 0.2 für die neue Maschine beträgt der Posterior der neuen Maschine $3/7$; bei je zur Hälfte aufgeteiltem Prior ergibt dieselbe Beobachtung $3/4$. Die zusätzliche Information steckt nicht in der Beobachtung.
- **Fehlende Abbildung**: Mit allein der Likelihood lässt sich keine eindeutige Massentabelle schreiben; 15.2 lässt dieselbe Likelihood durch drei Erzeugungsmechanismen laufen und erhält drei voneinander verschiedene Massengruppen. Die Wahl des Mechanismus ist nicht in der Likelihood enthalten.

### Einsichten aus dieser Einheit

- **Den Mechanismus festhalten**: Die latente Zufallszahl $U$ nehme vier gleich wahrscheinliche Werte an, und der Mechanismus legt fest, zu welcher Station jede der beiden Maschinen unter jedem $U$ sendet. Nach der Beobachtung A listet man für jedes $U$ die Parametermenge auf, die unter diesem $U$ A erzeugen kann; die Menge jeder Zeile ist die Vereinbarkeitsmenge dieses $U$, und nichtleere Zeilen werden nach Gewicht zu Massen zusammengefasst.
- **Masse nach Vereinbarkeitsmenge zuteilen**: Bei $U=4$ senden beide Maschinen nach B, daher entfällt diese Zeile. Die übrigen drei Werte waren ursprünglich gleich wahrscheinlich; unter der Bedingung, dass die Vereinbarkeitsmenge nichtleer ist, hat jeder Wert das Gewicht $(1/4)/(3/4)=1/3$.
- **Zwei Eingänge**: die Gleichwahrscheinlichkeit aus dem Mechanismus und die Filterung durch die Beobachtung; die Filterung entfernt nur unvereinbare Zeilen, die verbleibenden Gewichte werden durch die Gleichwahrscheinlichkeit neu normiert.
- **Messwert**: 2 und 3 erlauben nur die neue Maschine, daher $\operatorname{Bel}(\{neu\})=2/3$; alle drei Werte erlauben die neue Maschine, daher $\operatorname{Pl}(\{neu\})=1$. Die Differenz ist die Masse der noch unbestimmten Parametermenge, hier gleich $m(\{alt,neu\})=1/3$.
- **Mechanismus wechseln**: Das Modell mit gemeinsamem $U$ in 15.1, das disjunkte Modell und das Modell mit unabhängigen Zufallszahlen in 15.2 bewahren alle die Einzelmaschinen-Likelihoods 0.25 und 0.75, liefern aber drei verschiedene Massengruppen. Im unabhängigen Modell werden unter 16 gleich wahrscheinlichen Paaren die 3 Paare ausgeschlossen, in denen beide Maschinen nach B senden; die Massen der drei nichtleeren Mengen $\{alt\}$, $\{neu\}$ und $\{alt,neu\}$ betragen $1/13$, $9/13$ bzw. $3/13$.

!!! important "Kernaussage"
    Behalte nur die mit der Beobachtung vereinbaren latenten Zufallszahlen und normiere sie gleichmäßig, dann fasse sie zu Parametermengen zusammen: $\operatorname{Bel}(\{neu\})=2/3$, $\operatorname{Pl}(\{neu\})=1$; nach einem Wechsel des Mechanismus ergibt dieselbe Likelihood drei verschiedene Massengruppen.

### Grenzen und Kosten

- **Gleichverteilung ist eine Annahme**: Dass $U$ vier gleich wahrscheinliche Werte annimmt, ist wie ein Prior ein Eingang außerhalb der Beobachtung; ändert man die relativen Gewichte zwischen den verbleibenden vereinbaren Zeilen, bleiben die Vereinbarkeitsmengen gleich, doch $\operatorname{Bel}(\{neu\})$ und $\operatorname{Pl}(\{alt\})$ ändern sich, während $\operatorname{Bel}(\{alt\})=0$ und $\operatorname{Pl}(\{neu\})=1$ unverändert bleiben.
- **Auch der Mechanismus ist ein Eingang**: Die drei Mechanismen in 15.1–15.2 verwenden alle gleich wahrscheinliche Atome und ändern nur die gemeinsame Struktur, liefern aber dennoch drei Massengruppen. Gespart wird der Schritt des Priors, nicht der Schritt des Mechanismus.
- **Innerhalb und außerhalb des Intervalls**: Mit Prior in 15.3 fällt der Posterior der neuen Maschine $3/7$ außerhalb des Intervalls $[\operatorname{Bel}(\{neu\}),\operatorname{Pl}(\{neu\})]=[2/3,1]$ aus 15.1, während $3/4$ bei je hälftigem Prior innerhalb dieses Intervalls liegt. Die Multiplikation von Prior und Beobachtung dient nur dem Vergleich; die Konstruktion dieses Kapitels enthält selbst keinen Prior.
- **Idealisierte Messwerte**: Standardmäßig ist der Messwert in diesem Kapitel das wahre Ziel; tatsächliche Messwerte laufen durch Geräte, und eine Anzeige kann blockieren oder nur den vorigen Wert wiederholen. Das ist der Einstieg in Einheit 16.

!!! warning "Leicht in die Irre"
    Dieselbe Likelihood liefert unter den drei Mechanismen in 15.1–15.2 drei Massengruppen; lässt sich der Mechanismus nicht angeben, gibt es keine eindeutige Antwort. Gleich wahrscheinliche Atome sind ebenfalls ein Eingang, der nicht weggelassen wurde.
## 15.1　Vereinbare Maschinen aus der Beobachtung zurückschließen {#_1}

Um diese Frage zu beantworten, ersetzt man „wie viel Stützung“ durch eine zeilenweise prüfbare Form: Welche Parameterwerte können die bereits gesehene Beobachtung beim selben Zufallszug erzeugen? Mit derselben gleichverteilten Zufallszahl $U\in\{1,2,3,4\}$ werden die möglichen Ausgaben beider Maschinen beschrieben. Die alte Maschine sendet nur bei $U=1$ nach A, die neue Maschine sendet bei $U=1,2,3$ nach A. Nach der Beobachtung A listet man für jeden Wert von $U$ auf, welche Maschinen unter diesem $U$ die Beobachtung erzeugen können.

| Gezogene Zahl | Alte Maschine | Neue Maschine | Mit der Beobachtung vereinbare Parameter |
| --- | --- | --- | --- |
| 1 | A | A | alt, neu |
| 2, 3 | B | A | neu |
| 4 | B | B | leere Menge |

[![Draw 1 allows both machines, draws 2 and 3 allow only the new machine, and draw 4 is incompatible with A.](../../assets/machines.png){ .lesson-figure }](../../assets/machines.png)

Bei $U=4$ senden beide Maschinen nach B, daher entfällt diese Zeile. Die übrigen drei Werte waren ursprünglich gleich wahrscheinlich; unter der Bedingung, dass die Vereinbarkeitsmenge nichtleer ist, hat jeder Wert das Gewicht $(1/4)/(3/4)=1/3$. Die Ziehungen 2 und 3 erlauben nur die neue Maschine, daher $\operatorname{Bel}(\{neu\})=2/3$. Alle drei Werte erlauben die neue Maschine, daher $\operatorname{Pl}(\{neu\})=1$. [Kapitel 2](https://doi.org/10.1007/978-3-540-44792-4_2), [Kapitel 10](https://doi.org/10.1007/978-3-540-44792-4_10) und [Kapitel 30](https://doi.org/10.1007/978-3-540-44792-4_30) der Anthologie behandeln die Inferenz von Parametern aus Stichproben.

```pycon
>>> from collections import Counter
>>> from dstz import Element, Evidence, bel, pl, ds_rule
>>> hits = {'旧': {1}, '新': {1, 2, 3}}
>>> worlds = [Element({k for k in hits if u in hits[k]}) for u in range(1, 5)]
>>> counts = Counter(w for w in worlds if w.value)
>>> model = Evidence({w: n / sum(counts.values()) for w, n in counts.items()})
>>> new = Element({'新'})
>>> round(bel(new, model), 4), pl(new, model)
(0.6667, 1.0)

```

## 15.2　Dieselbe Likelihood mit einem anderen Erzeugungsmechanismus {#coupling}

Die obigen Werte von Bel und Pl folgen alle aus der Konvention, dass eine einzige Zufallszahl beide Maschinen steuert; das gemeinsame $U$ ist nur eine Kopplung, die die beiden Einzelmaschinen-Likelihoods unter dasselbe Stichprobenschema bringt. Da heute nur eine Maschine läuft, hat diese gemeinsame Struktur selbst keine beobachtbare Bedeutung, und eine Änderung ändert die Massen. Sendet die alte Maschine stattdessen nur bei der Ziehung 4 nach A, entspricht nach der Beobachtung A jede Zahl nur noch einer Maschine. Nun betrachtet man ein Modell, in dem die beiden Maschinen unabhängige Zufallszahlen verwenden. Unter den 16 gleich wahrscheinlichen Zahlenpaaren gibt es $1\times1=1$ Paar, in dem nur die alte Maschine nach A sendet (der 1 Wert, bei dem die alte Maschine nach A sendet × der 1 Wert, bei dem die neue Maschine nicht nach A sendet), $3\times3=9$ Paare, in denen nur die neue Maschine nach A sendet (die 3 Werte, bei denen die alte Maschine nicht nach A sendet × die 3 Werte, bei denen die neue Maschine nach A sendet), und $1\times3=3$ Paare, in denen beide Maschinen nach A senden. Nach Ausschluss der 3 Paare, in denen beide Maschinen nach B senden, betragen die Massen der drei nichtleeren Mengen der Reihe nach $1/13$, $9/13$ und $3/13$. `generalized_bayes` verwendet dieses Modell der unabhängigen Auswahl.

```pycon
>>> from dstz.evpiece import generalized_bayes
>>> old, both = Element({'旧'}), Element({'旧', '新'})
>>> exclusive = Evidence({old: 0.25, new: 0.75})
>>> independent = generalized_bayes({'旧': 0.25, '新': 0.75})
>>> for source in (model, exclusive, independent):
...     print([round(source.get(k, 0.0), 4) for k in (old, new, both)])
[0.0, 0.6667, 0.3333]
[0.25, 0.75, 0.0]
[0.0769, 0.6923, 0.2308]

```

In allen drei Modellen bleiben die Wahrscheinlichkeiten, dass die alte bzw. neue Maschine nach A sendet, 0.25 und 0.75. Die Wahrscheinlichkeit, dass beide Maschinen zugleich die Beobachtung erfüllen, ändert sich dagegen mit der gemeinsamen Verteilung der latenten Ausgaben: bei gemeinsamem $U$ (geschachtelte Ereignisse) beträgt sie $1/4$, bei disjunkten Maschinen 0 und bei unabhängigen $3/16$. Die dritte Zahl jeder Zeile oben ist die Wahrscheinlichkeit, dass beide Maschinen die Beobachtung erfüllen, geteilt durch die Wahrscheinlichkeit, dass mindestens eine sie erfüllt. [Verallgemeinertes Bayes-Theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 15.3　Prior hinzufügen und ein zweites Paket betrachten {#_2}

Oben wurde bewusst kein Prior verwendet, sodass nur der von der Beobachtung selbst erlaubte Bereich abgelesen werden kann. Um das mit einem Posterior zu vergleichen, muss man zuerst den Prior ergänzen. Das Startprotokoll liefert die Prior-Wahrscheinlichkeiten 0.8 für die alte und 0.2 für die neue Maschine. Die Fokalelemente des Priors sind alle Einzelpunkte; überschneidet man einen solchen Einzelpunkt mit einem Beobachtungsfokalelement, bleibt der Einzelpunkt nur erhalten, wenn das Beobachtungsfokalelement diese Maschine enthält. Daher ist die Masse jedes Einzelpunkts vor der Normierung gleich seiner Prior-Wahrscheinlichkeit mal seinem Pl. Im Modell mit gemeinsamem $U$ aus 15.1 betragen die Pl-Werte der alten und der neuen Maschine $1/3$ bzw. 1, genau ihre jeweilige Likelihood geteilt durch die gemeinsame Vereinbarkeitswahrscheinlichkeit $3/4$. Bei der Normierung kürzt sich dieser gemeinsame Faktor, sodass die neue Maschine die Posterior-Wahrscheinlichkeit erhält:

$$
\frac{0.2\times0.75}{0.8\times0.25+0.2\times0.75}=\frac{3}{7}.
$$

Weist der Prior jeder Maschine die Hälfte zu, ersetzt man in der Formel die Likelihoods durch Pl (der gemeinsame Faktor kürzt sich), und dieselbe Gleichung liefert $0.5\times1/(0.5\times1+0.5\times1/3)=3/4$.

Werden beide Pakete von derselben Maschine bearbeitet und sind die beiden Ziehungen gegeben die Maschine unabhängig, so ändert das zweite Paket mit Ziel A die Posterior-Chancen der neuen gegenüber der alten Maschine von $3:4$ auf $9:4$. Die Posterior-Wahrscheinlichkeit der neuen Maschine steigt dadurch auf $9/13$.

```pycon
>>> prior = Evidence({old: 0.8, new: 0.2})
>>> once = ds_rule(prior, model)
>>> twice = ds_rule(once, model)
>>> round(once[new], 4), round(twice[new], 4)
(0.4286, 0.6923)

```

**Übung.** Wenn das zweite Paket nach B ging, welche Zahlen der ersten Tabelle sind mit der Beobachtung vereinbar? 2 und 3 erlauben nur die alte Maschine, 4 erlaubt beide Maschinen; daher weist die zweite Evidenz der alten Maschine $2/3$ und der Gesamtmenge $1/3$ zu. Beide Maschinen haben die Wahrscheinlichkeit $3/16$, zuerst A und dann B zu erzeugen; der Posterior sollte zum Prior zurückkehren.

```pycon
>>> observed_b = Evidence({old: 2 / 3, both: 1 / 3})
>>> round(ds_rule(once, observed_b)[new], 4)
0.2

```

Lautet die Frage stattdessen „Wohin geht das nächste Paket?“, werden die Kandidatenantworten zu Stationen. Man vergleicht [Zählvorhersage](possibility.md) mit der [Implementierung von Stichproben zu Massen](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes) und prüft, zu welcher Art von Objekten die Schlüssel der Ausgabe gehören.

Unbeantwortet bleibt die Seite der Beobachtung: Hier gilt standardmäßig, dass der Messwert das wahre Ziel ist; tatsächliche Messwerte laufen durch Geräte, und eine Anzeige kann blockieren oder nur den letzten Wert wiederholen. Zwischen Messwert und Zustand liegt noch eine weitere Schicht, die den Einstieg in das nächste Kapitel bildet.

## 15.4　Verwandte Ressourcen {#resources}

[BFTA 2025 Vorlesung 5 · Statistische Inferenz und Glaubensfunktionen](https://www.bfasociety.org/BFTA2025/index.html#programme) bietet öffentliche Vorlesungsunterlagen. Mit dem Beispiel der beiden Maschinen aus diesem Kapitel schreibt man die Parametermenge auf, die nach der Beobachtung noch möglich ist.

## 15.5　Literaturverzeichnis (References) {#references}

1. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
2. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
3. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.
4. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.

[Nächste Einheit　Hinweismodelle, epistemische Logik und Prüfungsrisiko](hints.md) · [Lernpfad](index.md)
