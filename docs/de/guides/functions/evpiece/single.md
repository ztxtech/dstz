# Diskontierung und Wahrscheinlichkeitsumwandlung

[`dstz.evpiece.single` API](../../../api/evpiece/single.md)

## Die Stützung eines zusammengesetzten Ereignisses auf einzelne Klassen verteilen {#usage-dstz.evpiece.single.pignistic_probability_transformation}

[`pignistic_probability_transformation` · Prinzip und Parameter ansehen](../../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation)

Wenn für jede Klasse ein erwarteter Nutzen berechnet werden soll, kann man die Masse zusammengesetzter Fokalelemente zuvor gleichmäßig auf die Mitglieder verteilen.
Im ersten Beispiel hat A bereits 0.4 und erhält zusätzlich 0.3, sodass A und B jeweils 0.7 und 0.3 bekommen.
Im zweiten Beispiel wird zuerst der Konflikt von 0.8 ausgeschlossen; A hat im verbleibenden Anteil 1.0. Bei der Berichterstattung sollte zugleich angegeben werden, wie viel Konflikt ausgeschlossen wurde.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import pignistic_probability_transformation
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> {str(k): round(v, 2) for k, v in pignistic_probability_transformation(ev).items()}
{'A': 0.7, 'B': 0.3}
>>> source = Evidence({Element(set()): 0.8, Element('A'): 0.2})
>>> pignistic_probability_transformation(source, normalize_conflict=True)[Element('A')]
1.0

```

## Aus vorhandenen Berichten die aufgetretenen Klassen zusammentragen {#usage-dstz.evpiece.single.get_fod}

[`get_fod` · Prinzip und Parameter ansehen](../../../api/evpiece/single.md#dstz.evpiece.single.get_fod)

Prüfen Sie beim Importieren von Daten zuerst, ob zusammengesetzte Klassen als Menge dargestellt sind. Im Beispiel liefert die Menge zwei Klassen A und B,
der String AB dagegen nur eine Klasse. Enthält der fachliche Katalog weitere nie aufgetretene Klassen,
sollten spätere Operationen, die den vollständigen Rahmen benötigen, direkt den fachlichen Katalog verwenden.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import get_fod
>>> sorted(get_fod(Evidence({Element({'A', 'B'}): 1.0})))
['A', 'B']
>>> sorted(get_fod(Evidence({Element('AB'): 1.0})))
['AB']

```

## Die Einzelpunktstützung entsprechend der Glaubwürdigkeit der Informationsquelle verringern {#usage-dstz.evpiece.single.shafer_discounting}

[`shafer_discounting` · Prinzip und Parameter ansehen](../../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting)

Wenn Sie beschließen, achtzig Prozent der Stützung einer Quelle zu behalten, setzen Sie den Glaubwürdigkeitsgrad auf 0.8 und prüfen Sie, ob die Gesamtmenge alle möglichen Klassen enthält.
Im Beispiel sinkt A von 0.6 auf 0.48; die Masse der Gesamtmenge wird zuerst skaliert und erhält dann 0.2 dazu, sodass sie schließlich 0.52 beträgt.
Der hinzugekommene Teil bedeutet, dass die Klasse noch nicht bestimmt werden kann, und darf nicht vollständig B zugerechnet werden.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import shafer_discounting
>>> ev = Evidence({Element({'A'}): 0.6, Element({'A', 'B'}): 0.4})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in shafer_discounting(ev, 0.8).items())
[(['A'], 0.48), (['A', 'B'], 0.52)]

```

## Anzeigen, wie viel kompatible Stützung jede Klasse erhält {#usage-dstz.evpiece.single.contour_transformation}

[`contour_transformation` · Prinzip und Parameter ansehen](../../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation)

Wenn Sie bereits vom Bericht ausgeschlossene Klassen herausfiltern möchten, betrachten Sie die Einzelpunktplausibilitäten einzeln.
Im Beispiel stützt der Bericht nur Rot; die Abfrage mit der Einzelpunktmenge, die red enthält, liefert 1.0.
Treten mehrere Klassen zugleich in demselben Fokalelement auf, können die Werte gleichzeitig hoch sein; man darf sie nicht einfach zur Gesamtwahrscheinlichkeit addieren.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import contour_transformation
>>> contour_transformation(Evidence({Element('red'): 1.0}))[Element({'red'})]
1.0

```

## Wahrscheinlichkeiten proportional zur kompatiblen Stützung der Klassen verteilen {#usage-dstz.evpiece.single.plausibility_transformation}

[`plausibility_transformation` · Prinzip und Parameter ansehen](../../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation)

Wenn ein zusammengesetztes Fokalelement zunächst jedem Mitglied volle Stützung beitragen soll, berechnen Sie zuerst die Einzelpunktplausibilitäten und normieren dann gemeinsam.
Im Beispiel beträgt die Plausibilität von A 1 und von B 0.5, daher ist die Wahrscheinlichkeit von A etwa 0.667.
Bei der Abfrage verwenden Sie einen Schlüssel mit dem skalaren A, anders als bei der Mengenabfrage der Konturfunktion.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import plausibility_transformation
>>> source = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> round(plausibility_transformation(source)[Element('A')], 3)
0.667

```

## Die Gewichte unterschiedlich großer Fokalelemente nach der Transformation vergleichen {#usage-dstz.evpiece.single.temperature_transformation}

[`temperature_transformation` · Prinzip und Parameter ansehen](../../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation)

Wenn Einpunkt- und zusammengesetztes Fokalelement dieselbe Masse haben und Sie Fokalelemente hervorheben möchten, deren Stützung nach der gleichmäßigen Verteilung über die Teilmengen konzentrierter ist, wählen Sie einen Exponenten größer als 1.
Im Beispiel haben beide Fokalelemente ursprünglich je die Hälfte; mit Exponent 2 erhält das Einpunktfokalelement A 0.75 und das zusammengesetzte Fokalelement 0.25.
Die 0.75 ist hier weiterhin eine Fokalelementmasse; für Klassenwahrscheinlichkeiten ist noch eine Wahrscheinlichkeitstransformation nötig.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import temperature_transformation
>>> ev = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in temperature_transformation(ev, 2.0).items())
[(['A'], 0.75), (['A', 'B'], 0.25)]

```

## Die Plausibilität einer Aussage aus dreiwertigen Aufzeichnungen berechnen {#usage-dstz.evpiece.single.ternary_mass}

[`ternary_mass` · Prinzip und Parameter ansehen](../../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass)

Jede Aufzeichnung verwendet dieselbe Scheitelpunktmenge und gibt für jeden Scheitelpunkt wahr, falsch oder halbwahr an. Projizieren Sie diese Aufzeichnungen zuerst auf Mengen
und summieren Sie dann mit `pl` die Masse, die das Ziel schneidet. Die beiden Zeilen unten schließen A nicht aus.

```pycon
>>> from dstz import Element, Evidence, Graph, pl
>>> from dstz.evpiece import ternary_mass
>>> both = Graph('AB', features={'A': 1, 'B': 1})
>>> missing = Graph('AB', features={'A': 0, 'B': 1})
>>> projected = ternary_mass(Evidence({Element(both): 0.4, Element(missing): 0.6}))
>>> pl(Element('A'), projected)
1.0

```
