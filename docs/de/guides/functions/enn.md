# Massen aus Prototypabständen berechnen

[`dstz.enn` API](../../api/enn.md)

## Die Gesamtmengenmasse bei gegensätzlichen Prototypenmeinungen ansehen {#usage-dstz.enn.prototype_masses}

[`prototype_masses` · Prinzip und Parameter ansehen](../../api/enn.md#dstz.enn.prototype_masses)

Richten Sie zuerst den Merkmalsmaßstab von Stichprobe und Prototypen aneinander aus und tragen dann Zugehörigkeit, Zuverlässigkeit und Präzision in der Zeilenreihenfolge der Prototypen ein.
Im Beispiel fällt die Stichprobe mit dem ersten Prototyp zusammen und die Zuverlässigkeit beträgt nur 0.5, daher bleibt die Hälfte der Masse für die Gesamtmenge übrig.
Nach Hinzufügen eines ebenso zuverlässigen Prototyps, der eine andere Klasse stützt, entfallen auf die beiden Klassen und die Gesamtmenge je etwa ein Drittel; der letzte Eintrag ist die Masse, mit der die beiden Klassen noch nicht unterschieden werden können.

```pycon
>>> from dstz.enn import prototype_masses
>>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
[0.5, 0.0, 0.5]
>>> masses = prototype_masses([0], [[0], [0]], [[1, 0], [0, 1]], [0.5, 0.5], [1, 1])
>>> [round(float(value), 4) for value in masses]
[0.3333, 0.3333, 0.3333]

```
