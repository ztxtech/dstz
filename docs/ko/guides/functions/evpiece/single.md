# 할인과 확률 변환

[`dstz.evpiece.single` API](../../../api/evpiece/single.md)

## 복합 사건의 지지를 개별 클래스에 배분하기 {#usage-dstz.evpiece.single.pignistic_probability_transformation}

[`pignistic_probability_transformation` · 원리와 인자 보기](../../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation)

각 클래스의 기대 이익을 계산해야 할 때는 복합 초점 요소의 질량을 먼저 구성원에게 균등하게 나눌 수 있다.
첫 번째 예에서 A는 이미 0.4를 가지고 0.3을 더 받으므로 A와 B는 각각 0.7과 0.3을 얻는다.
두 번째 예는 0.8의 충돌을 먼저 제거한 뒤 A가 남은 부분에서 1.0을 차지한다. 결과를 보고할 때는 얼마나 많은 충돌을 제거했는지도 함께 밝혀야 한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import pignistic_probability_transformation
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> {str(k): round(v, 2) for k, v in pignistic_probability_transformation(ev).items()}
{'A': 0.7, 'B': 0.3}
>>> source = Evidence({Element(set()): 0.8, Element('A'): 0.2})
>>> pignistic_probability_transformation(source, normalize_conflict=True)[Element('A')]
1.0

```

## 기존 보고에 나타난 클래스 정리하기 {#usage-dstz.evpiece.single.get_fod}

[`get_fod` · 원리와 인자 보기](../../../api/evpiece/single.md#dstz.evpiece.single.get_fod)

데이터를 가져올 때는 복합 클래스가 집합으로 표현되었는지 먼저 확인한다. 예에서 집합은 A와 B 두 클래스를 주지만,
문자열 AB는 한 클래스만 준다. 비즈니스 목록에 아직 나타나지 않은 클래스가 있다면
이후 전체 틀이 필요한 연산에는 비즈니스 목록을 직접 사용해야 한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import get_fod
>>> sorted(get_fod(Evidence({Element({'A', 'B'}): 1.0})))
['A', 'B']
>>> sorted(get_fod(Evidence({Element('AB'): 1.0})))
['AB']

```

## 정보원의 신뢰 정도에 따라 단일점 지지 낮추기 {#usage-dstz.evpiece.single.shafer_discounting}

[`shafer_discounting` · 원리와 인자 보기](../../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting)

어떤 출처의 지지 중 8할을 유지하기로 했다면 신뢰도를 0.8로 두고, 전체 집합이 가능한 모든 클래스를 포함하는지 확인한다.
예에서 A는 0.6에서 0.48로 줄고, 전체 집합의 원래 질량을 축소한 뒤 0.2를 더해 최종적으로 0.52가 된다.
늘어난 부분은 아직 클래스를 확정할 수 없다는 뜻이며, 전부 B의 몫으로 계산하면 안 된다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import shafer_discounting
>>> ev = Evidence({Element({'A'}): 0.6, Element({'A', 'B'}): 0.4})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in shafer_discounting(ev, 0.8).items())
[(['A'], 0.48), (['A', 'B'], 0.52)]

```

## 각 클래스가 얼마나 많은 양립 지지를 받는지 보기 {#usage-dstz.evpiece.single.contour_transformation}

[`contour_transformation` · 원리와 인자 보기](../../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation)

보고에서 이미 배제된 클래스를 걸러 내려면 단일점 개연성을 하나씩 확인할 수 있다.
예에서 보고는 빨강만 지지하므로 red를 포함하는 단일점 집합으로 조회하면 1.0을 얻는다.
여러 클래스가 같은 초점 요소에 함께 나타나면 판독값이 동시에 모두 높을 수 있으므로, 바로 더해 총확률로 삼으면 안 된다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import contour_transformation
>>> contour_transformation(Evidence({Element('red'): 1.0}))[Element({'red'})]
1.0

```

## 각 클래스의 양립 지지 비율에 따라 확률 분배하기 {#usage-dstz.evpiece.single.plausibility_transformation}

[`plausibility_transformation` · 원리와 인자 보기](../../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation)

복합 초점 요소가 각 구성원에게 먼저 온전한 지지를 내주길 바란다면, 단일점 개연성을 계산한 뒤 한꺼번에 정규화할 수 있다.
예에서 A의 개연성은 1, B는 0.5이므로 A의 확률은 약 0.667이다.
값을 조회할 때는 스칼라 A를 감싼 키를 쓰며, 윤곽 함수를 조회할 때 쓰는 집합 키와 다르다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import plausibility_transformation
>>> source = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> round(plausibility_transformation(source)[Element('A')], 3)
0.667

```

## 크기가 다른 초점 요소의 변환 후 가중치 비교하기 {#usage-dstz.evpiece.single.temperature_transformation}

[`temperature_transformation` · 원리와 인자 보기](../../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation)

단일점과 복합 초점 요소의 질량이 같고, 부분집합 수로 나눈 뒤 지지가 더 집중되는 초점 요소를 부각하고 싶다면 1보다 큰 지수를 고른다.
예에서 두 초점 요소는 원래 각각 절반을 차지했지만, 지수를 2로 두면 단일점 A가 0.75, 복합 초점 요소가 0.25를 차지한다.
여기서 0.75는 여전히 초점 요소 질량이므로, 분류 확률이 필요하면 확률 변환을 한 번 더 해야 한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import temperature_transformation
>>> ev = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in temperature_transformation(ev, 2.0).items())
[(['A'], 0.75), (['A', 'B'], 0.25)]

```

## 삼값 기록에서 명제의 개연성 계산하기 {#usage-dstz.evpiece.single.ternary_mass}

[`ternary_mass` · 원리와 인자 보기](../../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass)

각 기록은 같은 꼭짓점 집합을 쓰며, 꼭짓점마다 참, 거짓 또는 반쯤 참을 준다. 먼저 이 기록들을 집합으로 사영하고,
`pl`로 대상과 교차하는 질량을 누적한다. 아래 두 행은 모두 A를 배제하지 않는다.

```pycon
>>> from dstz import Element, Evidence, Graph, pl
>>> from dstz.evpiece import ternary_mass
>>> both = Graph('AB', features={'A': 1, 'B': 1})
>>> missing = Graph('AB', features={'A': 0, 'B': 1})
>>> projected = ternary_mass(Evidence({Element(both): 0.4, Element(missing): 0.6}))
>>> pl(Element('A'), projected)
1.0

```
