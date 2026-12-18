# Compute and invert Fourier and Walsh–Hadamard spectra

[`dstz.math.matrix.spectral` API](../../../../api/math/matrix/spectral.md)

## Inspect the response of one piece of evidence at multiple frequency points {#usage-dstz.math.matrix.spectral.fourier_transform}

[`fourier_transform` · View principle and parameters](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform)

Give each atom an angular frequency in frame order. The example first reads the total mass at the origin, then sets the first frequency to π, at which point all masses containing the first atom change sign. To scan a batch of masses at the same set of frequencies, add a frequency axis of length one to the mass array.

```pycon
>>> from math import pi
>>> from dstz.math.matrix.spectral import fourier_transform
>>> spectrum = fourier_transform([0, .4, .3, .3], [[0, 0], [pi, 0]])
>>> spectrum.real.round(6).tolist()
[1.0, -0.4]

```

## Recover the mass of each focal element from complex samples {#usage-dstz.math.matrix.spectral.inverse_fourier_transform}

[`inverse_fourier_transform` · View principle and parameters](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform)

Arrange frequency axes in frame order, starting each axis at zero and omitting the repeated 2π sample at the end. The example's four frequency points are spaced by π/2. If each axis uses only zero and π and is already flattened in subset-index order, call `walsh_hadamard_transform` on the real spectrum with `inverse=True`.

```pycon
>>> from dstz.math.matrix.spectral import inverse_fourier_transform
>>> inverse_fourier_transform([1, .25-.75j, -.5, .25+.75j], 1).tolist()
[0.25, 0.75]

```

## Compute all frequency points made of zero and π at once {#usage-dstz.math.matrix.spectral.walsh_hadamard_transform}

[`walsh_hadamard_transform` · View principle and parameters](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform)

Place masses in subset-index order; the same index in the return value indicates which atoms use π as their frequency. In the example the first atom's spectral value is negative because the mass containing it is 0.8. Preserve negative values and the zeroth entry when inverting.

```pycon
>>> from dstz.math.matrix.spectral import walsh_hadamard_transform
>>> spectrum = walsh_hadamard_transform([0, .3, .2, .5])
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> walsh_hadamard_transform(spectrum, inverse=True).round(6).tolist()
[0.0, 0.3, 0.2, 0.5]

```
