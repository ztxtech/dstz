# 푸리에 및 Walsh–Hadamard 스펙트럼 계산 및 역변환

[`dstz.math.matrix.spectral` API](../../../../api/math/matrix/spectral.md)

## 한 증거가 여러 주파수점에서 보이는 응답 살펴보기 {#usage-dstz.math.matrix.spectral.fourier_transform}

[`fourier_transform` · 원리와 인자 보기](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform)

틀 순서대로 각 원자에 각주파수를 준다. 예제는 먼저 원점에서 총질량을 읽고, 다음에 첫 번째 주파수를 π로 맞춘다. 이때 첫 번째 원자를 포함하는 질량은 모두 부호가 바뀐다. 질량 묶음을 같은 주파수 집합에서 훑으려면 질량 배열에 길이 1인 주파수 축을 추가할 수 있다.

```pycon
>>> from math import pi
>>> from dstz.math.matrix.spectral import fourier_transform
>>> spectrum = fourier_transform([0, .4, .3, .3], [[0, 0], [pi, 0]])
>>> spectrum.real.round(6).tolist()
[1.0, -0.4]

```

## 복소 샘플 값에서 각 초점 요소의 질량 복원하기 {#usage-dstz.math.matrix.spectral.inverse_fourier_transform}

[`inverse_fourier_transform` · 원리와 인자 보기](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform)

주파수 축을 틀 순서로 배열하고 각 축을 0에서 시작하며 끝에서 2π를 반복하지 않는다. 예제의 네 주파수점은 π/2 간격이다. 각 축이 0과 π만 쓰고 이미 부분집합 인덱스 순서로 펼쳐졌다면 실수 스펙트럼에 `inverse=True`를 지정해 `walsh_hadamard_transform`을 바로 호출할 수 있다.

```pycon
>>> from dstz.math.matrix.spectral import inverse_fourier_transform
>>> inverse_fourier_transform([1, .25-.75j, -.5, .25+.75j], 1).tolist()
[0.25, 0.75]

```

## 0과 π로 이루어진 주파수점을 한 번에 모두 계산하기 {#usage-dstz.math.matrix.spectral.walsh_hadamard_transform}

[`walsh_hadamard_transform` · 원리와 인자 보기](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform)

질량을 부분집합 인덱스 순으로 넣는다. 반환값의 같은 인덱스는 어떤 원자의 주파수를 π로 하는지 나타낸다. 예제에서 첫 번째 원자의 스펙트럼 값은 음수인데, 이를 포함하는 질량이 0.8이기 때문이다. 반전할 때 음수와 0번 항을 보존한다.

```pycon
>>> from dstz.math.matrix.spectral import walsh_hadamard_transform
>>> spectrum = walsh_hadamard_transform([0, .3, .2, .5])
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> walsh_hadamard_transform(spectrum, inverse=True).round(6).tolist()
[0.0, 0.3, 0.2, 0.5]

```
