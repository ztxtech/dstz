# Doppelte Quellen behandeln

[`dstz.evpiece.decomposition` API](../../../api/evpiece/decomposition.md)

## Einfache Stützfaktoren aus einer einzelnen Evidenz herauslösen {#usage-dstz.evpiece.decomposition.canonical_weights}

[`canonical_weights` · Prinzip und Parameter ansehen](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights)

Wenn man die Stützung vergleichen will, die zwei Quellen derselben Aussage geben, wählt man zuerst einen gemeinsamen Rahmen und prüft, ob die Masse auf der Gesamtmenge positiv ist.
Im Beispiel beträgt das kanonische Gewicht von A 0.25; der zugehörige Faktor gibt A eine Stützung von 0.75.
Beim Speichern des Zerlegungsergebnisses muss der Rahmen mitgespeichert werden; allein an den zurückgegebenen Schlüsseln fehlt B.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import canonical_weights
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> canonical_weights(ev)[Element({'A'})]
0.25

```

## Die ursprüngliche Massenzuweisung aus gespeicherten Gewichten wiederherstellen {#usage-dstz.evpiece.decomposition.from_canonical_weights}

[`from_canonical_weights` · Prinzip und Parameter ansehen](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights)

Beim Lesen eines Zerlegungsergebnisses übergibt man den ursprünglichen vollständigen Rahmen mit. Im Beispiel gibt eine leere Gewichtstabelle 1.0 vollständig an die Gesamtmenge,
was keine Bevorzugung einer einzelnen Klasse bedeutet. Fügt man das Gewicht 0.25 für A hinzu, erhält A allein 0.75;
an diesem Beispiel lässt sich prüfen, ob beim Speichern versehentlich Stützmasse als Gewicht eingetragen wurde.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decomposition import from_canonical_weights
>>> from_canonical_weights({}, {'A', 'B'})[Element({'A', 'B'})]
1.0
>>> from_canonical_weights({Element({'A'}): 0.25}, {'A', 'B'})[Element({'A'})]
0.75

```

## Berichte zusammenführen, die dieselbe Beobachtung mehrfach zitieren können {#usage-dstz.evpiece.decomposition.cautious_rule}

[`cautious_rule` · Prinzip und Parameter ansehen](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule)

Wenn zwei Berichte dieselbe Beobachtung wiederverwenden können, prüft man zuerst, ob beide auf demselben vollen Rahmen positive Masse behalten.
Das Beispiel übergibt denselben Bericht zweimal; das Ergebnis stimmt mit dem ursprünglichen Bericht überein, der Vergleich ergibt daher True.
Soll darauf eine Entscheidung gestützt werden, prüft man zuerst, ob das konjunktive Ergebnis Masse auf der leeren Menge behält.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import cautious_rule
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> cautious_rule(ev, ev) == ev
True

```
