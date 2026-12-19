# Marginalverteilungen aus multivariaten Beziehungen inferieren

[`dstz.evpiece.network` API](../../../api/evpiece/network.md)

## Aus der Relation zwischen Wetter und Straßenzustand den Straßenzustand ableiten {#usage-dstz.evpiece.network.infer_marginal}

[`infer_marginal` · Prinzip und Parameter ansehen](../../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal)

Man ordnet Wetter und Straßenzustand gemäß der Spaltennamensfolge zu Zeilen an und legt nicht unterscheidbare Zeilen in dasselbe Fokalelement.
Im Beispiel ist der Straßenzustand bei Regen wie bei Schnee nass; fragt man nur den Straßenzustand ab, erhält „nass“ den Wert 1.0.
Will man nach dem Hinzufügen weiterer Berichte die unverträglichen Anteile sehen, schaltet man die Normalisierung aus und betrachtet die Masse der leeren Menge.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import infer_marginal
>>> source = Evidence({Element({('雨', '湿'), ('雪', '湿')}): 1.0})
>>> infer_marginal([(('天气', '路面'), source)], ('路面',))[Element({'湿'})]
1.0

```

## Interne Implementierung

Diese Hilfsfunktionen dienen zum Lesen des Quellcodes und zum Debuggen.

### Vor dem Verknüpfen von Tabellen die Spaltennamen der Variablen prüfen {#usage-dstz.evpiece.network._check_scope}

[`_check_scope` · Prinzip und Parameter ansehen](../../../api/evpiece/network.md#dstz.evpiece.network._check_scope)

Beim Importieren von Beziehungstabellen legt man die Spaltennamen in ihrer ursprünglichen Reihenfolge in ein Tupel und sucht zuerst nach doppelten Namen und nach Spalten, die nur Leerzeichen enthalten.
Im Beispiel sind Wetter und Straßenzustand zwei gültige Namen, daher ist der Rückgabewert None und das Prüfergebnis True.
Als Nächstes sind noch Spaltenzahl und Reihenfolge der tatsächlichen Datenzeilen zu prüfen.

```pycon
>>> from dstz.evpiece.network import _check_scope
>>> _check_scope(('天气', '路况')) is None
True

```

### Mehrere Pfade zusammenführen, die auf dieselbe Relation führen {#usage-dstz.evpiece.network._accumulate}

[`_accumulate` · Prinzip und Parameter ansehen](../../../api/evpiece/network.md#dstz.evpiece.network._accumulate)

Beim Debuggen der Gesamtmasse eines Inferenzergebnisses prüft man zuerst, ob die Tabelle gewöhnliche Massen oder natürliche Logarithmen von Massen speichert.
Im Beispiel wird zuerst ein gewöhnlicher Pfad in die leere Tabelle geschrieben; danach liest man aus der Tabelle 0.5. Im logarithmischen Modus
müssten alle Pfade zuerst logarithmiert werden, und das direkte Aufsummieren der Tabellenwerte stünde nicht mehr für die Gesamtmasse.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _accumulate
>>> result = Evidence()
>>> _accumulate(result, Element({(1,)}), 0.5, False)
>>> sum(result.values())
0.5

```

### Die gemeinsamen Spalten zweier Sensorberichte abgleichen {#usage-dstz.evpiece.network._join}

[`_join` · Prinzip und Parameter ansehen](../../../api/evpiece/network.md#dstz.evpiece.network._join)

Dieselbe physikalische Größe muss in beiden Tabellen denselben Spaltennamen und dieselbe Einheit haben, damit sie nach Wert zugeordnet werden kann.
Im Beispiel stützen beide Seiten nur die Temperatur 30; nach der Verknüpfung sind es weiterhin dieselbe Spalte, dieselbe Zeile und die Masseneinheit, daher ist der Vergleich True.
Weichen die Namen der beiden Spalten voneinander ab, behandelt die Verknüpfung sie als verschiedene Variablen.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> factor = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _join(factor, factor) == factor
True

```

### Herausfinden, warum gleichnamige Spalten keine passende Zeile haben {#usage-dstz.evpiece.network._join.connect}

[`_join.connect` · Prinzip und Parameter ansehen](../../../api/evpiece/network.md#dstz.evpiece.network._join.connect)

Man übergibt der äußeren Verknüpfungsfunktion zwei Berichte mit nur einer Temperaturspalte und behält die rohen Massen, um den Konflikt zu sehen.
Im Beispiel hat die eine Seite nur 30, die andere nur 31; keine Zeile erfüllt beide Aufzeichnungen zugleich, daher entsteht die leere Menge.
Prüfen Sie zuerst Einheit und Messgenauigkeit und beurteilen dann, ob die beiden Beobachtungen tatsächlich unvereinbar sind.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()

```

### Nach dem Eliminieren der letzten Spalte die verträgliche Masse prüfen {#usage-dstz.evpiece.network._project}

[`_project` · Prinzip und Parameter ansehen](../../../api/evpiece/network.md#dstz.evpiece.network._project)

Ist eine Gruppe von Variablen für die Abfrage unerheblich, kann man das leere Tupel als Zielspalten verwenden und prüfen, wie viel verträgliche Masse darin noch vorhanden ist.
Im Beispiel wird die Zeile mit Temperatur 30 nach der Projektion zum leeren Tupel; die Menge, die sie enthält, hat weiterhin Masse 1.0.
Unterscheiden Sie eine nullspaltige Tabelle mit einer Zeile von der leeren Relation ganz ohne Zeilen; letztere bedeutet Konflikt.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _project
>>> source = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _project(source, ())[1][Element({()})]
1.0

```
