# 초점 요소 정의 및 비교

[`dstz.core.atom` API](../../../api/core/atom.md)

## 사용자 지정 초점 요소의 식별 필드 고르기 {#usage-dstz.core.atom.Item}

[`Item` · 원리와 인자 보기](../../../api/core/atom.md#dstz.core.atom.Item)

사용자 지정 초점 요소를 사전 키로 써야 한다면 두 원소가 같은지를 결정하는 속성을 먼저 고른 뒤 그 이름을 하위 클래스에 선언하세요.
예에서는 구체 하위 클래스로 이름이 같은 원소 두 개를 만들고, 집합에 하나만 남아 같은 키로 취급된다는 것을 보여 줍니다.

```pycon
>>> from dstz.core.atom import Element, Item
>>> labels = [Element('A'), Element('A')]
>>> isinstance(labels[0], Item), len(set(labels))
(True, 1)

```

## 하위 클래스가 기본 클래스 초기화를 마쳤는지 확인하기 {#usage-dstz.core.atom.Item.\_\_init\_\_}

[`Item.__init__` · 원리와 인자 보기](../../../api/core/atom.md#dstz.core.atom.Item.__init__)

사용자 지정 원소에 내부 속성이 빠진 문제를 디버깅할 때는 먼저 하위 클래스 생성자가 기본 클래스 초기화 메서드를 호출하는지 확인하세요.
예의 True는 예약 속성이 비었음을 뜻하며, 실제 레이블 A는 여전히 공개된 value 속성에서 읽어야 합니다.

```pycon
>>> from dstz.core.atom import Element
>>> Element('A')._value is None
True

```

## 하위 클래스가 선언한 식별 필드 확인하기 {#usage-dstz.core.atom.Item.idattr}

[`Item.idattr` · 원리와 인자 보기](../../../api/core/atom.md#dstz.core.atom.Item.idattr)

새 형식을 설계할 때는 비교와 해시에 모두 필요한 속성을 나열하고 표시 이름처럼 변할 수 있는 정보는 넣지 마세요.
예에서는 추상 속성의 기본 구현을 직접 읽으면 빈 튜플이 나오고, 구체 원소는 value가 든 목록을 반환해 하위 클래스가 비교 근거를 지정했음을 보여 줍니다.

```pycon
>>> from dstz.core.atom import Element, Item
>>> Item.idattr.fget(Element('A'))
()
>>> Element('A').idattr
['value']

```

## 두 기록이 같은 초점 요소를 공유할 수 있는지 판단하기 {#usage-dstz.core.atom.Item.\_\_eq\_\_}

[`Item.__eq__` · 원리와 인자 보기](../../../api/core/atom.md#dstz.core.atom.Item.__eq__)

서로 다른 출처의 기록을 합치기 전에 양쪽 레이블을 같은 값 형태로 맞추세요.
예에서는 따로 만든 집합 초점 요소 두 개가 같다고 판정되므로 하나를 써서 다른 쪽으로 기록한 값을 찾을 수 있습니다.
한쪽이 문자열 A이고 다른 쪽이 A만 포함한 집합이라면 먼저 표현을 맞춰야 합니다.

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A'}) == Element({'A'})
True

```

## 입력 순서가 다른 사전 키 확인하기 {#usage-dstz.core.atom.Item.\_\_hash\_\_}

[`Item.__hash__` · 원리와 인자 보기](../../../api/core/atom.md#dstz.core.atom.Item.__hash__)

두 기록이 같은 후보를 다른 순서로 나열할 수 있으며, 색인을 만들 때는 이를 집합 초점 요소로 감쌉니다.
예는 True를 반환해 입력 순서를 뒤집어도 해시값이 같음을 보여 줍니다.
해시가 같아도 충돌이 일어날 수 있으므로 초점 요소가 같은지는 동등 비교로 판정합니다.

```pycon
>>> from dstz.core.atom import Element
>>> hash(Element({'A', 'B'})) == hash(Element({'B', 'A'}))
True

```

## 후보 집합과 순서 있는 후보 목록 구별하기 {#usage-dstz.core.atom.Element}

[`Element` · 원리와 인자 보기](../../../api/core/atom.md#dstz.core.atom.Element)

답이 A와 B 사이라는 것만 알면 집합을 쓰고, 어느 쪽이 먼저인지 기록해야 하면 튜플을 씁니다.
예에서 구성원 순서를 바꾸면 집합 초점 요소는 같지만 순열 초점 요소는 달라집니다.
분포를 만들기 전에 작업이 순서를 보존해야 하는지 먼저 정하세요.

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A', 'B'}) == Element({'B', 'A'})
True
>>> Element(('A', 'B')) == Element(('B', 'A'))
False

```

## 기존 순위를 순열 초점 요소로 저장하기 {#usage-dstz.core.atom.Element.\_\_init\_\_}

[`Element.__init__` · 원리와 인자 보기](../../../api/core/atom.md#dstz.core.atom.Element.__init__)

순위를 앞에서부터 튜플로 정리한 뒤 생성자에 넘겨 집합에서 순위가 사라지지 않게 하세요.
다시 읽은 튜플에서 B는 여전히 A보다 앞에 있습니다.
변경 가능한 집합을 대신 쓰면 원소를 키로 사용한 뒤 그 집합을 제자리에서 수정하지 마세요.

```pycon
>>> from dstz.core.atom import Element
>>> Element(('B', 'A')).value
('B', 'A')

```

## 추가 정보가 중복 제거에 영향을 주지 않는 이유 살펴보기 {#usage-dstz.core.atom.Element.idattr}

[`Element.idattr` · 원리와 인자 보기](../../../api/core/atom.md#dstz.core.atom.Element.idattr)

원소에 메모를 붙인 뒤에도 두 기록이 같은 키로 합쳐지면 비교에 쓰는 필드를 확인하세요.
예의 목록에는 value만 있어, 메모가 달라도 같은 형식이고 값이 같으면 두 원소가 여전히 같다는 것을 보여 줍니다.

```pycon
>>> from dstz.core.atom import Element
>>> Element(1).idattr
['value']

```

## 날씨 레이블 하나를 범례에 표시하기 {#usage-dstz.core.atom.Element.\_\_str\_\_}

[`Element.__str__` · 원리와 인자 보기](../../../api/core/atom.md#dstz.core.atom.Element.__str__)

예측 클래스를 표시할 때는 원소를 텍스트로 바꾼 뒤 범례에 넘길 수 있습니다.
예에서는 래퍼 클래스 이름을 빼고 rain을 얻습니다.
같은 이름의 텍스트가 다른 형식에서 나올 수 있으므로 나중에 가중치를 조회할 때는 원래 원소를 보관하세요.

```pycon
>>> from dstz.core.atom import Element
>>> str(Element('rain'))
'rain'

```

## 디버깅 출력에서 순열 순서 식별하기 {#usage-dstz.core.atom.Element.\_\_repr\_\_}

[`Element.__repr__` · 원리와 인자 보기](../../../api/core/atom.md#dstz.core.atom.Element.__repr__)

순열 묶음을 확인할 때는 먼저 개별 원소가 컨테이너 안에서 어떻게 표시되는지 보세요.
예의 괄호와 쉼표는 바탕 튜플이 2를 1보다 앞에 둔다는 것을 보여 줍니다.
기록에서 객체를 복원하려면 증거 직렬화 인터페이스로 형식 정보를 따로 저장해야 합니다.

```pycon
>>> from dstz.core.atom import Element
>>> repr(Element((2, 1)))
'(2, 1)'

```

## 집합 초점 요소에 후보가 몇 개 있는지 세기 {#usage-dstz.core.atom.Element.\_\_len\_\_}

[`Element.__len__` · 원리와 인자 보기](../../../api/core/atom.md#dstz.core.atom.Element.__len__)

질량을 후보에 똑같이 나누기 전에 후보를 집합으로 나타내고 원소 길이를 확인하세요.
예의 2는 빨강과 파랑이 각각 자리 하나를 차지한다는 뜻입니다.
공집합의 길이는 0이므로 똑같이 나누기 전에 충돌을 처리해야 합니다.

```pycon
>>> from dstz.core.atom import Element
>>> len(Element({'red', 'blue'}))
2

```

## 순열 레이블을 원래 순서대로 하나씩 읽기 {#usage-dstz.core.atom.Element.\_\_iter\_\_}

[`Element.__iter__` · 원리와 인자 보기](../../../api/core/atom.md#dstz.core.atom.Element.__iter__)

색 순위를 차례로 처리할 때는 색을 튜플에 넣고 원소를 반복하세요.
예에서는 red와 blue를 원래 순서대로 읽고, 문자열과 정수에서는 빈 목록을 얻습니다.
레이블 하나를 읽을 때는 value에 직접 접근해 스칼라를 빈 초점 요소로 잘못 보지 않게 하세요.

```pycon
>>> from dstz.core.atom import Element
>>> list(Element(('red', 'blue')))
['red', 'blue']
>>> list(Element('AB')), list(Element(3))
([], [])

```

## 레이블이 망라하는 서로 다른 원자 세기 {#usage-dstz.core.atom.atom_set}

[`atom_set` · 원리와 인자 보기](../../../api/core/atom.md#dstz.core.atom.atom_set)

여러 기록이 전체적으로 어떤 클래스와 관련되는지 알려면 각 값의 원자를 먼저 추출한 뒤 합집합을 구하세요.
예는 True를 반환해 red가 하나의 완전한 레이블로 집계된다는 것을 보여 줍니다.
순위도 비교해야 한다면 변환이 순서를 버리므로 원래 순열을 보관하세요.

```pycon
>>> from dstz.core.atom import atom_set
>>> atom_set('red') == {'red'}
True

```
