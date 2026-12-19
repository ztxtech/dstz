# 18　Näherungsrechnung und Stichproben bei hohem Konflikt

!!! abstract "Kernpunkte dieses Kapitels"
    - **Frage**: Haben die Fokalelemente je zehntausend Einträge, ergeben sich etwa hundert Millionen Paare; lässt sich das Ergebnis der Konjunktion durch Stichproben innerhalb einer vorgegebenen Genauigkeit schätzen?
    - **Wegweiser**: Lassen sich hundert Millionen Paare nicht einzeln durchlaufen, wie schätzt man dann die Masse jeder Schnittmenge über die Schnittfrequenz? Wenn hundert Ziehungen kein einziges verträgliches Paar treffen, darf man daraus auf vollständigen Konflikt schließen? Wenn verträgliche Paare selten sind oder nur die Aufnahmewahrscheinlichkeiten bekannt sind, wie ändert man die Ziehung so, dass die Stichproben nicht auf der leeren Menge landen?
    - **Vorgehen**: Beide Seiten ziehen Fokalelemente unabhängig nach der Masse und summieren die Schnittfrequenzen; bei seltenem Konflikt zieht man zuerst eine Seite fest und zieht dann aus der verträglichen Gegenseite.
    - **Grenzen**: Stichprobenumfang und Startwert müssen mit der Schlussfolgerung angegeben werden; wenn $K$ nahe bei 1 liegt, wird ein nichtleerer Schnitt zum seltenen Ereignis.

**Aufbau dieses Kapitels**

```mermaid
mindmap
  root((Näherungsrechnung und Stichproben bei hohem Konflikt))
    18.1 Schätzung über die Schnittfrequenz
      Fokalelemente beider Seiten unabhängig ziehen
      Indikatorvariable der leeren Menge
    18.2 Hoher Konflikt und bedingte Stichproben
      Hundertmal alles Konflikt
      Nach bedingter Wahrscheinlichkeit ziehen und Gewicht zurückmultiplizieren
    18.3 Aufnahmewahrscheinlichkeit
      Standardmäßig nichtleere Mengen erzeugen
    Grenzen
      Stichprobenumfang und Startwert mit der Schlussfolgerung angeben
      Nur für nummerierbare Fokalelemente geeignet
```

### Rückblick auf die vorherigen Einheiten

Die Einheit 4 führt zwei Berichte über ihre Schnittmengen zusammen: Jedes Fokalelementpaar wird multipliziert und nach Schnittmenge summiert; der Teil mit leerem Schnitt heißt $K$, die nichtleeren Terme werden unter der Bedingung der Verträglichkeit durch $1-K$ geteilt. Gibt das Radar Regen 0.6 und Gesamtmenge 0.4, die Bodenstation Sonne 0.3 und Gesamtmenge 0.7, so ergeben die vier Paarprodukte: leere Menge 0.18, Regen 0.42, Sonne 0.12, Gesamtmenge 0.28. Die Einheit 14 erhält mit einem Bericht, der A 0.6 und Gesamtmenge 0.4 gibt, und einem, der B 0.5 und Gesamtmenge 0.5 gibt, aus der Vierfeldertafel: leere Menge 0.3, A 0.3, B 0.2, Gesamtmenge 0.2, und entnimmt daraus die jeweiligen Normierungsfaktoren. Die Einheit 17 fasst bei einer zulässigen Familie, die einen Baum bildet, die Paare über Ahnenketten zu knotenweiser Summierung zusammen; das verlangt aber, dass die Berichte auf den Knoten liegen und die Struktur abgeschlossen ist; ist die Struktur nicht erfüllt oder gibt es zu viele Fokalelemente, bleiben Stichproben nötig.

