# 프로토타입 거리로 질량 계산

[`dstz.enn` API](../../api/enn.md)

## 원형의 의견이 엇갈릴 때 전체 집합 질량 살펴보기 {#usage-dstz.enn.prototype_masses}

[`prototype_masses` · 원리와 인자 보기](../../api/enn.md#dstz.enn.prototype_masses)

표본과 원형의 특징 척도를 먼저 맞춘 뒤, 원형의 행 순서대로 소속도, 신뢰도, 정밀도를 적는다.
예에서 표본은 첫 번째 원형과 겹치고 신뢰도가 0.5뿐이므로 질량의 절반은 전체 집합에 남는다.
같은 신뢰도로 다른 클래스를 지지하는 원형을 더하면 두 클래스와 전체 집합이 각각 약 3분의 1을 차지하며, 마지막 항은 두 클래스를 아직 구분할 수 없는 질량을 뜻한다.

```pycon
>>> from dstz.enn import prototype_masses
>>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
[0.5, 0.0, 0.5]
>>> masses = prototype_masses([0], [[0], [0]], [[1, 0], [0, 1]], [0.5, 0.5], [1, 1])
>>> [round(float(value), 4) for value in masses]
[0.3333, 0.3333, 0.3333]

```
