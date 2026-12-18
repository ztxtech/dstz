# 충돌 비교 및 처리

[`dstz.evpiece.fusion` API](../../../api/evpiece/fusion.md)

## 두 정보원이 완전히 상호 배타적인지 확인한다 {#usage-dstz.evpiece.fusion.conflict_mass}

[`conflict_mass` · 원리와 인자 보기](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass)

정규화된 결합을 고르기 전에 클래스 부호화를 맞추고 충돌량을 계산한다.
예에서 한 정보원은 클래스 1만 인정하고 다른 쪽은 클래스 2만 인정하므로 1.0을 반환한다는 것은
양립하는 질량이 남지 않는다는 뜻이다. 이때 정규화 접속 결합에는 쓸 수 있는 분모가 없으므로
관측을 다시 살피거나 충돌을 보존하는 규칙을 명시적으로 고른다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conflict_mass
>>> conflict_mass(Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0}))
1.0

```

## 조화할 수 없는 판단을 모든 후보로 되돌린다 {#usage-dstz.evpiece.fusion.yager_rule}

[`yager_rule` · 원리와 인자 보기](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule)

보고가 모순될 때 모든 클래스를 다시 고려하고 싶으면 두 보고가 언급하지 않은 클래스까지 포함한
완전한 틀을 넘긴다. 예에서는 클래스 1과 2가 완전히 충돌하므로 1, 2, 3을 포함한 전체 집합이
1.0을 얻는다. 틀을 생략하면 클래스 3은 결과에 나타나지 않는다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import yager_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> yager_rule(a, b, {1, 2, 3})[Element({1, 2, 3})]
1.0

```

## 의견 차이를 충돌이 발생한 후보들 사이로 제한한다 {#usage-dstz.evpiece.fusion.dubois_prade_rule}

[`dubois_prade_rule` · 원리와 인자 보기](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule)

두 보고가 모두 후보 범위를 좁힐 수 있지만 구체적인 클래스에서 어긋날 때는 그 보고 쌍이
제시한 모든 선택지를 보존할 수 있다. 예에서 클래스 1과 2는 상호 배타적이므로 둘로 된 집합이
1.0을 얻는다. 목록에 클래스 3이 있어도 이 충돌 쌍이 클래스 3을 후보로 끌어들이지는 않는다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import dubois_prade_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> dubois_prade_rule(a, b)[Element({1, 2})]
1.0

```

## 두 보고의 충돌을 원래 지지도에 따라 되돌린다 {#usage-dstz.evpiece.fusion.pcr5_rule}

[`pcr5_rule` · 원리와 인자 보기](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

다툼이 있는 질량을 원래 판단으로 되돌리고 싶을 때는 각 정보원이 각 초점 요소에 준 원래 질량을
보존한다. 예에서 양쪽은 서로 다른 클래스를 1.0으로 지지하며 가중치가 같으므로 클래스 1이
0.5를 얻고 나머지 절반이 클래스 2로 간다. 세 개 이상의 정보원이 함께 참여하면
다중 정보원 규칙에 한꺼번에 넘긴다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr5_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr5_rule(a, b)[Element({1})]
0.5

```

## 서로 충돌하는 여러 분류 보고를 한꺼번에 처리한다 {#usage-dstz.evpiece.fusion.pcr6_rule}

[`pcr6_rule` · 원리와 인자 보기](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule)

포함할 모든 정보원을 함께 넘겨 두 개씩 융합하다 분배 결과가 바뀌는 것을 피한다.
예에서 두 보고는 클래스 1만, 다른 하나는 클래스 2만 지지하므로 앞쪽이 3분의 2를 얻고
비교는 True가 된다. 같은 보고를 두 번 넘기면 두 번 세어지므로 쓰기 전에 중복 기록을 확인한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr6_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr6_rule(left, left, right)[Element({1})] == 2 / 3
True

```

## 충돌 정도에 따라 교집합과 합집합의 가중치를 조절한다 {#usage-dstz.evpiece.fusion.florea_rule}

[`florea_rule` · 원리와 인자 보기](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule)

보고가 일치할 때는 공통 판단을 유지하고 의견 차이가 클 때는 후보 범위를 넓히고 싶으면
이 규칙을 쓸 수 있다. 예에서 두 보고가 완전히 충돌하여 교집합 부분의 가중치가 0으로
떨어지고 클래스 1과 2의 합집합이 1.0을 얻는다. 하류에서 단일 클래스를 골라야 한다면
별도의 결정 기준이 필요하다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import florea_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> florea_rule(left, right)[Element({1, 2})]
1.0

```

## 여러 분류 보고에 대해 등가중 평균 기준선을 만든다 {#usage-dstz.evpiece.fusion.mean_rule}

[`mean_rule` · 원리와 인자 보기](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule)

각 보고의 클래스를 맞춘 뒤 각 정보원을 한 번씩 넘긴다. 어떤 정보원에 없는 초점 요소는 0으로 센다.
예에서는 보고 하나만 넘기므로 클래스 1의 질량은 1.0으로 남아 키 표기를 확인할 수 있다.
클래스 2만 지지하는 보고를 더하면 두 클래스가 각각 절반을 차지한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import mean_rule
>>> mean_rule(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```

## 복합 클래스를 포함하는 두 보고의 차이를 측정한다 {#usage-dstz.evpiece.fusion.jousselme_distance}

[`jousselme_distance` · 원리와 인자 보기](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance)

두 기법의 출력을 비교할 때는 복합 초점 요소를 보존하고 클래스 식별자를 통일한다.
그러면 겹치는 집합이 유사성을 반영한다. 예에서 같은 보고와의 거리는 0.0이며
일관성 검사로 쓸 수 있다. 여러 보고를 비교할 때는 거리가 작은 순서로 정렬하여
참조 보고에 가장 가까운 결과를 찾는다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import jousselme_distance
>>> a = Evidence({Element(1): 1.0})
>>> jousselme_distance(a, a)
0.0

```

## 확정된 조건으로 후보 집합을 좁힌다 {#usage-dstz.evpiece.fusion.conditioning}

[`conditioning` · 원리와 인자 보기](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning)

새로운 정보를 확실한 사실로 다룰 수 있을 때만 그것을 조건 사건으로 삼는다.
예에서 원래 보고는 1 또는 2를 허용하고 확정 사건이 1이 되면 단일 원소 1의 질량이 1.0이 된다.
조건이 양의 질량을 가진 어떤 초점 요소와도 교집합이 없으면 조건의 출처를 다시 살핀다.
직접 정규화할 수는 없다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conditioning
>>> conditioning(Evidence({Element({1, 2}): 1.0}), 1)[Element({1})]
1.0

```

## 내부 구현

이 보조 함수들은 소스를 읽거나 디버깅할 때 참고합니다.

### 융합 전에 폐세계 증거의 형식을 확인한다 {#usage-dstz.evpiece.fusion._closed}

[`_closed` · 원리와 인자 보기](../../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed)

분류 보고를 가져올 때는 가능한 모든 클래스가 틀 안에 있고 빈 집합에 양의 질량이 없는지
먼저 확인한다. 예에서는 스칼라 1로 입력하고 단일 원소 집합으로 조회해도 1.0을 읽을 수 있다.
원래 보고가 빈 집합에 질량을 배정했다면 그 질량이 무엇을 뜻하는지 먼저 파악한 뒤
폐세계 규칙을 적용할지 결정한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import _closed
>>> _closed(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```
