# Paper nach Fragestellung auswählen

Wählen Sie zuerst eine Forschungsfrage und vergleichen Sie dann Eingaben, Annahmen und Ausgaben zweier Quellen. Die zweite Spalte listet die Fragen, die beim genauen Lesen zu beantworten sind; die dritte Spalte bietet die passende Übung oder den Einstieg in den Originaltext. Buchtitel und Aufsatztitel sind verkürzt; vollständige Titel und bibliographische Angaben stehen am Seitenende unter [Literatur](#references). Kapitelnummern und Seitenzahlen der Anthologie finden Sie im [Kapitel-für-Kapitel-Leitfaden](classics.md). Für begleitende Vorlesungsunterlagen, Tagungsbände oder andere Implementierungen springen Sie zu [Kurse und Software](#resources).

## Station 1: Untere Wahrscheinlichkeiten und statistische Inferenz

| Quelle | Frage beim genauen Lesen | Praktischer Vergleich |
| --- | --- | --- |
| [Dempster 1967 · Upper and Lower Probabilities](https://doi.org/10.1214/aoms/1177698950) | Wie liefern das innere und das äußere Urbild einer mehrdeutigen Abbildung Wahrscheinlichkeitsschranken? | [Masse aus vier Aufzeichnungen konstruieren](bounds.md) |
| [Dempster 1968 · A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x) | Welche Teile der Stichprobeninformation in der statistischen Inferenz lassen sich kombinieren? | [Zwei Konditionierungen vergleichen](conditioning.md) |
| [Shafer 1976 · A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696) | Welche Abhängigkeiten bestehen zwischen einfacher Stützung, Gewichten, orthogonaler Summe und Rahmenverfeinerung? | [Konjunktion](combination.md) und [kanonische Zerlegung](decomposition.md) |
| [Fagin und Halpern · A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119) | Warum bewahrt das schrittweise Aktualisieren kompatibler Wahrscheinlichkeiten einen breiteren Bereich? | [0.4 und 0.7 berechnen](conditioning.md) |
| [Walley 1996 · Inferences from Multinomial Data](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) | Wie wirken Stichprobenumfang und Priorstärke jeweils auf das Vorhersageintervall? | [Platz für Kandidaten mit Zähler null lassen](possibility.md) |
| [Martin und Liu · Inferential Models](https://arxiv.org/abs/1206.4091) | Wie beschränkt die Validität prädiktiver Zufallsmengen die Stützung falscher Behauptungen? | [90%-Abdeckung aus einem Einzelpunkt-Pl herleiten](bounds.md#calibration) |
| [Martin 2025 · Decision-Theoretic Properties of Possibilistic Inferential Models](https://proceedings.mlr.press/v290/martin25a.html) | Wie lassen sich Zuverlässigkeitsanforderungen aus der Inferenz in die Handlungsbewertung übertragen? | Berechnen Sie zuerst den [schlechtesten erwarteten Verlust mit Regenschirm](decisions.md) und prüfen Sie dann im Originaltext, gegenüber welchem Bezugspunkt das Choquet-Integral Handlungen bewertet |
| [Cuzzolin 2021 · The Geometry of Belief Functions](https://doi.org/10.1007/978-3-030-63153-6_7) | Worin unterscheidet sich die Lage einer Glaubensfunktion im Glaubensraum von der Menge der zulässigen Verteilungen im Wahrscheinlichkeitsraum? | [Die vier Eckpunkte der Credal-Menge auflisten](bounds.md#credal-set) |
| [Smets 2005 · Belief Functions on Real Numbers](https://doi.org/10.1016/j.ijar.2005.04.001) | Welche Bereiche in der Endpunkt-Ebene entsprechen Enthaltensein, Schnitt und Überdeckung? | [Intervallintegration](continuous.md) |

**Beispiel.** Die Endpunkte eines zufälligen Intervalls erfüllen $0\le l\le r\le1$ mit gemeinsamer Dichte 2. Damit das Intervall vollständig in der linken Hälfte liegt, muss $0\le l\le r\le1/2$ gelten; das Integrationsgebiet ist ein Dreieck der Fläche $1/8$, die Wahrscheinlichkeit ist also $2\times1/8=1/4$. Damit das Intervall den Mittelpunkt überdeckt, muss $0\le l\le1/2\le r\le1$ gelten; das Integrationsgebiet ist ein Rechteck der Fläche $1/4$, die Wahrscheinlichkeit ist also $2\times1/4=1/2$.

## Station 2: Glaube, Möglichkeit und Handeln

| Quelle | Frage beim genauen Lesen | Praktischer Vergleich |
| --- | --- | --- |
| [Zadeh 1978 · Fuzzy Sets as a Basis for a Theory of Possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5) | Warum bewertet eine Möglichkeitsverteilung Vereinigungen mit dem Maximum? | [Geschachtelte Mengen](possibility.md) |
| [Smets 1993 · Disjunctive Rule and Generalized Bayesian Theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X) | Wie wird die bedingte Stützung einer Beobachtung unter jeder Hypothese in Fokalelemente umgewandelt? | [Produktkonstruktion der Likelihoods](possibility.md) |
| [Smets und Kennes 1994 · The Transferable Belief Model](https://doi.org/10.1016/0004-3702%2894%2990026-4) | Wann bleibt Masse auf der leeren Menge, wann wird sie auf Entscheidungsatome verteilt? | [Zwei Ebenen der Beurteilung](decisions.md) |
| [Cobb und Shenoy 2006 · Plausibility Transformation](https://doi.org/10.1016/j.ijar.2005.06.008) | Wie verändert die Normalisierung des Einzelpunkt-Pl die relativen Chancen? | [Zwei Transformationen vergleichen](decisions.md) |
| [Dubois, Prade und Smets 2008 · A Definition of Subjective Possibility](https://doi.org/10.1016/j.ijar.2007.01.005) | Wenn eine Punktwahrscheinlichkeit mehreren Massen entspricht, wie wählt man eine geschachtelte Darstellung? | [Inverse BetP](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) |
| [Jøsang 2016 · Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1) | Wie bestimmen Glaube, nicht zugewiesene Masse und Basisrate gemeinsam die erwartete Wahrscheinlichkeit? | [Basisrate ändern](deep.md#opinion); allgemeine Opinionsoperatoren im Originaltext nachlesen |
| [Denœux · Decision-Making with Belief Functions](https://arxiv.org/abs/1808.05322) | Welche Kriterien liefern eine eindeutige Handlung, und welche schließen nur unterlegene Handlungen aus? | [Regenschirmkosten ändern](decisions.md) |
| [Denœux · Belief Functions Induced by Random Fuzzy Sets](https://arxiv.org/abs/2004.11638v2) | Wie lassen sich Zufälligkeit und Begriffsgrenzen innerhalb desselben Modells unterscheiden? | [Zuerst Maximum oder zuerst Mittelwert](possibility.md#random-fuzzy) |
| [Denœux, BELIEF 2026 · Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3) | Wie verändert die Höhe des Produktschnitts die Chance, dass ein Paar von Fokalelementen gezogen wird? | [Höhe des Schnitts berechnen](possibility.md#random-fuzzy); die drei Stichprobenverfahren im Originaltext nachlesen |

## Station 3: Konflikt, Abhängigkeit und Berechnung

| Quelle | Frage beim genauen Lesen | Praktischer Vergleich |
| --- | --- | --- |
| [Zadeh · A Simple View of the Dempster-Shafer Theory, Nachdruck](https://doi.org/10.1142/9789814261302_0033) | Warum kann ein Kandidat, den beide Seiten kaum stützen, die gesamte bedingte Masse erhalten? | [Ein kompatibler Term von einem Zehntausendstel](combination.md) |
| [Yager 1987 · New Combination Rules](https://doi.org/10.1016/0020-0255%2887%2990007-7) | Wenn der Konflikt auf die Gesamtmenge geht, wie wirkt die Rahmengröße auf die Antwort? | [Einen dritten Kandidaten einführen](conflict.md) |
| [Dubois und Prade 1988 · Representation and Combination of Uncertainty](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) | Wie lässt man kompatible Paare Schnitte bilden und konfliktbehaftete Paare eine lokale Vereinigung behalten? | [Vergleichen, wohin der Konflikt geht](conflict.md) |
| [Kennes und Smets · Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122) | Wie vermeidet die Akkumulation entlang eines Binärbits eine explizite Transformationsmatrix? | [Multiplikation und Inversion](transforms.md) |
| [Smets 2002 · The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X) | Warum multipliziert die Konjunktion Summen über Obermengen und die Disjunktion Summen über Teilmengen? | [Die siebte Spalte der zwei Matrizen in Tabelle 10 der Autorenfassung nachrechnen](transforms.md#smets-table) und dann die [Matrixdiagonalisierung](../matrix.md) ansehen |
| [Jousselme, Grenier und Bossé 2001 · A New Distance](https://doi.org/10.1016/S1566-2535%2801%2900026-4) | Wie können sich schneidende verschiedene Fokalelemente näher liegen als disjunkte? | [Schnitt-über-Vereinigung-Verhältnis und Abstand vergleichen](conflict.md#redistribution) |
| [Smarandache und Dezert · Proportional Conflict Redistribution](https://arxiv.org/abs/cs/0408064) | Um den paarweisen Konflikt an beide Seiten zurückzugeben, welche Produkte müssen in der Berechnung erhalten bleiben? | [PCR5](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule) |
| [Martin und Osswald · Generalization of the PCR Rule](https://arxiv.org/abs/0806.1797) | Bei Konflikten aus mehreren Quellen: Wie viel entfällt auf jede Quelle? | [PCR6 mit mehreren Quellen in einem Aufruf](conflict.md#redistribution) |
| [Liu 2006 · Analyzing the Degree of Conflict](https://doi.org/10.1016/j.artint.2006.05.002) | Welche Fälle werden verwechselt, wenn man nur die Masse der leeren Menge betrachtet? | [Zwei identische Berichte](conflict.md) |
| [Smets 2007 · Analyzing the Combination of Conflicting Belief Functions](https://doi.org/10.1016/j.inffus.2006.04.003) | Welche Modellannahmen lohnt es sich nach beobachtetem Konflikt erneut zu prüfen? | [Die Quellen überprüfen](lab.md) |
| [Denœux 2008 · Non-distinct Bodies of Evidence](https://doi.org/10.1016/j.artint.2007.05.008) | Welche Zerlegung erlaubt es, dass überlappende Information nur einmal wirkt? | [Mehrfaktorzerlegung und vorsichtige Konjunktion](decomposition.md) |
| [Cheng und Deng · Fourier Transform of Basic Probability Assignment](https://doi.org/10.1016/j.ins.2025.122818) | Wie viele Phasenbeiträge von Atomen enthält ein Frequenzpunkt? | [Komplexe Frequenzpunkte und Inversion](spectral.md#fourier) |
| [Cheng und Deng · Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30) | Warum können negative Spektralwerte aus nichtnegativen Massen stammen? | [Eine vierzeilige Vorzeichentabelle von Hand ausfüllen](spectral.md) |
| [Landes und Destercke 2025 · On the Value of Varied Evidence for Imprecise Probabilities](https://proceedings.mlr.press/v290/landes25a.html) | Wann ergeben eine erhöhte Stützung einer Hypothese und ein verkleinertes Wahrscheinlichkeitsintervall unterschiedliche Bewertungen? | [Ein unabhängiges Radar mit einem weitergeleiteten Bericht vergleichen](lab.md); die Gegenbeispiele zu den beiden Aussagen im Originaltext nachlesen |
| [Pichon, Landes und Destercke, BELIEF 2026 · The Variety of Evidence Thesis Holds in Evidence Theory](https://doi.org/10.1007/978-3-032-41960-6_33) | Wie wird eine teilweise zuverlässige Quelle dargestellt, wenn man zum Evidenzmodell übergeht? Welche Annahme ändert die Schlussfolgerung? | Zusammen mit dem vorigen Eintrag lesen; berechnen Sie zuerst die [Zuverlässigkeitsdiskontierung](conflict.md) |
| [Dezert und Smarandache · An Introduction to DSmT](https://arxiv.org/abs/0903.0279) | Wenn die ursprünglichen Aussagen Überschneidungen zulassen, welche Schnitte können noch nichtleer sein? Welche schließen die Nebenbedingungen aus? | [Wrapper-Zustände zum Vergleich aufzählen](conflict.md#overlap); die Konstruktion der Hyper-Potenzmenge im Originaltext nachlesen |
| [Shenoy und Shafer · Axioms for Probability and Belief-Function Propagation, Anthologie-Ausgabe](https://doi.org/10.1007/978-3-540-44792-4_20) | Welche Distributivitätseigenschaften muss eine lokale Berechnung erfüllen? | [Variablenelimination](networks.md) |
| [Sangalli, Krak und de Campos 2025 · Conservative Inference in Credal Chains](https://proceedings.mlr.press/v290/sangalli25a.html) | Wie viel breiter ist das durch Bel- und Pl-Propagation erhaltene konservative Intervall als die durch direkte Enumeration des Netzes erhaltenen kompatiblen Wahrscheinlichkeiten? | [Dreivariablenkette](networks.md); Näherungsalgorithmen für Credal-Netze im Originaltext nachlesen |

## Station 4: Mehrattribute Beurteilung und erweiterte Darstellungen {#rule-papers}

| Quelle | Frage beim genauen Lesen | Praktischer Vergleich |
| --- | --- | --- |
| [Yang et al. 2006 · RIMER](https://doi.org/10.1109/TSMCA.2005.851270) | Was bestimmt den Aktivierungsgrad einer Regel, und was bestimmt ihre Konklusion? | [Abgleich, Aktivierung und Synthese in einer Belief-Rule-Base](reasoning.md#brb) |
| [Yang et al. 2007 · Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606) | Wie schätzt man aus Trainingsstichproben Regelgewichte, Attributgewichte und Konklusionsgrade? | [Die Konklusion aus Auftragsbewertungen zurückschließen](reasoning.md#training) |
| [Zhou et al. 2010 · A Sequential Learning Algorithm for Online Constructing Belief-Rule-Based Systems](https://doi.org/10.1016/j.eswa.2009.07.067) | Wenn eine neue Stichprobe eintrifft, sollte man eine Regel hinzufügen oder eine bestehende anpassen? | [Die Auswirkung, eine Regel doppelt hinzuzufügen](reasoning.md#online) |
| [Chang et al. 2013 · Structure Learning for Belief Rule Base Expert System](https://doi.org/10.1016/j.knosys.2012.10.016) | Welche Antezedenzien und Regeln sollten beibehalten werden? | [Das Gewicht eines Attributs auf null setzen](reasoning.md#activation); die Struktursuche im Originaltext nachlesen |
| [Liu et al. 2013 · A Novel Belief Rule Base Representation](https://doi.org/10.1016/j.knosys.2013.08.019) | Wie kann eine einzelne Regel die Unsicherheit der Eingabe selbst bewahren? | [Antezedenzien von klassischem BRB und EBRB](reasoning.md#extended) |
| [Yang und Xu 2013 · Evidential Reasoning Rule for Evidence Combination](https://doi.org/10.1016/j.artint.2013.09.003) | In welchen Term gehen Wichtigkeit und Zuverlässigkeit jeweils ein? | [Den Zweiquellen-Sonderfall von Hand rechnen](reasoning.md) |
| [Deng · Generalized Evidence Theory](https://doi.org/10.1007/s10489-015-0661-2) | Wie drückt man aus, dass eine Antwort außerhalb des Rahmens noch möglich ist? | [Zwei Herkünfte derselben Tabelle](conflict.md#open-world); die verallgemeinerte Kombination im Originaltext nachlesen |
| [Xiao · Generalization of Dempster–Shafer Theory](https://doi.org/10.1007/s10489-019-01617-y) | Wie sind Betrag, Phase und Konflikt definiert, wenn man zu komplexen Massen übergeht? | [Die Reihenfolge von Summation und Betragsbildung vergleichen](conflict.md#complex); die komplexe Kombination im Originaltext nachlesen |
| [Deng · D Numbers Theory](https://arxiv.org/abs/1405.3175v1) | Wenn nur achtzig Prozent der Stützung zugewiesen sind, welche Information löscht die Normalisierung? | [Die Integraldarstellung von Gleichung (17) nachrechnen](conflict.md#d-numbers) |
| [Deng 2022 · Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542) | Welche Seite bestimmt die Reihenfolge, die der Schnitt behält? | [Linke und rechte Eingabe vertauschen](graphset.md) |
| [Wang, Li und Deng 2024 · A New Orthogonal Sum](https://doi.org/10.1016/j.fss.2024.109034) | Wie erzeugt ein Reihenfolgekonflikt mehrere mögliche Ergebnisse? | [Zwei umgekehrte Ranglisten](ranking.md) |
| [Cheng et al. 2026 · Adjacency Matrix Encoding for Random Permutation Sets](https://doi.org/10.1016/j.cja.2026.104569) | Wie gewinnt man aus wiederholten Bewertungen eine Rangliste und verteilt dann Masse auf die Kandidaten? | [Adjazenzkodierung und Rangliste](ranking.md) |
| [Zhan, Li und Deng 2024 · Random Graph Set, Preprint v2](https://arxiv.org/abs/2402.13058v2) | Welche Eigenschaften gehören zu allgemeinen Musteroperationen, und welche hängen vom gewählten Graphenoperator ab? | [Direkte Kanten und Projektion](graphset.md) sowie [nicht beobachtete Kanten](graphset.md#partial-graphs) |

## Station 5: Informationsgehalt und strukturelle Zählung

| Quelle | Frage beim genauen Lesen | Praktischer Vergleich |
| --- | --- | --- |
| [Shannon 1948 · A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) | Sind die Werte einer Zufallsvariablen Atome, Fokalelemente oder interne Zustände? | [Die beiden Stichprobenprobleme vergleichen](information.md) |
| [Dubois und Prade 1987 · Measures of Information](https://doi.org/10.1016/0165-0114%2887%2990088-1) | Warum kann die mittlere logarithmische Kardinalität die Nichtspezifität quantifizieren? | [Gewichtetes Hartley-Maß](../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity) |
| [Deng 2016 · Deng Entropy](https://doi.org/10.1016/j.chaos.2016.07.014) | Warum entspricht ein Fokalelement der Größe zwei drei nichtleeren internen Zuständen? | [Das Maximum zweier Atome bestimmen](information.md) |
| [Chen und Deng · Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975) | Wie wächst die Zahl der internen Zustände, wenn geordnete Ereignisse mitgezählt werden? | [Permutationsentropie](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) |
| [Deng und Deng · Maximum Entropy of Random Permutation Set](https://doi.org/10.1007/s00500-022-07351-x) | Warum erhalten Ereignisse unterschiedlicher Länge unter der optimalen Verteilung unterschiedliche Massen? | Vergleichen Sie [Gleichung (19) des Preprints](https://arxiv.org/abs/2203.11941v1) mit der [Maximum-Entropie-Verteilung](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution) und versuchen Sie, [die Reihenfolge zu entfernen](information.md#forget-order) |
| [Zhan et al. 2024 · Generalized Information Entropy and Generalized Information Dimension](https://doi.org/10.1016/j.chaos.2024.114976) | Wenn man die Erzeugungsregel interner Ereignisse ändert, welche Größe ändert sich? | [Zustandszahl und Entropieobergrenze herleiten](information.md#maximum); die Informationsdimension im Originaltext nachlesen |
| [Zhan, He und Deng 2026 · Ternary Coding of Maximum Deng Entropy](https://doi.org/10.1016/j.fss.2026.109913) | Wie entsprechen zwei Ebenen der Teilmengenwahl drei Kodierungszuständen? | [Zwei Wahrheitstabellen](patterns.md#truth) |

## Station 6: Von den nächsten Nachbarn zu neuronalen Netzen

| Quelle | Frage beim genauen Lesen | Praktischer Vergleich |
| --- | --- | --- |
| [Denœux 1995 · A k-Nearest Neighbor Classification Rule](https://doi.org/10.1109/21.376493) | Je weiter ein Nachbar mit bekanntem Label entfernt ist, welcher Teil der Masse steigt? | [Den Abfragepunkt verschieben](learning.md#knn) |
| [Denœux 2000 · A Neural Network Classifier](https://doi.org/10.1109/3468.833094) | Was steuern Prototypenposition, Zuverlässigkeit und Zugehörigkeitsgrad jeweils? | [Prototypen-Masseschicht](../../api/enn.md#dstz.enn.prototype_masses) |
| [Denœux und Masson 2004 · EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) | Wie kann man eine Mengenpartition lernen, wenn nur Abstände zwischen Objekten vorliegen? | Originaltext lesen und mit den Eingabeanforderungen von ECM vergleichen |
| [Masson und Denœux 2008 · ECM](https://doi.org/10.1016/j.patcog.2007.08.014) | Wie konkurrieren die Kosten zusammengesetzter Cluster und von Ausreißern? | [Mittelpunkt-Stichprobe](learning.md) |
| [Sensoy et al. 2018 · Evidential Deep Learning](https://arxiv.org/abs/1806.01768v3) | Kann derselbe prädiktive Mittelwert aus unterschiedlicher Gesamtkonzentration stammen? | [Klassifikationsverlust](deep.md) |
| [Amini et al. 2020 · Deep Evidential Regression](https://arxiv.org/abs/1910.02600) | Bestimmt die prädiktive Dichte die beiden Varianzen eindeutig? | [Student-t-Verteilung festhalten](deep.md) |
| [Tong, Xu und Denœux 2021 · An Evidential Classifier](https://arxiv.org/abs/2103.13549) | Wie werden neuronale Merkmale an die Prototypenschicht übergeben, und was nimmt die Entscheidungsschicht auf? | [Dimensionen der Prototypenausgabe](learning.md) |
| [Han et al. 2021 · Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051) | Wie vereinfacht das Verhältnis von Einzelklassenmasse zu Gesamtmengenmasse die Kombination? | [Sechs-Sichten-Training](../learning.md) und [Datenaufteilung](../../development/validation.md) |
| [Denœux 2021 · NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) | Wie lernt man aus paarweisen Beziehungen der Trainingsobjekte eine Abbildung auf neue Objekte? | Originaltext lesen und mit [Clustering](learning.md) vergleichen |
| [Denœux 2022 · Regression Based on Random Fuzzy Numbers](https://doi.org/10.1007/978-3-031-17801-6_6) | Wie beschreibt eine zufällige Fuzzy-Zahl zugleich Mittellage und Unschärfe? | Originaltext lesen und mit dem [Normal-Invers-Gamma-Modell](deep.md) vergleichen |
| [Shen et al. 2024 · Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160) | Wenn die Datenmenge wächst, verhält sich der als Unsicherheit zweiter Ordnung verwendete Wert wie erwartet? | [Gleicher Mittelwert, unterschiedliche Konzentration](deep.md) |
| [Juergens et al. 2024 · Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html) | Sind die Lösungen verschiedener Verluste zweiter Ordnung eindeutig bestimmt? | Originaltext lesen und mit der [prädiktiven Varianzzerlegung](deep.md) vergleichen |
| [Zhou et al., BELIEF 2026 · Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9) | Wenn die Klassifikationskanäle sich gegenseitig ausschließen, wie gibt das Netz dann überlappende Fokalelemente aus? | [Zusammengesetzte Fokalelemente in der Dreiklassenklassifikation](deep.md#power-set); das Training des Power-Set Network im Originaltext nachlesen |

## Kurse, Tagungsbände und Software {#resources}

Die Belief Functions and Applications Society (BFAS) hat die Folien aller 11 Vorträge der BFTA 2025 School in Granada veröffentlicht. Wählen Sie unten eine Vorlesung und laden Sie das PDF im [Programm](https://www.bfasociety.org/BFTA2025/index.html#programme) herunter. Die Übungen in der Tabelle verwenden DSTZ; probieren Sie sie zuerst aus und vergleichen Sie dann mit den Definitionen in den Folien.

| Was Sie weiterverfolgen möchten | Passende Vorlesung | Übung zum Mitbringen |
| --- | --- | --- |
| Von einer Evidenz zu mehreren Evidenzen | Vorlesung 1: Grundlagen; Vorlesung 2: Inkonsistenz; Vorlesung 3: Kombination | Warum ist der Abstand [identischer Berichte](conflict.md) null, während ihr Konjunktionskonflikt 0,5 beträgt? |
| Wie lässt sich die vollständige Aufzählung vermeiden | Vorlesung 4: Graphische Modelle; Vorlesung 10: Approximation | In der [Dreivariablenkette](networks.md): Welcher Schritt lässt sich exakt eliminieren? Warum kann [Stichproben bei hohem Konflikt](sampling.md) alle kompatiblen Paare verfehlen? |
| Die statistische Bedeutung von Ober- und Untergrenzen | Vorlesung 5: Statistische Inferenz; Vorlesung 6: Unpräzise Wahrscheinlichkeiten | Zeigen Sie mit den [zwei Konditionierungen](conditioning.md), wie eine neue Nachricht die Anteile der Stichprobe verändert |
| Wenn die Beschreibung selbst unscharf ist | Vorlesung 7: Zufallsmengen und zufällige Fuzzy-Mengen; Vorlesung 9: Verallgemeinerte Evidenztheorie | [Maximum und Mittelwert vertauschen](possibility.md#random-fuzzy) und die verlorene gemeinsame Information aufschreiben |
| Training und Wahl der Handlung | Vorlesung 8: Entscheidungsfindung; Vorlesung 11: Evidentielles maschinelles Lernen | [Klassenwahrscheinlichkeiten festsetzen](deep.md#view-conflict), dann die Kombinationsregel und die Schwelle für die manuelle Prüfung ändern |

**Neue Paper verfolgen.** Der Zugang zu den Tagungsbänden führt über die [bisherigen BFAS-Konferenzen](https://www.bfasociety.org/#conferences). Der [BELIEF-2026-Band](https://doi.org/10.1007/978-3-032-41960-6) aus Nanjing enthält 39 Beiträge. Drei Einträge in der obigen Tabelle sind nach der Konferenzausgabe gekennzeichnet; die Kapitel gingen im Oktober 2026 online, das Copyrightjahr des Bandes ist 2027. Beim vergleichenden Lesen mit der [Unpräzise-Wahrscheinlichkeiten-Konferenz ISIPTA 2025](https://proceedings.mlr.press/v290/) prüfen Sie zuerst die Definitionen von „Quellenunabhängigkeit“ und „Zuverlässigkeit“ auf beiden Seiten.

**Dieselbe Zahl zweimal berechnen.** Das [Softwareverzeichnis der Gesellschaft](https://www.bfasociety.org/#software) enthält Werkzeuge wie TBM, iBelief, pyds und evclust. Nehmen Sie die beiden Rohbotschaften aus dem [Gesamtexperiment](lab.md): Berechnen Sie zuerst in DSTZ die Masse der leeren Menge $K=0.18$ und suchen Sie dann im [pyds-Quelltext](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py) nach `conflict`. Diese Funktion liefert das Konfliktgewicht $w=-\ln(1-K)$, hier etwa 0.19845. Mit $1-\exp(-w)$ lässt sich die Masse der leeren Menge zurückgewinnen. Wenn Sie selbst experimentieren möchten, wählen Sie ein Problem aus den [Datensätzen der Gesellschaft](https://www.bfasociety.org/#datasets) oder verwenden Sie die Datenaufteilung aus dem [Sechs-Sichten-Experiment](../learning.md) weiter.

## Das Tutorium mit einem Paper erweitern {#extend}

Vergleichen Sie beim Lesen eines neuen Papers zuerst dessen Forschungsfrage mit den vorhandenen [Zweigexperimenten](index.md#branches). Schreibt man etwa AB und BA beide als Mengen, so sind die beiden Aufzeichnungen völlig identisch. Um zu untersuchen, wie die Reihenfolge die Stützung verändert, können Sie von diesem Paar ausgehen und die [Stützung für identische Mitglieder und für Reihenfolgekompatibilität](ranking.md) getrennt berechnen. Stammt der Unterschied zwischen den beiden Stützungen aus der Reihenfolge, sollten Sie im Experiment die ursprünglichen Permutationen erhalten.

Beginnen Sie mit einer Eingabe, die sich von Hand rechnen lässt. Geben Sie Rahmen, Metriken, Formelstellen, Version und die zu prüfende Ausgabe der Originalarbeit klar an. Stellen Sie für dieselbe Eingabe eine Vergleichsmethode gegenüber und ändern Sie dann eine Bedingung, sodass beide Methoden zu unterschiedlichen Antworten kommen. Bei nur zwei sich ausschließenden Atomen ist etwa die lokale Vereinigung womöglich genau die Gesamtmenge. Erst mit einem dritten Atom lässt sich der Unterschied zwischen Yager und Dubois–Prade zuverlässig überprüfen.

Vorhandene Implementierungen finden Sie über die [Funktionsübersicht](../functions/index.md) bis hin zur [API und zum Quelltext](../../api/index.md). Bei bibliotheksübergreifender Validierung prüfen Sie zuerst die [Unterschiede bei Eingabe und Normalisierung](../coverage.md). Für noch umzusetzende Methoden können Sie im [Einstieg zur Papierreproduktion](../paper.md) Originalarbeit und erwartete Ergebnisse angeben; vorgeschlagene Patches müssen dennoch die [Prüfung gegen den Originaltext und die numerische Verifikation](../../development/paper.md) bestehen.

## Literaturverzeichnis (References) {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. A. P. Dempster (1968). [A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 30(2), 205–232.
3. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
4. Ronald Fagin, Joseph Y. Halpern (1990). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1119, 2013.
5. Peter Walley (1996). [Inferences from Multinomial Data: Learning About a Bag of Marbles](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 58(1), 3–34.
6. Ryan Martin, Chuanhai Liu (2012). [Inferential models: A framework for prior-free posterior probabilistic inference](https://arxiv.org/abs/1206.4091). *arXiv*, 1206.4091.
7. Ryan Martin (2025). [Decision-theoretic properties of possibilistic inferential models](https://proceedings.mlr.press/v290/martin25a.html). *Proceedings of Machine Learning Research*, 290, 183–195.
8. Fabio Cuzzolin (2021). [The geometry of belief functions](https://doi.org/10.1007/978-3-030-63153-6_7). *The Geometry of Uncertainty*, 323–349.
9. Philippe Smets (2005). [Belief functions on real numbers](https://doi.org/10.1016/j.ijar.2005.04.001). *International Journal of Approximate Reasoning*, 40(3), 181–223.
10. L. A. Zadeh (1978). [Fuzzy sets as a basis for a theory of possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5). *Fuzzy Sets and Systems*, 1(1), 3–28.
11. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
12. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
13. Barry R. Cobb, Prakash P. Shenoy (2006). [On the plausibility transformation method for translating belief function models to probability models](https://doi.org/10.1016/j.ijar.2005.06.008). *International Journal of Approximate Reasoning*, 41(3), 314–330.
14. Didier Dubois, Henri Prade, Philippe Smets (2008). [A definition of subjective possibility](https://doi.org/10.1016/j.ijar.2007.01.005). *International Journal of Approximate Reasoning*, 48(2), 352–364.
15. Audun Jøsang (2016). [Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1). *Springer*.
16. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
17. Thierry Denœux (2020). [Belief functions induced by random fuzzy sets: A general framework for representing uncertain and fuzzy evidence](https://arxiv.org/abs/2004.11638v2). *arXiv*, 2004.11638v2.
18. Thierry Denœux (2026). [Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3). *BELIEF 2026*, 21–28.
19. Lotfi A. Zadeh (1996). [A Simple View of the Dempster-Shafer Theory of Evidence and its Implication for the Rule of Combination](https://doi.org/10.1142/9789814261302_0033). *Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems*, 674–679.
20. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
21. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
22. Robert Kennes, Philippe Smets (1990). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1122, 2013.
23. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
24. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
25. Florentin Smarandache, Jean Dezert (2004). [Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064). *arXiv*, cs/0408064.
26. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
27. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
28. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
29. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
30. Ruolan Cheng, Yong Deng (2026). [Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818). *Information Sciences*, 728, 122818.
31. Ruolan Cheng, Yong Deng (2026). [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30). *BELIEF 2026*, 291–299.
32. Jürgen Landes, Sébastien Destercke (2025). [On the value of varied evidence for imprecise probabilities](https://proceedings.mlr.press/v290/landes25a.html). *Proceedings of Machine Learning Research*, 290, 169–182.
33. Frédéric Pichon, Jürgen Landes, Sébastien Destercke (2026). [The Variety of Evidence Thesis Holds in Evidence Theory](https://doi.org/10.1007/978-3-032-41960-6_33). *BELIEF 2026*, 319–327.
34. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
35. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
36. Marco Sangalli, Thomas Krak, Cassio de Campos (2025). [Towards conservative inference in credal networks using belief functions: the case of credal chains](https://proceedings.mlr.press/v290/sangalli25a.html). *Proceedings of Machine Learning Research*, 290, 231–241.
37. Jian-Bo Yang et al. (2006). [Belief rule-base inference methodology using the evidential reasoning approach—RIMER](https://doi.org/10.1109/TSMCA.2005.851270). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 36(2), 266–285.
38. Jian-Bo Yang et al. (2007). [Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 37(4), 569–585.
39. Zhi-Jie Zhou et al. (2010). [A sequential learning algorithm for online constructing belief-rule-based systems](https://doi.org/10.1016/j.eswa.2009.07.067). *Expert Systems with Applications*, 37(2), 1790–1799.
40. Leilei Chang et al. (2013). [Structure learning for belief rule base expert system: A comparative study](https://doi.org/10.1016/j.knosys.2012.10.016). *Knowledge-Based Systems*, 39, 159–172.
41. Jun Liu et al. (2013). [A novel belief rule base representation, generation and its inference methodology](https://doi.org/10.1016/j.knosys.2013.08.019). *Knowledge-Based Systems*, 53, 129–141.
42. Jian-Bo Yang, Dong-Ling Xu (2013). [Evidential reasoning rule for evidence combination](https://doi.org/10.1016/j.artint.2013.09.003). *Artificial Intelligence*, 205, 1–29.
43. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
44. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
45. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).
46. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
47. Ruolan Cheng et al. (2026). [Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569). *Chinese Journal of Aeronautics*, 104569.
48. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.
49. C. E. Shannon (1948). [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal*, 27(3), 379–423.
50. Didier Dubois, Henri Prade (1987). [Properties of measures of information in evidence and possibility theories](https://doi.org/10.1016/0165-0114%2887%2990088-1). *Fuzzy Sets and Systems*, 24(2), 161–182.
51. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
52. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
53. Jixiang Deng, Yong Deng (2022). [Maximum entropy of random permutation set](https://doi.org/10.1007/s00500-022-07351-x). *Soft Computing*, 26(21), 11265–11275. [arXiv:2203.11941v1](https://arxiv.org/abs/2203.11941v1).
54. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
55. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
56. T. Denœux (1995). [A k-nearest neighbor classification rule based on Dempster-Shafer theory](https://doi.org/10.1109/21.376493). *IEEE Transactions on Systems, Man, and Cybernetics*, 25(5), 804–813.
57. T. Denœux (2000). [A neural network classifier based on Dempster-Shafer theory](https://doi.org/10.1109/3468.833094). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 30(2), 131–150.
58. T. Denœux, M.-H. Masson (2004). [EVCLUS: Evidential Clustering of Proximity Data](https://doi.org/10.1109/TSMCB.2002.806496). *IEEE Transactions on Systems, Man and Cybernetics, Part B (Cybernetics)*, 34(1), 95–109.
59. Marie-Hélène Masson, T. Denœux (2008). [ECM: An evidential version of the fuzzy c-means algorithm](https://doi.org/10.1016/j.patcog.2007.08.014). *Pattern Recognition*, 41(4), 1384–1397.
60. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
61. Alexander Amini et al. (2020). [Deep Evidential Regression](https://arxiv.org/abs/1910.02600v2). *arXiv*, 1910.02600v2.
62. Zheng Tong, Philippe Xu, Thierry Denœux (2021). [An evidential classifier based on Dempster-Shafer theory and deep learning](https://arxiv.org/abs/2103.13549). *arXiv*, 2103.13549.
63. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
64. Thierry Denœux (2021). [NN-EVCLUS: Neural network-based evidential clustering](https://doi.org/10.1016/j.ins.2021.05.011). *Information Sciences*, 572, 297–330.
65. Thierry Denœux (2022). [An Evidential Neural Network Model for Regression Based on Random Fuzzy Numbers](https://doi.org/10.1007/978-3-031-17801-6_6). *BELIEF 2022*, 57–66.
66. Maohao Shen et al. (2024). [Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160). *arXiv*, 2402.06160.
67. Mira Juergens et al. (2024). [Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html). *Proceedings of Machine Learning Research*, 235, 22624–22642.
68. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
69. Thierry Denœux, Anne-Laure Jousselme, Zhi-Gang Su (eds.) (2027). [Belief Functions: Theory and Applications](https://doi.org/10.1007/978-3-032-41960-6). *BELIEF 2026*, Springer.
70. ISIPTA (2025). [Proceedings of the Fourteenth International Symposium on Imprecise Probabilities: Theories and Applications](https://proceedings.mlr.press/v290/). *Proceedings of Machine Learning Research*, 290.
71. Deng, Y. (2014). [D numbers theory: a generalization of Dempster-Shafer evidence theory](https://arxiv.org/abs/1405.3175v1). *arXiv*, 1405.3175v1.

[Lernpfad](index.md) · [Forschungslinien](traditions.md) · [Kapitel-für-Kapitel-Leitfaden zur Anthologie](classics.md)
