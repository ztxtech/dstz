# Kontinuierliche Evidenz mit Intervallen darstellen und kombinieren

[`dstz.evpiece.continuous` API](../../../api/evpiece/continuous.md)

## Ein Messintervall durch eine Endpunktverteilung beschreiben {#usage-dstz.evpiece.continuous.IntervalEvidence}

[`IntervalEvidence` · Prinzip und Parameter ansehen](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence)

Gibt jede Messung nur ein Intervall an, bestimmt man zuerst Unter- und Obergrenze aller möglichen Endpunkte und beschreibt dann mit einer Funktion die Dichte des Auftretens der einzelnen Endpunktpaare. Das Beispiel beschränkt die Endpunkte auf `[0, 1]`; der linke Endpunkt darf den rechten nicht überschreiten, daher hat die zulässige Fläche den Inhalt `0.5` und die Gleichverteilungsdichte ist `2`.
`bel(0, 0.5)` liefert `0.25`, also den Anteil von einem Viertel der Intervalle, die vollständig im linken Halbintervall liegen.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(0, 0.5), 6)
0.25

```

## Die Integrationsgenauigkeit einer glatten Dichte anpassen {#usage-dstz.evpiece.continuous.IntervalEvidence.\_\_init\_\_}

[`IntervalEvidence.__init__` · Prinzip und Parameter ansehen](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__)

Berechnen Sie zunächst mit dem Standardwert `panels=2` und verdoppeln Sie dann die Segmentzahl, um zu prüfen, ob die betrachteten Abfrageergebnisse stabil bleiben.
Jedes Segment schätzt den Fehler nach Gauss–Kronrod und wird bei Bedarf adaptiv unterteilt. Bei der Konstruktion werden nur die Abtastpunkte und die drei Eckpunkte geprüft; schmale Spitzen oder lokal negative Werte können dabei unentdeckt bleiben.
Das Beispiel verschiebt den Träger auf `[0, 2]`; die zulässige Fläche der Endpunktpaare wird dann `2`, und mit der konstanten Dichte `0.5` ergibt sich die Gesamtmasse `1`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 2, lambda l, r: 0.5, panels=3)
>>> round(e.bel(0, 2), 8)
1.0

```

## Dichte und Intervallmasse unterscheiden {#usage-dstz.evpiece.continuous.IntervalEvidence.density}

[`IntervalEvidence.density` · Prinzip und Parameter ansehen](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density)

Beim Prüfen einer benutzerdefinierten Dichtefunktion übergibt man ein Paar von Endpunkten. Das Beispiel liefert bei `(0.2, 0.8)` den Wert `2.0`.
Eine Dichte kann größer als 1 sein; die Wahrscheinlichkeit eines einzelnen Endpunktpaars bleibt null. Um die Masse in einem Bereich zu berechnen, verwendet man `bel`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda l, r: 2).density(0.2, 0.8)
2.0

```

## Die Masse berechnen, die vollständig im Zielbereich liegt {#usage-dstz.evpiece.continuous.IntervalEvidence.bel}

[`IntervalEvidence.bel` · Prinzip und Parameter ansehen](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel)

`bel` verwendet man, wenn das gesamte Messintervall im zulässigen Intervall liegen muss. Das Beispiel fragt `[-1, 0.5]` ab;
die Endpunkte können nur in `[0, 1]` liegen, der wirksame Bereich ist also `[0, 0.5]`. Der Rückgabewert `0.25`
zählt nur Intervalle, deren linker und rechter Endpunkt beide in diesem Bereich liegen; Intervalle, die `0.5` überschreiten, werden nicht gezählt.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(-1, 0.5), 6)
0.25

```

## Die Masse berechnen, die das Abfrageintervall an mindestens einem Punkt überschneidet {#usage-dstz.evpiece.continuous.IntervalEvidence.pl}

[`IntervalEvidence.pl` · Prinzip und Parameter ansehen](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl)

