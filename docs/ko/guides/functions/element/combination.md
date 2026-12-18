# 집합과 부분 집합 생성

[`dstz.element.combination` API](../../../api/element/combination.md)

## 스칼라와 단일점 집합 기록 합치기 {#usage-dstz.element.combination.focal_set}

[`focal_set` · 원리와 인자 보기](../../../api/element/combination.md#dstz.element.combination.focal_set)

데이터 원본마다 같은 색을 문자열이나 단일 원소 집합으로 쓸 수 있으므로, 질량을 모으기 전에 표현을 통일할 수 있다.
예는 red가 색 하나만 담은 집합이 되는지 확인한다.
순열을 만나면 순서를 버릴지 먼저 정한 뒤 명시적으로 변환해야 한다.

```pycon
>>> from dstz.element.combination import focal_set
>>> focal_set('red') == {'red'}
True

```

## 판별 대기 중인 후보와 동시에 성립하는 사건 구분하기 {#usage-dstz.element.combination.ternary_features}

[`ternary_features` · 원리와 인자 보기](../../../api/element/combination.md#dstz.element.combination.ternary_features)

명제 순서를 고정하고 초점 요소마다 꼭짓점 특징을 만든다. A와 B가 동시에 성립함을 알고 있으면 둘 다에 바로 1을 준다.
아래 기록은 A와 B가 아직 판별되지 않았고 C는 배제되었음을 나타낸다.

```pycon
>>> from dstz.element.combination import ternary_features
>>> ternary_features('ABC', {'A', 'B'})
{'A': 0, 'B': 0, 'C': -1}
>>> ternary_features('ABC', 'A')
{'A': 1, 'B': -1, 'C': -1}

```

## 완전한 삼값 진리표 구성하기 {#usage-dstz.element.combination.ternary_codes}

[`ternary_codes` · 원리와 인자 보기](../../../api/element/combination.md#dstz.element.combination.ternary_codes)

명제 순서를 먼저 고정한 뒤 각 행의 부호를 명제와 하나씩 짝지어 읽는다. 두 항목 검사에는 아홉 가지 기록이 있으며,
동시 검출, 동시 배제, 어느 한 검사 결과가 반쯤 참인 경우를 포함한다.

```pycon
>>> from dstz.element.combination import ternary_codes
>>> list(ternary_codes(1))
[(-1,), (0,), (1,)]
>>> len(list(ternary_codes(2)))
9

```

## 최대 엔트로피 분포에서 각 초점 요소가 몇 가지 상태를 담는지 확인하기 {#usage-dstz.element.combination.max_deng_codes}

[`max_deng_codes` · 원리와 인자 보기](../../../api/element/combination.md#dstz.element.combination.max_deng_codes)

틀 크기를 고정하고, 자리별로 −1을 배제해 0과 1에 해당하는 원자를 남긴다.
원자가 두 개일 때 등질량 부호는 다섯 가지이며, 그중 세 가지가 같은 이원소 집합으로 사영된다.

```pycon
>>> from dstz.element.combination import max_deng_codes
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]

```

## 소규모 손계산용 문자 레이블 준비하기 {#usage-dstz.element.combination.simple_space}

[`simple_space` · 원리와 인자 보기](../../../api/element/combination.md#dstz.element.combination.simple_space)

서로 배타적인 가설 세 개를 다룰 때 가설 수만 넘기면 쓰기 편한 레이블을 얻는다.
예는 정렬을 해야 A, B, C로 보이지만, 원래 집합에는 고정된 순서가 없다.
벡터 첨자로 쓸 때는 이렇게 정렬한 순서를 저장해야 한다.

```pycon
>>> from dstz.element.combination import simple_space
>>> sorted(str(x) for x in simple_space(3))
['A', 'B', 'C']

```

## 공집합을 포함한 후보 사건 나열하기 {#usage-dstz.element.combination.powerset}

[`powerset` · 원리와 인자 보기](../../../api/element/combination.md#dstz.element.combination.powerset)

조합이 만드는 충돌을 확인할 때는 원자 두 개를 같은 틀에 넣고 공집합 옵션을 켠다.
예의 네 항목은 차례로 공집합, A만, 둘로 이루어진 집합, B만을 뜻한다.
첫 항목이 빈 튜플로 표시되는 것은 정렬을 위해서이며, 실제 초점 요소는 여전히 집합을 저장한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import powerset
>>> s = {Element('A'), Element('B')}
>>> sorted(tuple(sorted(x.value)) for x in powerset(s, allow_empty=True))
[(), ('A',), ('A', 'B'), ('B',)]

```

## 내부 구현

이 보조 함수들은 소스를 읽거나 디버깅할 때 참고합니다.

### 부분집합 구성원이 이중으로 감싸지는 문제 점검하기 {#usage-dstz.element.combination._raw_atoms}

[`_raw_atoms` · 원리와 인자 보기](../../../api/element/combination.md#dstz.element.combination._raw_atoms)

손으로 만든 원자와 도구가 만든 원소를 섞어 쓸 때는 부분집합을 이루기 전의 중간값을 확인할 수 있다.
예에서 A는 포장 한 겹을 벗고 B는 그대로 남으므로, 이후 집합을 만들면 원래 레이블과 바로 비교할 수 있다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import _raw_atoms
>>> _raw_atoms([Element('A'), 'B'])
['A', 'B']

```
