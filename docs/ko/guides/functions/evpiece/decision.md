# 증거로 의사 결정

[`dstz.evpiece.decision` API](../../../api/evpiece/decision.md)

## 동점 후보 가운데 거부할지 판단하기 {#usage-dstz.evpiece.decision.decide}

[`decide` · 원리와 인자 보기](../../../api/evpiece/decision.md#dstz.evpiece.decision.decide)

클래스 하나만 고를 때는 먼저 기본 기준이 유일한 답을 주는지 확인합니다. 예에서는 질량 전체가 A와 B로 된 집합에 있어 똑같이 나누면 둘이 동점이 되고, 집합의 첫 항목을 고르면 동점 정보를 잃습니다. 거부 선택지를 유지하려면 `bel_reject`를 쓸 수 있습니다. 두 번째 예에서는 A의 0.4가 그 여집합의 0.6보다 낮으므로 공집합이 반환되고, 이 표본을 검토로 보낼 수 있습니다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decision import decide
>>> decide(Evidence({Element({'A', 'B'}): 1.0})) == {Element({'A'}), Element({'B'})}
True
>>> source = Evidence({Element('A'): 0.4, Element('B'): 0.3, Element('C'): 0.3})
>>> decide(source, criterion='bel_reject')
set()

```

## 분류 확률에서 포함 관계에 있는 집합 증거 복원하기 {#usage-dstz.evpiece.decision.inverse_pignistic}

[`inverse_pignistic` · 원리와 인자 보기](../../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic)

분류기의 확률을 얻으면 먼저 클래스가 서로 배타적이고 확률 합이 1인지 확인하세요. 예에서 A와 B의 확률은 각각 0.75와 0.25이며, 둘을 포함한 집합이 0.5를 받고 나머지 0.5는 A에만 갑니다. 다시 BetP를 계산하면 원래 확률을 확인할 수 있지만, 같은 확률이 다른 질량 배분에서도 나올 수 있습니다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decision import inverse_pignistic
>>> inverse_pignistic({'A': 0.75, 'B': 0.25})[Element({'A', 'B'})]
0.5

```
