# 집합·순열·그래프 증거 결합

[`dstz.evpiece.dual` API](../../../api/evpiece/dual.md)

## 사용자 정의 집합 연산으로 두 보고를 결합한다 {#usage-dstz.evpiece.dual.combine_focals}

[`combine_focals` · 원리와 인자 보기](../../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals)

두 집합을 처리하는 규칙이 이미 있을 때는 매번 결과를 정확히 하나만 내는지 먼저 확인한다.
예에서는 A만 지지하는 같은 보고끼리 합집합을 취하면 원래 보고와 같아지므로 출력은 True이다.
연산이 빈 집합을 낼 수 있으면 나중에 그 질량을 어떻게 다룰지 따로 정해야 한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import combine_focals
>>> source = Evidence({Element({'A'}): 1.0})
>>> combine_focals(source, source, set.union) == source
True

```

## 두 독립 보고가 양립하는 부분에서 판단한다 {#usage-dstz.evpiece.dual.ds_rule}

[`ds_rule` · 원리와 인자 보기](../../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule)

먼저 두 보고의 클래스를 맞춘 뒤 서로 배타적인 질량이 얼마나 되는지 확인한다.
예에서 A와 B의 직접 충돌은 0.4이고 나머지 0.6을 분모로 쓰므로 A 단독 지지는
0.4에서 약 0.667로 바뀐다. 충돌도 분석하려면 정규화하지 않은 접속 결합 결과를 먼저 보존한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import ds_rule
>>> ev1 = Evidence({Element({'A'}): 0.8, Element({'A', 'B'}): 0.2})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in ds_rule(ev1, ev2).items())
[(['A'], 0.667), (['A', 'B'], 0.167), (['B'], 0.167)]

```

## 적어도 한 정보원이 지지하는 가능한 클래스를 보존한다 {#usage-dstz.evpiece.dual.disjunctive_rule}

[`disjunctive_rule` · 원리와 인자 보기](../../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule)

두 보고 중 적어도 하나가 신뢰할 만하다는 것만 알 때는 후보 집합의 각 쌍에 합집합을 취할 수 있다.
예에서 양쪽에 같은 가중치의 단일 원소가 둘씩 있어 네 쌍이 각각 0.25를 차지한다.
양쪽 모두 B를 고른 경우에만 단일 원소 B가 남는다. 나머지 세 항은 여전히 복합 사건이므로
각 항의 전체 질량을 한 클래스에 모두 적립하면 안 된다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import disjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'C'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in disjunctive_rule(ev1, ev2).items())
[(['A', 'B'], 0.25), (['A', 'C'], 0.25), (['B'], 0.25), (['B', 'C'], 0.25)]

```

## 보고를 결합할 때 모순이 차지하는 몫을 보존한다 {#usage-dstz.evpiece.dual.conjunctive_rule}

[`conjunctive_rule` · 원리와 인자 보기](../../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule)

두 관측이 일치하는지 비교할 때는 모든 교집합을 보존하고 먼저 출력의 빈 집합을 확인한다.
예에서 두 보고가 각각 A와 B에 질량 절반을 주므로 이 쌍이 0.25의 충돌을 기여하고
나머지 세 항은 각각 0.25가 된다. 충돌을 배제하고 판단하려면 나중에 비어 있지 않은 부분을
정규화한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import conjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in conjunctive_rule(ev1, ev2).items())
[([], 0.25), (['A'], 0.25), (['A', 'B'], 0.25), (['B'], 0.25)]

```

## 두 관계 그래프가 공통으로 지지하는 구조를 추출한다 {#usage-dstz.evpiece.dual.graph_rule}

[`graph_rule` · 원리와 인자 보기](../../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule)

먼저 노드 식별자와 간선 방향을 맞춘다. 기본 그래프 교집합은 양쪽이 공유하는 정점과 간선을 보존한다.
예에서 두 그래프는 모두 정점 a만 있고 간선이 없으므로 결합 결과가 원래 그래프와 같아 True를 반환한다.
공통 정점이 없는 경우에 질량이 얼마나 떨어지는지도 알고 싶으면 정규화를 끈다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.element.graph import Graph
>>> from dstz.evpiece.dual import graph_rule
>>> ev = Evidence({Element(Graph('a')): 1.0})
>>> graph_rule(ev, ev) == ev
True

