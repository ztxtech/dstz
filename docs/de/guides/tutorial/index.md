---
title: Evidenztheorie zum Anfassen · Dempster–Shafer-Theorie und Python-Praxis
description: Beginnen Sie mit zwei Regenvorhersagen mit gleicher Wahrscheinlichkeit, berechnen Sie von Hand Glaubensfunktionen, kombinieren Sie widersprüchliche Evidenz und setzen Sie mit Python die Multi-View-Fusion um. Der Kurs bietet Rechenbeispiele, Übungen und Paper-Leitfäden.
image: assets/two-stations.png
---

# Evidenztheorie zum Anfassen

Zwei Wetterstationen sagen für morgen beide eine Regenwahrscheinlichkeit von 50% voraus. Unterscheiden sie sich gleich gut zwischen Regen und Trockenheit? Vergleiche zunächst die beiden Aufzeichnungen, aus denen die Vorhersagen entstanden sind. In der Tabelle summiert sich jede Zeile zu 1, und jede Spalte gibt die Stützung an, die dem entsprechenden Urteil zugeteilt wurde; diese Stützung heißt **Masse**.

| Wetterstation | Stützt eindeutig Regen | Stützt eindeutig kein Regen | Sagt nur, dass beides möglich ist |
| --- | ---: | ---: | ---: |
| A | 0.5 | 0.5 | 0 |
| B | 0 | 0 | 1 |

Beide Stationen verteilen die Masse der letzten Spalte gleichmäßig auf Regen und kein Regen. Station A erhält $0.5+0/2=0.5$, Station B erhält $0+1/2=0.5$. Wenn nur eine weitere Beobachtung ergänzt werden darf, welche Station besitzt noch Masse, die nicht auf eine bestimmte Wetterlage entfallen ist?

[![Beide Stationen melden eine Wahrscheinlichkeit von 0.5. Die verträglichen Regenwahrscheinlichkeiten betragen bei A 0.5 und bei B 0 bis 1.](../../assets/two-stations.png){ .lesson-figure }](../../assets/two-stations.png)

Teilt man die letzte Spalte ganz auf kein Regen zu, erhält man die untere Schranke der Regenwahrscheinlichkeit; teilt man sie ganz auf Regen zu, die obere Schranke. Die Strecke unter den Farbschichten in der Abbildung zeigt den Bereich zwischen diesen beiden Schranken. Bei Station A fallen die beiden Endpunkte zusammen, bei Station B deckt das Intervall alle Werte von 0 bis 1 ab.

Der Unterschied zwischen den beiden 50% liegt nicht in der letzten Zahl, sondern in der Aufzeichnung, die sie erzeugt hat. Die Aufzeichnung von Station A führt „Regen“ und „Trockenheit“ getrennt auf, die von Station B nur „eines von beiden“. Die Punktwahrscheinlichkeit bewahrt das Ergebnis jener einen Gleichverteilung, verliert aber, bis zu welcher Ebene die Aufzeichnung unterscheiden kann, also die Auflösung dieser Evidenz. Sobald die Auflösung zu einer einzigen Zahl verdichtet ist, sind mehrere Fragen nicht mehr zu beantworten: Bei gleichen 50%, welcher Bericht ist zuverlässiger (Einheiten 5 und 8); stimmen zwei Aufzeichnungen wirklich überein, weil sie sich gegenseitig bestätigen, oder wurden sie nur zufällig auf dieselbe Zahl verteilt (Einheiten 7 und 12); wie viel der zusammengefassten Schlussfolgerung stammt aus Beobachtungen und wie viel nur daher, dass „einige Möglichkeiten ausgeschlossen wurden“ (Einheit 4); und reicht diese letzte Zahl, um die Reihenfolge der Handlungen festzulegen, oder müssen beide Endpunkte erhalten bleiben (Einheit 6). Alle diese Antworten stehen in der Struktur der Aufzeichnung und gehen nach der Gleichverteilung verloren.

