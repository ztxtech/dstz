# Konflikt vergleichen und behandeln

[`dstz.evpiece.fusion` API](../../../api/evpiece/fusion.md)

## Prüfen, ob sich zwei Quellen vollständig gegenseitig ausschließen {#usage-dstz.evpiece.fusion.conflict_mass}

[`conflict_mass` · Prinzip und Parameter ansehen](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass)

Gleichen Sie vor einer normalisierten Kombination zuerst die Klassenkodierung an und berechnen Sie die Konfliktmasse.
Im Beispiel kennt die eine Quelle nur Klasse 1 und die andere nur Klasse 2; die Rückgabe 1.0 bedeutet, dass keine verträgliche Masse existiert.
Dann hat die normalisierte Konjunktion keinen brauchbaren Nenner; Sie können die Beobachtung nachprüfen oder gezielt eine Regel wählen, die den Konflikt behält.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conflict_mass
>>> conflict_mass(Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0}))
1.0

```

## Unvereinbare Beurteilungen an alle Kandidaten zurückgeben {#usage-dstz.evpiece.fusion.yager_rule}

[`yager_rule` · Prinzip und Parameter ansehen](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule)

Wenn Sie bei widersprüchlichen Berichten alle Klassen neu erwägen möchten, übergeben Sie den vollständigen Rahmen einschließlich der Klassen, die keiner der beiden Berichte erwähnt.
Im Beispiel stehen die Klassen 1 und 2 in völligem Konflikt, daher erhält die Gesamtmenge aus 1, 2 und 3 die Masse 1.0.
Lassen Sie den Rahmen weg, erscheint Klasse 3 nicht im Ergebnis.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import yager_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> yager_rule(a, b, {1, 2, 3})[Element({1, 2, 3})]
1.0

```

## Den Dissens auf die Kandidaten beschränken, zwischen denen Konflikt besteht {#usage-dstz.evpiece.fusion.dubois_prade_rule}

[`dubois_prade_rule` · Prinzip und Parameter ansehen](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule)

Wenn beide Berichte den Kandidatenbereich verkleinern, aber verschiedene konkrete Klassen beurteilen, können Sie alle von diesem Berichtspaar vorgeschlagenen Optionen behalten.
Im Beispiel schließen sich die Klassen 1 und 2 aus; die aus ihnen gebildete Menge erhält 1.0.
Selbst wenn im Katalog noch Klasse 3 steht, nimmt dieser Konflikt sie nicht in die Kandidaten auf.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import dubois_prade_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> dubois_prade_rule(a, b)[Element({1, 2})]
1.0

```

## Den Konflikt zweier Berichte nach ihrer ursprünglichen Stützung zurückverteilen {#usage-dstz.evpiece.fusion.pcr5_rule}

[`pcr5_rule` · Prinzip und Parameter ansehen](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

Wenn die strittige Masse zu den ursprünglichen Beurteilungen zurückkehren soll, behalten Sie die ursprünglichen Massen jedes Fokalelements aus beiden Quellen.
Im Beispiel stützt jede Seite mit 1.0 eine andere Klasse; beide Gewichte sind gleich, daher erhält Klasse 1 den Anteil 0.5,
die andere Hälfte geht an Klasse 2. Nehmen mehr als zwei Quellen gleichzeitig teil, übergeben Sie sie auf einmal an die Mehrquellenregel.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr5_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr5_rule(a, b)[Element({1})]
0.5

```

## Mehrere widersprüchliche Klassifikationsberichte auf einmal verarbeiten {#usage-dstz.evpiece.fusion.pcr6_rule}

[`pcr6_rule` · Prinzip und Parameter ansehen](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule)

Übergeben Sie alle Quellen gemeinsam, die gezählt werden sollen, damit eine paarweise Fusion die Verteilung nicht verändert.
Im Beispiel stützen zwei Berichte nur Klasse 1 und ein weiterer nur Klasse 2; daher erhält die erste Seite zwei Drittel,
und der Vergleich ist True. Wird derselbe Bericht doppelt übergeben, wird er auch doppelt gezählt; prüfen Sie vor dem Einsatz auf doppelte Einträge.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr6_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr6_rule(left, left, right)[Element({1})] == 2 / 3
True