Diese Berechnungen müssen alle Fokalelemente beider Seiten paarweise prüfen: Bei zehntausend Fokalelementen auf jeder Seite ergeben sich rund hundert Millionen Paare, ein paarweises Durchlaufen ist unvermeidlich; $m_{\cap}(S)$ entsteht durch Addition des Beitrags jedes Paares mit Schnitt $S$, und die Konfliktmasse $K$ stammt nur von Paaren mit leerem Schnitt; überspringt man ein Paar, fehlt ein Term. Ob sich diese Massen mit endlich vielen Stichproben innerhalb einer vorgegebenen Genauigkeit schätzen lassen, wie man einen Zahlenwert angibt, wenn verträgliche Paare so selten sind, dass hundert Ziehungen keines treffen, und wie man Stichproben von der leeren Menge fernhält, wenn nur die Aufnahmewahrscheinlichkeiten bekannt sind, war bisher nicht definiert.

### Bisherige Einschränkungen

- **Quadratisches Wachstum der Paarzahl**: Die 7 Knoten von vier Stationen erfordern bereits 49 Paare; verdoppelt sich die Zahl der Fokalelemente, vervierfacht sich die Zahl der Paare, bei zehntausend Fokalelementen sind es etwa hundert Millionen Paare; die Einheit 17 wandelt die Paare nur dann über Ahnenketten in knotenweise Summen um, wenn die zulässige Familie einen Baum bildet, sonst bleibt das paarweise Vorgehen.
- **Schnittgruppen nicht zusammenfassbar**: $m_{\cap}(S)$ wird durch Addition der Paare mit Schnitt $S$ gebildet; überspringt man ein Paar, fehlt ein Term.
- **Konfliktmasse**: $K$ stammt nur von Paaren mit leerem Schnitt; um die Beiträge zu zählen, muss man weiterhin alle Paare prüfen.
- **Koordinatenwechsel kostet weiterhin exponentiell**: Die Zahl der Paare bei paarweiser Multiplikation wächst quadratisch mit der Zahl der Fokalelemente; erst die Einheit 2 wechselt in Commonality-Koordinaten und verwandelt die unnormalisierte Konjunktion in gliedweise Multiplikation, um den Preis, $2^n$ Terme zu durchlaufen.
- **Lücke der Näherung**: Der Fehler ist zusammen mit dem Stichprobenumfang anzugeben; bei extrem seltenem Konflikt, sodass kein verträgliches Paar gezogen wird, muss man dennoch einen Zahlenwert liefern.

### Einsichten dieses Kapitels

- **Frequenz als Schätzer**: Jedes Paar tritt mit $m_1(X)m_2(Y)$ auf; die Frequenz mit Schnitt $S$ schätzt im Erwartungssinn $m_{\cap}(S)$.
- **Konfliktindikator**: Leerer Schnitt wird mit 1 notiert, sonst mit 0; am Beispiel der Vierfeldertafel von 18.1 treten bei 10000 Ziehungen (`seed=42`) 2946-mal Konflikte auf, $\hat K=0.2946$.
- **Standardabweichung**: Die Varianz der einzelnen Indikatorvariablen beträgt $K(1-K)$; mit dem exakten $K=0.3$ der Vierfeldertafel von 18.1 ergibt sich die Standardabweichung des Stichprobenmittels zu $\sqrt{0.3\times0.7/10000}\approx0.00458$ (mit $\hat K=0.2946$ eingesetzt etwa 0.00456); erst vierfacher Stichprobenumfang halbiert sie.
- **Bedingte Ziehung**: Zuerst $X$ nach $m_1$ ziehen, dann die rechte Seite nach $m_2(Y)/\operatorname{Pl}_2(X)$ ziehen ($\operatorname{Pl}_2(X)=0$ wird übersprungen), die Schnittmenge mit $\operatorname{Pl}_2(X)$ akkumulieren und anschließend durch das Gesamtgewicht teilen.
- **Aufnahmewahrscheinlichkeit**: Sinken beide Aufnahmewahrscheinlichkeiten auf 0.01, erhält unabhängiges Ziehen mit Wahrscheinlichkeit $0.99^2=0.9801$ die leere Menge; bedingtes Ziehen liefert jedes Mal eine nichtleere Menge (18.3).

