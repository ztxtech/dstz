# Calculer et inverser les spectres de Fourier et de Walsh–Hadamard

[`dstz.math.matrix.spectral` API](../../../../api/math/matrix/spectral.md)

## Examiner la réponse d'une preuve à plusieurs fréquences {#usage-dstz.math.matrix.spectral.fourier_transform}

[`fourier_transform` · Voir le principe et les paramètres](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform)

Donner à chaque atome, dans l'ordre du cadre, une fréquence angulaire. L'exemple lit d'abord la masse totale à l'origine, puis règle la première fréquence à π ; alors toutes les masses contenant le premier atome changent de signe. Pour balayer un lot de masses sur le même jeu de fréquences, on peut ajouter au tableau de masses un axe de fréquence de longueur un.

```pycon
>>> from math import pi
>>> from dstz.math.matrix.spectral import fourier_transform
>>> spectrum = fourier_transform([0, .4, .3, .3], [[0, 0], [pi, 0]])
>>> spectrum.real.round(6).tolist()
[1.0, -0.4]

```

## Restaurer la masse de chaque élément focal à partir d'échantillons complexes {#usage-dstz.math.matrix.spectral.inverse_fourier_transform}

[`inverse_fourier_transform` · Voir le principe et les paramètres](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform)

Ranger les axes de fréquence dans l'ordre du cadre, chaque axe partant de zéro et sans répéter l'échantillon 2π à la fin. Les quatre fréquences de l'exemple sont espacées de π/2. Si chaque axe ne prend que zéro et π et est déjà aplati dans l'ordre des indices de sous-ensemble, appeler directement `walsh_hadamard_transform` sur le spectre réel avec `inverse=True`.

```pycon
>>> from dstz.math.matrix.spectral import inverse_fourier_transform
>>> inverse_fourier_transform([1, .25-.75j, -.5, .25+.75j], 1).tolist()
[0.25, 0.75]

```

## Calculer en une fois toutes les fréquences composées de zéro et π {#usage-dstz.math.matrix.spectral.walsh_hadamard_transform}

[`walsh_hadamard_transform` · Voir le principe et les paramètres](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform)

Placer les masses dans l'ordre des indices de sous-ensemble ; le même indice dans la valeur de retour indique quels atomes prennent π comme fréquence. Dans l'exemple, la valeur spectrale du premier atome est négative car la masse qui le contient vaut 0.8. Conserver les valeurs négatives et l'entrée zéro lors de l'inversion.

```pycon
>>> from dstz.math.matrix.spectral import walsh_hadamard_transform
>>> spectrum = walsh_hadamard_transform([0, .3, .2, .5])
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> walsh_hadamard_transform(spectrum, inverse=True).round(6).tolist()
[0.0, 0.3, 0.2, 0.5]

```
