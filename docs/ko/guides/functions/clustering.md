# 증거 클러스터링

[`dstz.clustering` API](../../api/clustering.md)

## 두 클러스터 중심의 한가운데 떨어진 표본 찾기 {#usage-dstz.clustering.ECMResult}

[`ECMResult` · 원리와 인자 보기](../../api/clustering.md#dstz.clustering.ECMResult)

클러스터링이 수렴했는지 먼저 확인한 뒤, 클러스터 부분집합별로 각 행의 질량을 본다.
아래 예의 가운데 표본은 두 중심의 평균 위치에 정확히 놓이며, 마지막 열이 1이어서 모든 질량이 이 두 클러스터로 이루어진 집합에 배정되었음을 뜻한다.
이런 모호한 소속을 보존해야 할 때는 앞의 두 단일 클러스터 최댓값만 취하지 말고 조합 열도 함께 저장해야 한다.

```pycon
>>> from dstz.clustering import ECMResult, evidential_cmeans
>>> result: ECMResult = evidential_cmeans([[0], [1], [2]], [[0], [2]])
>>> result.converged, result.centers.tolist()
(True, [[0.0], [2.0]])
>>> result.masses[1].tolist()
[0.0, 0.0, 0.0, 1.0]

```

## 알려진 중심 두 개로 클러스터링 배정 결과 확인하기 {#usage-dstz.clustering.evidential_cmeans}

[`evidential_cmeans` · 원리와 인자 보기](../../api/clustering.md#dstz.clustering.evidential_cmeans)

먼저 표본과 초기 중심을 행마다 한 점, 열마다 한 특징인 행렬로 정리하고, 특징의 척도에 맞춰 이상치 거리를 고른다.
예의 두 표본은 각각 한 중심과 겹치므로 각 행에서 대응하는 단일 클러스터의 질량만 1이다.
첫 갱신에서 변위가 없고 목적함수는 0이며 수렴 표시는 참이다. 실제 데이터에서 공집합 질량이 크다면 이상치 거리를 너무 작게 잡지 않았는지 확인할 수 있다.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> result = evidential_cmeans([[0], [2]], [[0], [2]])
>>> result.masses.tolist()
[[0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0]]
>>> result.objective, result.iterations, result.converged
(0.0, 1, True)

```
