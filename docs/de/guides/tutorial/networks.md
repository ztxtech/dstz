# 9　Multivariate Propagation und Zustandsvorhersage

!!! abstract "Kernpunkte dieses Kapitels"
    - **Frage**: Jede Beziehung erklärt nur, welche Variablen sie betrifft, und der Rahmen ist nicht von vornherein festgelegt. Wenn Wetter, Fahrbahn und Geschwindigkeit je drei Werte annehmen, gibt es 27 Atome und $2^{27}$, etwa $1.34\times10^{8}$, Positionen.
    - **Wegweiser**: Lässt sich eine gemeinsame Tabelle von 27 Atomen direkt hinschreiben? Jede Beziehung betrifft nur zwei oder drei davon; genügt es, nur die von ihr erlaubten Zeilen zu behalten? Welche Variable muss zuerst eliminiert werden, damit beim Verbinden der Beziehungen keine Information verloren geht?
    - **Vorgehen**: Keine gemeinsame Tabelle bauen; jede Beziehung als erlaubte Zeilen schreiben und nur die beiden Operationen Verbinden und Eliminieren verwenden, um entlang der Zielvariable zum Ergebnis zu gelangen (9.1).
    - **Grenzen**: Die Kosten liegen in den Voraussetzungen der Eliminationsreihenfolge, der Größe der Zwischentabellen und der Festlegung der Stützstärke zwischen Zeilen.

**Aufbau dieses Kapitels**

```mermaid
mindmap
  root((Multivariate Propagation und Zustandsvorhersage))
    9.1 Verbinden und Eliminieren
      Erlaubte Zeilen
      Gemeinsame Variablen mit gleichen Werten
      Massen nach der Projektion addieren
    9.2 Vom Ergebnis rückwärts abfragen
      Konflikt geht in die leere Menge
      Konditioniertes Ergebnis normalisieren
    9.3 Der nächste Zeitschritt
      Disjunktive Regel bildet Vereinigungen
      Übergangsmassen dürfen multipliziert werden
    Grenzen
      Eliminationsreihenfolge hat Voraussetzungen
      Umsortieren ändert die Größe der Zwischentabelle
```

### Rückblick auf das Vorherige

Die Rechnungen der ersten acht Einheiten entfalten sich alle auf einer Masstabelle über einem festen Rahmen, wobei die Masse mehreren Kandidatenmengen (Fokalelementen) zugeteilt ist. Einheit 4 schneidet zwei Tabellen paarweise, vermerkt die Masse mit leerem Schnitt als $K$ und teilt jeden nichtleeren Term durch $1-K$; die disjunktive Regel ersetzt den Schnitt durch die Vereinigung. Einheit 8 fügt jedem Attribut ein Gewicht $w_i$ und eine Zuverlässigkeit $r_i$ hinzu: Die Zuverlässigkeitsdiskontierung multipliziert die Masse echter Teilmengen mit $r_i$ und überträgt den verminderten Teil auf die Gesamtmenge; die ER-Regel (evidential reasoning) berechnet zunächst die gewichtete Stützung jeder Stufe $v_{ji}=w_i p_{ji}$ ($p_{ji}$ ist die Stützung, die Bericht $i$ der Stufe $j$ gibt), und fasst dann über $t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2}$ zusammen. Nimmt man Pünktlichkeit (gut 0.8, mittel 0.2, $w=0.6$, $r=0.8$) und Service (gut 0.3, mittel 0.7, $w=0.4$, $r=0.5$) aus Einheit 8 als Beispiel, erhält „gut“ 0.3216; addiert man dazu 0.1496 für „mittel“ und normalisiert, ergibt sich 0.6825.

Diese Formeln setzen alle voraus, dass die Variablen bereits in demselben Rahmen als Fokalelemente aufgeführt sind. Bei nebeneinanderstehenden Attributen lässt sich noch Stück für Stück aufzählen; sobald jedoch die Ausgabe eines Attributs zur Eingabe des nächsten wird, sind die betroffenen Variablen nicht dieselben: Nehmen Wetter, Fahrbahn und Geschwindigkeit je drei Werte an, gibt es 27 sich gegenseitig ausschließende Ergebnisse (Atome) und $2^{27}$, etwa $1.34\times10^{8}$, mögliche Fokalelementpositionen; zwei solche Tabellen über alle Positionen paarweise zu paaren kann im schlimmsten Fall das Quadrat von $2^{27}$ erreichen. Der Schluss von Einheit 8 endete hier; der vorige Text hat weder festgehalten, welche Variablen geteilt werden, noch Verbinden und Eliminieren definiert.