!!! important "Zentrale Schlussfolgerung"
    Zieht man Fokalelemente unabhängig nach der Masse, ist der Erwartungswert der Schnittfrequenz gleich $m_{\cap}(S)$; bei der Angabe des Schätzwerts $\hat K$ müssen Stichprobenumfang und Zufalls-Startwert mit angegeben werden, zum Beispiel 10000 Ziehungen mit `seed=42` ergeben $\hat K=0.2946$.

### Grenzen und Kosten

- **Zufälliger Fehler**: Wechselt der Startwert, ändert sich 0.2946; Stichprobenumfang und Startwert müssen mit der Schlussfolgerung angegeben und beim Vergleich mit Toleranz geprüft werden.
- **Seltene Ereignisse**: Bei gleichem Stichprobenumfang treten seltene Ereignisse seltener auf, und der relative Fehler wächst; liegt $K$ nahe bei 1, wird das seltene Ereignis zum nichtleeren Schnitt, was 18.2 mit dem Beispiel mit hundert Ziehungen zeigt.
- **Abhängigkeit zwischen links und rechts und hoher Konflikt**: Beim gewöhnlichen unabhängigen Ziehen in der ursprünglichen Richtung haben hundert Ergebnisse alle die leere Menge mit Wahrscheinlichkeit etwa 0.9048; eine direkte Normalisierung wirft dann wegen fehlender nichtleerer Schnitte `ValueError`; mit bedingtem Ziehen dagegen erhält man jedes Mal ein mit A verträgliches AB, das kumulierte Gewicht beträgt 0.1. Vertauscht man links und rechts und zieht dann bedingt, wird zuerst B mit Wahrscheinlichkeit 0.999 gezogen; dann ist die Wahrscheinlichkeit, rechts ein zu B verträgliches Fokalelement zu ziehen, null, die Wahrscheinlichkeit, dass alle hundert Ziehungen übersprungen werden, beträgt ebenfalls etwa 0.9048, das kumulierte Gewicht ist null, und auch hier wird `ValueError` geworfen; die exakte unnormalisierte verträgliche Masse beträgt weiterhin 0.001.
- **Sprungkosten**: Gewöhnliches unabhängiges Ziehen zieht bei jedem Schritt beide Seiten nach ihrer Verteilung; bedingtes Importance-Sampling muss für jedes verschiedene linke Fokalelement die rechten Fokalelemente filtern; bei großem Umfang der Fokalelemente müssen die verträglichen Mengen vorher organisiert oder andere Strategien gewählt werden.
- **Nummerierbare Fokalelemente**: Zehntausend Fokalelemente lassen sich einzeln nummerieren; Intervallelemente haben keine endliche Nummerierung (siehe Ende von 18.3, Einheit 19).

!!! warning "Leicht in die Irre zu führen"
    Gibt man Startwert und Stichprobenumfang nicht mit der Schlussfolgerung an, lassen sich Ablesungen wie 0.2946 nicht nachrechnen; liegt $K$ nahe bei 1, trifft man mit hundert Ziehungen möglicherweise keinen einzigen verträglichen Schnitt.

## 18.1　Den Konflikt aus der Schnittfrequenz schätzen {#_1}

Hundert Millionen Paare lassen sich nicht einzeln durchlaufen; hier ersetzt man das durch endlich viele unabhängige Ziehungen, unter der Annahme, dass die beiden Evidenzen voneinander unabhängig sind und jeder Zug unabhängig erfolgt; bei jedem Zug werden nach der Massenverteilung je ein Fokalelement gezogen. Man prüft dieses Verfahren an der Vierfeldertafel von [Einheit 14](decomposition.md). Der Vektor notiert der Reihe nach die Massen von leerer Menge, A, B, AB. Nur wenn links A und rechts B gezogen wird, entsteht Konflikt, mit Wahrscheinlichkeit $0.6\times0.5=0.3$. A geschnitten mit der Gesamtmenge ergibt A, ebenfalls mit Wahrscheinlichkeit 0.3. Wird links die Gesamtmenge gezogen, entscheidet die rechte Seite den Schnitt; B und AB erhalten je $0.4\times0.5=0.2$.

