# Evidenz aus Beobachtungen erzeugen oder abtasten

[`dstz.evpiece.sampling` API](../../../api/evpiece/sampling.md)

## Die Masse der Mengen aus den bedingten Likelihoods einer Beobachtung berechnen {#usage-dstz.evpiece.sampling.generalized_bayes}

[`generalized_bayes` · Prinzip und Parameter ansehen](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes)

Tragen Sie für jede Hypothese die Likelihood der Beobachtung unter dieser Hypothese ein; die Einträge müssen sich nicht zu 1 addieren.
Im Beispiel ist A sicher und B hat eine Chance von 0.2, hinzuzukommen; daher erhält die Menge, die nur A enthält, 0.8.
Im zweiten Beispiel liest man nach Ausschalten der Normalisierung 0.75 für die leere Menge ab, was zur Prüfung der Möglichkeit geeignet ist, dass alle Hypothesen ausfallen.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import generalized_bayes
>>> generalized_bayes({'甲': 1, '乙': 0.2})[Element({'甲'})]
0.8
>>> generalized_bayes({'甲': 0.25}, normalize=False)[Element(set())]
0.75

```

## Direkt gültige Stichproben ziehen, wenn nichtleere Ereignisse selten sind {#usage-dstz.evpiece.sampling.monte_carlo_bayes}

[`monte_carlo_bayes` · Prinzip und Parameter ansehen](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes)

Wenn nur der Fall von Interesse ist, dass mindestens eine Hypothese zutrifft, behalten Sie die Standardnormalisierung bei und notieren Sie Stichprobenzahl und Seed.
Im Beispiel ist die ursprüngliche Likelihood von A äußerst klein, aber A ist die einzige mögliche ausgewählte Hypothese; zehn gültige Stichproben ergeben alle A,
daher beträgt die bedingte Häufigkeit 1.0. Um die Häufigkeit zu schätzen, mit der alle Hypothesen ausfallen, schaltet man die Normalisierung aus.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import monte_carlo_bayes
>>> monte_carlo_bayes({'甲': 1e-30}, 10, seed=7)[Element({'甲'})]
1.0

```

## Eine Gruppe von Fokalelementstichproben mit der Zielproportion erzeugen {#usage-dstz.evpiece.sampling.sample_focals}

[`sample_focals` · Prinzip und Parameter ansehen](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals)

Für die Untersuchung zufälliger Schwankungen verwendet man unabhängige Stichproben; zur Herstellung kleiner Demonstrationsdaten kann man nach Häufigkeit zuteilen.
Im ersten Beispiel gibt es nur A, die gezogene Menge entspricht der Erwartung, daher gibt die Ausgabe True.
Im zweiten Beispiel erhält A drei Viertel der Masse; von vier Plätzen werden genau drei an A verteilt, der Zufallsseed beeinflusst nur die Reihenfolge dieser Charge.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import sample_focals
>>> sample_focals(Evidence({Element('甲'): 1.0}), 1)[0].value == {'甲'}
True
>>> source = Evidence({Element('甲'): 0.75, Element('乙'): 0.25})
>>> sample_focals(source, 4, quantization=True, seed=1).count(Element({'甲'}))
3

```

## Den Durchschnitt zweier Berichte mit endlich vielen Stichproben schätzen {#usage-dstz.evpiece.sampling.monte_carlo_conjunctive}

[`monte_carlo_conjunctive` · Prinzip und Parameter ansehen](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive)

Wenn gleichzeitig die Konfliktproportion geschätzt werden soll, verwendet man die standardmäßige unabhängige Stichprobenziehung und behält die leere Menge.
Im Beispiel stützen beide Berichte nur A, die Schnittmengen beider Stichprobenpaare sind A, daher beträgt die empirische Masse 1.0.
Sind kompatible Stichproben selten und wird nur das normalisierte Ergebnis benötigt, kann man Normalisierung und Importance-Sampling gleichzeitig einschalten.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import monte_carlo_conjunctive
>>> ev = Evidence({Element('甲'): 1.0})
>>> monte_carlo_conjunctive(ev, ev, 2)[Element({'甲'})]
1.0

```

## Aus wenigen Beobachtungen die noch unentschiedene Masse behalten {#usage-dstz.evpiece.sampling.from_histogram}

[`from_histogram` · Prinzip und Parameter ansehen](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram)

Tragen Sie zuerst alle möglichen Klassen in die Zähltabelle ein, auch wenn eine Klasse noch nicht aufgetreten ist.
Im Beispiel werden zwei Regenfälle und null Trockenperioden beobachtet; die Priorstärke beträgt 2, daher erhält Regen 0.5,
und die restlichen 0.5 bleiben in der Gesamtmenge. Streicht man den Eintrag für Trockenheit, verschmilzt Regen mit der Gesamtmenge und das Ergebnis wird 1.0.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import from_histogram
>>> from_histogram({"rain": 2, "dry": 0}, strength=2)[Element({"rain"})]
0.5