### Bisherige Einschränkungen

- **Rahmen vorab festgelegt**: Die ersten acht Einheiten nehmen einen festen Rahmen als Eingabe und führen die Masse als Fokalelemente über diesem Rahmen auf; der Umfang wird von der Zahl der Variablen bestimmt.
- **Paarbildung ist quadratisch**: Die Vereinigung zweier solcher Tabellen paart über alle möglichen Fokalelementpositionen ($2^{27}$) und erreicht im schlimmsten Fall die Größenordnung $1.8\times10^{16}$.
- **Quellen decken nur lokale Beziehungen ab**: Die Wetterstation gibt nur Regen 0.8 und unentschieden 0.2; die Beziehung zwischen Fahrbahn und Geschwindigkeit listet nur nass–langsam, trocken–langsam und trocken–schnell auf. Es sind lokale Beziehungen; eine gemeinsame Tabelle dreier Variablen wird nicht aufgeführt.
- **Erweiterung bedeutet gemeinsame Tabelle**: Erweitert man lokale Bedingungen nacheinander auf alle Variablen und schneidet dann, muss man gliedweise auf einer gemeinsamen Tabelle rechnen, die alle Atome aufführt.
- **Keine Notation für die Verkettung**: Der Schluss von Einheit 8 will die Ausgabe eines Attributs zur Eingabe des nächsten verbinden, doch welche Variablen geteilt werden, ist nicht notiert; 9.1 schreibt sie in die Variablennamen.

### Einsichten dieses Kapitels

- **Zwei Operationen genügen**: Verbinden behält nur Zeilen mit gleichen Werten der gemeinsamen Variablen; Eliminieren löscht die Spalte der Variablen und fasst doppelte Zeilen innerhalb desselben Fokalelements zusammen.
- **Projektion addiert**: Projizieren verschiedene Fokalelemente auf dieselbe Menge, werden ihre Massen addiert; Verbinden hat denselben Ursprung wie die Konjunktion in Einheit 4, und Eliminieren entspricht der Marginalisierung.
- **Keine gemeinsame Tabelle wird gebaut**: In 9.1 hat die Vorhersage 2 Fokalelemente, die Fahrbahntabelle 1 Fokalelement mit 2 Zeilen und die Geschwindigkeitstabelle 1 Fokalelement mit 3 Zeilen; das Ergebnis lautet weiterhin $m(\{慢\})=0.8$, $m(\{快,慢\})=0.2$.
- **Beziehungstabelle hat Masse 1**: Gibt man der ganzen Tabelle Masse 1, bedeutet das, dass die Bedingung gilt; weist man jeder Zeile einzeln Masse zu, wird zusätzlich die relative Stützung zwischen den Zeilen festgelegt, was der Schluss von 9.3 als nicht behandelt aufführt.
- **Kompatibilitätsbedingungen**: Shenoy und Shafer führen lokale Berechnungen auf Kombination, Marginalisierung und deren Kompatibilitätsbedingungen zurück und stellen sicher, dass die Eliminationsreihenfolge das endgültige Ergebnis nicht ändert.

!!! important "Kernaussage"
    Jede Beziehung wird als erlaubte Zeilen geschrieben, und mit nur den beiden Operationen Verbinden und Eliminieren lässt sich das Ergebnis ohne gemeinsame Tabelle gewinnen.

### Grenzen und Kosten

- **Eliminieren hat Voraussetzungen**: Bevor eine Variable eliminiert wird, müssen alle Faktoren verbunden werden, die sie referenzieren; referenzieren spätere Beziehungen sie nicht, kann man früh projizieren, ohne das Ergebnis zu beeinflussen. In 9.1 wird das Wetter nur deshalb früh eliminiert, weil die Geschwindigkeitsbeziehung nur die Fahrbahn braucht; gibt es eine weitere Bedingung, die zugleich Wetter und Geschwindigkeit referenziert, muss man auf alle zusammen warten.
- **Umsortieren ändert Zwischentabellen**: Die Eliminationsreihenfolge ändert das endgültige Ergebnis nicht, wohl aber die Größe der Zwischentabellen; wie groß der Unterschied nach dem Umsortieren ist, lässt sich in der Übung von 9.4 berechnen, und im schlimmsten Fall kann noch eine sehr große gemeinsame Tabelle entstehen.
- **Harte Bedingungen**: Beobachtet 9.2 hohe Geschwindigkeit, wandern die 0.8, die zuvor den Regen stützten, vollständig in die leere Menge; von den ursprünglich unentschiedenen 0.2 bleibt nur der mit klarem Wetter verträgliche Teil, und nach Normalisierung ergibt sich $0.2/(1-0.8)=1$; die Schlussfolgerung hängt von der Zeile ab, dass nasse Fahrbahn nur langsam erlaubt.
- **Quellenabhängigkeit nicht behandelt**: Stammen zwei Beziehungen aus derselben Aufzeichnungsmenge, zählt man sie bei der Vereinigung als unabhängige Quellen doppelt.
- **Übergangsmasse**: Der Schritt zum nächsten Zeitpunkt muss eigens festgelegt werden; die drei Massen 0.4, 0.5, 0.1 für morgen in 9.3 entstehen so; woher die Masse stammt, bleibt Einheit 10 überlassen.