```pycon
>>> from dstz import Element, Evidence, mass_vector
>>> from dstz.evpiece import conjunctive_rule, monte_carlo_conjunctive
>>> empty, a, b, both = [Element(set(s)) for s in ('', 'A', 'B', 'AB')]
>>> left = Evidence({a: 0.6, both: 0.4})
>>> right = Evidence({b: 0.5, both: 0.5})
>>> exact = conjunctive_rule(left, right)
>>> estimate = monte_carlo_conjunctive(left, right, 10000, seed=42)
>>> for source in (exact, estimate):
...     print(mass_vector(source, 'AB').round(4).tolist())
[0.3, 0.3, 0.2, 0.2]
[0.2946, 0.3011, 0.1995, 0.2048]

```

Jeder leere Schnitt wird mit 1 notiert, sonst mit 0. Von 10000 unabhängigen Ziehungen treffen 2946 Konflikte, das Stichprobenmittel beträgt $\hat K=0.2946$. Die Varianz der einzelnen Indikatorvariablen ist $K(1-K)$, daher beträgt die Standardabweichung des Stichprobenmittels $\sqrt{K(1-K)/10000}\approx0.00458$. Diese Schätzung liegt um 0.0054 unter dem exakten Wert, etwa 1.18 Standardabweichungen. Um die Standardabweichung zu halbieren, braucht man den vierfachen Stichprobenumfang. Der Code verwendet diesmal `seed=42`; ein fester Startwert macht die Schätzung reproduzierbar. Für eine beliebige Menge $S$ ist die Schätzung von $m_{\cap}(S)$ ebenfalls eine erwartungstreue Frequenzschätzung mit Varianz $m_{\cap}(S)(1-m_{\cap}(S))/N$; nach der Normalapproximation kann man den Fehler angeben oder den Stichprobenumfang rückrechnen; die Varianzen beider Arten von Schätzung haben die Form $p(1-p)/N$, nur der Wahrscheinlichkeitsparameter unterscheidet sich.

## 18.2　Hundertmal Konflikt: Darf man auf vollständigen Konflikt schließen? {#_2}

Bei gewöhnlichem unabhängigem Ziehen ist der Nenner bei der Normalisierung die Zahl der Stichproben mit nichtleerem Schnitt; bei bedingtem Ziehen wird der Nenner zum kumulierten Gewicht, und sobald kein einziges gezogen wird, lässt sich weder bedingte Frequenz noch Normalisierung berechnen. Hier werde zuerst geklärt, wie häufig dieser Fall ist. Die linke Seite unterstützt nur A, die rechte gibt B die Masse 0.999 und der Gesamtmenge 0.001. Nur wenn rechts die Gesamtmenge gezogen wird, ist der Schnitt nichtleer. Daher beträgt die Wahrscheinlichkeit, dass 100 unabhängige Ziehungen alle einen leeren Schnitt treffen, trotz vorhandener verträglicher Fokalelementpaare $0.999^{100}\approx0.9048$.

[![Bei Konfliktwahrscheinlichkeit 0.999 je Zug treten alle 100 Ziehungen mit Wahrscheinlichkeit 0.9048 in Konflikt.](../../assets/rare-events.png){ .lesson-figure }](../../assets/rare-events.png)

```pycon
>>> certain = Evidence({a: 1.0})
>>> rare = Evidence({b: 0.999, both: 0.001})
>>> round(0.999 ** 100, 4), conjunctive_rule(certain, rare)[a]
(0.9048, 0.001)
>>> sampled = monte_carlo_conjunctive(certain, rare, 100, seed=4)
>>> sampled[empty]
1.0

```

Die Normalisierung setzt einen nichtleeren Schnitt als Bedingung voraus. Die Zahl der nichtleeren Stichproben dieses Laufs ist null, die bedingte Frequenz lässt sich nicht berechnen. Man kann zuerst nach $m_1$ das linke Fokalelement $X$ ziehen und dann aus den zu $X$ verträglichen Fokalelementen der rechten Seite $Y$ ziehen. Die Gesamtmasse der Kandidaten ist $\operatorname{Pl}_2(X)$, daher wird die Ziehungswahrscheinlichkeit jedes Kandidaten zu $m_2(Y)/\operatorname{Pl}_2(X)$.

