# Multivariate Inferenz und Zustandsvorhersage

## Straßenzustand aus Regenevidenz ableiten

Die Wetterstation vergibt Masse 0.8 für „Regen“; die restliche 0.2 sagt nur, dass es regnen oder nicht regnen kann.
In diesem vereinfachten Szenario ist die Straße bei Regen nass und ohne Regen trocken. Beide zulässigen Fälle werden in dasselbe Fokalelement gelegt,
was ausdrückt, dass nur diese Beziehung bekannt ist und noch keiner der beiden Fälle ausgewählt wurde.

[![Regen bedeutet eine nasse Straße. Kein Regen bedeutet eine trockene Straße.](../assets/wet-road.png){ .lesson-figure }](../assets/wet-road.png)

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece import infer_marginal
>>> weather = Evidence({Element({'雨'}): 0.8, Element({'雨', '晴'}): 0.2})
>>> road = Evidence({Element({('雨', '湿'), ('晴', '干')}): 1.0})
>>> factors = [(('天气',), weather), (('天气', '路面'), road)]
>>> result = infer_marginal(factors, ('路面',))
>>> result[Element({'湿'})], result[Element({'湿', '干'})]
(0.8, 0.2)
>>> joint = infer_marginal(factors, ('路面', '天气'))
>>> joint[Element({('湿', '雨')})]
0.8

```

Einzelne Variablen verwenden Atommengen, mehrere Variablen Tupelmengen. Die Spaltenreihenfolge jeder Zeile entspricht den Variablennamen des Faktors,
und die Ausgabe folgt der Abfragereihenfolge. Gleichnamige Variablen müssen dieselbe Wertkonvention verwenden. Die Massen jeder Evidenz summieren sich zu eins.

## Konflikt prüfen

Behauptet ein Straßensensor, die Straße sei trocken, so steht er im Konflikt mit dem Teil der Evidenz der Wetterstation, der den Regen ausdrücklich stützt.
Prüfen Sie zuerst mit `normalize=False` die Masse der leeren Menge und entscheiden Sie dann, ob das normalisierte Ergebnis verwendet wird.

```pycon
>>> observed = factors + [(('路面',), Evidence({Element({'干'}): 1.0}))]
>>> raw = infer_marginal(observed, ('路面',), normalize=False)
>>> raw[Element(set())], raw[Element({'干'})]
(0.8, 0.2)
>>> infer_marginal(observed, ('路面',))[Element({'干'})]
1.0

```

Die normalisierte 1.0 spiegelt nur die verbleibenden 0.2 wider. Konflikte aller Komponenten werden in der leeren Menge gezählt, auch die von Komponenten,
die nicht mit den abgefragten Variablen verbunden sind. Bei vollständigem Konflikt lässt sich nur das unnormalisierte Ergebnis betrachten; der Standardaufruf wirft `ValueError`.

Fassen Sie nur Evidenz mit endlichen Mengen zusammen, die für die Konjunktion geeignet ist. Die wiederholte Verwendung derselben Quelle zählt die Evidenz mehrfach. Zwischenrelationen in dichten Netzwerken können groß sein, und die Reihenfolge der Faktoren beeinflusst den Rechenaufwand. Produkte sehr kleiner Massen können den Bereich der Gleitkommadarstellung verlassen. Wird nur das normalisierte Ergebnis benötigt, rufen Sie direkt den Standardmodus auf; er rechnet im Logarithmusbereich.

## Den nächsten Zeitpunkt vorhersagen

Angenommen, wenn es heute regnet, beträgt die Masse dafür, dass es morgen weiterregnet, 0.75 und die Masse für Aufklaren 0.25. Ist es heute klar, ist es morgen bestimmt klar. Die heutige Vorhersage lässt 0.2 für beide Wetterarten übrig; wie berechnet man, wohin dieser Teil morgen geht?

```pycon
>>> from dstz.evpiece import markov_predict
>>> transitions = {
...     "雨": Evidence({Element({"雨"}): 0.75, Element({"晴"}): 0.25}),
...     "晴": Evidence({Element({"晴"}): 1.0}),
... }
>>> tomorrow = markov_predict(weather, transitions)
>>> [round(tomorrow[Element(key)], 2) for key in ({"雨"}, {"晴"}, {"雨", "晴"})]
[0.6, 0.25, 0.15]

```

Die 0.8, die den Regen heute ausdrücklich stützen, werden auf Regen und Klar von morgen aufgeteilt, was 0.6 bzw. 0.2 ergibt. Für die 0.2, die heute nicht unterschieden werden kann, bildet man die Vereinigung der Nachfolger beider Zustände. Davon gehen 0.05 aus zwei Übergängen hervor, die beide auf Klar zeigen, und die übrigen 0.15 bleiben ununterscheidbar. So erhält man 0.6, 0.25 und 0.15.

`markov_predict` eignet sich, wenn für jeden Zustand die Nachfolgerevidenz gegeben ist und die Übergänge unabhängig sind. Ist stattdessen die Menge zulässiger gemeinsamer Werte mehrerer Variablen bekannt, beschreiben Sie diese Nebenbedingungen direkt mit [infer_marginal](../api/evpiece/network.md).
