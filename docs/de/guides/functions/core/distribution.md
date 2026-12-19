# Massenfunktionen erstellen und aktualisieren

[`dstz.core.distribution` API](../../../api/core/distribution.md)

## Die Masse einer einzelnen Kategorie und einer Kandidatengruppe festhalten {#usage-dstz.core.distribution.Evidence}

[`Evidence` · Prinzip und Parameter ansehen](../../../api/core/distribution.md#dstz.core.distribution.Evidence)

Eine Wettervorhersage kann den Regen unmittelbar stützen oder nur bestimmen, dass einer der beiden Fälle Regen und trocken vorliegt.
Die beiden Masseanteile werden auf einer Einmenge und einer Kandidatenmenge getrennt vermerkt; das Beispiel erhält zwei Einträge mit Gesamtmasse 1.
Vor dem Kombinieren von Evidenz ist außerdem zu prüfen, ob jedes Gewicht nichtnegativ ist.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> weather = Evidence({Element({'rain'}): 0.6, Element({'rain', 'dry'}): 0.4})
>>> len(weather), sum(weather.values())
(2, 1.0)

```

## Aus einer vorhandenen Zuordnung eine Evidenzverteilung aufbauen {#usage-dstz.core.distribution.Evidence.\_\_init\_\_}

[`Evidence.__init__` · Prinzip und Parameter ansehen](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__)

Werden mehrere Urteile auf einmal importiert, sind zuerst die Fokalelemente als Elemente zu verpacken und die Gewichte als Gleitkommazahlen zu ordnen.
Die 1 im Beispiel steht für einen einzigen Eintrag.
Um die Normierung zu prüfen, ist zusätzlich die Summe aller Gewichte zu berechnen.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> len(Evidence({Element({'A'}): 1.0}))
1

```

## Gewichte einzeln schreiben oder vorhandene aktualisieren {#usage-dstz.core.distribution.Evidence.\_\_setitem\_\_}

[`Evidence.__setitem__` · Prinzip und Parameter ansehen](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__)

Werden Sensormessungen einzeln gelesen, kann zuerst eine leere Verteilung angelegt und dann mit derselben Fokalelement-Darstellung einzeln zugewiesen werden.
Das Beispiel liest 1.0 zurück; die Masse ist damit gespeichert.
Eine erneute Zuweisung auf denselben Schlüssel überschreibt den alten Wert; zum Aufsummieren ist zuerst der alte Wert abzurufen.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> source = Evidence()
>>> source[Element({'A'})] = 1.0
>>> source[Element({'A'})]
1.0

```

## Das Gewicht eines vorhandenen Eintrags über die Beschriftung suchen {#usage-dstz.core.distribution.Evidence.\_\_getitem\_\_}

[`Evidence.__getitem__` · Prinzip und Parameter ansehen](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__)

Bei der Abfrage ist derselbe Beschriftungstyp wie beim Schreiben zu verwenden; das ursprünglich angelegte Schlüsselobjekt muss nicht aufbewahrt werden.
Das Beispiel verpackt die Zeichenkette A neu und liest weiterhin 1.0.
Soll ein fehlendes Fokalelement als null gelten, kann nach der Typprüfung des Schlüssels `get` mit Standardwert verwendet werden.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> Evidence({Element('A'): 1.0})[Element('A')]
1.0

```
