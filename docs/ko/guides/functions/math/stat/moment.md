# 엔트로피, 정보량, 모멘트 계산

[`dstz.math.stat.moment` API](../../../../api/math/stat/moment.md)

## 정보량 제곱의 가중 평균 계산하기 {#usage-dstz.math.stat.moment.high_order_moment}

[`high_order_moment` · 원리와 인자 보기](../../../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment)

정보량이 큰 초점 요소에 통계에서 더 큰 비중을 주려면 정보량을 값 함수로 고르고 차수를 2로 설정합니다. 예의 세 초점 요소 정보량은 1, 2, 2입니다. 비트 수의 제곱을 질량으로 가중하면 2.5가 됩니다. 평균 주변에서 정보량의 변동을 보려면 평균을 먼저 빼는 information_var를 사용하세요.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import high_order_moment, information_content
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> high_order_moment(ev, information_content, 2)
2.5
>>> high_order_moment({}, information_content, 1)
0

```

## 후보 클래스가 아직 구별되지 않을 때의 불확실성 측정하기 {#usage-dstz.math.stat.moment.deng_entropy}

[`deng_entropy` · 원리와 인자 보기](../../../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy)

기록에서 클래스가 A와 B 중 하나라는 것만 확인할 수 있을 때, 둘을 모두 포함하는 집합에 모든 질량을 둡니다. 이 집합에는 비어 있지 않은 부분집합이 세 개 있으므로 초점 요소가 하나뿐이어도 Deng 엔트로피는 약 1.585비트입니다. 입력 전에 질량이 0인 자리 표시 항목을 제거하세요. 그러지 않으면 단일 초점 요소의 정보량을 계산할 때 오류가 납니다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import deng_entropy
>>> round(deng_entropy({Element({'A', 'B'}): 1.0}), 4)
1.585
>>> deng_entropy({})
0

```

## 원자 수로 최대 Deng 엔트로피를 직접 계산하기 {#usage-dstz.math.stat.moment.max_deng_entropy}

[`max_deng_entropy` · 원리와 인자 보기](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy)

