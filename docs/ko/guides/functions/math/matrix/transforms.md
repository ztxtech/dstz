# 질량 벡터 배치 처리

[`dstz.math.matrix.transforms` API](../../../../api/math/matrix/transforms.md)

## 초점 요소 사전을 배치 계산할 수 있는 벡터로 변환하기 {#usage-dstz.math.matrix.transforms.mass_vector}

[`mass_vector` · 원리와 인자 보기](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector)

여러 기록을 결합할 준비를 할 때는 모든 기록에 같은 원자 목록을 먼저 고정한다. 예제는 파랑을 빨강보다 앞에 두므로 빨강만을 지지하는 질량은 첨자 `2`에 나타난다. 다음 기록에 파랑만 나타나도 같은 목록을 써야 한다.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.transforms import mass_vector
>>> mass_vector(Evidence({Element('red'): 1.0}), ['blue', 'red']).tolist()
[0.0, 0.0, 1.0, 0.0]

```

## 배치 연산에서 한 표본의 초점 요소 읽기 {#usage-dstz.math.matrix.transforms.from_mass_vector}

[`from_mass_vector` · 원리와 인자 보기](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector)

배치에서 한 행을 골라 인코딩 때의 원자 순서로 복원한다. 예제에서는 첫 항목 `0.25`가 공집합 질량으로 남는다. `1e-14`가 반올림 오차임을 확인했다면 `atol=1e-12`로 걸러낼 수 있다. 훈련에서는 미분을 마친 뒤 복호화한다.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> from_mass_vector([0.25, 0.75], ['red'])[Element(set())]
0.25
>>> len(from_mass_vector([1e-14, 1.0], ['red'], atol=1e-12))
1

```

## 한 후보의 지지 하한과 상한 계산하기 {#usage-dstz.math.matrix.transforms.belief_transform}

[`belief_transform` · 원리와 인자 보기](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform)

같은 벡터로 먼저 기본 `belief`를 계산하고 다음에 `plausibility`를 고른다. 예제의 첨자 `1`은 첫 번째 원자에 해당하며, 직접 지지는 `0.5`이고 여전히 지지할 수 있는 질량까지 더하면 `0.75`이다. 질량을 복원하려면 `inverse=True`로 두고 총질량이 1이 아니면 `total_mass`를 넘긴다.

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> belief_transform([0.25, 0.5, 0, 0.25]).tolist()
[0.0, 0.5, 0.0, 0.75]
>>> belief_transform([0.25, 0.5, 0, 0.25], domain="plausibility").tolist()
[0.0, 0.75, 0.25, 0.75]
>>> belief_transform([0, 0.75], inverse=True).tolist()
[0.25, 0.75]

```

## 큰 행렬을 만들지 않고 배치로 합 구하기 {#usage-dstz.math.matrix.transforms.powerset_transform}

[`powerset_transform` · 원리와 인자 보기](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform)

각 표본의 질량을 마지막 차원에 둔다. 주어진 집합을 포함하는 초점 요소를 알고 싶으면 `commonality`, 그 집합 안에 드는 초점 요소만 세려면 `implicability`를 고른다. 두 번째 예제는 왕복 변환으로 `[0.25, 0.75]`를 복원한다. 반전에는 순방향 계산과 같은 `domain`을 써야 한다.

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform([0, 0.25, 0, 0.75]).tolist()
[1.0, 1.0, 0.75, 0.75]
>>> values = powerset_transform([0.25, 0.75], domain="implicability")
>>> powerset_transform(values, domain="implicability", inverse=True).tolist()
[0.25, 0.75]

```

## 두 모델 묶음이 주는 질량 벡터를 한 번에 결합하기 {#usage-dstz.math.matrix.transforms.combine_vectors}

[`combine_vectors` · 원리와 인자 보기](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors)

양쪽의 마지막 차원은 같은 부분집합 순서를 써야 한다. 예제에서 두 모델은 각각 첫째와 둘째 원자만 고른다. 기본 접속 결합은 질량을 첨자 `0`에 두어 완전 충돌을 나타낸다. `disjunctive`로 바꾸면 질량이 마지막 항목으로 옮겨져 두 원자가 모두 후보로 남는다는 뜻이다. 배치 입력에서는 각 행을 같은 방법으로 읽는다.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0]).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0], rule="disjunctive").tolist()
[0.0, 0.0, 0.0, 1.0]
>>> combine_vectors([0, 1, 0, 0], [0, 1, 0, 0], rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]

```
