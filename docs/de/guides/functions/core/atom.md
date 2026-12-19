# Fokalelemente definieren und vergleichen

[`dstz.core.atom` API](../../../api/core/atom.md)

## Identitätsfelder für ein eigenes Fokalelement wählen {#usage-dstz.core.atom.Item}

[`Item` · Prinzip und Parameter ansehen](../../../api/core/atom.md#dstz.core.atom.Item)

Soll ein eigenes Fokalelement als Wörterbuchschlüssel verwendet werden, wählt man zuerst die Attribute, die über Gleichheit entscheiden, und deklariert dann diese Namen in der Unterklasse.
Im Beispiel werden aus einer konkreten Unterklasse zwei gleichnamige Elemente erzeugt; in der Menge bleibt nur eines übrig, was zeigt, dass sie als derselbe Schlüssel gelten.

```pycon
>>> from dstz.core.atom import Element, Item
>>> labels = [Element('A'), Element('A')]
>>> isinstance(labels[0], Item), len(set(labels))
(True, 1)

```

## Prüfen, ob eine Unterklasse die Basisklasseninitialisierung ausgeführt hat {#usage-dstz.core.atom.Item.\_\_init\_\_}

[`Item.__init__` · Prinzip und Parameter ansehen](../../../api/core/atom.md#dstz.core.atom.Item.__init__)

Bei der Fehlersuche an einem eigenen Element mit fehlendem internen Attribut prüft man zuerst, ob der Konstruktor der Unterklasse den Initialisierer der Basisklasse aufruft.
Das True im Beispiel zeigt, dass das reservierte Attribut auf null gesetzt ist; das tatsächliche Label A sollte weiterhin über das öffentliche Attribut value gelesen werden.

```pycon
>>> from dstz.core.atom import Element
>>> Element('A')._value is None
True

```

## Bestätigen, welche Identitätsfelder eine Unterklasse deklariert {#usage-dstz.core.atom.Item.idattr}

[`Item.idattr` · Prinzip und Parameter ansehen](../../../api/core/atom.md#dstz.core.atom.Item.idattr)

Beim Entwurf eines neuen Typs listet man die Attribute auf, die für Vergleich und Hash nötig sind, und nimmt keine veränderlichen Angaben wie Anzeigenamen auf.
Das Beispiel liest die Standardimplementierung der abstrakten Eigenschaft und erhält ein leeres Tupel, während ein konkretes Element eine Liste mit value zurückgibt; so zeigt sich, dass die Unterklasse die Vergleichsgrundlage festgelegt hat.

```pycon
>>> from dstz.core.atom import Element, Item
>>> Item.idattr.fget(Element('A'))
()
>>> Element('A').idattr
['value']

```

## Entscheiden, ob zwei Aufzeichnungen dasselbe Fokalelement verwenden können {#usage-dstz.core.atom.Item.\_\_eq\_\_}

[`Item.__eq__` · Prinzip und Parameter ansehen](../../../api/core/atom.md#dstz.core.atom.Item.__eq__)

Bevor man Aufzeichnungen verschiedener Quellen zusammenführt, vereinheitlicht man die Beschriftungen beider Seiten auf dieselbe Wertform.
Im Beispiel sind zwei unabhängig erzeugte Mengenfokalelemente gleich; mit dem einen lässt sich daher eine Aufzeichnung nachschlagen, die mit dem anderen geschrieben wurde.
Verwendet eine Seite die Zeichenkette A und die andere die Menge mit nur A, muss man zuerst die Darstellung vereinheitlichen.

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A'}) == Element({'A'})
True

```

## Wörterbuchschlüssel bei unterschiedlicher Eingabereihenfolge prüfen {#usage-dstz.core.atom.Item.\_\_hash\_\_}

[`Item.__hash__` · Prinzip und Parameter ansehen](../../../api/core/atom.md#dstz.core.atom.Item.__hash__)

Zwei Aufzeichnungen können dieselben Kandidaten in verschiedener Reihenfolge auflisten; beim Aufbau eines Index kann man sie als Mengenfokalelemente verpacken.
Das Beispiel gibt True zurück, was zeigt, dass der Hashwert nach Umkehrung der Eingabereihenfolge gleich bleibt.
Gleiche Hashwerte können trotzdem kollidieren; ob Fokalelemente gleich sind, entscheidet der Gleichheitsvergleich.

```pycon
>>> from dstz.core.atom import Element
>>> hash(Element({'A', 'B'})) == hash(Element({'B', 'A'}))
True

```

## Kandidatenmenge und geordnete Kandidatenliste unterscheiden {#usage-dstz.core.atom.Element}

[`Element` · Prinzip und Parameter ansehen](../../../api/core/atom.md#dstz.core.atom.Element)

Weiß man nur, dass die Antwort zwischen A und B liegt, verwendet man eine Menge; muss die Reihenfolge festgehalten werden, verwendet man ein Tupel.
Im Beispiel bleiben Mengenfokalelemente nach dem Tauschen der Mitglieder gleich, Permutationsfokalelemente werden dagegen verschieden.
Vor dem Aufbau einer Verteilung entscheidet man zuerst, ob die Aufgabe die Reihenfolge erhalten muss.

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A', 'B'}) == Element({'B', 'A'})
True
>>> Element(('A', 'B')) == Element(('B', 'A'))
False

```

## Eine vorhandene Rangfolge als Permutationsfokalelement speichern {#usage-dstz.core.atom.Element.\_\_init\_\_}

[`Element.__init__` · Prinzip und Parameter ansehen](../../../api/core/atom.md#dstz.core.atom.Element.__init__)

Man ordnet die Rangfolge der Reihe nach als Tupel an und übergibt sie dann dem Konstruktor, damit eine Menge die Plätze nicht verwirft.
Im zurückgelesenen Tupel steht B weiterhin vor A.
Wird stattdessen eine veränderliche Menge verwendet, darf man die Menge nach der Verwendung des Elements als Schlüssel nicht mehr an Ort und Stelle ändern.

```pycon
>>> from dstz.core.atom import Element
>>> Element(('B', 'A')).value
('B', 'A')

```

## Nachvollziehen, warum Zusatzinformationen die Deduplizierung nicht beeinflussen {#usage-dstz.core.atom.Element.idattr}

[`Element.idattr` · Prinzip und Parameter ansehen](../../../api/core/atom.md#dstz.core.atom.Element.idattr)

Hängt man einem Element eine Anmerkung an und werden zwei Aufzeichnungen dennoch zu demselben Schlüssel zusammengeführt, prüft man die am Vergleich beteiligten Felder.
Die Beispielsliste enthält nur value, was zeigt, dass zwei Elemente desselben Typs bei gleichem Wert gleich bleiben, auch wenn ihre Anmerkungen verschieden sind.

```pycon
>>> from dstz.core.atom import Element
>>> Element(1).idattr
['value']

```

## Ein einzelnes Wetterlabel in der Legende anzeigen {#usage-dstz.core.atom.Element.\_\_str\_\_}

[`Element.__str__` · Prinzip und Parameter ansehen](../../../api/core/atom.md#dstz.core.atom.Element.__str__)

Beim Anzeigen einer vorhergesagten Klasse kann man das Element in Text umwandeln und dann an die Legende übergeben.
Im Beispiel ergibt sich rain ohne den Klassennamen der Hülle.
Gleichlautender Text kann aus verschiedenen Typen stammen; beim späteren Nachschlagen von Gewichten sollte man das ursprüngliche Element behalten.

```pycon
>>> from dstz.core.atom import Element
>>> str(Element('rain'))
'rain'

```

## Permutationsreihenfolge in Debug-Ausgaben erkennen {#usage-dstz.core.atom.Element.\_\_repr\_\_}

[`Element.__repr__` · Prinzip und Parameter ansehen](../../../api/core/atom.md#dstz.core.atom.Element.__repr__)

Bei der Prüfung einer Gruppe von Permutationen sieht man sich zuerst an, wie ein einzelnes Element in einem Container dargestellt wird.
Die Klammern und das Komma im Beispiel zeigen, dass das zugrunde liegende Tupel die 2 vor die 1 setzt.
Um Objekte aus Aufzeichnungen wiederherzustellen, sollte man eine Serialisierungsschnittstelle für Evidenz verwenden, die Typinformationen speichert.

```pycon
>>> from dstz.core.atom import Element
>>> repr(Element((2, 1)))
'(2, 1)'

```

## Zählen, wie viele Kandidaten ein Mengenfokalelement enthält {#usage-dstz.core.atom.Element.\_\_len\_\_}

[`Element.__len__` · Prinzip und Parameter ansehen](../../../api/core/atom.md#dstz.core.atom.Element.__len__)

Bevor man die Masse gleichmäßig auf die Kandidaten verteilt, stellt man die Kandidaten als Menge dar und prüft dann die Länge des Elements.
Die 2 im Beispiel bedeutet, dass rot und blau je einen Platz belegen.
Die leere Menge hat die Länge null; vor der gleichmäßigen Verteilung muss man Konflikt behandeln.

```pycon
>>> from dstz.core.atom import Element
>>> len(Element({'red', 'blue'}))
2

```

## Permutationslabels in ihrer ursprünglichen Reihenfolge einzeln lesen {#usage-dstz.core.atom.Element.\_\_iter\_\_}

[`Element.__iter__` · Prinzip und Parameter ansehen](../../../api/core/atom.md#dstz.core.atom.Element.__iter__)

Wenn man eine Farbrangfolge nacheinander verarbeiten will, legt man die Farben in ein Tupel und iteriert über das Element.
Das Beispiel liest red und blue in ihrer ursprünglichen Reihenfolge, Zeichenketten und ganze Zahlen ergeben dagegen leere Listen.
Für ein einzelnes Label greift man direkt auf value zu, damit ein Skalar nicht als leeres Fokalelement missverstanden wird.

```pycon
>>> from dstz.core.atom import Element
>>> list(Element(('red', 'blue')))
['red', 'blue']
>>> list(Element('AB')), list(Element(3))
([], [])

```

## Verschiedene von Beschriftungen abgedeckte Atome zählen {#usage-dstz.core.atom.atom_set}

[`atom_set` · Prinzip und Parameter ansehen](../../../api/core/atom.md#dstz.core.atom.atom_set)

Um herauszufinden, welche Klassen in mehreren Aufzeichnungen zusammen vorkommen, extrahiert man zuerst die Atome jedes Werts und bildet dann ihre Vereinigung.
Das Beispiel gibt True zurück, was zeigt, dass red als vollständiges Label in die Zählung eingeht.
Sollen auch Ränge verglichen werden, behält man die ursprüngliche Permutation bei, weil die Umwandlung die Reihenfolge verwirft.

```pycon
>>> from dstz.core.atom import atom_set
>>> atom_set('red') == {'red'}
True

```