Um die ursprünglichen relativen Gewichte der Paare wiederherzustellen, addiert man bei jedem Zug $\operatorname{Pl}_2(X)$ zur Schnittmenge und teilt am Ende durch das kumulierte Gesamtgewicht. Ist $\operatorname{Pl}_2(X)=0$, wird dieser Zug übersprungen. Allgemein zieht man zu gegebenem $X$ die rechte Seite $Y$ nach $m_2(Y)/\operatorname{Pl}_2(X)$ und verwendet $\operatorname{Pl}_2(X)\mathbf 1\{X\cap Y=C\}$ als Beitrag zu nichtleerem $C$; bildet man den Erwartungswert über das gezogene $X$ und das bedingt gezogene $Y$ zusammen, erhält man $m_\cap(C)$; der Erwartungswert der Summe der Gewichte aller nichtleeren Schnittbeiträge einer Ziehung, also von $\operatorname{Pl}_2(X)$, ist $1-K$, der Erwartungswert des kumulierten Gewichts über $N$ Ziehungen ist $N(1-K)$, und die Normalisierung erfolgt über das tatsächliche kumulierte Gewicht. Das unnormalisierte $H(C)/N$ ist erwartungstreu; das normalisierte Verhältnis $\hat m(C)=H(C)/\sum_D H(D)$ ist eine Verhältnisschätzung, bei endlichem Stichprobenumfang verzerrt, konvergiert aber mit wachsendem $N$. `importance_sampling=True` verlangt zugleich `normalize=True`, sonst wirft die Schnittstelle `ValueError`. In diesem Beispiel ist $X$ stets A, rechts ist nur die Gesamtmenge wählbar. 100 Ziehungen addieren $100\times0.001=0.1$ zu A, also das gesamte kumulierte Gewicht; nach der Normalisierung ist A gleich 1.0.

```pycon
>>> conditional = monte_carlo_conjunctive(certain, rare, 100, seed=4,
...                                        normalize=True, importance_sampling=True)
>>> conditional[a]
1.0

```

**Warum die verträgliche Masse zurückmultiplizieren?** Die linke Seite verteile je 0.5 auf die beiden Singletons A und B, die rechte je 0.9 und 0.1. Ist das linke Singleton gegeben, kann rechts nur dasselbe Singleton gezogen werden. Zählt man nur die Treffer, streben die Frequenzen von A und B beide gegen 0.5. Nach dem Zurückmultiplizieren der verträglichen Masse betragen die erwarteten Beiträge je Ziehung für beide $0.5\times0.9=0.45$ bzw. $0.5\times0.1=0.05$. Nach der Normalisierung erhält man 0.9 und 0.1, übereinstimmend mit der exakten Rechnung: Die exakte unnormalisierte Konjunktion ergibt A 0.45, B 0.05, $K=0.5$; erst nach der Normalisierung entstehen 0.9 und 0.1.

**Zurück zum Beispiel mit hohem Konflikt: Was geschieht nach dem Vertauschen von links und rechts?** B wird zuerst mit Wahrscheinlichkeit 0.999 gezogen; dann hat die andere Seite nur A, die Verträglichkeitswahrscheinlichkeit ist null. Die Wahrscheinlichkeit, dass alle 100 Ziehungen übersprungen werden, beträgt weiterhin etwa 0.9048. Dann ist das kumulierte Gewicht null, die Normalisierung ist nicht definiert, und die Funktion wirft `ValueError`. Die exakte unnormalisierte verträgliche Masse dieses Beispiels beträgt weiterhin 0.001. Die exakte Konjunktion ist kommutativ, die Effizienz der bedingten Stichprobe hängt jedoch davon ab, welche Seite zuerst gezogen wird. Im [Quelltext der bedingten Stichprobe](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive) kann man die von `monte_carlo_conjunctive` aufgerufene Funktion `_conditional_hits` nachsehen und die Stelle finden, an der unverträgliche linke Fokalelemente übersprungen werden.

