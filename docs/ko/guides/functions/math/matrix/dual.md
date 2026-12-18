# 행렬로 증거 결합 및 철회

[`dstz.math.matrix.dual` API](../../../../api/math/matrix/dual.md)

## 사용자 행렬로 결합 규칙 검증하기 {#usage-dstz.math.matrix.dual.matrix_rule}

[`matrix_rule` · 원리와 인자 보기](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule)

행렬의 원자 순서를 그대로 `fod`에 전달합니다. 예에서는 `get_qfrm(2)`로 결합을 검증합니다. 먼저 충돌 `0.75`와 `A`에 남은 `0.25`를 읽은 다음, 결과를 첫 번째 자리에 두고 `mul=False`로 두 번째 증거를 철회합니다. 두 번째 증거가 전체 집합에 `0.25`를 남기므로 모든 상위집합 합이 양수이고 철회 후 첫 번째 증거를 복원할 수 있습니다. 두 번째 증거가 `B`만 지지하면 결합 후에는 첫 번째 증거가 `A`를 지지했는지 공집합을 지지했는지 구별할 수 없습니다. `0/0`을 만나면 후보 해만 얻을 수 있습니다.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.const import get_qfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> matrix, frame = get_qfrm(2), ['A', 'B']
>>> result = matrix_rule(first, second, matrix, frame)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)
>>> matrix_rule(result, second, matrix, frame, mul=False) == first
True

```

## 두 장치의 의견 차이 유지하기 {#usage-dstz.math.matrix.dual.conjunctive_rule}

[`conjunctive_rule` · 원리와 인자 보기](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule)

두 장치가 같은 대상을 독립적으로 판단할 때 먼저 접속 결합을 계산하여 증거가 서로 얼마나 모순되는지 살펴볼 수 있습니다. 예에서 첫 장치는 `A`만 지지하고, 둘째 장치는 `B`에 `0.75`를 주며 나머지를 `A` 또는 `B`로 허용합니다. 결과의 공집합에 있는 `0.75`가 충돌이고 `A`에 남은 질량은 `0.25`입니다. 비어 있지 않은 질량으로 추가 정규화가 필요하면 `dstz.ds_rule`을 고려하세요.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import conjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> result = conjunctive_rule(first, second)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)

```

## 접속 결합 결과에서 장치 철회하기 {#usage-dstz.math.matrix.dual.de_conjunctive_rule}

[`de_conjunctive_rule` · 원리와 인자 보기](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule)

장치를 다시 보정할 때는 그 장치가 이전에 기여한 증거를 먼저 제거할 수 있습니다. 충돌을 유지한 접속 결합 결과를 `ev1`에, 원래 장치의 증거를 `ev2`에 전달합니다. 예에서는 다른 장치의 `A` 질량 `1.0`을 복원합니다. 여기서 `ev2`는 전체 집합에 `0.25`를 배분하므로 모든 상위집합 합이 0이 아닙니다. 어떤 상위집합 합이 0이면 충돌을 유지했더라도 여러 증거가 같은 결과를 만들 수 있습니다. 정규화한 결과만 저장했다면 원래 충돌량은 이미 사라졌습니다. 두 경우 모두 원래 데이터에서 다시 계산하는 편이 좋습니다.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> combined = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> known = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> de_conjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## 적어도 한 장치가 지지하는 후보 모으기 {#usage-dstz.math.matrix.dual.disjunctive_rule}

[`disjunctive_rule` · 원리와 인자 보기](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule)

적어도 한 장치는 신뢰할 수 있다는 것만 알 뿐 어느 장치인지 판단할 수 없을 때, 양쪽이 제시한 후보를 남길 수 있습니다. 예에서 첫 장치는 `A`만 선택하고 둘째 장치는 `B`를 선택하거나 둘 모두를 허용합니다. 이접 결합 후 `{'A', 'B'}`의 질량은 `1.0`이며 두 후보를 아직 구별할 수 없다는 뜻입니다. 이를 근거로 두 후보가 각각 반반이라고 단정할 수는 없습니다.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import disjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> disjunctive_rule(first, second)[Element({'A', 'B'})]
1.0

```

## 후보 합집합에서 다른 증거 복원하기 {#usage-dstz.math.matrix.dual.de_disjunctive_rule}

[`de_disjunctive_rule` · 원리와 인자 보기](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule)

한 출처의 원래 할당과 둘의 이접 결합 결과를 알 때, "결과, 알려진 출처" 순서로 전달합니다. 예에서 알려진 출처는 공집합 질량 `0.25`를 가지며 다른 증거를 구별하는 데 필요한 정보를 보존하므로, `A`의 질량 `1.0`을 복원할 수 있습니다. 알려진 출처의 부분집합 합에 0이 있으면 원래 기록도 함께 보관하는 편이 좋습니다.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_disjunctive_rule
>>> combined = Evidence({Element({'A'}): 0.25, Element({'A', 'B'}): 0.75})
>>> known = Evidence({Element(set()): 0.25, Element({'B'}): 0.75})
>>> de_disjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## 내부 구현

이 보조 함수들은 소스를 읽거나 디버깅할 때 참고합니다.

### 역결합의 영 성분 진단 {#usage-dstz.math.matrix.dual._combine}

[`_combine` · 원리와 인자 보기](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine)

`matrix_rule`을 디버그할 때는 먼저 변환된 두 배열을 확인하세요. 결합된 값을 왼쪽에, 알려진 인자를 오른쪽에 두고 `False`를 전달합니다. 예에서 첫 항은 `0.5`로 계산되지만 두 번째 항은 두 수가 모두 0이므로, 반환된 0은 후보값일 뿐입니다. 원래 증거를 다룰 때는 해당 역결합 함수를 직접 호출하세요.

```pycon
>>> from dstz.math.backend import as_array
>>> from dstz.math.matrix.dual import _combine
>>> _combine(as_array([1, 0]), as_array([2, 0]), False).tolist()
[0.5, 0.0]

```

### 반전 결과가 유효한 질량 할당인지 판단하기 {#usage-dstz.math.matrix.dual._positive_masses}

[`_positive_masses` · 원리와 인자 보기](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses)

반전 결과를 확인할 때는 원래 원자 순서를 전달합니다. 예의 두 위치는 각각 공집합과 `{'A'}`를 나타내며, 반환된 분포는 질량 `1.0`을 가진 후자만 유지합니다. 음수가 허용 오차를 넘으면 행렬과 알려진 인자를 다시 확인하세요. 절댓값을 취하면 질량 할당이 달라집니다.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.dual import _positive_masses
>>> _positive_masses([0, 1], ['A'])[Element({'A'})]
1.0

```

### 결합 규칙이 선택하는 변환 확인하기 {#usage-dstz.math.matrix.dual._standard_rule}

[`_standard_rule` · 원리와 인자 보기](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule)

표준 규칙을 디버그할 때는 먼저 `A`만 지지하는 증거로 자기 검사를 합니다. 결합에는 `commonality`를 사용하고 `True`를 전달합니다. 두 입력 모두 `A`로 확정되어 있으므로 결과는 그대로여야 합니다. 실제 데이터를 처리할 때는 `conjunctive_rule` 또는 `disjunctive_rule`을 직접 호출해 변환 선택을 맡기세요.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import _standard_rule
>>> source = Evidence({Element({'A'}): 1.0})
>>> _standard_rule(source, source, 'commonality', True) == source
True

```
