# Migration von anderen Evidenzbibliotheken

Gleichen Sie zuerst den Bezugsrahmen, die Bedeutung der leeren Menge und die Art der Normalisierung ab, bevor Sie zwei Ausgaben vergleichen. Liefert eine Bibliothek einen Vektor, ist zusätzlich zu prüfen, in welcher Reihenfolge sie die Atome anordnet.

## Entsprechende Funktionen auswählen

| Projekt und geprüfte Version | In DSTZ verfügbar | Bei der Migration weiterhin separat zu behandeln |
| --- | --- | --- |
| [reineking/pyds 0.7, Commit 30d669c](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py) | Bel, Pl, Q und Inversion; Konjunktion, Disjunktion und vorsichtige Konjunktion; Konditionierung; kanonische Zerlegung; generalisierte Bayes-Inferenz und direkte Stichprobenziehung; unabhängige Stichproben und Stichproben nach Anzahl; bedingte Wichtigkeitsstichproben; BetP und inverse BetP; IDM-Zählschätzung; [exakte Markov-Vorhersage](network.md) | Zufällige Übergangs-Callbacks, Histogrammschätzung auf Basis von Konfidenzintervallen, Stichproben aus verträglichen Wahrscheinlichkeitsverteilungen |
| [pybelief 0.1.0](https://pypi.org/project/pybelief/0.1.0/) | Sparse Massen, Bitmaskenvektoren, Abfragen, Konjunktion, Dempster, Yager, Konflikt, Diskontierung, Konditionierung, BetP, normalisiertes Pl, Nicht-Spezifität und Deng-Entropie | Objektmethoden und Schwellenwerte für das Beschneiden. Externes JSON muss in das [DSTZ-Format](serialization.md) umgewandelt werden |
| [R ibelief 1.3.1](https://cran.r-project.org/web/packages/ibelief/ibelief.pdf) | Umrechnung zwischen Massen und Bel, Pl, Q, Teilmengensummen und konjunktiven Gewichten; PCR6; arithmetisches Mittel; Diskontierung; sechs Entscheidungskriterien | Disjunktive Zerlegungsgewichte `v`, die vollständige Zuordnung der Kombinationsindizes, zufällige Massenerzeugung. Zur Wahl der Florea-Gewichte siehe die Tabelle unten |
| [R dst 1.8.0](https://cran.r-project.org/package=dst) | Vakante Erweiterung und Marginalisierung auf binären Produkträumen, Verfeinerung, Vergröberung, Commonality-Funktion und Möbius-Inversion, [multivariate lokale Elimination](network.md) | Relationstabellen und Spaltennamen müssen in Variablennamen-Tupel und Mengen-Fokalelemente umgewandelt werden. Die Elimination folgt derzeit der Reihenfolge des ersten Auftretens |
| [R evclust 2.0.3](https://cran.r-project.org/src/contrib/Archive/evclust/evclust_2.0.3.tar.gz) und [Python evclust 0.2.1](https://pypi.org/project/evclust/0.2.1/) | [Voll-Potenzmengen-ECM](learning.md) mit gegebenen Anfangszentren; gibt die Clustermengen-Massen und den Zielwert jedes Samples aus | RECM, Constrained Clustering, KEVCLUS, BPEC, Clustering-Bewertung und Modellvorhersage müssen für die einzelnen Versionen gesondert abgeglichen werden |

## Bitmasken-Massen in Fokalelemente umwandeln

Auf `["雨", "晴"]` bezeichnet die Bitmaske 1 Regen, 2 klares Wetter und 3 die Gesamtmenge aus beiden. Nicht vorkommende Indizes werden mit null gefüllt. Eine andere Atomreihenfolge ändert die Bedeutung jedes Index.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector, mass_vector
>>> frame = ["雨", "晴"]
>>> weights = {1: 0.6, 3: 0.4}
>>> vector = [weights.get(mask, 0.0) for mask in range(2 ** len(frame))]
>>> source = from_mass_vector(vector, frame)
>>> source[Element({"雨"})], source[Element({"雨", "晴"})]
(0.6, 0.4)
>>> mass_vector(source, frame).tolist()
[0.0, 0.6, 0.0, 0.4]

```

## Gleiche Namen, unterschiedliche Konventionen

| Fall | So werden sie abgeglichen |
| --- | --- |
| Konjunktion | `conjunctive_rule` behält den Konflikt. `ds_rule` normalisiert die nichtleeren Terme über ihre tatsächliche Summe und entspricht dem Standardverhalten von `pyds.combine_conjunctive`. Bei vollständigem Konflikt wirft `ds_rule` einen `ValueError` |
| Konflikt | `conflict_mass` liefert die Masse der leeren Menge K für zwei Quellen in geschlossener Welt. `pyds.conflict` liefert das Konfliktgewicht `−ln(1−K)`, bei vollständigem Konflikt positiv unendlich |
| Diskontierung | `shafer_discounting(ev, 0.8)` behält 80 % der Stützung und entspricht `discount(0.2)` in `pybelief` |
| Commonality-Funktion | Die Sparse-Abfrage `q(∅)` schließt die Masse der leeren Menge aus. Die schnelle Superset-Summe schließt die leere Menge ein, ihr nullter Eintrag ist die Gesamtmasse. Für die kanonische Zerlegung wird die letztere verwendet |
| Kombinationsregeln | `florea_rule` verwendet symmetrische Gewichte und nimmt bei vollständigem Konflikt das disjunktive Ergebnis. Regel 7 in `ibelief` verwendet logarithmische Gewichte |
| Entscheidung | BetP lehnt leere Fokalelemente standardmäßig ab. `normalize_conflict=True` entfernt zuerst den Konflikt. `decide` behält alle gleichrangigen Ergebnisse, und `bel_reject` kann eine leere Menge zurückgeben, um die Ablehnung anzuzeigen |
| Informationsgehalt | `pybelief.specificity()` entspricht `nonspecificity`. Der Informationsgehalt wird in Bit gemessen, die EDL-Verlustfunktion verwendet den natürlichen Logarithmus |

Numerische Vergleiche, bekannte Unterschiede und Quellenangaben zu den einzelnen Versionen stehen in [Algorithmusvalidierung und Reproduktion](../development/validation.md).
