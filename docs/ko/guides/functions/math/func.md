# 믿음과 개연성의 상한과 하한 계산

[`dstz.math.func` API](../../../api/math/func.md)

## 후보 클래스가 받을 수 있는 지지의 상한 추정하기 {#usage-dstz.math.func.pl}

[`pl` · 원리와 인자 보기](../../../api/math/func.md#dstz.math.func.pl)

후보 클래스를 선별할 때 남길 클래스만 모아 집합으로 만들고, 그 집합과 양립하는 질량이 얼마나 있는지 봅니다. 예에서는 질량 0.4가 A만 지지하고 나머지 0.6은 A와 B 사이에서 미정이므로 B가 받을 수 있는 것은 최대 0.6입니다. B를 이미 명시적으로 지지하는 몫을 보려면 같은 집합으로 믿음을 조회하세요.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import pl
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(pl(Element({'B'}), ev), 12)
0.6

```

## 여러 후보 클래스를 동시에 남기는 증거 찾기 {#usage-dstz.math.func.q}

[`q` · 원리와 인자 보기](../../../api/math/func.md#dstz.math.func.q)

증거가 A와 B를 모두 허용하는 양이 얼마인지 알려면 둘을 같은 조회 집합에 넣습니다. 첫 예에서는 두 클래스를 모두 포함하는 초점 요소만 조건을 만족하므로 0.6입니다. 둘째 예에서는 공집합으로 조회하면 모든 비어 있지 않은 초점 요소가 더해져 0.75입니다. 남은 0.25는 이미 공집합에 배정된 질량입니다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import q
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(q(Element({'A', 'B'}), ev), 12)
0.6
>>> empty = Element(set())
>>> q(empty, Evidence({empty: 0.25, Element('A'): 0.75}))
0.75

```

## 단일 클래스가 이미 받은 명시적 지지 확인하기 {#usage-dstz.math.func.bel}

[`bel` · 원리와 인자 보기](../../../api/math/func.md#dstz.math.func.bel)

의사결정에서 적어도 절반의 질량이 A를 명시적으로 지지해야 한다면 조회 집합에 A만 넣습니다. 예에서 질량 0.6은 B도 허용하므로 A에 명시적으로 귀속할 수 있는 것은 0.4뿐이며 아직 의사결정 요건을 충족하지 않습니다. 이때는 두 후보 클래스를 남기고 더 많은 증거를 기다릴 수 있습니다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import bel
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(bel(Element({'A'}), ev), 12)
0.4

```