```

## 첫 번째 순위로 양쪽에 공통인 선택지를 걸러 낸다 {#usage-dstz.evpiece.dual.rps_left_rule}

[`rps_left_rule` · 원리와 인자 보기](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule)

신뢰하는 순위를 왼쪽에 두고 오른쪽은 선정 목록만 제공한다.
예에서 1은 제거되고 3은 여전히 2보다 앞서므로 유일하게 남은 순열이 1.0을 얻는다.
오른쪽 순서를 쓰면 두 선택지의 순위가 뒤바뀐다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_left_rule
>>> ev1 = Evidence({Element((1, 3, 2)): 1.0})
>>> ev2 = Evidence({Element((2, 3)): 1.0})
>>> {str(k): v for k, v in rps_left_rule(ev1, ev2).items()}
{'(3, 2)': 1.0}

```

## 옛 목록으로 선택지를 거르고 새 순위를 유지한다 {#usage-dstz.evpiece.dual.rps_right_rule}

[`rps_right_rule` · 원리와 인자 보기](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule)

왼쪽에 옛 목록을, 오른쪽에 최신 순위를 놓고 각 순위를 순서 있는 튜플로 나타낸다.
예에서 두 목록의 원소는 같고 순서가 반대이므로 결과는 오른쪽 순위와 같아져 비교가 True이다.
옛 순위를 유지하려면 왼쪽 교집합 규칙을 쓴다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_right_rule
>>> left = Evidence({Element((1, 2)): 1.0})
>>> right = Evidence({Element((2, 1)): 1.0})
>>> rps_right_rule(left, right) == right
True

```

## 두 순위에서 순서가 서로 모순되는 선택지를 다룬다 {#usage-dstz.evpiece.dual.wang_orthogonal_rule}

[`wang_orthogonal_rule` · 원리와 인자 보기](../../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule)

두 순위가 모두 정렬에 참여해야 할 때는 튜플로 원래 위치를 유지한다.
첫 예는 원소를 보여 주기 위해서만 정렬했고 b와 c를 포함하는 결과가 약 0.783을 차지한다.
실제 순서를 볼 때는 튜플을 직접 읽어야 한다.
둘째 예는 두 순위가 정확히 반대여서 a와 b의 위치 코드가 같아 각각 후보 하나를 이루고
질량을 0.5씩 나눈다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import wang_orthogonal_rule
>>> ev1 = Evidence({Element(('b', 'c')): 0.9, Element(('a',)): 0.1})
>>> ev2 = Evidence({Element(('c', 'a', 'b')): 0.4, Element(('a',)): 0.6})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in wang_orthogonal_rule(ev1, ev2).items())
[(['a'], 0.217), (['b', 'c'], 0.783)]
>>> left = Evidence({Element(('a', 'b')): 1.0})
>>> right = Evidence({Element(('b', 'a')): 1.0})
>>> sorted((key.value, mass) for key, mass in wang_orthogonal_rule(left, right).items())
[(('a',), 0.5), (('b',), 0.5)]

```

## 내부 구현

이 보조 함수들은 소스를 읽거나 디버깅할 때 참고합니다.

### 결합 결과에서 충돌을 덜어 내고 다시 분배한다 {#usage-dstz.evpiece.dual._drop_empty_and_renormalize}

[`_drop_empty_and_renormalize` · 원리와 인자 보기](../../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize)

원래 충돌량을 분석용으로 남기려면 먼저 빈 키의 질량을 기록하고 초점 요소 유형에 맞는 빈 키를
넘긴다. 예에서 0.75를 제거하면 A만 남으므로 원래 0.25가 1.0으로 정규화된다.
이 연산은 넘긴 표를 직접 수정하므로 그 뒤에는 원래 충돌량을 표에서 읽을 수 없다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import _drop_empty_and_renormalize
>>> masses = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> _drop_empty_and_renormalize(masses, Element(set()))[Element({'A'})]
1.0

```
