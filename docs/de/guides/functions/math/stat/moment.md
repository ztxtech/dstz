# Entropie, Informationsgehalt und Momente berechnen

[`dstz.math.stat.moment` API](../../../../api/math/stat/moment.md)

## Den gewichteten Mittelwert des quadrierten Informationsgehalts berechnen {#usage-dstz.math.stat.moment.high_order_moment}

[`high_order_moment` · Prinzip und Parameter ansehen](../../../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment)

Soll eine hohe Informationsmenge in der Statistik stärker wiegen, wählt man den Informationsgehalt als Wertfunktion und setzt die Ordnung auf 2.
Im Beispiel betragen die Informationsgehalte der drei Fokalelemente 1, 2 und 2; nach dem Quadrieren in Bit und Gewichtung mit der Masse ergibt sich 2.5.
Wenn die Schwankung des Informationsgehalts um den Mittelwert interessiert, verwendet man stattdessen information_var, das zuerst den Mittelwert abzieht.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import high_order_moment, information_content
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> high_order_moment(ev, information_content, 2)
2.5
>>> high_order_moment({}, information_content, 1)
0

```

## Die Unsicherheit messen, solange die Kandidatenklassen noch nicht unterschieden sind {#usage-dstz.math.stat.moment.deng_entropy}

[`deng_entropy` · Prinzip und Parameter ansehen](../../../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy)

Kann eine Aufzeichnung nur festlegen, dass die Klasse zwischen A und B liegt, gibt man die ganze Masse der Menge, die beide enthält.
Diese Menge hat drei nichtleere Teilmengen, daher beträgt die Deng-Entropie selbst bei nur einem Fokalelement etwa 1.585 Bit.
Vor der Eingabe entfernt man Einträge mit Masse null, sonst meldet die Berechnung des Informationsgehalts eines einzelnen Fokalelements einen Fehler.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import deng_entropy
>>> round(deng_entropy({Element({'A', 'B'}): 1.0}), 4)
1.585
>>> deng_entropy({})
0

```

## Die maximale Deng-Entropie direkt aus der Atomanzahl berechnen {#usage-dstz.math.stat.moment.max_deng_entropy}

[`max_deng_entropy` · Prinzip und Parameter ansehen](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy)

