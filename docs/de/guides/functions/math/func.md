# Glaubens- und Plausibilitätsgrenzen berechnen

[`dstz.math.func` API](../../../api/math/func.md)

## Die obere Schranke der Stützung schätzen, die eine Kandidatenklasse erhalten kann {#usage-dstz.math.func.pl}

[`pl` · Prinzip und Parameter ansehen](../../../api/math/func.md#dstz.math.func.pl)

Beim Filtern von Kandidatenklassen fasst man die zu behaltenden Klassen in einer Menge zusammen und sieht nach, wie viel Masse mit ihr verträglich ist.
Im Beispiel unterstützt eine Masse von 0.4 nur A, die übrigen 0.6 sind zwischen A und B noch unentschieden, daher kann B höchstens 0.6 erhalten.
Will man den Anteil sehen, der B bereits eindeutig unterstützt, fragt man für dieselbe Menge den Glauben ab.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import pl
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(pl(Element({'B'}), ev), 12)
0.6

```

## Evidenz finden, die mehrere Kandidatenklassen zugleich offen lässt {#usage-dstz.math.func.q}

[`q` · Prinzip und Parameter ansehen](../../../api/math/func.md#dstz.math.func.q)

Will man wissen, wie viel Evidenz A und B noch gleichzeitig zulässt, setzt man beide in dieselbe Abfragemenge.
Im ersten Beispiel erfüllt nur das Fokalelement, das beide Klassen abdeckt, die Bedingung, daher erhält man 0.6.
Im zweiten Beispiel fragt man mit der leeren Menge alle nichtleeren Fokalelemente ab und erhält 0.75; die restlichen 0.25 sind die der leeren Menge zugeteilte Masse.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import q
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(q(Element({'A', 'B'}), ev), 12)
0.6
>>> empty = Element(set())
>>> q(empty, Evidence({empty: 0.25, Element('A'): 0.75}))
0.75

```

## Die bereits erreichte eindeutige Stützung einer einzelnen Klasse prüfen {#usage-dstz.math.func.bel}

[`bel` · Prinzip und Parameter ansehen](../../../api/math/func.md#dstz.math.func.bel)

Verlangt die Entscheidung, dass mindestens die Hälfte der Masse A eindeutig unterstützt, setzt man nur A in die Abfragemenge.
Im Beispiel erlaubt eine Masse von 0.6 auch B, eindeutig auf A entfallen nur 0.4, die Entscheidungsbedingung ist noch nicht erfüllt.
Dann kann man beide Kandidatenklassen behalten und auf weitere Evidenz warten.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import bel
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(bel(Element({'A'}), ev), 12)
0.4

```
