# 인접 행렬로 순열 인코딩 및 복원

[`dstz.element.adjacency` API](../../../api/element/adjacency.md)

## 고정된 틀에서 부분 순위 기록하기 {#usage-dstz.element.adjacency.encode_adjacency}

[`encode_adjacency` · 원리와 인자 보기](../../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency)

각 순위는 같은 행·열 순서를 공유한다. 예제에서 B가 A보다 앞서므로 둘째 행 첫째 열은 1이다.

```pycon
>>> from dstz.element.adjacency import encode_adjacency
>>> encode_adjacency(('B', 'A'), ('A', 'B')).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```

## 인접 행렬에서 순위 복원하기 {#usage-dstz.element.adjacency.decode_adjacency}

[`decode_adjacency` · 원리와 인자 보기](../../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency)

인코딩 때의 행·열 순서대로 레이블을 넘긴다. 행렬에 활성 노드가 하나뿐이면 복호화는 단일 항목 순열을 준다.

```pycon
>>> from dstz.element.adjacency import decode_adjacency
>>> decode_adjacency([[0, 0], [0, 1]], ('A', 'B')).value
('B',)

```

## 잘못된 순열 인코딩 걸러내기 {#usage-dstz.element.adjacency.is_valid_adjacency}

[`is_valid_adjacency` · 원리와 인자 보기](../../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency)

예제에서는 두 항목이 모두 나타나지만 연결되지 않아 선후 순서를 정할 수 없다. 구체적인 이유가 필요하면 복호화 함수를 직접 부른다.

```pycon
>>> from dstz.element.adjacency import is_valid_adjacency
>>> is_valid_adjacency([[1, 0], [0, 1]])
False

```

## 순위 중간의 후보 삭제하기 {#usage-dstz.element.adjacency.restrict_adjacency}

[`restrict_adjacency` · 원리와 인자 보기](../../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency)

첫째와 셋째 항목을 고르면 새 행렬은 첫째 행 셋째 열에서 두 항목을 직접 연결한다.

```pycon
>>> from dstz.element.adjacency import encode_adjacency, restrict_adjacency
>>> matrix = encode_adjacency('ABC', 'ABC')
>>> restrict_adjacency(matrix, [[1, 0, 0], [0, 0, 0], [0, 0, 1]]).tolist()[0]
[1.0, 0.0, 1.0]

```

## 구성원이 같은 것과 순서가 같은 것 구분하기 {#usage-dstz.element.adjacency.adjacency_contains}

[`adjacency_contains` · 원리와 인자 보기](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains)

예제의 두 구성원은 모두 원래 순위에 있지만 순서가 반대다. 구성원만 확인하려면 `ordered=False`를 넘긴다.

```pycon
>>> from dstz.element.adjacency import adjacency_contains, encode_adjacency
>>> adjacency_contains(encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC'))
False

```

## 공통 후보가 어느 순위를 따를지 결정하기 {#usage-dstz.element.adjacency.adjacency_intersection}

[`adjacency_intersection` · 원리와 인자 보기](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection)

왼쪽은 A를 C 앞에 두고 오른쪽은 순서를 뒤집는다. 오른쪽 교집합은 C, A를 준다.

```pycon
>>> from dstz.element.adjacency import adjacency_intersection, decode_adjacency, encode_adjacency
>>> a, b = encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC')
>>> decode_adjacency(adjacency_intersection(a, b, side='right'), 'ABC').value
('C', 'A')

```

## 내부 구현

이 보조 함수들은 소스를 읽거나 디버깅할 때 참고합니다.

### 순열 안의 레이블 확인하기 {#usage-dstz.element.adjacency._labels}

[`_labels` · 원리와 인자 보기](../../../api/element/adjacency.md#dstz.element.adjacency._labels)

순열 초점 요소를 이 함수에 넘겨 원래 순서를 읽는다. 틀도 같은 규칙으로 검사한다.

```pycon
>>> from dstz import Element
>>> from dstz.element.adjacency import _labels
>>> _labels(Element(('B', 'A')))
('B', 'A')

```

### 이산 행렬의 원래 항목 읽기 {#usage-dstz.element.adjacency._binary_square}

[`_binary_square` · 원리와 인자 보기](../../../api/element/adjacency.md#dstz.element.adjacency._binary_square)

간선을 추출하기 전에 원래 값을 확인하여 소수를 반올림한 뒤 합법 경로로 잘못 판정하지 않는다.

```pycon
>>> from dstz.element.adjacency import _binary_square
>>> _binary_square(((1, 0), (0, 0)))
[[1, 0], [0, 0]]

```