!!! warning "Leicht in die Irre zu führen"
    Gibt es eine weitere Bedingung, die zugleich Wetter und Geschwindigkeit referenziert, würde man sie übersehen, wenn man nur Wetter und Fahrbahn lokal verbindet und dann projiziert; alle Faktoren, die Wetter betreffen, müssen zuerst verbunden werden, bevor eliminiert wird.

## 9.1　Beziehungstabellen über gemeinsame Variablen verbinden {#_1}

Um eine gemeinsame Tabelle dreier Variablen zu vermeiden, muss man zuerst die Darstellung wechseln: Jede Beziehung wird als Menge erlaubter Zeilen geschrieben, die nur erklärt, welche Variablen sie betrifft. Die erste erlaubt (Regen, nass), (klar, trocken), die zweite erlaubt (nass, langsam), (trocken, langsam), (trocken, schnell). Gibt man einer ganzen Beziehungstabelle Masse 1, bedeutet das, dass die Bedingung als erfüllt gilt. Weist man jeder Zeile einzeln Masse zu, legt man zusätzlich die relative Stützung zwischen den Zeilen fest.

[![Eine nasse Fahrbahn erlaubt nur langsamen Verkehr. Eine trockene Fahrbahn erlaubt sowohl langsamen als auch schnellen Verkehr.](../../assets/traffic.png){ .lesson-figure }](../../assets/traffic.png)

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece import infer_marginal
>>> forecast = Evidence({Element({"雨"}): 0.8, Element({"雨", "晴"}): 0.2})
>>> surface = Evidence({Element({("雨", "湿"), ("晴", "干")}): 1.0})
>>> traffic = Evidence({Element({("湿", "慢"), ("干", "慢"), ("干", "快")}): 1.0})
>>> factors = [(("天气",), forecast), (("天气", "路面"), surface), (("路面", "速度"), traffic)]
>>> speed = infer_marginal(factors, ("速度",))
>>> speed[Element({"慢"})], speed[Element({"快", "慢"})]
(0.8, 0.2)

```

Beim Verbinden zweier Tabellen werden nur Zeilen mit gleichen Werten in gemeinsamen Variablen zusammengeführt. Beim Eliminieren einer Variablen wird ihre Spalte gelöscht und doppelte Zeilen innerhalb desselben Fokalelements werden zusammengeführt. Projizieren verschiedene Fokalelemente auf dieselbe Menge, werden ihre Massen addiert.

Zuerst verbindet man die Vorhersage mit der ersten Beziehungstabelle über das Wetter und eliminiert dann das Wetter. Die Masse 0.8 entspricht der nassen Fahrbahn, die Masse 0.2 entspricht sowohl trockener als auch nasser Fahrbahn. Danach verbindet man mit der zweiten Tabelle über die Fahrbahn und eliminiert die Fahrbahn. Nasse Fahrbahn erlaubt nur langsamen Verkehr, daher gilt $m(\{慢\})=0.8$. Trockene und nasse Fahrbahn zusammen erlauben schnell und langsam, daher gilt $m(\{快,慢\})=0.2$. Die frühe Elimination des Wetters ist gültig, weil alle Faktoren, die das Wetter betreffen, bereits verbunden sind und die spätere Geschwindigkeitsbeziehung nur die Fahrbahn braucht; gäbe es eine weitere Bedingung, die zugleich Wetter und Geschwindigkeit referenziert, müsste man warten, bis alle Terme mit Wetter gemeinsam behandelt werden.

Shenoy und Shafer führen diese Art lokaler Berechnung auf Kombination, Marginalisierung und ihre Kompatibilitätsbedingungen zurück. Die Eliminationsreihenfolge ändert die Größe der Zwischentabellen. Im schlimmsten Fall kann noch eine sehr große gemeinsame Tabelle entstehen. [Propagationsaxiome, Kapitel 20 der Anthologie](https://doi.org/10.1007/978-3-540-44792-4_20)

## 9.2　Die Evidenz vom Ergebnis rückwärts abfragen {#_2}

9.1 hat die Beziehungstabellen nur auf die Seite der Geschwindigkeit propagiert. Die umgekehrte Frage lautet, ob sich das Wetter von einer Beobachtung rückwärts erschließen lässt. Wird zugleich zur selben Zeit hohe Geschwindigkeit beobachtet, erlaubt in der Beziehungstabelle nur trockene Fahrbahn schnellen Verkehr, sodass das Wetter nur klar sein kann. Diese Nachricht schließt zugleich die 0.8 aus, die ursprünglich den Regen stützten. Zuerst betrachtet man den Konflikt, dann das konditionierte Ergebnis.

```pycon
>>> fast = (("速度",), Evidence({Element({"快"}): 1.0}))
>>> raw = infer_marginal(factors + [fast], ("天气",), normalize=False)
>>> raw[Element(set())], raw[Element({"晴"})]
(0.8, 0.2)
>>> infer_marginal(factors + [fast], ("天气",))[Element({"晴"})]
1.0

