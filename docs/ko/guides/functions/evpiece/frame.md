# 틀 간 변환

[`dstz.evpiece.frame` API](../../../api/evpiece/frame.md)

## 굵은 분류 보고를 가는 분류 목록으로 사상하기 {#usage-dstz.evpiece.frame.refinement}

[`refinement` · 원리와 인자 보기](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement)

옛 보고가 큰 클래스 a만 주었고 새 목록이 이를 1과 2로 나누면, a에 이 두 하위 클래스로 이루어진 블록을 준다.
예에서 1.0이 블록 전체에 남는데, 둘 중 하나만 성립한다는 것만 알고 있다는 뜻이다.
이후 가는 분류 증거와 합칠 수 있으며, 두 하위 클래스에 각각 절반을 나눠 줄 필요는 없다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> refinement(Evidence({Element('a'): 1.0}), {'a': {1, 2}})[Element({1, 2})]
1.0

```

## 가는 분류 예측을 큰 클래스 증거로 모으기 {#usage-dstz.evpiece.frame.coarsening}

[`coarsening` · 원리와 인자 보기](../../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening)

큰 클래스 결과를 보고할 때는 세분화 때의 목록을 그대로 쓰며, 큰 클래스를 키로, 하위 클래스 집합을 값으로 적는다.
예에서 가는 클래스 1이 이미 a에 속함을 확정할 수 있으므로 큰 클래스 a는 1.0을 얻는다.
하나의 초점 요소가 두 큰 클래스에 걸치면 질량은 그 두 큰 클래스로 이루어진 집합에 남는다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import coarsening
>>> coarsening(Evidence({Element(1): 1.0}), {'a': {1, 2}})[Element({'a'})]
1.0

```

## 단변량 보고에 알려지지 않은 다른 차원 채우기 {#usage-dstz.evpiece.frame.vacuous_extension}

[`vacuous_extension` · 원리와 인자 보기](../../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension)

단변량 보고를 결합 보고와 합치려면 다른 차원의 가능한 값을 모두 나열하고 열 순서를 맞춘다.
예에서 알려진 값 a가 왼쪽에 있고 오른쪽에는 1만 있으므로, 튜플로 이루어진 단일점 집합이 1.0을 얻는다.
오른쪽에 다른 값이 더 있다면 모두 전체 집합에 넣어야 하며, 가능한 조합 전체가 원래 질량을 나누어 가진다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import vacuous_extension
>>> vacuous_extension(Evidence({Element('a'): 1.0}), {1})[Element({('a', 1)})]
1.0

```

## 두 열로 된 결합 기록에서 한 열의 증거 추출하기 {#usage-dstz.evpiece.frame.marginalization}

[`marginalization` · 원리와 인자 보기](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization)

결합 기록은 튜플을 집합에 넣고, 남기려는 열을 지정한다.
예는 왼쪽 열을 남기므로 a가 있는 단일점 집합이 1.0을 얻는다. 오른쪽 열이 궁금하면 좌표 1을 고르고,
오른쪽 열의 값으로 결과를 조회한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> marginalization(Evidence({Element({('a', 1)}): 1.0}))[Element({'a'})]
1.0

```

## 내부 구현

이 보조 함수들은 소스를 읽거나 디버깅할 때 참고합니다.

### 변환 전에 단일점 초점 요소의 표기 통일하기 {#usage-dstz.evpiece.frame._transform}

[`_transform` · 원리와 인자 보기](../../../api/evpiece/frame.md#dstz.evpiece.frame._transform)

스칼라와 집합을 섞어 쓴 데이터를 다룰 때는 집합 생성자를 사상으로 먼저 쓸 수 있다.
예에서 스칼라 1은 1만 담은 집합이 되며, 조회한 질량은 여전히 1.0이다.
자신의 사상으로 바꿀 때는 모든 키를 포함해야 하며, 질량이 0인 항목도 사상 검사를 거친다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import _transform
>>> _transform(Evidence({Element(1): 1.0}), set)[Element({1})]
1.0

```

### 가는 클래스가 단 하나의 소속만 갖는지 확인하기 {#usage-dstz.evpiece.frame._owners}

[`_owners` · 원리와 인자 보기](../../../api/evpiece/frame.md#dstz.evpiece.frame._owners)

가는 클래스를 모으기 전에 굵은 클래스별로 각자 포함하는 가는 클래스를 나열한다.
예에서 역조회 표는 가는 클래스 1을 굵은 클래스 a로 가리키며, 이후 이를 근거로 분류할 수 있다.
두 굵은 클래스가 모두 1을 포함한다면 이 분할을 먼저 고친 뒤 거칠게 하기를 해야 한다.

```pycon
>>> from dstz.evpiece.frame import _owners
>>> _owners({'a': {1}})
{1: 'a'}

```

### 굵은 초점 요소를 전개했을 때 어떤 하위 클래스가 포함되는지 확인하기 {#usage-dstz.evpiece.frame.refinement.expand}

[`refinement.expand` · 원리와 인자 보기](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand)

세분화 결과에서 빠진 항목을 살펴볼 때는 a만 담은 초점 요소와 그 블록을 바깥쪽 세분화 함수에 넘긴다.
예는 True를 반환하여 전개된 같은 집합에 1과 2가 모두 들어 있음을 보여 준다.
원래 초점 요소에 큰 클래스가 여러 개 있으면 기대 결과는 대응하는 모든 블록의 합집합이다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True

```

### 여러 행을 사영했을 때 중복이 올바르게 제거되는지 판단하기 {#usage-dstz.evpiece.frame.marginalization.project}

[`marginalization.project` · 원리와 인자 보기](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project)

왼쪽 열이 같고 오른쪽 열이 다른 두 행을 바깥쪽 주변화 함수에 넘겨 왼쪽 열을 남긴다.
예는 비교 결과가 True이며, 두 행을 사영하면 a만 하나 남는다는 것을 보여 준다.
두 행은 원래 같은 초점 요소에 속하므로 그 초점 요소의 질량은 한 번만 세어야 한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True

```