```

## Die Gewichte von Schnittmenge und Vereinigung nach Konfliktstärke abstimmen {#usage-dstz.evpiece.fusion.florea_rule}

[`florea_rule` · Prinzip und Parameter ansehen](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule)

Diese Regel eignet sich, wenn bei übereinstimmenden Berichten gemeinsame Urteile erhalten bleiben und bei größerem Dissens der Kandidatenbereich erweitert werden soll.
Im Beispiel stehen beide Berichte im vollständigen Konflikt; das Gewicht des Schnittanteils sinkt auf null, und die Vereinigung der Klassen 1 und 2 erhält 1.0.
Wenn stromabwärts eine einzelne Klasse gewählt werden muss, ist zusätzlich ein Entscheidungskriterium nötig.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import florea_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> florea_rule(left, right)[Element({1, 2})]
1.0

```

## Eine gleichgewichtige Mittelungsbasis für mehrere Klassifikationsberichte bilden {#usage-dstz.evpiece.fusion.mean_rule}

[`mean_rule` · Prinzip und Parameter ansehen](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule)

Gleichen Sie die Klassen aller Berichte an und übergeben Sie jede Quelle einmal; fehlende Fokalelemente einer Quelle zählen als null.
Das Beispiel enthält nur einen Bericht, daher bleibt die Masse von Klasse 1 bei 1.0; daran lässt sich die Schlüsselschreibweise prüfen.
Kommt ein weiterer Bericht hinzu, der nur Klasse 2 stützt, entfallen auf beide Klassen je die Hälfte.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import mean_rule
>>> mean_rule(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```

## Den Unterschied zweier Berichte mit zusammengesetzten Klassen messen {#usage-dstz.evpiece.fusion.jousselme_distance}

[`jousselme_distance` · Prinzip und Parameter ansehen](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance)

Vergleichen Sie die Ausgaben zweier Verfahren, behalten Sie zusammengesetzte Fokalelemente und vereinheitlichen Sie die Klassenbezeichner, damit überlappende Mengen ihre Ähnlichkeit zeigen.
Im Beispiel beträgt die Distanz eines Berichts zu sich selbst 0.0; das eignet sich als Konsistenzprüfung.
Bei mehreren Berichten finden Sie über aufsteigende Distanzen die Ergebnisse, die einem Referenzbericht am nächsten liegen.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import jousselme_distance
>>> a = Evidence({Element(1): 1.0})
>>> jousselme_distance(a, a)
0.0

```

## Den Kandidatenbereich mit einer bestätigten Bedingung verkleinern {#usage-dstz.evpiece.fusion.conditioning}

[`conditioning` · Prinzip und Parameter ansehen](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning)

Verwenden Sie neue Informationen nur dann als Konditionierungsereignis, wenn sie als sichere Tatsache gelten können.
Im Beispiel lässt der ursprüngliche Bericht 1 oder 2 zu; nach Bestätigung des Ereignisses 1 beträgt die Masse des Einzelpunkts 1 genau 1.0.
Schneidet die Bedingung kein Fokalelement mit positiver Masse, sollten Sie die Herkunft der Bedingung prüfen; eine direkte Normalisierung ist dann nicht möglich.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conditioning
>>> conditioning(Evidence({Element({1, 2}): 1.0}), 1)[Element({1})]
1.0

```

## Interne Implementierung

Diese Hilfsfunktionen dienen zum Lesen des Quellcodes und zum Debuggen.

### Das Format der Evidenz in geschlossener Welt vor der Fusion prüfen {#usage-dstz.evpiece.fusion._closed}

[`_closed` · Prinzip und Parameter ansehen](../../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed)

Beim Import eines Klassifikationsberichts prüfen Sie zuerst, ob alle möglichen Klassen im Rahmen liegen und die leere Menge keine positive Masse hat.
Das Beispiel gibt den Skalar 1 ein und fragt mit der Einzelmenge ab; es lässt sich weiterhin 1.0 ablesen.
Hat der ursprüngliche Bericht der leeren Menge Masse zugewiesen, klären Sie zuerst, was diese Masse bedeutet, und entscheiden dann über die Verwendung von Regeln der geschlossenen Welt.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import _closed
>>> _closed(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```