```

Das Fokalelement, das ursprünglich den Regen stützte, hat keine verträgliche Zeile, sodass seine Masse 0.8 vollständig in die leere Menge wandert. Die verbleibenden 0.2 sind nur mit klarem Wetter verträglich; nach Normalisierung beträgt die Masse klaren Wetters $0.2/(1-0.8)=1$. Dieses Ergebnis hängt von der harten Bedingung „nasse Fahrbahn erlaubt nur langsamen Verkehr“ ab. Kann ein reales Fahrzeug auf nasser Fahrbahn auch schnell fahren, sollte man diese Zeile zulassen. Stammen die beiden Beziehungen aus derselben Menge von Trainingsaufzeichnungen, ist die Quellenabhängigkeit zusätzlich gesondert zu betrachten.

## 9.3　Kandidatenmengen im nächsten Zeitschritt {#_3}

Beide Richtungen aus 9.1 und 9.2 enden am selben Zeitpunkt. Der Schritt zum nächsten Zeitpunkt wandelt die Frage von „welche Zeilen sind verträglich“ zu „was erlaubt jeder der heutigen Kandidatenzustände für morgen“, und eine Kandidatenmenge enthält nicht unbedingt nur einen Zustand. Angenommen, heute regnet es; morgen kann es regnen oder klar sein, jeweils zur Hälfte. Ist es heute klar, muss es morgen klar sein. Ist die heutige Kandidatenmenge $\{雨,晴\}$, können beide Ausgangszustände gelten, sodass die Vorhersage die von einem der Zustände erlaubten Nachfolger behalten muss. `markov_predict` bildet mit der disjunktiven Regel die Vereinigung der Nachfolgermengen über die Zustände und gewichtet sie mit den Produkten der Übergangsmassen. In diesem Beispiel muss der klare Zustand im Fokalelement $\{雨,晴\}$ zu klar übergehen; geht der regnerische Zustand mit Wahrscheinlichkeit 0.5 zu Regen über, ergibt die Vereinigung mit dem Nachfolger des klaren Zustands $\{雨,晴\}$; geht er mit Wahrscheinlichkeit 0.5 zu klar über, ist die Vereinigung $\{晴\}$.

```pycon
>>> from dstz.evpiece import markov_predict
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> transition = {"雨": Evidence({rain: 0.5, dry: 0.5}), "晴": Evidence({dry: 1.0})}
>>> tomorrow = markov_predict(forecast, transition)
>>> [round(tomorrow[key], 2) for key in (rain, dry, sky)]
[0.4, 0.5, 0.1]