Die Masse auf Kandidatenmengen zu verlagern heißt, die Auflösung wieder in der Aufzeichnung zu speichern: Jede Kandidatenmenge erhält ihre eigene Stützung, und die letzte Zahl wird zur Summe dieser Stützungen nach gleichmäßiger Verteilung auf die Mitglieder der Menge. Der Preis ist, dass aus einer Zeile von Zahlen eine Tabelle von Teilmengen wird, die Stützungen zweier Quellen sich nicht direkt addieren lassen und dasselbe Fokalelement gleichzeitig in die Schranken mehrerer Abfragen eingeht (zum Beispiel zählt $\{雨,晴\}$ sowohl zu $\operatorname{Bel}(\Omega)$ als auch zu $\operatorname{Pl}(\{雨\})$); daher erfüllt Bel keine Additivität und muss stets zusammen mit Pl gelesen werden. Die folgenden Einheiten behandeln der Reihe nach die Probleme, die dieser Preis mit sich bringt.

Mit einer Teilmengentabelle besteht die erste Aufgabe darin, abzulesen, wie viel Stützung eine Menge erhält: Die Summe der Massen der darin enthaltenen Mengen ergibt die untere Schranke, die Summe der sich mit ihr schneidenden Mengen die obere Schranke, wobei für jede Schranke die Teilmengentabelle einmal durchlaufen werden muss: Bel durchläuft die Teilmengen von A, Pl die A schneidenden Fokalelemente (Einheit 1). Sind die Summen einmal gelesen, lassen sich die einzelnen Terme nicht mehr trennen; um die Schranken wieder in Massen umzuwandeln, braucht man eine Inversion (Einheit 2). Die Schranken gelten nur für die aktuelle Aufzeichnung; nachdem ein Ereignis eingetreten ist, kombiniert die Konditionierung diese Nachricht noch einmal mit der ursprünglichen Evidenz und berechnet die ganze Tabelle neu (Einheit 3).

Eine einzelne Evidenz liefert nur Schranken; zwei Quellen müssen zusammen verwendet werden: Die Kombination fasst die Massen beider Seiten nach Schnittmengen zusammen, der unverträgliche Teil wird durch Normalisierung in den Nenner gedrückt (Einheit 4). Der in den Nenner gedrückte Teil darf nicht einfach verschwinden, und wiederholte Quellen dürfen nicht zweimal gezählt werden; wohin die Konfliktmasse gehört, wie Zuverlässigkeit und Masse der leeren Menge in der offenen Welt zu behandeln sind, muss gesondert erklärt werden (Einheit 5). Die Schranken können auch keine Reihenfolge der Handlungen festlegen; dazu muss man zu einer vergleichbaren Wahrscheinlichkeit verdichten, was die Entscheidungskriterien leisten (Einheit 6).

Bis hierher werden die Massen von Menschen oder Regeln vorgegeben. Sind jedoch nur Plausibilitäten, Expertenregeln, Stichproben oder Netzausgaben vorhanden, wird die Erzeugung der Massen selbst zum Problem: Konsonanz und Möglichkeit, mehrattributive Regelbasen, Tabellen multivariater Beziehungen, nächste Nachbarn und Prototypen sowie evidenzbasiertes Deep Learning liefern jeweils eine Konstruktionsweise (Einheiten 7 bis 11); danach müssen Konflikt und Unschärfe getrennt gemessen werden (Einheit 12).