Will man wissen, ob das Messintervall einen bestimmten Wert enthalten kann, verwendet man diesen Wert für beide Endpunkte der Abfrage.
Im Beispiel deckt die Hälfte der Intervalle `0.5` ab, daher liefert `pl(0.5, 0.5)` den Wert `0.5`.
Für dieselben Daten ist `bel(0.5, 0.5)` null, weil eine stetige Dichte keine Masse auf diesem Punkt konzentriert.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> ranges = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(ranges.pl(0.5, 0.5), 6), ranges.bel(0.5, 0.5)
(0.5, 0.0)

```

## Die Masse der Fokalelemente abfragen, die das gesamte Zielintervall enthalten {#usage-dstz.evpiece.continuous.IntervalEvidence.q}

[`IntervalEvidence.q` · Prinzip und Parameter ansehen](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q)

`q` verwendet man, wenn eine Messung zugleich alle Werte von `0.25` bis `0.75` umfassen soll.
Der linke Endpunkt kann nur in `[0, 0.25]` liegen, der rechte nur in `[0.75, 1]`.
Im Beispiel beträgt die Dichte `2`, die zulässigen Intervalle nehmen daher `2 × 0.25 × 0.25 = 0.125` ein.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).q(0.25, 0.75), 6)
0.125

```

## Den Konfliktanteil nach der Kombination prüfen {#usage-dstz.evpiece.continuous.IntervalEvidence.combine}

[`IntervalEvidence.combine` · Prinzip und Parameter ansehen](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine)

Verwenden zwei unabhängige Quellen dieselbe Endpunktverteilung, lässt sich die Kombination mit demselben Verteilungsobjekt vorführen. Im Beispiel schneiden sich ein Drittel der
Intervallpaare nicht. Mit `normalize=False` beträgt die nichtleere Masse über den gesamten Träger etwa `0.666667`.
Nach der standardmäßigen Normalisierung ist dieser Wert `1.0`; der Konflikt vor der Normalisierung bleibt über `conflict` ablesbar.
Bei hohem Konflikt kann `conflict` wegen der Gleitkommagenauigkeit den Wert `1.0` anzeigen. Commonality und Ableitungen werden Ebene für Ebene zusammengeführt;
die Segmentzahl ist der größere Wert der beiden Quellen.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> source = IntervalEvidence(0, 1, lambda left, right: 2)
>>> raw = source.combine(source, normalize=False)
>>> normalized = source.combine(source)
>>> round(raw.bel(0, 1), 6), round(normalized.bel(0, 1), 6)
(0.666667, 1.0)
>>> round(normalized.conflict, 6)
0.333333

```

## Interne Implementierung

Diese Hilfsfunktionen dienen zum Lesen des Quellcodes und zum Debuggen.

### Den Typ von Intervall-Daten prüfen {#usage-dstz.evpiece.continuous._finite}

[`_finite` · Prinzip und Parameter ansehen](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite)

Wenn Endpunkte oder Dichten einen Fehler melden, prüfen Sie zuerst den eingelesenen Wert für sich. Das Beispiel wandelt die Ganzzahl `2` in `2.0` um.
Ist die Eingabe eine boolesche Marke oder unendlich, sollte man in den Rohaufzeichnungen nach der Ursache suchen.

```pycon
>>> from dstz.evpiece.continuous import _finite
>>> _finite(2)
2.0

```

### Über einen einzelnen Endpunkt integrieren {#usage-dstz.evpiece.continuous.IntervalEvidence._integrate}

[`IntervalEvidence._integrate` · Prinzip und Parameter ansehen](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate)

Beim Debuggen der Endpunktintegration prüft man zuerst mit einer von Hand berechenbaren Funktion einer Variablen die Grenzen. Das Beispiel integriert `x` von 0 bis 1;
der Rückgabewert `0.5` entspricht der Fläche des Dreiecks zwischen der Geraden und der horizontalen Achse.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda l, r: 2)
>>> round(e._integrate(lambda x: x, 0, 1), 8)
0.5

```