```

## Interne Implementierung

Diese Hilfsfunktionen dienen zum Lesen des Quellcodes und zum Debuggen.

### Likelihood-Werte in einer externen Tabelle prüfen {#usage-dstz.evpiece.sampling._probability}

[`_probability` · Prinzip und Parameter ansehen](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability)

Bestätigen Sie vor der Stichprobenziehung, dass die Eingabe eine Zahl zwischen null und eins ist; Prozentangaben sind zuvor durch hundert zu teilen.
Im Beispiel wird die ganze Zahl 1 in die Gleitkommazahl 1.0 umgewandelt, was sichere Auswahl bedeutet. Auch wenn ein boolesches Flag wie 1 erscheint,
muss seine Bedeutung zuerst bestätigt werden; es darf nicht direkt als Wahrscheinlichkeit übergeben werden.

```pycon
>>> from dstz.evpiece.sampling import _probability
>>> _probability(1)
1.0

```

### Ermitteln, welche Hypothesen zufällig gezogen werden müssen {#usage-dstz.evpiece.sampling._split_likelihoods}

[`_split_likelihoods` · Prinzip und Parameter ansehen](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods)

Listen Sie zuerst jede Hypothese mit ihrer bedingten Likelihood auf und entscheiden Sie dann, ob nur nichtleere Ergebnisse von Interesse sind.
Im Beispiel ist A sicher und B unmöglich ausgewählt, daher enthält der erste Eintrag nur A und der zweite eine leere Liste;
anschließend müssen keine weiteren Hypothesen gezogen werden. Sind alle Likelihoods null, kann man nur fortsetzen, wenn die leere Menge behalten wird.

```pycon
>>> from dstz.evpiece.sampling import _split_likelihoods
>>> _split_likelihoods({'甲': 1, '乙': 0}, True)
({'甲'}, [])

```

### Prüfen, ob Stichprobenkandidaten und Gewichte übereinstimmen {#usage-dstz.evpiece.sampling._population}

[`_population` · Prinzip und Parameter ansehen](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._population)

Bei ungewöhnlichen Stichprobenergebnissen prüfen Sie, ob jedes Fokalelement mit positiver Masse und sein Gewicht an derselben Position in beiden Listen erscheinen.
Im Beispiel gibt es nur den Kandidaten A, die zweite Liste enthält nur 1.0, und jede Stichprobe sollte A treffen.
Wenn die Kandidaten umgeordnet werden, müssen die zugehörigen Gewichte mitbewegt werden.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import _population
>>> _population(Evidence({Element('甲'): 1.0}))[1]
[1.0]

```

### Für ein Stichprobenexperiment eine eigenständige Zufallsquelle vorbereiten {#usage-dstz.evpiece.sampling._generator}

[`_generator` · Prinzip und Parameter ansehen](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator)

Bei explorativen Versuchen kann das System den Seed automatisch initialisieren; für reproduzierbare Experimente sollte man hingegen einen ganzzahligen Seed und die Kandidatenreihenfolge festlegen.
Im Beispiel zeigt True, dass ein eigenständiger Generator erhalten wurde, aber noch keine Stichprobe gezogen ist.
Innerhalb eines Experiments sollte dieser Generator für aufeinanderfolgende Stichproben wiederverwendet werden; ein Neubau mit demselben Seed wiederholt die Sequenz vom Anfang.

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _generator
>>> isinstance(_generator(1, None), random.Random)
True

```

### Den Beitrag jedes Treffers bei der bedingten Stichprobenziehung prüfen {#usage-dstz.evpiece.sampling._conditional_hits}

[`_conditional_hits` · Prinzip und Parameter ansehen](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits)

Bereiten Sie für eine Charge bereits gezogener linker Fokalelemente die rechten Kandidaten und die zugehörigen Gewichte vor; ausgewählt wird nur unter den kompatiblen Einträgen.
Im Beispiel gibt es auf beiden Seiten nur Rot, die kompatible Masse ist 1.0, daher beträgt die gewichtete Häufigkeit eines Treffers ebenfalls 1.0.
Wenn nur ein Teil der rechten Masse mit der linken Seite kompatibel ist, ist der Beitrag jedes Treffers kleiner als 1; am Ende muss noch gemeinsam normalisiert werden.

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _conditional_hits
>>> focal = frozenset({"red"})
>>> _conditional_hits([focal], ([focal], [1.0]), random.Random(1))[focal]
1.0

```