```

Die heutigen 0.8, die nur den Regen stützen, tragen je 0.4 zu Regen und klar von morgen bei. Die heutigen unentschiedenen 0.2 tragen je 0.1 zu klarem Wetter und zur Gesamtmenge von morgen bei. Die drei Massen lauten daher der Reihe nach 0.4, 0.5 und 0.1.

**Warum dürfen Übergangsmassen multipliziert werden?** `markov_predict` setzt voraus, dass bei gegebenem aktuellem Fokalelement für jeden möglichen Zustand darin unabhängig eine Nachfolgermenge gezogen wird. Angenommen, das aktuelle Fokalelement enthält zwei Zustände, von denen jeder mit derselben Wahrscheinlichkeit zu x oder y übergeht. Bei unabhängiger Ziehung erzeugen zwei der vier gleichwahrscheinlichen Kombinationen verschiedene Nachfolger, sodass die Wahrscheinlichkeit, dass die Vereinigung {x, y} ist, $2/4=0.5$ beträgt. Teilen sich die beiden Zustände eine einzige Ziehung, gehen beide zu x über, wenn x gezogen wird, und beide zu y, wenn y gezogen wird; dann wird diese Wahrscheinlichkeit 0. Die beiden Modelle haben dieselben einzeiligen Übergangswahrscheinlichkeiten, aber verschiedene gemeinsame Übergangsmechanismen.

**Variante.** Was ergibt sich, wenn man zuerst BetP für die heutige Vorhersage bildet und dann einen gewöhnlichen probabilistischen Übergang anwendet? Die heutige Regenwahrscheinlichkeit beträgt 0.9, die morgige Regenwahrscheinlichkeit 0.45. In diesem Beispiel ergibt zuerst Vorhersagen und danach BetP ebenfalls 0.45. Wechselt man zu drei möglichen aktuellen Zuständen im selben Fokalelement, von denen zwei unbedingt zu x und einer unbedingt zu y übergeht, so erhält bei vorheriger Gleichaufteilung x zwei Drittel; bildet man zuerst die Vereinigung der Nachfolger und teilt dann gleich auf, erhält x nur die Hälfte. Bei der Vereinigung wird der identische Nachfolger x, den zwei Zustände erzeugen, nur einmal behalten.

```pycon
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> prior = Evidence({Element(set("abc")): 1.0})
>>> model = {key: Evidence({Element({target}): 1.0}) for key, target in zip("abc", "xxy")}
>>> round(betp(prior)[Element("a")] + betp(prior)[Element("b")], 4)
0.6667
>>> betp(markov_predict(prior, model))[Element("x")]
0.5

```

Vom [multivariaten Beispiel](../network.md) gelangt man zu [infer_marginal](../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal), findet die Zeilen, die `_join` behält, und wie `_project` identische Ergebnisse zusammenführt. Danach liest man, wie [markov_predict](../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict) `disjunctive_rule` aufruft. Der Graph hier stellt dar, wie Variablen aneinander anschließen. Die [Graphenmengen-Einheit](graphset.md) legt einen ganzen Graphen in ein Fokalelement; welchen Gegenstand behandelt jede der beiden?

Drei Dinge bleiben offen: Die Eliminationsreihenfolge nennt nur die Voraussetzungen, und wie stark sich die Größe der Zwischentabelle nach dem Umsortieren ändert, muss in der Übung von 9.4 berechnet werden; die Beziehungstabellen behandeln jede Bedingung als harte Bedingung, Zuverlässigkeit zwischen Zeilen und die Frage, ob zwei Beziehungen aus derselben Aufzeichnungsmenge stammen, werden hier nicht behandelt; woher die Masse selbst stammt, wird stets als bekannt angenommen. Das letzte ist die Frage, die Einheit 10 übernimmt: Es gibt nur Stichproben, keine von einem Experten gelieferte Tabelle.

## 9.4　Verwandte Ressourcen {#resources}

[BFTA 2025 Vorlesung 4 · Graphische Modelle und lokale Berechnung](https://www.bfasociety.org/BFTA2025/index.html#programme) stellt öffentliche Vorlesungsunterlagen bereit. Man ändert die Eliminationsreihenfolge der Kette dreier Variablen und vermerkt die größte Zwischentabelle in der jeweiligen Rechnung (nach Gesamteinträgen, das heißt Zeilen mal Spalten): Wird zuerst das Wetter eliminiert, ist das Maximum 8 Einträge; wird zuerst die Fahrbahn eliminiert, ist das Maximum 9; zählt man nur Zeilen oder Fokalelemente, erreichen beide Reihenfolgen einen Höchstwert von 4 Zeilen und 2 Fokalelementen. Die Zwischentabellen lassen sich mit jedem Schritt aus Verbinden und Projektion von Hand berechnen oder durch Aufruf von `_join` und `_project` im Quellcode ansehen; die Reihenfolge von `factors` zu ändern ändert die Eliminationsreihenfolge.

## 9.5　Literaturverzeichnis (References) {#references}

1. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
2. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.

[Nächste Einheit　Nächste Nachbarn, Prototypen und Clusterbildung](learning.md) · [Lernpfad](index.md)