Um die Entropie einer Mengenevidenz mit der theoretischen Obergrenze zu vergleichen, übergibt man die Atomanzahl des ganzen Rahmens.
Drei Atome entsprechen 19 gleichmäßig gewichteten Zuständen. Braucht man zusätzlich die optimalen Massen jeder Menge,
kann man auf einem kleinen Rahmen `max_deng_entropy_distribution` aufrufen.

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy
>>> [round(max_deng_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 2.3219, 4.2479]

```

## Die Streuung der Masse über verschiedene Fokalelemente vergleichen {#usage-dstz.math.stat.moment.shannon_entropy}

[`shannon_entropy` · Prinzip und Parameter ansehen](../../../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy)

Interessiert nur, auf wie viele verschiedene Optionen die Masse verteilt ist und ob die Verteilung gleichmäßig ist, nimmt man jede Option als einen Schlüssel.
Im folgenden Beispiel macht jede der beiden Einzelklassen die Hälfte aus, die Entropie beträgt 1 Bit.
Legt man die gesamte Masse dagegen auf eine einzige Menge, die beide Klassen enthält, bleibt hier nur eine Option übrig und die Entropie sinkt auf null.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import shannon_entropy
>>> shannon_entropy({Element('A'): 0.5, Element('B'): 0.5})
1.0

```

## Quantifizieren, wie viel Auswahl jede Evidenz offen lässt {#usage-dstz.math.stat.moment.nonspecificity}

[`nonspecificity` · Prinzip und Parameter ansehen](../../../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity)

Kann ein Annotator nur eine Gruppe von Ersatzkandidaten angeben, setzt man diese Kandidaten in dieselbe Menge und behält deren gesamte Masse.
Im Beispiel entfällt die ganze Masse auf eine Menge mit zwei Optionen, die Unspezifität beträgt 1 Bit.
Teilt man sie auf zwei Einzelklassen mit je der Hälfte auf, lässt jede Evidenz nur eine Wahl übrig und dieses Maß wird null.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import nonspecificity
>>> nonspecificity({Element({'A', 'B'}): 1.0})
1.0

```

## Die Unsicherheit geordneter Evidenz bewerten {#usage-dstz.math.stat.moment.rps_entropy}

[`rps_entropy` · Prinzip und Parameter ansehen](../../../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy)

Beim Aufzeichnen eines Rangfolgeergebnisses speichert man die Reihenfolge als Tupel und teilt umgekehrten Reihenfolgen jeweils eigene Massen zu.
Im Beispiel entfällt die ganze Masse auf das Tupel, in dem A vor B steht; diese beiden Atome können zwei Permutationen mit einem Element und zwei vollständige Permutationen bilden.
Vier innere Zustände entsprechen 2 Bit; bei der Berechnung muss man diese eine Aufzeichnung nicht von Hand in vier Einträge zerlegen.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import rps_entropy
>>> rps_entropy({Element(('A', 'B')): 1.0})
2.0

```

## Die Entropieobergrenze bei Erhalt der Permutationsreihenfolge berechnen {#usage-dstz.math.stat.moment.max_rps_entropy}

[`max_rps_entropy` · Prinzip und Parameter ansehen](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy)

Übergib die Gesamtzahl der Atome, die in eine Reihenfolge gebracht werden können. Bei drei Atomen beträgt die Zahl der nach Längen gruppierten inneren Zustände
`3 × 1 + 6 × 4 + 6 × 15 = 117`. Möchte man die optimalen Massen jeder Reihenfolge sehen,
kann man auf einem kleinen Rahmen `max_rps_entropy_distribution` aufrufen.

```pycon
>>> from dstz.math.stat.moment import max_rps_entropy
>>> [round(max_rps_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 3.3219, 6.8704]

```

## Prüfen, wie stark sich die Informationsgehalte verschiedener Fokalelemente unterscheiden {#usage-dstz.math.stat.moment.information_var}

[`information_var` · Prinzip und Parameter ansehen](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

Vergleicht man zwei Verteilungen mit ähnlichem mittlerem Informationsgehalt, prüft man zuerst, ob sich beide zu 1 summieren, und vergleicht dann die Varianz des Informationsgehalts.
Im Beispiel betragen die Informationsgehalte der drei Einzelklassen 1, 2 und 2 Bit; alle weichen um einen halben Bit vom gewichteten Mittel 1.5 ab, daher beträgt die Varianz 0.25 Quadratbit.
Eine leere Abbildung liefert ebenfalls null; sieht man eine Varianz von null, sollte man zuerst prüfen, ob die Eingabe überhaupt Daten enthält.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_var
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> information_var(ev)
0.25
>>> information_var({})
0

```

## Den Informationsgehalt eines Einzelklassenereignisses und eines geordneten Ereignisses vergleichen {#usage-dstz.math.stat.moment.information_content}

[`information_content` · Prinzip und Parameter ansehen](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_content)

Zuerst legt man fest, welche inneren Zustände gezählt werden, dann übergibt man die Masse dieses Fokalelements in der ursprünglichen Verteilung.
Bei gleicher Masse 0.5 hat die Einzelklasse A nur einen inneren Zustand, der Informationsgehalt beträgt 1 Bit.
Wählt man für die geordneten A und B einen Permutationsgenerator, erhöhen vier innere Zustände den Informationsgehalt auf 3 Bit; mit der standardmäßigen Potenzmenge fehlt eine Reihenfolge.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_content
>>> information_content(Element('A'), 0.5)
1.0
>>> from dstz.element.permutation import permutation_set
>>> information_content(Element(('A', 'B')), 0.5, event_generator=permutation_set)
3.0

```

## Fokalelemente finden, deren Informationsgehalt über dem Mittel der Verteilung liegt {#usage-dstz.math.stat.moment.central_information_content}

[`central_information_content` · Prinzip und Parameter ansehen](../../../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content)

Man entnimmt Fokalelement und zugehörige Masse aus derselben Massenzuweisung und behält die vollständige Verteilung zur Berechnung des Mittelwerts.
Gibt es nur eine Einzelklasse, ist die Abweichung null. Im zweiten Beispiel beträgt der Informationsgehalt von A 1 Bit und liegt unter dem Mittel 1.5, das Ergebnis ist also minus 0.5 Bit.
Um Einträge mit überdurchschnittlichem Informationsgehalt auszuwählen, behält man die Fokalelemente mit positiver Abweichung.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import central_information_content
>>> central_information_content(Element('A'), 1, {Element('A'): 1})
0.0
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> central_information_content(Element('A'), 0.5, ev)
-0.5

```

## Interne Implementierung

Diese Hilfsfunktionen dienen zum Lesen des Quellcodes und zum Debuggen.

### Den Eingabebereich der maximalen Entropie prüfen {#usage-dstz.math.stat.moment._check_frame_size}

[`_check_frame_size` · Prinzip und Parameter ansehen](../../../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size)

Zuerst zählt man in den Daten die verschiedenen Atome und berechnet dann die Obergrenze. Bei nur einem Atom gibt es noch einen zulässigen Zustand;
ein leerer Rahmen hat kein nichtleeres Fokalelement, dem positive Masse zugeteilt werden könnte.

```pycon
>>> from dstz.math.stat.moment import _check_frame_size
>>> _check_frame_size(1) is None
True

```

### Beim Nachvollziehen von Entropieberechnungen übersprungene Einträge mit Masse null finden {#usage-dstz.math.stat.moment._positive_items}

[`_positive_items` · Prinzip und Parameter ansehen](../../../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items)

Beim Debuggen statistischer Funktionen durchläuft man diesen internen Generator und sieht, welche Einträge tatsächlich in die Summe eingehen.
Im Beispiel hat A die Masse null, die Ausgabe enthält nur B mit Masse 1; eine leere Abbildung liefert keinen Ausgabeeintrag.
Will man die ganze Eingabe prüfen, muss man bis zum Ende iterieren; ungültige Werte späterer Einträge melden sich erst beim Lesen.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import _positive_items
>>> ev = {Element('A'): 0.0, Element('B'): 1.0}
>>> [(key.value, mass) for key, mass in _positive_items(ev)]
[('B', 1.0)]
>>> list(_positive_items({}))
[]

```

### Die Zahl der inneren Zustände eines Permutations-Fokalelements prüfen {#usage-dstz.math.stat.moment._rps_state_count}

[`_rps_state_count` · Prinzip und Parameter ansehen](../../../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count)

Übergib die Anzahl der verschiedenen Atome im Fokalelement. Drei Atome bilden 3 Permutationen mit einem Element,
6 mit zwei Elementen und 6 vollständige Permutationen, zusammen 15.

```pycon
>>> from dstz.math.stat.moment import _rps_state_count
>>> [_rps_state_count(k) for k in range(4)]
[0, 1, 4, 15]

```
