---
title: Mit Python Glaubwürdigkeit Bel, Plausibilität Pl und Spielerwahrscheinlichkeit BetP berechnen
description: Die Wetterstation gibt Regen eine Stützung von 0.42; warum kann die obere Schranke 0.82 erreichen? Berechne mit DSTZ die Glaubensintervalle, zeichne sie und vergleiche das Fusionsergebnis zweier widersprüchlicher Vorhersagen.
image: assets/rain-bounds.png
---

# Evidenz anhand einer Vorhersage verstehen

Angenommen, für morgen gibt es nur zwei Möglichkeiten: Regen oder kein Regen. Die Wetterstation gibt Regen eine Stützung von 0.42, kein Regen 0.18, und 0.40 lässt sich nur einem der beiden Fälle zuordnen. Wie ist dieser letzte Teil zu verwenden?

## Zuerst das noch Unentschiedene behalten

Die Menge aller möglichen Fälle heißt **Rahmen der Unterscheidung** (frame of discernment), bezeichnet mit Ω. Jede Menge, die positive Masse erhält, heißt **Fokalelement**. Schreibt man `m(Ω) = 0.40`, so bleibt der noch unentschiedene Teil gesondert erhalten. Ihn gleichmäßig auf die beiden Wetterlagen zu verteilen, ist ein späterer, bei der Entscheidung wählbarer Schritt.

```pycon
>>> from dstz import Element, Evidence, bel, pl, plot_evidence
>>> from dstz.evpiece import pignistic_probability_transformation
>>> rain = Element({"rain"})
>>> dry = Element({"dry"})
>>> sky = Element({"rain", "dry"})
>>> forecast = Evidence({rain: 0.42, dry: 0.18, sky: 0.40})
>>> round(bel(rain, forecast), 2), round(pl(rain, forecast), 2)
(0.42, 0.82)
>>> decision = pignistic_probability_transformation(forecast)
>>> round(decision[Element("rain")], 2)
0.62

```

`Bel` summiert nur die Masse, die Regen vollständig stützt, und ergibt 0.42. `Pl` zählt auch die 0.40 hinzu, die Regen nicht ausschließen, und ergibt 0.82. Die Spielerwahrscheinlichkeit `BetP` halbiert diese 0.40 und gibt Regen 0.20. Hier liegt `BetP` genau in der Mitte des Intervalls; bei drei oder mehr Atomen muss das nicht so sein.

[![Regen hat Glaube 0.42, Plausibilität 0.82 und Spielerwahrscheinlichkeit 0.62.](../assets/rain-bounds.png){ .lesson-figure }](../assets/rain-bounds.png)

Installiere die Zeichenerweiterung `python -m pip install -e '.[plot]'` und führe dann die folgende Zeile aus.

```pycon
>>> figure = plot_evidence(forecast)
>>> len(figure.axes)
2

```

![Die obere Abbildung zeigt die Massen der drei Fokalelemente, in der unteren läuft die Strecke von Bel bis Pl, der Rhombus ist BetP.](evidence.png)

Mit `figure.savefig("forecast.svg")` exportiert man eine Vektorgrafik; die Endung lässt sich auch durch `.pdf` oder `.png` ersetzen. Übergibt man ein Konjunktionsergebnis mit Konflikt, zeigt die Abbildung die Masse der leeren Menge und lässt BetP weg. Die Werte von `Evidence` sind Fließkommazahlen; für sicher geltende Evidenz schreibt man `1.0`.

## Wohin die Masse gerät, wenn zwei Vorhersagen in Konflikt stehen {#forecast-conflict}

Nimm zwei weitere Quellen. Das Radar stützt Regen mit Masse 0.6, die Bodenstation stützt kein Regen mit 0.3, die restliche Masse geht jeweils an die Gesamtmenge. Paarweise Schnitte gibt es nur vier Einträge.

