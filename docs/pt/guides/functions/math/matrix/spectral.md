# Calcular e inverter espetros de Fourier e Walsh–Hadamard

[`dstz.math.matrix.spectral` API](../../../../api/math/matrix/spectral.md)

## Observar a resposta de uma evidência em vários pontos de frequência {#usage-dstz.math.matrix.spectral.fourier_transform}

[`fourier_transform` · Ver princípio e parâmetros](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform)

Atribua a cada átomo uma frequência angular pela ordem do quadro. O exemplo lê primeiro a massa total na origem e depois coloca a primeira frequência em π, momento em que todas as massas que contêm o primeiro átomo mudam de sinal. Para varrer um lote de massas no mesmo conjunto de frequências, pode acrescentar ao array de massas um eixo de frequência de comprimento um.

```pycon
>>> from math import pi
>>> from dstz.math.matrix.spectral import fourier_transform
>>> spectrum = fourier_transform([0, .4, .3, .3], [[0, 0], [pi, 0]])
>>> spectrum.real.round(6).tolist()
[1.0, -0.4]

```

## Recuperar a massa de cada elemento focal a partir de amostras complexas {#usage-dstz.math.matrix.spectral.inverse_fourier_transform}

[`inverse_fourier_transform` · Ver princípio e parâmetros](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform)

Ordene os eixos de frequência pela ordem do quadro, cada eixo a começar em zero e sem repetir a amostra 2π no fim.
Os quatro pontos de frequência do exemplo estão separados por π/2. Se cada eixo usar apenas zero e π e já estiver achatado pela ordem do índice dos subconjuntos,
pode chamar-se diretamente `walsh_hadamard_transform` sobre o espetro real com `inverse=True`.

```pycon
>>> from dstz.math.matrix.spectral import inverse_fourier_transform
>>> inverse_fourier_transform([1, .25-.75j, -.5, .25+.75j], 1).tolist()
[0.25, 0.75]

```

## Calcular de uma vez todos os pontos de frequência formados por zero e π {#usage-dstz.math.matrix.spectral.walsh_hadamard_transform}

[`walsh_hadamard_transform` · Ver princípio e parâmetros](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform)

Coloque as massas pela ordem do índice dos subconjuntos; o mesmo índice no valor devolvido indica quais átomos usam π como frequência.
No exemplo o valor espetral do primeiro átomo é negativo porque a massa que o contém é 0.8.
Ao inverter é preciso conservar os números negativos e a entrada zero.

```pycon
>>> from dstz.math.matrix.spectral import walsh_hadamard_transform
>>> spectrum = walsh_hadamard_transform([0, .3, .2, .5])
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> walsh_hadamard_transform(spectrum, inverse=True).round(6).tolist()
[0.0, 0.3, 0.2, 0.5]

```
