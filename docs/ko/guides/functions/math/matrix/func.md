# 인덱스로 원자 찾기

[`dstz.math.matrix.func` API](../../../../api/math/matrix/func.md)

## 벡터 인덱스를 후보 항목으로 되돌리기 {#usage-dstz.math.matrix.func.get_ones_indices}

[`get_ones_indices` · 원리와 인자 보기](../../../../api/math/matrix/func.md#dstz.math.matrix.func.get_ones_indices)

질량 벡터를 디버그할 때는 먼저 0이 아닌 항의 인덱스를 꺼냅니다. 예에서 `5`는 위치 `0`과 `2`에 대응하며, 프레임이 `['A', 'B', 'C']`이면 그 항은 집합 `{'A', 'C'}`에 속합니다. 분포 전체를 복원하려면 벡터와 원래 프레임을 `from_mass_vector`에 직접 전달하세요.

```pycon
>>> from dstz.math.matrix.func import get_ones_indices
>>> get_ones_indices(0)
[]
>>> get_ones_indices(5)  # 二进制 101
[0, 2]
>>> get_ones_indices(10)  # 二进制 1010
[1, 3]

```
