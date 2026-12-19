# Kapitel-für-Kapitel-Leitfaden der klassischen Anthologie

Der 2008 bei Springer erschienene Band *Classic Works of the Dempster-Shafer Theory of Belief Functions* enthält eine Einleitung und 29 ausgewählte Arbeiten. Die Verlagsangabe nennt Roland R. Yager und Liping Liu als Herausgeber; die Autorenzeilen der Kapitel 1, 11 und 24 lauten dagegen Ronald R. Yager. Bei der Suche nach den persönlichen Veröffentlichungen können Sie die Namensangabe in den Kapiteln verwenden. [Verlagsverzeichnis](https://link.springer.com/book/10.1007/978-3-540-44792-4) · [Einleitung und Autorenzeile](https://doi.org/10.1007/978-3-540-44792-4_1)

Für die erste Lektüre empfiehlt sich die Reihenfolge der Kapitel 3, 5, 14, 25, 28 und 29. Nehmen Sie die [Aufzeichnungen der Wetterstation](bounds.md) als Beispiel und notieren Sie bei jedem Kapitel, welchen Gegenstand es behandelt, welche Annahmen es einführt und welches Ergebnis es berechnet. In den Aufzeichnungen lassen sich beispielsweise 40 % nicht zwischen Regen und Sonne unterscheiden. Wer die Darstellung untersucht, muss angeben, welcher Menge diese Masse zukommt. Wer die Entscheidung untersucht, muss erst angeben, wie sich damit der erwartete Verlust einer Handlung berechnen lässt. Lesen Sie zuletzt Kapitel 1 und ordnen Sie die historischen Zusammenhänge dieser Fragen ein.

Die folgende Tabelle ist nach Kapitelnummer und Seitenzahl im Band geordnet. Die Links führen zu den einzelnen Kapiteln; die Kurztitel deuten den Leseansatz an. Originalveröffentlichungen und Folgestudien finden Sie in der [Themenbibliographie](papers.md). Die Beispiele in den Übungen wurden für dieses Tutorial eigens entworfen. Wer die Zerlegung von Glaubensfunktionen untersucht, kann zunächst mit der [Übung zum internen Konflikt](decomposition.md#internal) aus Kapitel 15 die Konfliktmasse vom Konfliktgewicht unterscheiden und dann zur [kanonischen Zerlegung](decomposition.md) zurückkehren, um die Faktoren vor und nach der Normalisierung zu prüfen.

## Wahrscheinlichkeit, zufällige Mengen und Glaubensfunktionen

| Kapitel und Seiten | Autor und Kurztitel | Leitfrage beim Lesen | Vergleichsübung |
| --- | --- | --- | --- |
| [1 · 1–34](https://doi.org/10.1007/978-3-540-44792-4_1) | Liu, Yager　Einleitung | Warum stellen die Herausgeber statistische Inferenz, künstliche Intelligenz und Entscheidung in ein und denselben Band? | [Zwei gleiche Punktwahrscheinlichkeiten](index.md) |
| [2 · 35–56](https://doi.org/10.1007/978-3-540-44792-4_2) | Dempster　Posterior-Inferenz aus Stichproben | Welche Nebenbedingungen liefern die Stichproben, und welche Wahl bleibt dem Inferenzierenden? | [Aus Beobachtungen auf Parameter schließen](inference.md) |
| [3 · 57–72](https://doi.org/10.1007/978-3-540-44792-4_3) | Dempster　Mehrwertige Abbildung | Welche zwei Ereignisse im ursprünglichen Wahrscheinlichkeitsraum erzeugen jeweils die untere und die obere Schranke? | [Drei Arten von Aufzeichnungen](bounds.md) |
| [4 · 73–104](https://doi.org/10.1007/978-3-540-44792-4_4) | Dempster　Verallgemeinerung der Bayes-Inferenz | Warum erhält man eine additive Wahrscheinlichkeit zurück, wenn alle Masse auf Einzelpunkten liegt? | [Prior und zwei Beobachtungen](inference.md) |
| [5 · 105–116](https://doi.org/10.1007/978-3-540-44792-4_5) | Nguyen　Zufällige Mengen | Ist die Menge zufällig oder ein Punkt innerhalb der Menge? | [Verträgliche Wahrscheinlichkeiten](bounds.md) |
| [6 · 117–182](https://doi.org/10.1007/978-3-540-44792-4_6) | Shafer　Bernoulli und Lambert | Warum berührt die frühe Frage der Stützung die Additivität? | [Disjunktion wissen und einzelne wissen](hints.md#knowledge) |
| [7 · 183–196](https://doi.org/10.1007/978-3-540-44792-4_7) | Shafer　Wahrscheinlichkeitszuweisung | Wie lässt sich die Stützung eines Ereignisses auf seine Evidenz zurückführen? | [Masse und Glaubwürdigkeit](transforms.md) |
| [8 · 197–216](https://doi.org/10.1007/978-3-540-44792-4_8) | Barnett　Berechnungsmethoden | Bei welcher Struktur der Evidenz lassen sich weniger Mengen aufzählen? | [Akkumulation auf der Vorfahrenkette](hierarchy.md) |
| [9 · 217–264](https://doi.org/10.1007/978-3-540-44792-4_9) | Shafer　Konstruktive Wahrscheinlichkeit | Welche Beurteilungen braucht jeweils der Aufbau verschiedener Wahrscheinlichkeitsmodelle für dieselbe Information? | [Drei Konstruktionen bei gleicher Likelihood](inference.md#coupling) |
| [10 · 265–290](https://doi.org/10.1007/978-3-540-44792-4_10) | Shafer　Parametrische Modelle | Wie lässt sich die Stützung von Parametern ausdrücken, wenn das Beobachtungsmodell bekannt ist? | [Das parametrische Modell der Maschine](inference.md) |

**Gruppendiskussion.** Fassen Sie Beobachtungsaufzeichnungen mit Gerätenummern zu einer Masstabelle zusammen. Berechnen Sie Bel und Pl sowohl aus den Rohaufzeichnungen als auch aus der Masstabelle und vergleichen Sie beide Ergebnisse. Wenn zwei Beobachtungen von demselben Gerät stammen, an welchen Feldern lässt sich ihre Herkunft nach dem Zusammenfassen noch erkennen? Geben Sie an, welche Informationen vor der Kombination erhalten bleiben müssen.

## Berechnung, Konflikt und Wissensrepräsentation

| Kapitel und Seiten | Autor und Kurztitel | Leitfrage beim Lesen | Vergleichsübung |
| --- | --- | --- | --- |
| [11 · 291–310](https://doi.org/10.1007/978-3-540-44792-4_11) | Yager　Entropie und Spezifität | Welche Unsicherheit bleibt bestehen, wenn sich die Stützung auf eine große Menge konzentriert? | [Zwei Entropieordnungen](information.md) |
| [12 · 311–344](https://doi.org/10.1007/978-3-540-44792-4_12) | Gordon, Shortliffe　Hierarchischer Hypothesenraum | Bleibt der Schnitt auf dem Baum, wenn nur Knoten des Baums zugelassen sind? | [Schnittabgeschlossener Hypothesenbaum](hierarchy.md) |
| [13 · 345–374](https://doi.org/10.1007/978-3-540-44792-4_13) | Shafer, Tversky　Sprache und Gestaltung von Beurteilungen | Erhält man mit einer anderen Art der Befragung von Expertinnen und Experten Antworten gleicher Auflösung? | [Fragebogen mit nur einer ankreuzbaren Station](hints.md#knowledge) |
| [14 · 375–410](https://doi.org/10.1007/978-3-540-44792-4_14) | Dubois, Prade　Mengentheoretische Sicht | Welche Mengenbeziehungen machen die Kontur der Singletons ausreichend, um gemeinsame Ereignisse zu beschreiben? | [Drei gleiche Konturen](possibility.md) |
| [15 · 411–418](https://doi.org/10.1007/978-3-540-44792-4_15) | N. L. Zhang　Evidenzgewichte und interner Konflikt | Wie lassen sich der interne Konflikt einer Stützfunktion und die Uneinigkeit zweier Quellen unterscheiden? | [Aus zwei einfachen Stützungen das interne Konfliktgewicht berechnen](decomposition.md#internal) |
| [16 · 419–434](https://doi.org/10.1007/978-3-540-44792-4_16) | Lowrance, Garvey, Strat　Evidenzielle Schlussfolgerungssysteme | Welche Fehler lassen sich leichter lokalisieren, wenn Quellen, Hypothesen und Beziehungen getrennt aufgezeichnet werden? | [Quittung zurückverfolgen](hints.md#audit) |
| [17 · 435–448](https://doi.org/10.1007/978-3-540-44792-4_17) | Ruspini　Epistemische Logik | Was unterscheidet „wissen, dass A oder B gilt“ von „wissen, dass A gilt, oder wissen, dass B gilt“? | [Wirkungsbereich des Wissensoperators](hints.md#knowledge) |
| [18 · 449–476](https://doi.org/10.1007/978-3-540-44792-4_18) | Shafer, Logan　Kombination hierarchischer Evidenz | Wie verringert eine Baumstruktur die Zahl der aufzubewahrenden Zwischenergebnisse? | [Exakte Konjunktion auf dem Baum und Gegenbeispiel über Bereiche](hierarchy.md) |
| [19 · 477–498](https://doi.org/10.1007/978-3-540-44792-4_19) | Chateauneuf, Jaffray　Möbius-Inversion | Unter welchen Bedingungen lässt sich eine monotone untere Schranktabelle zu nichtnegativen Massen invertieren? | [Gegenbeispiel mit negativer Masse](transforms.md) |
| [20 · 499–528](https://doi.org/10.1007/978-3-540-44792-4_20) | Shenoy, Shafer　Propagationsaxiome | Welche algebraischen Bedingungen machen lokale Elimination vor der Projektion gleichwertig zur Projektion am Ende? | [Dreivariablen-Inferenz](networks.md) |

**Gruppendiskussion.** Zeichnen Sie für „Hypothesen mit Hierarchie“ aus den Kapiteln 12 und 18 sowie für „lokale Faktoren mit gemeinsamen Variablen“ aus Kapitel 20 je ein kleines Beispiel. Vergleichen Sie dann die [zufälligen Graphmengen](graphset.md). Stehen die Knoten des Graphen für Hypothesen, für Variablen oder für beobachtete Entitäten?

## Erweiterungen, Entscheidung und Lernen aus Daten

| Kapitel und Seiten | Autor und Kurztitel | Leitfrage beim Lesen | Vergleichsübung |
| --- | --- | --- | --- |
| [21 · 529–554](https://doi.org/10.1007/978-3-540-44792-4_21) | Yen　Unscharfe Fokalelemente | Was beschreiben der Zugehörigkeitsgrad zu „Temperatur ist hoch“ und die Masse der Beobachtungsquelle jeweils? | [Unschärfe und Zufälligkeit](possibility.md#random-fuzzy) |
| [22 · 555–576](https://doi.org/10.1007/978-3-540-44792-4_22) | Jaffray　Bayes-Aktualisierung | Welchen Bereich erhält man, wenn man verträgliche Wahrscheinlichkeiten einzeln aktualisiert? | [Ausgewählte zugestellte Stichproben](conditioning.md) |
| [23 · 577–618](https://doi.org/10.1007/978-3-540-44792-4_23) | Srivastava, Shafer　Prüfungsrisiko | Wo sollte markiert werden, wenn zwei Berichte eine gemeinsame vorgelagerte Aufzeichnung nutzen? | [Risikoberechnung zweier Belege](hints.md#audit) |
| [24 · 619–632](https://doi.org/10.1007/978-3-540-44792-4_24) | Yager　Entscheidung unter Unsicherheit | Wie verändert die Haltung der Entscheiderin oder des Entscheiders zum schlimmsten Fall die Wahl? | [Regenschirmkosten](decisions.md) |
| [25 · 633–664](https://doi.org/10.1007/978-3-540-44792-4_25) | Smets　Disjunktion und verallgemeinerte Bayes-Inferenz | Welche Art von Ereignis erzeugt den Term der leeren Menge, wenn die Beobachtungswahrscheinlichkeiten unter jeder Hypothese gegeben sind? | [Disjunktion und Konjunktion](combination.md#_1) · [Ausgewählt und nicht ausgewählt](possibility.md#_2) |
| [26 · 665–681](https://doi.org/10.1007/978-3-540-44792-4_26) | Kohlas, Monney　Hinweismodelle | Wie beschränkt eine probabilistische hypothetische Welt die möglichen Antworten? | [Gerätezustand und verträgliche Antworten](hints.md) |
| [27 · 683–692](https://doi.org/10.1007/978-3-540-44792-4_27) | Rogova　Mehrere Netzwerkklassifikatoren | Welcher Schritt deutet die Netzausgaben als kombinierbare Evidenz? | [Zeichenerkennung kombinieren und moderne Multi-View-Ansätze vergleichend lesen](deep.md#classifiers) |
| [28 · 693–736](https://doi.org/10.1007/978-3-540-44792-4_28) | Smets, Kennes　Transferierbares Glaubensmodell | Auf welcher Ebene bleibt die leere Menge erhalten, und auf welcher Ebene beginnt die Bewertung von Handlungen? | [BetP](decisions.md) |
| [29 · 737–760](https://doi.org/10.1007/978-3-540-44792-4_29) | Denœux　Nächste-Nachbar-Klassifikation | Welcher Anteil der Masse ändert sich mit dem Abstand zwischen Nachbar und zu klassifizierendem Sample? | [Nachbarn nach Abfragepunkt wählen](learning.md#knn) |
| [30 · 761–786](https://doi.org/10.1007/978-3-540-44792-4_30) | Dempster　Logizistische statistische Inferenz | Welche Rollen spielen Stichproben, Unbekannte und logische Nebenbedingungen, wenn man zu Kapitel 2 zurückkehrt? | [Stichproben, Hilfszufallszahlen und logische Nebenbedingungen](inference.md) |

**Vergleich über die Jahrzehnte.** Vergleichen Sie nach der Lektüre der Kapitel 27 und 29 [Prototypennetze](learning.md) und [Dirichlet-Klassifikation](deep.md) hinsichtlich Trainingssignal, Ausgabeform, Objekten der Massenzuweisung und kombinierter Annahmen. Für einen Vergleich der Klassifikationsleistung verwenden Sie dieselbe Datenaufteilung, dieselben Klassendefinitionen und dieselben Bewertungsmaße. Behalten Sie die ursprüngliche Ausgabedarstellung jeder Methode bei und erläutern Sie, wie sich daraus Klassenprädiktionen gewinnen lassen.

## Verwandte Ressourcen {#resources}

Die [öffentlichen Kurse der Gesellschaft](papers.md#resources) geben die Themen und begleitenden Übungen der einzelnen Vorlesungen an. Wenn Sie die Propagationsaxiome in Kapitel 20 erreichen, können Sie zunächst mit dem graphischen Modell aus Vorlesung 4 die Dreivariablenkette zeichnen und dann im Buch nachsehen, von welchen Bedingungen die Elimination abhängt.

## Literaturverzeichnis (References) {#references}

1. Roland R. Yager, Liping Liu (eds.) (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4). *Springer*.
2. Liping Liu, Ronald R. Yager (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions: An Introduction](https://doi.org/10.1007/978-3-540-44792-4_1). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 1–34.
3. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
4. Arthur P. Dempster (2008). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1007/978-3-540-44792-4_3). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 57–72.
5. Arthur P. Dempster (2008). [A Generalization of Bayesian Inference](https://doi.org/10.1007/978-3-540-44792-4_4). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 73–104.
6. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.
7. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
8. Glenn Shafer (2008). [Allocations of Probability](https://doi.org/10.1007/978-3-540-44792-4_7). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 183–196.
9. Jeffrey A. Barnett (2008). [Computational Methods for A Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_8). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 197–216.
10. Glenn Shafer (2008). [Constructive Probability](https://doi.org/10.1007/978-3-540-44792-4_9). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 217–264.
11. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
12. Ronald R. Yager (2008). [Entropy and Specificity in a Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_11). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 291–310.
13. Jean Gordon, Edward H. Shortliffe (2008). [A Method for Managing Evidential Reasoning in a Hierarchical Hypothesis Space](https://doi.org/10.1007/978-3-540-44792-4_12). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 311–344.
14. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
15. Didier Dubois, Henri Prade (2008). [A Set-Theoretic View of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_14). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 375–410.
16. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
17. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
18. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
19. Glenn Shafer, Roger Logan (2008). [Implementing Dempster’s Rule for Hierarchical Evidence](https://doi.org/10.1007/978-3-540-44792-4_18). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 449–476.
20. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
21. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
22. John Yen (2008). [Generalizing the Dempster–Shafer Theory to Fuzzy Sets](https://doi.org/10.1007/978-3-540-44792-4_21). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 529–554.
23. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.
24. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.
25. Ronald R. Yager (2008). [Decision Making Under Dempster–Shafer Uncertainties](https://doi.org/10.1007/978-3-540-44792-4_24). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 619–632.
26. Philippe Smets (2008). [Belief Functions: The Disjunctive Rule of Combination and the Generalized Bayesian Theorem](https://doi.org/10.1007/978-3-540-44792-4_25). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 633–664.
27. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
28. Galina Rogova (2008). [Combining the Results of Several Neural Network Classifiers](https://doi.org/10.1007/978-3-540-44792-4_27). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 683–692.
29. Philippe Smets, Robert Kennes (2008). [The Transferable Belief Model](https://doi.org/10.1007/978-3-540-44792-4_28). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 693–736.
30. Thierry Denœux (2008). [A k-Nearest Neighbor Classification Rule Based on Dempster-Shafer Theory](https://doi.org/10.1007/978-3-540-44792-4_29). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 737–760.
31. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.

[Themenbibliographie](papers.md) · [Forschungslinien](traditions.md) · [Lernpfad](index.md)