Die Menge als Träger enthält weder Reihenfolge noch Struktur; Fokalelemente müssen zu Permutationsmengen und Graphmengen erweitert werden (Einheit 13); nach der Kombination lassen sich die einzelnen Faktoren nicht mehr zurückgewinnen, die Parameter selbst sind unsicher, und die Ablesungen sind mit dem Zustand über Hinweisbeziehungen gekoppelt (Einheiten 14 bis 16). Die Zahl der Fokalelemente wächst exponentiell mit der Anzahl der Atome, die exakte Kombination lässt sich nicht mehr berechnen, hierarchische Annahmen und Stichproben übernehmen (Einheiten 17 und 18). Werden Fokalelemente als Intervalle gewählt, geht die Paarbildung vom Endlichen ins Überabzählbare über (Einheit 19); im endlichen Fall wächst die Zahl der paarweisen Schnittbildungen ohnehin quadratisch mit der Zahl der Fokalelemente, und verschiebt man die Konjunktion auf die Seite der Commonality-Funktion, lässt sie sich in gliedweise Multiplikation umwandeln (Einheiten 2 und 20). Zum Schluss kehrt man zur Struktur selbst zurück: Wege müssen gespeichert und einzeln zurückgewonnen werden können, und unterschiedliche Urteile auf demselben Graphen müssen getrennt gespeichert werden können (Einheiten 21 und 22).

Für die späteren Einheiten braucht man nur zwei Dinge: elementare Wahrscheinlichkeitsbegriffe wie bedingte Wahrscheinlichkeit, Unabhängigkeit und Erwartungswert sowie das Bearbeiten von NumPy-Arrays mit Slicing und Summen. Funktionalanalysis oder Maßtheorie sind vorher nicht nötig; wo Integrale vorkommen, sind Integrationsvariable und Trägerbereich angegeben, sodass sich alles nach Definition nachrechnen lässt.

## Wahrscheinlichkeitsschranken mit Python prüfen

Führe im Wurzelverzeichnis des Repositorys `python -m pip install -e .` aus und starte Python. Gib die Codezeilen nach `>>>` der Reihe nach ein; die Fortsetzungsmarke `...` darf auch weggelassen werden. Beginne jede Seite in einer neuen Sitzung; innerhalb einer Seite laufen die Codeabschnitte nacheinander weiter. Die Basisschritte brauchen nur NumPy und DSTZ. Die [Installationsanleitung](../index.md) führt die Erweiterungen für Zeichnen, Training und weitere Backends auf.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> rain, dry = Element({"雨"}), Element({"晴"})
>>> sky = Element({"雨", "晴"})
>>> first = Evidence({rain: 0.5, dry: 0.5})
>>> second = Evidence({sky: 1.0})
>>> [(float(bel(rain, m)), float(pl(rain, m))) for m in (first, second)]
[(0.5, 0.5), (0.0, 1.0)]