[![Die Fläche jeder Zelle ist das Produkt der Massen beider Quellen.](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

| Radar | Bodenstation | Schnitt | Massenprodukt |
| --- | --- | --- | ---: |
| Regen | kein Regen | leere Menge | 0.18 |
| Regen | Ω | Regen | 0.42 |
| Ω | kein Regen | kein Regen | 0.12 |
| Ω | Ω | Ω | 0.28 |

```pycon
>>> from dstz.evpiece import conjunctive_rule, ds_rule, yager_rule, pcr5_rule
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conjunctive_rule(radar, station)[Element(set())], 2)
0.18
>>> for rule in (ds_rule, yager_rule, pcr5_rule):
...     fused = rule(radar, station)
...     print([round(fused[key], 4) for key in (rain, dry, sky)])
[0.5122, 0.1463, 0.3415]
[0.42, 0.12, 0.46]
[0.54, 0.18, 0.28]

```

- Die Dempster-Regel teilt die nichtleeren Massen durch 0.82. Bei vollständigem Konflikt gibt es keine zu normalisierende Masse, die Funktion wirft `ValueError`.
- Yager übergibt die Konfliktmasse 0.18 an die Gesamtmenge. Enthält der Rahmen auch Schnee, muss man ihn ausdrücklich übergeben: `frame={"rain", "dry", "snow"}`.
- Dubois–Prade gibt jede Konfliktpaarung an die Vereinigung der beiden Fokalelemente weiter. Gibt es im Rahmen Schnee, liefert diese Konfliktpaarung weiterhin nur `{rain, dry}`.
- PCR5 für zwei Quellen teilt die 0.18 im Verhältnis von 0.6 zu 0.3 in 0.12 und 0.06 und addiert sie jeweils zu beiden Seiten zurück.

Wenn jeder Bericht über tausend Fokalelemente verfügt, müssen dann alle Paare aufgeführt werden? [Smets' Matrizenverfahren und schnelle Kombination](matrix.md) zeigt an derselben Vorhersage, wie sich die Schnittbildung in gliedweise Multiplikation umschreiben lässt und wie man aus dem Ergebnis die Konfliktmasse 0.18 zurückgewinnt.

## Wenn beide Vorhersagen in Wahrheit von demselben Radar stammen

Wird dieselbe Nachricht zweimal weitergeleitet, bläht die direkte Fusion als unabhängige Evidenzen die Stützung für Regen von 0.6 auf 0.84 auf. Die vorsichtige Konjunktion zerlegt die Evidenz zuerst in einfache Stützungsfaktoren und nimmt für jeden Faktor das kleinere Gewicht. Wird dieselbe Eingabe wiederholt fusioniert, bleibt das Ergebnis unverändert.

```pycon
>>> from dstz.evpiece import canonical_weights, cautious_rule, from_canonical_weights
>>> weights = canonical_weights(radar)
>>> round(weights[rain], 2)
0.4
>>> restored = from_canonical_weights(weights, sky.value)
>>> [round(source[rain], 2) for source in (restored, ds_rule(radar, radar), cautious_rule(radar, radar))]
[0.6, 0.84, 0.6]

```

Das Gewicht 0.4 bedeutet hier, dass dieser Faktor der Gesamtmenge die Masse 0.4 überlässt. Im Allgemeinen können kanonische Gewichte 1 überschreiten. Die aktuelle Implementierung verlangt, dass beide Seiten denselben Rahmen verwenden und die Masse der Gesamtmenge jeweils strikt größer als null ist. Die vorsichtige Konjunktion behält den Konflikt auf der leeren Menge.

## Einen anderen Rahmen wählen

Wenn die Vorhersage nur das Wetter kennt und die Windstärke noch nicht beobachtet wurde, paart man jedes Wetteratom mit allen Windstärken. Das heißt **leere Erweiterung** (vacuous extension). Projiziert man anschließend auf die Wetterkoordinaten zurück, erhält man die ursprüngliche Verteilung zurück.

```pycon
>>> from dstz.evpiece import vacuous_extension, marginalization, refinement, coarsening
>>> joint = vacuous_extension(forecast, {"calm", "windy"})
>>> marginalization(joint) == forecast
True
>>> mapping = {"rain": {"drizzle", "shower"}, "dry": {"dry"}}
>>> coarsening(refinement(forecast, mapping), mapping) == forecast
True

```

Im Produktrahmen bezeichnet `Element({("rain", "calm")})` eine Menge aus einem Paar-Atom. Direktes Schreiben von `Element(("rain", "calm"))` bezeichnet eine geordnete Permutation und hat eine andere Bedeutung.

## Wenn nur Plausibilitäten vorliegen

Angenommen, dieselbe Beobachtung hat unter Regen und unter Trockenheit die bedingten Plausibilitäten 0.6 und 0.3. Der verallgemeinerte Bayes-Satz gibt dem Singleton Regen die unnormalisierte Masse `0.6 × (1 − 0.3) = 0.42`, der leeren Menge die Masse `0.4 × 0.7 = 0.28`. Nach Beibehaltung der nichtleeren Terme und Normalisierung beträgt die Masse des Singletons Regen `0.42 / 0.72`.

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> likelihoods = {"rain": 0.6, "dry": 0.3}
>>> exact = generalized_bayes(likelihoods)
>>> estimate = monte_carlo_bayes(likelihoods, 10000, seed=42)
>>> round(exact[rain], 4), round(estimate[rain], 4)
(0.5833, 0.5874)

```

Die exakte Methode zählt alle Kombinationen der unsicheren Hypothesen auf. Bei großem Rahmen kann man direkt stichprobenartig ziehen. Standardmäßig werden nur nichtleere Mengen gezogen; mit `normalize=False` wird auch die leere Menge in die Häufigkeit einbezogen. Ein fester `seed` macht eine Stichprobe reproduzierbar, beseitigt aber nicht den Stichprobenfehler.

## Integration und Fusion von Intervallbeobachtungen {#interval-evidence}

Angenommen, die Vorhersage liefert einen möglichen Niederschlagsbereich $[l,r]$ in Millimetern. Auch die linken und rechten Endpunkte selbst sind unsicher. Mit $f(l,r)$ bezeichnet man die gemeinsame Dichte der beiden Endpunkte in der Einheit pro Quadratmillimeter. Auf dem Dreieck $0\leq l\leq r\leq 1$ ergibt die Integration der konstanten Dichte 2 genau 1.

Für den Zielbereich $[a,b]$ summiert die Glaubwürdigkeit `bel` die Intervalle, die vollständig darin liegen. Die folgende Gleichung setzt voraus, dass das Ziel im Träger liegt.

$$
\operatorname{Bel}([a,b])=\int_a^b\int_l^b f(l,r)\,dr\,dl.
$$

Die Plausibilität `pl` summiert die Intervalle mit einem Schnittpunkt mit dem Ziel, die Commonality `q` summiert die Intervalle, die das ganze Ziel überdecken. Unter demselben Vorhersagemodell lassen sich zwei unabhängige Beobachtungen so verstehen, dass jeweils ein Endpunktpaar aus dem Dreieck gezogen wird. Bei der Fusion nimmt man den Schnitt der beiden Intervalle.

```pycon
>>> from dstz import IntervalEvidence
>>> rain_range = IntervalEvidence(0, 1, lambda left, right: 2.0)
>>> round(rain_range.bel(0.25, 0.75), 7), round(rain_range.q(0.25, 0.75), 7)
(0.25, 0.125)
>>> raw = rain_range.combine(rain_range, normalize=False)
>>> round(raw.conflict, 6), round(raw.bel(0, 1), 6)
(0.333333, 0.666667)
>>> fused = rain_range.combine(rain_range)
>>> round(fused.bel(0.25, 0.75), 7), round(fused.pl(0.25, 0.75), 7)
(0.5, 0.8984375)

```

Bei den beiden Beobachtungen fällt `1/3` der Masse auf den leeren Schnitt. Standardmäßig wird nur auf nichtleere Schnittmengen normalisiert; `conflict` hält die Konfliktmenge vor dieser Normalisierung fest. Bei vollständigem Konflikt kann man `normalize=False` übergeben, um das rohe Ergebnis einzusehen.

Nehme nun eine dritte unabhängige Beobachtung hinzu. Drei Intervalle haben einen gemeinsamen Schnitt genau dann, wenn alle drei linken Endpunkte vor allen drei rechten Endpunkten stehen; die Wahrscheinlichkeit gleicher Endpunkte ist null. Ordnet man die sechs Endpunkte von klein nach groß, beträgt die Wahrscheinlichkeit, dass die ersten drei aus verschiedenen Beobachtungen stammen, $(4/5)(2/4)=2/5$. Um den Gesamtkonflikt der drei Beobachtungen zu erhalten, behält man bei jedem Schritt die ursprünglichen Massen.

```pycon
>>> triple = raw.combine(rain_range, normalize=False)
>>> round(triple.bel(0, 1), 6), round(triple.conflict, 6)
(0.4, 0.6)
>>> round(fused.combine(rain_range).conflict, 6)
0.4

```

Die letzte Zeile normalisiert zuerst das nichtleere Ergebnis der ersten beiden Beobachtungen. Kommt die dritte hinzu, beträgt die bedingte Wahrscheinlichkeit der Verträglichkeit $(2/5)/(2/3)=3/5$, der Konflikt dieses Schritts ist $2/5$.

Hier wird [Smets' Glaubensfunktion auf der reellen Achse](https://doi.org/10.1016/j.ijar.2005.04.001) verwendet. `IntervalEvidence` eignet sich für glatte Endpunktdichten auf einem endlichen Bereich. Punktmassen oder Massen auf der ganzen Diagonale müssen gesondert modelliert werden. Bei der numerischen Integration beginnt jede Dimension standardmäßig mit zwei Abschnitten; die Schätzungen der 7-Punkt-Gauss- und der 15-Punkt-Kronrod-Formel werden verglichen und bei großer Abweichung der Abschnitt halbiert. Schmale Spitzen können trotzdem zwischen den Stützstellen liegen; eine größere anfängliche Abschnittszahl `panels` prüft, ob das Ergebnis stabil bleibt.

Bei Zeitstempeln empfiehlt es sich, zuerst einen gemeinsamen Startzeitpunkt abzuziehen und die Endpunkte durch die verstrichenen Sekunden auszudrücken. Der Integrator teilt in lokalen Koordinaten in Abschnitte. Wird beim Addieren des Startpunkts die Verschiebung gerundet, interpoliert er die Dichte an benachbarten Gleitkommakoordinaten linear. Ist eine Spitze schmaler als der Abstand benachbarter Gleitkommazahlen, lässt sich diese Spitze durch die Rückruffunktion kaum beschreiben.

Als Nächstes kann man die [Struktur der Fokalelemente und numerische Backends](structure.md) kennenlernen oder mit dieser Vorhersage den [Fahrbahnzustand ableiten](network.md).
