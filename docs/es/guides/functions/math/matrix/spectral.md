# Calcular e invertir espectros de Fourier y Walsh–Hadamard

[`dstz.math.matrix.spectral` API](../../../../api/math/matrix/spectral.md)

## Ver la respuesta de una evidencia en varios puntos de frecuencia {#usage-dstz.math.matrix.spectral.fourier_transform}

[`fourier_transform` · Ver principio y parámetros](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform)

Asigne a cada átomo una frecuencia angular en el orden del marco. El ejemplo lee primero la masa total en el origen y luego ajusta la primera frecuencia a π, con lo que cambian de signo las masas que contienen el primer átomo. Para recorrer un lote de masas con el mismo conjunto de frecuencias, puede añadir al array de masas un eje de frecuencias de longitud uno.

```pycon
>>> from math import pi
>>> from dstz.math.matrix.spectral import fourier_transform
>>> spectrum = fourier_transform([0, .4, .3, .3], [[0, 0], [pi, 0]])
>>> spectrum.real.round(6).tolist()
[1.0, -0.4]

```

## Recuperar la masa de cada elemento focal a partir de muestras complejas {#usage-dstz.math.matrix.spectral.inverse_fourier_transform}

[`inverse_fourier_transform` · Ver principio y parámetros](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform)

Ordene los ejes de frecuencia en el orden del marco, con cada eje desde cero y sin repetir la muestra 2π al final.
Los cuatro puntos de frecuencia del ejemplo están separados por π/2. Si cada eje solo toma cero y π y ya está aplanado en el orden del índice de subconjuntos,
se puede llamar a `walsh_hadamard_transform` sobre el espectro real con `inverse=True`.

```pycon
>>> from dstz.math.matrix.spectral import inverse_fourier_transform
>>> inverse_fourier_transform([1, .25-.75j, -.5, .25+.75j], 1).tolist()
[0.25, 0.75]

```

## Calcular de una vez todos los puntos de frecuencia formados por cero y π {#usage-dstz.math.matrix.spectral.walsh_hadamard_transform}

[`walsh_hadamard_transform` · Ver principio y parámetros](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform)

Coloque las masas en el orden del índice de subconjuntos; el mismo índice en el valor devuelto indica qué átomos usan π como frecuencia.
En el ejemplo el valor espectral del primer átomo es negativo porque la masa que lo contiene es 0.8.
Al invertir hay que conservar los números negativos y la entrada cero.

```pycon
>>> from dstz.math.matrix.spectral import walsh_hadamard_transform
>>> spectrum = walsh_hadamard_transform([0, .3, .2, .5])
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> walsh_hadamard_transform(spectrum, inverse=True).round(6).tolist()
[0.0, 0.3, 0.2, 0.5]

```