집합값 증거의 엔트로피를 이론적 상한과 비교하려면 전체 프레임의 원자 수를 전달합니다. 원자 세 개는 질량이 같은 상태 19개에 대응합니다. 각 집합의 최적 질량도 필요하면 작은 프레임에서 `max_deng_entropy_distribution`을 호출하세요.

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy
>>> [round(max_deng_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 2.3219, 4.2479]

```

## 질량이 서로 다른 초점 요소 사이에 얼마나 분산되었는지 비교하기 {#usage-dstz.math.stat.moment.shannon_entropy}

[`shannon_entropy` · 원리와 인자 보기](../../../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy)

질량이 몇 개의 서로 다른 선택지에 나뉘었는지와 얼마나 고르게 나뉘었는지만 관심 있다면 각 선택지를 키로 둡니다. 아래 예에서는 두 단일 클래스가 각각 절반씩 질량을 받으므로 엔트로피는 1비트입니다. 모든 질량을 두 클래스를 함께 담은 한 집합으로 옮기면 선택지가 하나만 남아 엔트로피가 0으로 내려갑니다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import shannon_entropy
>>> shannon_entropy({Element('A'): 0.5, Element('B'): 0.5})
1.0

```

## 각 증거가 남기는 선택지 수를 정량화하기 {#usage-dstz.math.stat.moment.nonspecificity}

[`nonspecificity` · 원리와 인자 보기](../../../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity)

주석자가 대체 레이블의 집합만 제공할 수 있을 때는 대체 레이블을 같은 집합에 넣고 그 집합 전체의 질량을 유지합니다. 예에서는 모든 질량이 두 선택지 집합으로 가므로 비특이성은 1비트입니다. 두 단일 클래스에 절반씩 나누면 각 증거가 하나의 선택지만 남기므로 이 지표는 0이 됩니다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import nonspecificity
>>> nonspecificity({Element({'A', 'B'}): 1.0})
1.0

```

## 순서가 있는 증거의 불확실성 평가하기 {#usage-dstz.math.stat.moment.rps_entropy}

[`rps_entropy` · 원리와 인자 보기](../../../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy)

순서 결과를 기록할 때는 순서를 튜플로 저장하고 반대 순서에도 질량을 따로 배정합니다. 예에서는 A가 B보다 앞서는 튜플에 모든 질량이 놓여 있습니다. 두 원자로는 길이 1인 순열 두 개와 전체 순열 두 개를 만들 수 있습니다. 네 내부 상태는 2비트에 해당하므로 이 기록 하나를 수동으로 네 항목으로 나눌 필요가 없습니다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import rps_entropy
>>> rps_entropy({Element(('A', 'B')): 1.0})
2.0

```

## 순서를 보존할 때의 엔트로피 상한 계산하기 {#usage-dstz.math.stat.moment.max_rps_entropy}

[`max_rps_entropy` · 원리와 인자 보기](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy)

순서 정렬에 참여할 수 있는 원자의 총수를 입력합니다. 원자 세 개일 때 길이별 내부 상태 수의 합은 `3 × 1 + 6 × 4 + 6 × 15 = 117`입니다. 각 순서의 최적 질량을 확인하려면 작은 프레임에서 `max_rps_entropy_distribution`을 호출하세요.

```pycon
>>> from dstz.math.stat.moment import max_rps_entropy
>>> [round(max_rps_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 3.3219, 6.8704]

```

## 서로 다른 초점 요소의 정보량 차이가 얼마나 큰지 확인하기 {#usage-dstz.math.stat.moment.information_var}

[`information_var` · 원리와 인자 보기](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

평균 정보량이 비슷한 두 분포를 비교할 때는 각 질량의 합이 1인지 먼저 확인한 뒤 정보량 분산을 비교합니다. 예에서 세 단일 클래스의 정보량은 1, 2, 2비트이고 가중 평균 1.5와 각각 0.5비트 차이가 나므로 분산은 0.25제곱비트입니다. 빈 매핑도 0을 반환하므로 분산이 0일 때는 입력에 실제 데이터가 있는지 먼저 확인하세요.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_var
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> information_var(ev)
0.25
>>> information_var({})
0

```

## 단일 클래스 사건과 순서가 있는 사건의 정보량 비교하기 {#usage-dstz.math.stat.moment.information_content}

[`information_content` · 원리와 인자 보기](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_content)

먼저 셀 내부 상태를 정하고 원래 분포에서 그 초점 요소에 배정된 질량을 전달합니다. 질량이 같은 0.5여도 단일 클래스 A에는 내부 상태가 하나뿐이므로 정보량은 1비트입니다. 순서가 있는 A와 B에 순열 생성기를 선택하면 내부 상태가 네 개가 되어 정보량이 3비트로 늘어납니다. 기본 멱집합을 그대로 쓰면 한 순서를 덜 셉니다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_content
>>> information_content(Element('A'), 0.5)
1.0
>>> from dstz.element.permutation import permutation_set
>>> information_content(Element(('A', 'B')), 0.5, event_generator=permutation_set)
3.0

```

## 정보량이 분포 평균보다 큰 초점 요소 찾기 {#usage-dstz.math.stat.moment.central_information_content}

[`central_information_content` · 원리와 인자 보기](../../../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content)

같은 질량 배정에서 초점 요소와 해당 질량을 꺼내고, 평균을 계산하기 위해 전체 분포도 유지합니다. 단일 클래스가 하나만 있으면 편차는 0입니다. 두 번째 예에서 A의 정보량은 1비트로 평균 1.5보다 작으므로 결과는 -0.5비트입니다. 평균보다 정보량이 큰 항목을 고르려면 편차가 양수인 초점 요소를 남기면 됩니다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import central_information_content
>>> central_information_content(Element('A'), 1, {Element('A'): 1})
0.0
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> central_information_content(Element('A'), 0.5, ev)
-0.5

```

## 내부 구현

이 보조 함수들은 소스를 읽거나 디버깅할 때 참고합니다.

### 최대 엔트로피의 입력 범위 확인하기 {#usage-dstz.math.stat.moment._check_frame_size}

[`_check_frame_size` · 원리와 인자 보기](../../../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size)

데이터에서 서로 다른 원자의 수를 센 뒤 상한을 계산합니다. 원자가 하나여도 실현 가능한 상태는 하나 있습니다. 빈 프레임에는 양의 질량을 받을 수 있는 비어 있지 않은 초점 요소가 없습니다.

```pycon
>>> from dstz.math.stat.moment import _check_frame_size
>>> _check_frame_size(1) is None
True

```

### 엔트로피 계산에서 건너뛰는 질량 0 항목 조사하기 {#usage-dstz.math.stat.moment._positive_items}

[`_positive_items` · 원리와 인자 보기](../../../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items)

통계 함수를 디버깅할 때 이 내부 제너레이터를 반복하면 실제로 합에 참여하는 항목을 볼 수 있습니다. 예에서 A의 질량은 0이므로 질량이 1인 B만 출력되며, 빈 매핑에서는 아무 항목도 나오지 않습니다. 데이터 전체를 확인하려면 끝까지 반복해야 합니다. 뒤쪽 항목의 잘못된 값은 그 항목을 읽을 때 비로소 오류가 납니다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import _positive_items
>>> ev = {Element('A'): 0.0, Element('B'): 1.0}
>>> [(key.value, mass) for key, mass in _positive_items(ev)]
[('B', 1.0)]
>>> list(_positive_items({}))
[]

```

### 순열 초점 요소의 내부 상태 수 확인하기 {#usage-dstz.math.stat.moment._rps_state_count}

[`_rps_state_count` · 원리와 인자 보기](../../../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count)

초점 요소에 있는 서로 다른 원자의 수를 전달합니다. 원자 세 개로는 길이 1인 순열 3개, 길이 2인 순열 6개, 전체 순열 6개를 만들 수 있으며 합계는 15개입니다.

```pycon
>>> from dstz.math.stat.moment import _rps_state_count
>>> [_rps_state_count(k) for k in range(4)]
[0, 1, 4, 15]

```