## 18.3　Nur die Aufnahmewahrscheinlichkeiten der Hypothesen sind bekannt {#_3}

Die leere Menge verbraucht auch auf andere Weise Stichproben: Sind die Aufnahmewahrscheinlichkeiten alle klein, landet unabhängiges Ziehen meist auf der leeren Menge. Im standardmäßigen Normalisierungsmodus muss man die Stichprobe auf nichtleere Mengen bedingen, um aus den Aufnahmewahrscheinlichkeiten die Masse der Singletons zu schätzen; sonst landet unabhängiges Ziehen meist auf der leeren Menge (`normalize=False` erlaubt es auch, die leere Menge zu behalten und die unnormalisierte Masse zu schätzen). Die [verallgemeinerte Bayes-Konstruktion](possibility.md) nimmt an, dass A und B mit Wahrscheinlichkeiten 0.6 bzw. 0.3 unabhängig in dieselbe zufällige Menge aufgenommen werden. Die Wahrscheinlichkeit, dass mindestens eines aufgenommen wird, beträgt $1-0.4\times0.7=0.72$. Nur A wird mit Wahrscheinlichkeit $0.6\times0.7=0.42$ aufgenommen; unter der Bedingung, dass die Menge nichtleer ist, beträgt die Masse des Singletons A $0.42/0.72\approx0.5833$.

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> chances = {'A': 0.6, 'B': 0.3}
>>> truth = generalized_bayes(chances)[a]
>>> sampled_a = monte_carlo_bayes(chances, 10000, seed=42)[a]
>>> round(truth, 4), abs(sampled_a - truth) < 0.02
(0.5833, True)

```

`monte_carlo_bayes` erzeugt standardmäßig direkt nichtleere Mengen. In diesem Beispiel wird A zuerst mit Wahrscheinlichkeit $0.6/0.72$ aufgenommen. Ist A bereits aufgenommen, wird B weiterhin mit Wahrscheinlichkeit 0.3 aufgenommen. Ist A nicht aufgenommen, muss B aufgenommen werden. Dies ist der Fall mit zwei Hypothesen; bei mehr Hypothesen berechnet man die bedingte Ziehungswahrscheinlichkeit jedes Eintrags nach der Rückwärtsrekursion $q_i=p_i+(1-p_i)q_{i+1}$ und verwendet vor dem ersten Treffer $p_i/q_i$. Sinken beide Aufnahmewahrscheinlichkeiten auf 0.01, erhält unabhängiges Ziehen mit Wahrscheinlichkeit $0.99^2=0.9801$ die leere Menge, direktes bedingtes Ziehen liefert dagegen jedes Mal eine nichtleere Menge. [Smets' verallgemeinertes Bayes-Theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [Verwendung der Stichproben](../functions/evpiece/sampling.md)

Der Preis ist der zufällige Fehler: Erst bei vierfachem Stichprobenumfang halbiert sich die Standardabweichung, und Startwert sowie Stichprobenumfang müssen in die Schlussfolgerung geschrieben werden. Das Problem der Zahl der Fokalelemente bleibt bestehen: Zehntausend Fokalelemente lassen sich einzeln nummerieren und nach der Masse ziehen, Intervallelemente haben keine endliche Nummerierung, ihre Stichprobenverteilung muss zuerst definiert werden. Die nächste Einheit behandelt kontinuierliche Evidenz und Intervallüberlappung.

## 18.4　Verwandte Ressourcen {#resources}

[BFTA 2025, Vorlesung 10 · Näherungsrechnung für Glaubensfunktionen](https://www.bfasociety.org/BFTA2025/index.html#programme) bietet öffentliche Lehrmaterialien. Bei festem Stichprobenbudget notiere man, wie viele gültige Stichproben bei steigendem Konflikt übrig bleiben.

## 18.5　Literaturverzeichnis (References) {#references}

1. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
2. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.

[Nächste Einheit　Kontinuierliche Evidenz und Intervallüberlappung](continuous.md) · [Lernpfad](index.md)
