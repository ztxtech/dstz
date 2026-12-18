# 질량 함수 생성 및 갱신

[`dstz.core.distribution` API](../../../api/core/distribution.md)

## 단일 범주와 후보군의 질량 기록하기 {#usage-dstz.core.distribution.Evidence}

[`Evidence` · 원리와 인자 보기](../../../api/core/distribution.md#dstz.core.distribution.Evidence)

날씨 예보는 비를 직접 지지할 수도 있고, 비와 맑음 중 하나라는 사실만 확정할 수도 있다. 두 질량을 각각 단일 원소 집합과 후보 집합에 기록하면 예제에서는 총질량 1인 두 기록을 얻는다. 증거를 결합하기 전에 각 가중치가 음수가 아닌지도 확인해야 한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> weather = Evidence({Element({'rain'}): 0.6, Element({'rain', 'dry'}): 0.4})
>>> len(weather), sum(weather.values())
(2, 1.0)

```

## 기존 매핑에서 증거 분포 구성하기 {#usage-dstz.core.distribution.Evidence.\_\_init\_\_}

[`Evidence.__init__` · 원리와 인자 보기](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__)

여러 판단을 한 번에 가져올 때는 먼저 초점 요소를 원소로 감싸고 가중치를 부동소수점 수로 정리한다. 예제의 1은 기록이 하나임을 뜻한다. 정규화 여부를 확인하려면 모든 가중치의 합도 따로 계산한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> len(Evidence({Element({'A'}): 1.0}))
1

```

## 기존 가중치를 하나씩 쓰거나 갱신하기 {#usage-dstz.core.distribution.Evidence.\_\_setitem\_\_}

[`Evidence.__setitem__` · 원리와 인자 보기](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__)

센서 결과를 하나씩 읽을 때 빈 분포를 먼저 만들고 같은 초점 요소 표현으로 하나씩 대입할 수 있다. 예제는 1.0을 다시 읽어 이 질량이 저장되었음을 보여 준다. 같은 키에 다시 대입하면 이전 값이 덮어쓰이므로, 누적하려면 먼저 원래 값을 읽어야 한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> source = Evidence()
>>> source[Element({'A'})] = 1.0
>>> source[Element({'A'})]
1.0

```

## 표지로 기존 기록의 가중치 찾기 {#usage-dstz.core.distribution.Evidence.\_\_getitem\_\_}

[`Evidence.__getitem__` · 원리와 인자 보기](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__)

조회할 때는 기록할 때와 같은 표지 타입을 사용하며, 처음 만든 키 객체를 보존할 필요는 없다. 예제는 문자열 A를 다시 감싸도 1.0을 읽는다. 없는 초점 요소를 0으로 처리해야 하면 키 타입을 확인한 다음 기본값을 받는 get을 사용한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> Evidence({Element('A'): 1.0})[Element('A')]
1.0

```
