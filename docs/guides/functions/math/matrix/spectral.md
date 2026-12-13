# 计算与反演傅里叶谱和 Walsh–Hadamard 谱

[`dstz.math.matrix.spectral` 的 API](../../../../api/math/matrix/spectral.md)

## 查看一份证据在多个频点的响应 {#usage-dstz.math.matrix.spectral.fourier_transform}

[`fourier_transform` · 查看原理和参数](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform)

按框架顺序给每个原子一个角频率。示例先在原点读出总质量，再把第一个
频率调到 π，此时包含第一个原子的质量都变号。要为一批质量扫描同一组频点，
可以给质量数组增加一个长度为一的频点轴。

```pycon
>>> from math import pi
>>> from dstz.math.matrix.spectral import fourier_transform
>>> spectrum = fourier_transform([0, .4, .3, .3], [[0, 0], [pi, 0]])
>>> spectrum.real.round(6).tolist()
[1.0, -0.4]

```

## 从复数采样值还原各个焦元的质量 {#usage-dstz.math.matrix.spectral.inverse_fourier_transform}

[`inverse_fourier_transform` · 查看原理和参数](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform)

按框架次序排列频率轴，每轴从零开始，末端不重复采样 2π。
示例的四个频点相隔 π/2。若每轴只取零和 π 且已经按子集下标展平，
可直接对实数谱调用 `walsh_hadamard_transform` 并设置 `inverse=True`。

```pycon
>>> from dstz.math.matrix.spectral import inverse_fourier_transform
>>> inverse_fourier_transform([1, .25-.75j, -.5, .25+.75j], 1).tolist()
[0.25, 0.75]

```

## 一次计算所有零和 π 组成的频点 {#usage-dstz.math.matrix.spectral.walsh_hadamard_transform}

[`walsh_hadamard_transform` · 查看原理和参数](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform)

按子集下标放入质量，返回值的同一下标表示哪些原子的频率取 π。
示例里第一个原子的谱值为负，因为包含它的质量占 0.8。
反演时要保留负数和第零项。

```pycon
>>> from dstz.math.matrix.spectral import walsh_hadamard_transform
>>> spectrum = walsh_hadamard_transform([0, .3, .2, .5])
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> walsh_hadamard_transform(spectrum, inverse=True).round(6).tolist()
[0.0, 0.3, 0.2, 0.5]

```
