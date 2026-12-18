# 후보 순서 유지

[`dstz.element.permutation` API](../../../api/element/permutation.md)

## 두 후보의 모든 비어 있지 않은 순위 나열하기 {#usage-dstz.element.permutation.permutation_set}

[`permutation_set` · 원리와 인자 보기](../../../api/element/permutation.md#dstz.element.permutation.permutation_set)

하나만 고르는 경우와 둘 다 고르는 경우를 함께 고려하려면 두 후보를 넘기고 기본 설정을 유지한다.
예제는 네 결과를 나열하며, A가 앞선 경우와 B가 앞선 경우를 따로 센다.
충돌까지 표현해야 하면 빈 순열 선택을 켤 수 있다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import permutation_set
>>> s = {Element('A'), Element('B')}
>>> sorted(x.value for x in permutation_set(s))
[('A',), ('A', 'B'), ('B',), ('B', 'A')]

```

## 기준 명단 순서대로 공통 후보 거르기 {#usage-dstz.element.permutation.left_intersection}

[`left_intersection` · 원리와 인자 보기](../../../api/element/permutation.md#dstz.element.permutation.left_intersection)

순위를 유지해야 하는 명단을 왼쪽에 두고, 다른 명단은 거르는 데만 쓴다.
첫 예제에서 3은 여전히 2보다 앞에 있고, 둘째 예제에서 두 1은 오른쪽에 없으므로 모두 삭제된다.
두 명단을 맞바꾸면 남는 순서가 달라질 수 있다.

```pycon
>>> from dstz.element.permutation import left_intersection
>>> left_intersection((1, 3, 2), (2, 3))
(3, 2)
>>> left_intersection((1, 1, 2), (2,))
(2,)

```

## 두 순위를 합치고 동점 항목 식별하기 {#usage-dstz.element.permutation.order_code_intersection}

[`order_code_intersection` · 원리와 인자 보기](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection)

두 순위를 반복해서 읽어야 하므로 먼저 한 번만 반복할 수 있는 이터레이터를 튜플로 바꾼다.
첫 예제에서 c의 합친 위치가 b보다 앞서므로 결과는 하나뿐이다.
둘째 예제에서 a와 b가 동점이 되어 두 개의 단일 후보가 나오므로, 질량을 나눌 때 두 결과를 고려해야 한다.

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('b', 'c'), ('c', 'a', 'b'))
[('c', 'b')]
>>> order_code_intersection('ab', 'ba')
[('a',), ('b',)]

```

## 내부 구현

이 보조 함수들은 소스를 읽거나 디버깅할 때 참고합니다.

### 순열 전개의 레이블 순서 확인하기 {#usage-dstz.element.permutation._raw_atoms}

[`_raw_atoms` · 원리와 인자 보기](../../../api/element/permutation.md#dstz.element.permutation._raw_atoms)

순위에 감싼 요소와 원시 레이블이 섞여 있을 때, 순열 생성자에 넘긴 구성원이 풀려 있는지 확인한다.
예제는 B, A를 읽어 첫 항목이 포장을 벗긴 뒤에도 앞에 남음을 보여 준다.
입력이 이미 집합이라면 처음 순위를 복원할 수 없다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import _raw_atoms
>>> _raw_atoms([Element('B'), 'A'])
['B', 'A']

```

### 동점 위치에서 생기는 여러 결과 추적하기 {#usage-dstz.element.permutation.order_code_intersection.swap_key_value}

[`order_code_intersection.swap_key_value` · 원리와 인자 보기](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value)

순서 코드 교집합을 디버깅할 때 서로 완전히 반대인 색 순위 두 개로 내부 묶기 단계를 유발할 수 있다.
빨강과 파랑은 모두 위치 코드 1에 들어가고, 같은 묶음에서 매번 한 색만 고르므로 바깥 호출은 두 개의 단일 튜플을 얻는다.
이 단계는 함수 내부에서 일어나지만 반환된 후보 순서로 묶기 효과를 확인할 수 있다.

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]

```
