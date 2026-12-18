# フーリエスペクトルと Walsh–Hadamard スペクトルを計算・反転する

[`dstz.math.matrix.spectral` の API](../../../../api/math/matrix/spectral.md)

## 一つの証拠が複数の周波数点で示す応答を見る {#usage-dstz.math.matrix.spectral.fourier_transform}

[`fourier_transform` · 仕組みと引数を見る](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform)

枠組みの順に各原子へ角周波数を与える。例ではまず原点で総質量を読み、次に最初の周波数を π に合わせる。このとき最初の原子を含む質量はすべて符号を変える。まとまった質量を同じ周波数群で走査するには、質量配列に長さ 1 の周波数軸を加える。

```pycon
>>> from math import pi
>>> from dstz.math.matrix.spectral import fourier_transform
>>> spectrum = fourier_transform([0, .4, .3, .3], [[0, 0], [pi, 0]])
>>> spectrum.real.round(6).tolist()
[1.0, -0.4]

```

## 複素数サンプル値から各焦点要素の質量を復元する {#usage-dstz.math.matrix.spectral.inverse_fourier_transform}

[`inverse_fourier_transform` · 仕組みと引数を見る](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform)

周波数軸を枠組みの順に並べ、各軸をゼロから始め、末尾で 2π を繰り返さない。例の四つの周波数点は π/2 間隔である。各軸がゼロと π だけを取り、すでに部分集合添字順で平坦化されているなら、実スペクトルに `inverse=True` を指定して `walsh_hadamard_transform` を呼べる。

```pycon
>>> from dstz.math.matrix.spectral import inverse_fourier_transform
>>> inverse_fourier_transform([1, .25-.75j, -.5, .25+.75j], 1).tolist()
[0.25, 0.75]

```

## ゼロと π からなる周波数点を一度にすべて計算する {#usage-dstz.math.matrix.spectral.walsh_hadamard_transform}

[`walsh_hadamard_transform` · 仕組みと引数を見る](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform)

質量を部分集合添字順に置く。戻り値の同じ添字は、どの原子の周波数を π にするかを表す。例では最初の原子を含む質量が 0.8 なので、最初の原子のスペクトル値は負になる。反転時には負の値と第 0 項目を保持する。

```pycon
>>> from dstz.math.matrix.spectral import walsh_hadamard_transform
>>> spectrum = walsh_hadamard_transform([0, .3, .2, .5])
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> walsh_hadamard_transform(spectrum, inverse=True).round(6).tolist()
[0.0, 0.3, 0.2, 0.5]

```