```

Jedes Zahlenpaar gibt der Reihe nach die untere und obere Schranke der Regenwahrscheinlichkeit an. Das Intervall von Station A hat die Breite 0, das von Station B die Breite 1. Ist das Ziel, die beiden Wetterlagen weiter zu unterscheiden, sollte man vorrangig für Station B weitere Beobachtungen ergänzen. Die Gleichverteilungsregel liefert zwar einen für Entscheidungen tauglichen Zahlenwert, lässt aber auch den Unterschied der beiden Aufzeichnungen in ihrer Trennschärfe aus diesem Wert verschwinden.

Um die beiden Endpunkte von Station B aus dem Code zu erklären, lies zuerst [Wie man Stützung abfragt](../functions/math/func.md) und dann den Quelltext von [bel](../../api/math/func.md#dstz.math.func.bel) und [pl](../../api/math/func.md#dstz.math.func.pl). Im Beispiel steht „Trockenheit“ für alle regenfreien Fälle. Die einzige Kandidatenmenge `{雨, 晴}` von Station B enthält beide Wetterlagen zugleich, kann Regen also nicht festlegen, daher rechnet `bel` 0 ein. Diese Menge schneidet `{雨}`, Regen bleibt also möglich, daher rechnet `pl` die ganze Masse 1 ein.

Wenn du die Markdown-Dateien direkt im Repository liest, kannst du auch in der eben gestarteten Python-Sitzung `import inspect` eingeben und danach `print(inspect.getsource(bel))` ausführen, um die lokal tatsächlich aufgerufene Funktion anzusehen. Willst du Ein- und Ausgaben einer ganzen Seite Zeile für Zeile prüfen, führe im Wurzelverzeichnis des Repositorys den folgenden Befehl aus und ersetze `lab.md` durch eine beliebige Kapiteldatei mit Python-Beispielen.

```bash
python -m doctest -v docs/guides/tutorial/lab.md
```

Die zu Beginn nach Abhängigkeiten geordnete Kapitelfolge ist eine gerade Linie; die drei Tabellen unten ändern diese Linie nicht, sondern wählen nur den Einstieg: eine Route nach Zielen liefert einen Startpunkt, um schnell prüfbare Ergebnisse zu erzielen; die Suche nach Forschungszweigen ordnet die Experimente neu nach Richtung; das Selbststudium der Reihe nach stellt die Linie in Kapitelnummern wieder her und führt die Fragen jeder Einheit samt zugehöriger Implementierung auf. Außer der Zeile „Übersicht schreiben oder Gruppensitzung vorbereiten“, die auf drei Leitfadenseiten außerhalb der Kapitelfolge zeigt, liegen die Startpunkte aller Pfeile auf dieser Linie.

## Nach Ziel eine Route wählen

| Einstieg | Empfohlene Reihenfolge | Ergebnis, das man danach selbst prüfen kann |
| --- | --- | --- |
| Erster Kontakt mit der Evidenztheorie | [Untere und obere Wahrscheinlichkeiten](bounds.md) → [Zwei Quellen zusammenführen](combination.md) → [Entscheidung](decisions.md) → [Integriertes Experiment](lab.md) | Konflikt und zwei Entscheidungen von Hand berechnen und erklären, warum sie sich unterscheiden |
| Wahrscheinlichkeitsrechnung bereits gelernt | [Untere und obere Wahrscheinlichkeiten](bounds.md) → [Inversion](transforms.md) → [Konditionierung](conditioning.md) → [Möglichkeit und Plausibilität](possibility.md) | Für dieselbe Evidenz unterschiedliche Antworten unter zwei Aktualisierungssemantiken konstruieren |
| Informationsfusion und Inferenz | [Zwei Quellen zusammenführen](combination.md) → [Konflikt und Abhängigkeit](conflict.md) → [Mehrattributive Bewertung](reasoning.md) → [Lokale Ausbreitung](networks.md) | Wiederholte Quellen erkennen, Zuverlässigkeit und Wichtigkeit unterscheiden, Randverteilungen verfolgen |
| Maschinelles Lernen | [Entscheidung](decisions.md) → [Nächste Nachbarn, Prototypen und Clusterbildung](learning.md) → [Deep Learning](deep.md) → [Trainingspraxis](../learning.md) | Massen aus Netzausgaben nachrechnen, eine unabhängige Kalibrierungsprüfung entwerfen |
| Neue Ereignisdarstellungen erforschen | [Informationsgehalt](information.md) → [Permutationen und Graphmengen](graphset.md) → [Integriertes Experiment](lab.md) | Erklären, wie das Entfernen der Reihenfolge die Maximum-Entropie-Verteilung ändert, und ausrechnen, wie die Wahrscheinlichkeit der Quellgraphen die Entscheidung beeinflusst |
| Übersicht schreiben oder Gruppensitzung vorbereiten | [Forschungslinien](traditions.md) → [Kapitel-für-Kapitel-Leitfaden zur klassischen Anthologie](classics.md) → [Paper nach Fragestellung auswählen](papers.md) | Zwei Originalarbeiten vergleichen und benennen, an welcher Annahme sie sich trennen |

## Nach Forschungszweigen Experimente finden {#branches}

| Richtung | Zwei Fragen, die man selbst vergleichen kann |
| --- | --- |
| Zufällige Mengen, elementare Glaubenszuweisung und unpräzise Wahrscheinlichkeit | [Untere und obere Wahrscheinlichkeiten aus Beobachtungen](bounds.md) · [Verträgliche Wahrscheinlichkeiten einzeln aktualisieren](conditioning.md) |
| Statistische Inferenz und parametrische Modelle | [Die Maschine aus Stichproben zurückrechnen](inference.md) · [Die nächste Beobachtung aus Zählungen vorhersagen](possibility.md) |
| Wissensrepräsentation und Prüfung | [Hinweismodelle und epistemische Logik](hints.md#knowledge) · [Gemeinsame Belege zurückverfolgen](hints.md#audit) |
| Darstellung und Zerlegung von Glaubensfunktionen | [Massen aus der Commonality-Funktion invertieren](transforms.md) · [Kanonische Zerlegung und Rücknahme](decomposition.md) |
| Evidenzabstand, Konflikt und Multi-Quellen-Fusion | [Konflikt bei Abstand null](conflict.md) · [Gemischte Regeln und PCR5](conflict.md#_1) · [Neuverteilung des Mehrquellenkonflikts](conflict.md#redistribution) |
| Verallgemeinerte Evidenztheorie und komplexe Glaubenszuweisung | [Masse außerhalb des Rahmens](conflict.md#open-world) · [Phase und Amplitude](conflict.md#complex) |
| D-Zahlen und unvollständige Zuweisung | [Integralwert und Gleichverteilung des zugewiesenen Teils vergleichen](conflict.md#d-numbers) |
| Quellenabhängigkeit und Zuverlässigkeit | [Vorsichtige Konjunktion und Diskontierung](conflict.md) · [Internes Konfliktgewicht](decomposition.md#internal) |
| Transferierbares Glaubensmodell und Entscheidung | [BetP und schlechtester Verlust](decisions.md) · [Basisrate der subjektiven Logik](deep.md#opinion) |
| Möglichkeit, Fuzzy-Mengen und kontinuierliche Evidenz | [Zugehörigkeitsgrade zufälliger Fuzzy-Mengen](possibility.md#random-fuzzy) · [Intervalldichte auf der reellen Achse](continuous.md) |
| Evidenzbasiertes Schließen und Glaubensregelbasen (BRB) | [Vom Eingang zur Konksequente zusammensetzen](reasoning.md#brb) · [Erweiterte Glaubensregelbasis](reasoning.md#extended) |
| Lernen von Glaubensregelbasen | [Konksequente aus Stichproben anpassen](reasoning.md#training) · [Verteilte und gemischte Ausgaben](reasoning.md#distribution-training) · [Weitergabe geschichteter Regeln](reasoning.md#hierarchical) · [Regeln online ergänzen](reasoning.md#online) |
| Hierarchische Annahmen, Evidenznetze und dynamische Modelle | [Kombination auf Bäumen](hierarchy.md) · [Variablenelimination und Markov-Vorhersage](networks.md) |
| Numerische Berechnung und Näherungsinferenz | [Kombinationsmatrizen](transforms.md#smets-table) · [Bedingtes Importance-Sampling](sampling.md) |
| Spektralanalyse | [Walsh–Hadamard-Vorzeichentabelle](spectral.md) · [Fourier-Sampling und Inversion](spectral.md#fourier) |
| Informationsmaße und Entropie | [Shannon-Entropie, Unspezifität und Deng-Entropie](information.md) · [Temperaturtransformation und Varianz des Informationsgehalts](information.md#temperature) |
| Evidenzklassifikation, neuronale Netze und Clusterbildung | [Nachbarwahl und Prototypen](learning.md#knn) · [Zusammengesetzte Cluster und Ausreißer](learning.md) |
| Evidenzbasiertes Deep Learning | [Dirichlet-Klassifikation und Evidenzregression](deep.md) · [Multi-View-Fusion](deep.md#view-conflict) |
| Zufällige Permutationsmengen | [Adjazenzmatrix und Rangfolgeentscheidung](ranking.md) · [Entropie nach dem Entfernen der Reihenfolge](information.md#forget-order) |
| Zufällige Graphmengen und Evidenzmusterinferenz | [Graphschnitt und unbeobachtete Kanten](graphset.md#partial-graphs) · [Dreiwertige Merkmale und Bewertungsgraph](patterns.md) |

## Der Reihe nach selbst lernen

| Einheit | Zu beantwortende Frage | Zugehörige Implementierung |
| --- | --- | --- |
| [1　Von der mehrwertigen Abbildung zu unteren und oberen Wahrscheinlichkeiten](bounds.md) | Warum kann eine Beobachtung eine ganze Menge stützen? | `bel`, `pl` |
| [2　Massen, Commonality-Funktion und Inversion](transforms.md) | Lassen sich aus einer Tabelle von Schranken die ursprünglichen Massen zurückgewinnen? | `q`, `belief_transform` |
| [3　Nach Bekanntwerden eines Ereignisses](conditioning.md) | Zuerst unmögliche Welten aussortieren oder die Wahrscheinlichkeiten einzeln aktualisieren? | `conditioning`, `refinement` |
| [4　Zwei Nachrichten zusammenführen](combination.md) | Welche Annahme führt jeweils Produkt, Schnitt und Normalisierung ein? | `conjunctive_rule`, `ds_rule` |
| [5　Konflikt, Zuverlässigkeit und wiederholte Quellen](conflict.md) | Können auch zwei gleiche Meinungen einen Konflikt erzeugen? | `conflict_mass`, `cautious_rule` |
| [6　Vom Glauben zum Handeln](decisions.md) | Wie entscheidet man nach Beibehaltung der Leermengenmasse, ob ein Schirm mitgenommen wird? | `pignistic_probability_transformation`, `decide` |
| [7　Möglichkeit, Plausibilität und Zählung](possibility.md) | Wie vielen Evidenzen kann dieselbe Singleton-Stützung entsprechen? | `inverse_pignistic`, `generalized_bayes`, `from_histogram` |
| [8　Mehrattributive Bewertung und Glaubensregelbasis (BRB)](reasoning.md) | Was bedeuten Zahlen, bei denen Gewicht und Zuverlässigkeit gleich sind? | `shafer_discounting`, `rule_activation`, `brb_inference` |
| [9　Multivariate Ausbreitung und Zustandsvorhersage](networks.md) | Wann lässt sich das Wetter eliminieren, wenn man vom Regen auf die Fahrbahn schließt? | `infer_marginal`, `markov_predict` |
| [10　Nächste Nachbarn, Prototypen und Clusterbildung](learning.md) | Wie drückt man Zögern aus, wenn eine Stichprobe zwischen zwei Clustern liegt? | `prototype_masses`, `evidential_cmeans` |
| [11　Evidenzbasiertes Deep Learning](deep.md) | Wie viel Information kann das Modell bei gleicher Klassifikationswahrscheinlichkeit noch ausgeben? | `dirichlet`, `fuse_views`, `regression_prediction` |
| [12　Unsicherheit und Informationsgehalt](information.md) | Wie viel tragen Anzahl, Größe und innere Struktur der Fokalelemente jeweils bei? | `nonspecificity`, `deng_entropy`, `rps_entropy` |
| [13　Von Mengen zu Permutationen und Graphmengen](graphset.md) | Entsteht eine neue Kante, wenn man einen mittleren Knoten entfernt? | `rps_left_rule`, `Graph.intersection`, `graph_rule` |
| [14　Kanonische Zerlegung, interner Konflikt und Evidenzrücknahme](decomposition.md) | Lassen sich nach der Kombination zweier einfacher Stützungen die ursprünglichen Faktoren zurückgewinnen? | `canonical_weights`, `from_canonical_weights` |
| [15　Parameter aus Stichproben ableiten](inference.md) | Warum lassen sich drei verschiedene Masstabellen bilden, wenn die Plausibilitäten beider Maschinen bekannt sind? | `generalized_bayes`, `ds_rule` |
| [16　Hinweismodelle, epistemische Logik und Prüfung](hints.md) | Wenn man weiß, dass das Paket im Norden liegt, kann man sagen, an welcher Station es liegt? | `Evidence`, `bel`, `pl` |
| [17　Hierarchische Annahmen und ausgedünnte Kombination](hierarchy.md) | Welche Baumoperation versagt bei Berichten über Gebietsgrenzen? | `conjunctive_rule`, `q` |
| [18　Näherungsrechnung und Stichproben bei hohem Konflikt](sampling.md) | Darf man aus hundert gezogenen Konflikten schließen, dass zwei Berichte völlig widersprüchlich sind? | `monte_carlo_conjunctive`, `monte_carlo_bayes` |
| [19　Kontinuierliche Evidenz und Intervallüberlappung](continuous.md) | Um wie viel unterscheiden sich die Wahrscheinlichkeiten dafür, dass ein zufälliges Intervall genau einem Punkt gleicht bzw. ihn überdeckt? | `IntervalEvidence` |
| [20　Zwei Spektren des Massenvektors](spectral.md) | Woher kommen negative Spektralwerte, und welche Frequenzpunkte genügen zur Rückgewinnung der Massen? | `walsh_hadamard_transform`, `fourier_transform` |
| [21　Permutationskodierung und Rangfolgeentscheidung](ranking.md) | Wie werden zwei Rangfolgen mit gleichen Mitgliedern und umgekehrter Reihenfolge kombiniert? | `encode_adjacency`, `wang_orthogonal_rule` |
| [22　Graphmerkmale und Musterinferenz](patterns.md) | Können zwei Graphen mit gleicher Struktur unterschiedliche Urteile ausdrücken? | `ternary_mass`, `pattern_fusion`, `eprm` |
| [Integriertes Experiment　Eine weitergeleitete Vorhersage](lab.md) | Lässt sich vom Entscheidungsergebnis bis zur ursprünglichen Quelle zurückverfolgen? | Die drei Darstellungen ausgedünnt, vektoriell und graphisch vergleichen |

Beim Lernen jeder Einheit rechne man aus der Aufgabenstellung zuerst eine Zwischengröße von Hand und prüfe sie dann mit dem Code nach. Bei Variantenaufgaben ändere man nur eine Bedingung und benenne, welchen Term sie in der Formel beeinflusst. Zum Beispiel entferne man in Einheit 4 den einzigen gemeinsamen Kandidaten beider Berichte und beobachte, wie sich der Normalisierungsnenner ändert.

Die [Literatur](#references) am Ende jeder Seite führt die Originalarbeiten auf; ein Klick auf den Titel öffnet sie. Weitere Begleitmaterialien stehen unter [Vorlesungen, Tagungsbände und Software](papers.md#resources). Stößt man beim Lesen auf eine Forschungsrichtung, die der Kurs noch nicht behandelt, kann man mit [einem Paper und einem Rechenbeispiel](papers.md#extend) das Tutorium erweitern. Wer eine Methode in DSTZ aufnehmen möchte, reicht sie nach dem [Paper-Reproduktionsablauf](../paper.md) ein. Den numerischen Vergleich vorhandener Implementierungen beschreibt [Algorithmusprüfung und Reproduktion](../../development/validation.md).

## Verwandte Ressourcen {#resources}

Die öffentliche Vorlesungsreihe [BFTA 2025](https://www.bfasociety.org/BFTA2025/index.html#programme) stellt in Vorlesung 1 Glaubensfunktionen vor und behandelt in den Vorlesungen 2 und 3 Konflikt und Kombination. Bei Einheit 12 kann man mit den [Lehrmaterialien zur Informationstheorie und den Python-Beispielen](information.md#resources) Entropie und KL-Divergenz nachrechnen.

## Literaturverzeichnis (References) {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
3. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
