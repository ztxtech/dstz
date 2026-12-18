# 중복 정보원 처리

[`dstz.evpiece.decomposition` API](../../../api/evpiece/decomposition.md)

## 단일 증거에서 단순 지지 인자 추출하기 {#usage-dstz.evpiece.decomposition.canonical_weights}

[`canonical_weights` · 원리와 인자 보기](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights)

두 출처가 같은 명제에 제공하는 지지를 비교하려면 먼저 공통 틀을 선택하고 전체 집합 질량이 양수인지 확인한다.
예시에서 A의 정준 가중치는 0.25이며, A에 0.75의 지지를 주는 인자에 해당한다.
분해 결과를 저장할 때는 틀도 함께 저장한다. 반환된 키만 보면 B를 놓친다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import canonical_weights
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> canonical_weights(ev)[Element({'A'})]
0.25

```

## 저장한 가중치에서 원래 질량 할당 복원하기 {#usage-dstz.evpiece.decomposition.from_canonical_weights}

[`from_canonical_weights` · 원리와 인자 보기](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.from_canonical_weights)

분해 결과를 읽을 때는 원래의 완전한 틀도 함께 전달한다. 예시에서는 빈 가중치 표가 1.0을 전부 전체 집합에 주므로
어느 단일 범주에도 편향이 없다. A의 가중치 0.25를 추가하면 A 단독이 0.75를 얻는다.
이 예시로 저장 시 지지 질량을 가중치로 잘못 기록했는지 확인할 수 있다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decomposition import from_canonical_weights
>>> from_canonical_weights({}, {'A', 'B'})[Element({'A', 'B'})]
1.0
>>> from_canonical_weights({Element({'A'}): 0.25}, {'A', 'B'})[Element({'A'})]
0.75

```

## 같은 관측을 여러 번 인용했을 수 있는 보고 결합하기 {#usage-dstz.evpiece.decomposition.cautious_rule}

[`cautious_rule` · 원리와 인자 보기](../../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule)

두 보고가 같은 관측을 재사용할 수 있다면 먼저 두 보고 모두 같은 전체 집합에 양의 질량을 유지하는지 확인한다.
예시는 같은 보고를 두 번 전달하며 결과가 원래 보고와 같으므로 비교 결과는 True다.
이 결과가 결정을 이끌어야 한다면 먼저 결합 결과에 공집합 질량이 남아 있는지 확인한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decomposition import cautious_rule
>>> ev = Evidence({Element({'A'}): 0.75, Element({'A', 'B'}): 0.25})
>>> cautious_rule(ev, ev) == ev
True

```
