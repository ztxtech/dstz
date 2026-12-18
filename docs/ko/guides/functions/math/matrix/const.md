# 변환 행렬 구성

[`dstz.math.matrix.const` API](../../../../api/math/matrix/const.md)

## 원자 하나의 변환을 틀 전체로 확장한다 {#usage-dstz.math.matrix.const.matrix_self_kron}

[`matrix_self_kron` · 원리와 인자 보기](../../../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron)

원자 하나를 처리하는 기저 행렬이 있으면 틀의 원자 수를 `n`에 넘긴다. 예는 `QFRM`을
원자 두 개로 확장하여 네 행 네 열을 얻는다. 두 번째 행은 1번과 3번 부분집합을 고른다.
표준 공통도 함수 행렬만 필요하면 `get_qfrm`을 바로 쓸 수 있다.

```pycon
>>> from dstz.math.matrix.const import QFRM, matrix_self_kron
>>> matrix_self_kron(QFRM, 2).shape
(4, 4)
>>> matrix_self_kron(QFRM, 2)[1].tolist()
[0.0, 1.0, 0.0, 1.0]
>>> matrix_self_kron(QFRM, 0).tolist()
[[1.0]]

```

## 접속 결합할 때 어떤 질량이 함께 더해지는지 확인한다 {#usage-dstz.math.matrix.const.get_qfrm}

[`get_qfrm` · 원리와 인자 보기](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm)

원자 하나로 행렬을 확인한다. 첫 번째 행의 두 1은 빈 집합과 단일 원소 집합의 질량을 누적하고
두 번째 행은 단일 원소 집합만 취한다. `matrix_rule`에서 접속 결합을 하려면 틀의 원자 수에 맞는
행렬을 넘긴다.

```pycon
>>> from dstz.math.matrix.const import get_qfrm
>>> get_qfrm(1).tolist()
[[1.0, 1.0], [0.0, 1.0]]

```

## 이접 결합에 쓰는 부분집합 합이 빈 집합을 포함하는지 확인한다 {#usage-dstz.math.matrix.const.get_bfrm}

[`get_bfrm` · 원리와 인자 보기](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm)

이접 결합을 항별로 검증해야 하면 `get_bfrm`으로 행렬을 생성한다. 예에서 첫 번째 행은 빈 집합 질량만
취하고 두 번째 행은 두 위치를 더한다. 빈 집합을 제외한 믿음 함수가 필요하면
`belief_transform`을 쓴다.

```pycon
>>> from dstz.math.matrix.const import get_bfrm
>>> get_bfrm(1).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```
