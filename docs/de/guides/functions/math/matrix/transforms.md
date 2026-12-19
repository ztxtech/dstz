# Massenvektoren in Stapeln verarbeiten

[`dstz.math.matrix.transforms` API](../../../../api/math/matrix/transforms.md)

## Ein Fokalelement-Wörterbuch in einen Vektor für Stapelberechnungen umwandeln {#usage-dstz.math.matrix.transforms.mass_vector}

[`mass_vector` · Prinzip und Parameter ansehen](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector)

Bevor man mehrere Aufzeichnungen zusammenführt, legt man für alle Aufzeichnungen dieselbe Atomliste fest. Im Beispiel steht Blau vor Rot, daher erscheint die Masse, die nur Rot unterstützt, am Index `2`. Auch wenn die nächste Aufzeichnung nur Blau enthält, muss sie diese Liste weiterverwenden.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.transforms import mass_vector
>>> mass_vector(Evidence({Element('red'): 1.0}), ['blue', 'red']).tolist()
[0.0, 0.0, 1.0, 0.0]

```

## Die Fokalelemente eines Beispiels aus einer Stapeloperation lesen {#usage-dstz.math.matrix.transforms.from_mass_vector}

[`from_mass_vector` · Prinzip und Parameter ansehen](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector)

Man wählt eine Zeile aus dem Stapel aus und stellt sie mit der Atomreihenfolge der Kodierung wieder her. Der erste Eintrag `0.25` des Beispiels bleibt als Masse der leeren Menge erhalten.
Ist bestätigt, dass `1e-14` Rundungsfehler ist, kann man mit `atol=1e-12` ihn herausfiltern. Beim Training sollte man erst nach Abschluss der Ableitung dekodieren.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> from_mass_vector([0.25, 0.75], ['red'])[Element(set())]
0.25
>>> len(from_mass_vector([1e-14, 1.0], ['red'], atol=1e-12))
1

```

## Untere und obere Schranke der Unterstützung für einen Kandidaten berechnen {#usage-dstz.math.matrix.transforms.belief_transform}

[`belief_transform` · Prinzip und Parameter ansehen](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform)

Mit demselben Vektor berechnet man zuerst das standardmäßige `belief` und wählt dann `plausibility`. Im Beispiel entspricht Index `1` dem ersten Atom; seine ausdrückliche Unterstützung beträgt `0.5`, und rechnet man die Masse hinzu, die es noch unterstützen könnte, ergibt sich `0.75`.
Um Massen wiederherzustellen, setzt man `inverse=True` und übergibt `total_mass`, wenn die Gesamtmasse nicht 1 ist.

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> belief_transform([0.25, 0.5, 0, 0.25]).tolist()
[0.0, 0.5, 0.0, 0.75]
>>> belief_transform([0.25, 0.5, 0, 0.25], domain="plausibility").tolist()
[0.0, 0.75, 0.25, 0.75]
>>> belief_transform([0, 0.75], inverse=True).tolist()
[0.25, 0.75]

```

## Stapelweise summieren, ohne eine große Matrix aufzubauen {#usage-dstz.math.matrix.transforms.powerset_transform}

[`powerset_transform` · Prinzip und Parameter ansehen](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform)

Man legt die Massen jedes Beispiels in die letzte Dimension. Will man wissen, welche Fokalelemente eine gegebene Menge enthalten, wählt man `commonality`;
sollen nur Fokalelemente innerhalb dieser Menge gezählt werden, wählt man `implicability`. Das zweite Beispiel transformiert hin und zurück und gewinnt
`[0.25, 0.75]` zurück; bei der Inversion muss dieselbe `domain` wie bei der Vorwärtsrechnung verwendet werden.

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform([0, 0.25, 0, 0.75]).tolist()
[1.0, 1.0, 0.75, 0.75]
>>> values = powerset_transform([0.25, 0.75], domain="implicability")
>>> powerset_transform(values, domain="implicability", inverse=True).tolist()
[0.25, 0.75]

```

## Massenvektoren zweier Modellstapel auf einmal zusammenführen {#usage-dstz.math.matrix.transforms.combine_vectors}

[`combine_vectors` · Prinzip und Parameter ansehen](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors)

Die letzte Dimension beider Seiten muss dieselbe Teilmengenreihenfolge verwenden. Im Beispiel wählen die beiden Modelle jeweils nur das erste bzw. das zweite Atom.
Die standardmäßige Konjunktion legt die Masse an Index `0`, was vollständigem Konflikt entspricht. Mit `disjunctive` wandert die Masse an den letzten Eintrag,
was bedeutet, dass beide Atome als Kandidaten erhalten bleiben. Bei gestapelten Eingaben liest man jede Zeile auf dieselbe Weise.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0]).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0], rule="disjunctive").tolist()
[0.0, 0.0, 0.0, 1.0]
>>> combine_vectors([0, 1, 0, 0], [0, 1, 0, 0], rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]

```