### Die Dichte an Integrationsknoten prüfen {#usage-dstz.evpiece.continuous.IntervalEvidence._value}

[`IntervalEvidence._value` · Prinzip und Parameter ansehen](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value)

Der Integrator hat die Reihenfolge von linkem und rechtem Endpunkt bereits festgelegt; zu prüfen ist nur der von der Rückruffunktion gelieferte Zahlenwert.

```pycon
>>> from dstz import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda x, y: 6 * x)._value(0.5, 0.8)
3.0

```

### Kleine Intervalle weit entfernt vom Nullpunkt behandeln {#usage-dstz.evpiece.continuous.IntervalEvidence._sample}

[`IntervalEvidence._sample` · Prinzip und Parameter ansehen](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample)

Der Ursprung sei ein sehr großer Zeitstempel. Werden beim Addieren des Messoffsets die niedrigen Bits gerundet, stellt man den linearen Verlauf über die Dichte an benachbarten Koordinaten wieder her. Das Gitter wird entlang der Diagonalen von links unten nach rechts oben unterteilt, sodass an jedem Abtastpunkt der linke Endpunkt nicht größer als der rechte ist. Bei Dichten mit sehr großer Krümmung empfiehlt es sich, den Zeitstempel zunächst in Sekunden relativ zum Startpunkt umzurechnen.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(1e9, 1e9 + 1, lambda x, y: 6 * (x - 1e9))
>>> round(e._sample(1e9, 0.1, 1e9, 0.2), 10)
0.6

```

### Über den linken Endpunkt des Schnitts integrieren {#usage-dstz.evpiece.continuous.IntervalEvidence._left_mass}

[`IntervalEvidence._left_mass` · Prinzip und Parameter ansehen](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass)

Als lokaler Ursprung dient `a`. Die Länge des Integrationsintervalls ergibt sich direkt aus der Differenz der Endpunkte; der Ursprung wird erst beim Aufruf der Dichtefunktion wieder addiert. So bleiben die Abstände der Unterteilungsknoten auch bei großem `a` erhalten.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._left_mass(0, 0.5, None), 6)
0.75

```

### Die Masse eines schmalen Abfrageintervalls prüfen {#usage-dstz.evpiece.continuous.IntervalEvidence._slice}

[`IntervalEvidence._slice` · Prinzip und Parameter ansehen](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice)

Die erste Gruppe wird direkt integriert, um die Subtraktion zweier nahezu gleicher Commonality-Werte zu vermeiden. Im Beispiel wird der linke Endpunkt auf `0.25` festgelegt und
über den rechten Endpunkt von `0.25` bis `0.75` integriert; man erhält die Randdichte `1`.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._slice(0, 0.25, 0.75)[1], 6)
1.0

```

### Die lokale Dichte mehrfacher Kombinationen prüfen {#usage-dstz.evpiece.continuous.IntervalEvidence._terms}

[`IntervalEvidence._terms` · Prinzip und Parameter ansehen](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms)

Man wählt Endpunkte im Träger des Schnitts und liest den letzten Term mit `density` aus. Die unnormalisierte Dichte zweier gleichverteilter Quellen
ist $16x(1-y)$ und beträgt an $(0.25,0.75)$ den Wert 1.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(e.combine(e, False).density(0.25, 0.75), 6)
1.0

```

### Eine Einpunktabfrage prüfen {#usage-dstz.evpiece.continuous._interval}

[`_interval` · Prinzip und Parameter ansehen](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval)

Für eine Einpunktabfrage übergibt man beiden Endpunkten denselben Wert. Im Beispiel werden beide `1` in `1.0` umgewandelt,
das Intervall bleibt gültig. Ein Reihenfolgefehler tritt nur aus, wenn der linke Endpunkt größer als der rechte ist.

```pycon
>>> from dstz.evpiece.continuous import _interval
>>> _interval(1, 1)
(1.0, 1.0)

```
