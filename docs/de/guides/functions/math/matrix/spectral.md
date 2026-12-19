# Fourier- und Walsh–Hadamard-Spektren berechnen und invertieren

[`dstz.math.matrix.spectral` API](../../../../api/math/matrix/spectral.md)

## Die Antwort einer Evidenz an mehreren Frequenzpunkten ansehen {#usage-dstz.math.matrix.spectral.fourier_transform}

[`fourier_transform` · Prinzip und Parameter ansehen](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform)

Jedem Atom wird in der Reihenfolge der Gesamtmenge eine Kreisfrequenz zugewiesen. Das Beispiel liest zuerst im Ursprung die Gesamtmasse ab und stellt dann die erste
Frequenz auf π; dadurch wechseln die Massen, die das erste Atom enthalten, das Vorzeichen. Soll dieselbe Gruppe von Frequenzpunkten für einen Stapel von Massen abgetastet werden,
kann man dem Massenfeld eine Frequenzachse der Länge eins hinzufügen.

```pycon
>>> from math import pi
>>> from dstz.math.matrix.spectral import fourier_transform
>>> spectrum = fourier_transform([0, .4, .3, .3], [[0, 0], [pi, 0]])
>>> spectrum.real.round(6).tolist()
[1.0, -0.4]

```

## Die Masse jedes Fokalelements aus komplexen Abtastwerten zurückgewinnen {#usage-dstz.math.matrix.spectral.inverse_fourier_transform}

[`inverse_fourier_transform` · Prinzip und Parameter ansehen](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform)

Die Frequenzachsen werden in der Reihenfolge der Gesamtmenge angeordnet, jede Achse beginnt bei null, und am Ende wird 2π nicht wiederholt abgetastet.
Die vier Frequenzpunkte des Beispiels liegen π/2 auseinander. Werden je Achse nur null und π genommen und liegt alles bereits in Subset-Indizes abgeflacht vor,
lässt sich `walsh_hadamard_transform` unmittelbar auf das reelle Spektrum mit `inverse=True` anwenden.

```pycon
>>> from dstz.math.matrix.spectral import inverse_fourier_transform
>>> inverse_fourier_transform([1, .25-.75j, -.5, .25+.75j], 1).tolist()
[0.25, 0.75]

```

## Alle Frequenzpunkte aus null und π auf einmal berechnen {#usage-dstz.math.matrix.spectral.walsh_hadamard_transform}

[`walsh_hadamard_transform` · Prinzip und Parameter ansehen](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform)

Die Massen werden nach dem Subset-Index abgelegt; derselbe Index im Rückgabewert bezeichnet, welche Atome die Frequenz π erhalten.
Im Beispiel ist der Spektralwert des ersten Atoms negativ, weil die Masse, die es enthält, 0,8 beträgt.
Bei der Inversion sind die negativen Werte und der nullte Term zu erhalten.

```pycon
>>> from dstz.math.matrix.spectral import walsh_hadamard_transform
>>> spectrum = walsh_hadamard_transform([0, .3, .2, .5])
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> walsh_hadamard_transform(spectrum, inverse=True).round(6).tolist()
[0.0, 0.3, 0.2, 0.5]

```
