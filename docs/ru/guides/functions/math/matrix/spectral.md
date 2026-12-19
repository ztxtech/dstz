# Вычисление и обращение спектров Фурье и Уолша–Адамара

[`dstz.math.matrix.spectral` API](../../../../api/math/matrix/spectral.md)

## Посмотреть отклик одного свидетельства в нескольких точках частоты {#usage-dstz.math.matrix.spectral.fourier_transform}

[`fourier_transform` · Принцип и параметры](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform)

Задайте каждому атому угловую частоту в порядке рамки. Пример сначала читает полную массу в начале координат, затем переводит первую частоту в π, и тогда все массы, содержащие первый атом, меняют знак. Чтобы прогнать пакет масс по одному набору точек частоты, добавьте к массиву масс ось частоты длины один.

```pycon
>>> from math import pi
>>> from dstz.math.matrix.spectral import fourier_transform
>>> spectrum = fourier_transform([0, .4, .3, .3], [[0, 0], [pi, 0]])
>>> spectrum.real.round(6).tolist()
[1.0, -0.4]

```

## Восстановить массу каждого фокального элемента из комплексных отсчётов {#usage-dstz.math.matrix.spectral.inverse_fourier_transform}

[`inverse_fourier_transform` · Принцип и параметры](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform)

Расположите оси частот в порядке рамки, начиная каждую ось с нуля и не повторяя в конце отсчёт 2π. Четыре точки частоты в примере отстоят на π/2. Если на каждой оси берутся только ноль и π и они уже развёрнуты в порядке индексов подмножеств, можно вызвать `walsh_hadamard_transform` для вещественного спектра с `inverse=True`.

```pycon
>>> from dstz.math.matrix.spectral import inverse_fourier_transform
>>> inverse_fourier_transform([1, .25-.75j, -.5, .25+.75j], 1).tolist()
[0.25, 0.75]

```

## Вычислить сразу все точки частоты из нуля и π {#usage-dstz.math.matrix.spectral.walsh_hadamard_transform}

[`walsh_hadamard_transform` · Принцип и параметры](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform)

Расположите массы в порядке индексов подмножеств; тот же индекс в результате указывает, для каких атомов частота равна π. В примере спектральное значение первого атома отрицательно, потому что масса, содержащая его, равна 0.8. При обращении сохраняйте отрицательные значения и нулевую запись.

```pycon
>>> from dstz.math.matrix.spectral import walsh_hadamard_transform
>>> spectrum = walsh_hadamard_transform([0, .3, .2, .5])
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> walsh_hadamard_transform(spectrum, inverse=True).round(6).tolist()
[0.0, 0.3, 0.2, 0.5]

```
