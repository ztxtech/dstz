# 순열 증거의 지지도와 순위 계산

[`dstz.evpiece.rps` API](../../../api/evpiece/rps.md)

## 순서를 무시하고 후보 그룹의 질량을 합산한다 {#usage-dstz.evpiece.rps.rps_support_mass}

[`rps_support_mass` · 원리와 인자 보기](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass)

두 순위가 A와 B의 위치만 바꾸었다면 합친 뒤 모든 질량이 같은 집합에 떨어진다.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_support_mass
>>> ev = Evidence({Element(('A', 'B')): 0.3, Element(('B', 'A')): 0.7})
>>> rps_support_mass(ev)[Element({'A', 'B'})]
1.0

```

## 역순이 하나의 순위에 미치는 영향을 정량화한다 {#usage-dstz.evpiece.rps.rps_measures}

[`rps_measures` · 원리와 인자 보기](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures)

B, A와 A, B는 모든 원소를 공유하므로 지지 개연성은 1이다.
두 순위의 상대 순서가 충돌하므로 순서 일치 개연성은 0이다.
공통 원소가 비어 있지 않고 양쪽 사영이 같을 때만 질량이 후자에 포함된다.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_measures
>>> scores = rps_measures('AB', Evidence({Element(('B', 'A')): 1.0}))
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.0)

```

## 양쪽 순서를 비교하고 충돌 질량을 확인한다 {#usage-dstz.evpiece.rps.adjacency_rule}

[`adjacency_rule` · 원리와 인자 보기](../../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule)

기본은 왼쪽 순서로 결합하고 비어 있지 않은 사건에 대해 정규화한다.
`normalize=False`를 넘기면 빈 튜플 키에서 충돌을 읽을 수 있다.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import adjacency_rule
>>> first = Evidence({Element(('A', 'B')): 1.0})
>>> second = Evidence({Element(('B', 'A')): 1.0})
>>> adjacency_rule(first, second, 'AB', side='right') == second
True

```

## 여러 번의 점수 매기기에서 순위 분포를 추정한다 {#usage-dstz.evpiece.rps.sample_rankings}

[`sample_rankings` · 원리와 인자 보기](../../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings)

한 평가자가 각 후보에 준 반복 점수를 넘긴다. 예에서 A와 B의 점수는 고정이고
C는 한 번만 점수 매겼으므로 모든 표본의 순위는 A, B이다.

```pycon
>>> from dstz import Element
>>> from dstz.evpiece.rps import sample_rankings
>>> ev, errors = sample_rankings({'A': [9, 9], 'B': [7, 7], 'C': [8]}, seed=1)
>>> ev[Element(('A', 'B'))], errors['A']
(1.0, 0.0)

```

## 커버리지가 다른 점수 정보원을 합친다 {#usage-dstz.evpiece.rps.fuse_rankings}

[`fuse_rankings` · 원리와 인자 보기](../../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

각 정보원의 `sample_rankings` 결과를 입력 순서대로 나열한다. 예에서 양쪽 점수가 모두 안정적이고
모든 후보를 덮는 정보원이 더 높은 점수를 얻는다. 공통 후보는 A뿐이므로 결국 A만 남는다.

```pycon
>>> from dstz.evpiece.rps import sample_rankings, fuse_rankings
>>> a = sample_rankings({'A': [9, 9], 'B': [6, 6]})
>>> b = sample_rankings({'A': [8, 8]})
>>> result, scores = fuse_rankings([a, b], 'AB')
>>> next(iter(result)).value, scores
(('A',), {0: 1.0, 1: 0.75})

```

## 반대 순위에서 후보 확률을 얻는다 {#usage-dstz.evpiece.rps.rps_marginal}

[`rps_marginal` · 원리와 인자 보기](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal)

1위 A의 질량은 0.6, 2위 B의 질량은 0.4이다. 가중치 0.7과 0.3으로 배분하면 0.54가 된다.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_marginal
>>> ev = Evidence({Element(('A', 'B')): 0.6, Element(('B', 'A')): 0.4})
>>> round(rps_marginal(ev)[Element('A')], 2)
0.54

```

## 내부 구현

이 보조 함수들은 소스를 읽거나 디버깅할 때 참고합니다.

### 분포를 확률 계산에 쓸 수 있는지 확인한다 {#usage-dstz.evpiece.rps._check_rps}

[`_check_rps` · 원리와 인자 보기](../../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps)

증거를 넘기면 함수가 순열, 빈 사건 질량, 전체 질량을 하나씩 확인한다.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import _check_rps
>>> _check_rps(Evidence({Element(('A',)): 1.0})) is None
True

```

### 각 순위에 배정되는 비율을 확인한다 {#usage-dstz.evpiece.rps._meowa_weights}

[`_meowa_weights` · 원리와 인자 보기](../../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights)

두 항목 순위에서 첫 항목이 주어진 선호 비율을 직접 받는다. 단일 항목 순위는 항상 전체 질량을 받는다.

```pycon
>>> from dstz.evpiece.rps import _meowa_weights
>>> [round(w, 2) for w in _meowa_weights(2, 0.7)]
[0.7, 0.3]

```
