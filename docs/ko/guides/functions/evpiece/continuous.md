# 구간으로 연속 증거 표현 및 융합

[`dstz.evpiece.continuous` API](../../../api/evpiece/continuous.md)

## 끝점 분포로 측정 범위 기술하기 {#usage-dstz.evpiece.continuous.IntervalEvidence}

[`IntervalEvidence` · 원리와 인자 보기](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence)

각 측정이 범위만 준다면 먼저 가능한 모든 끝점의 하한과 상한을 정하고, 다음으로 여러 끝점 쌍의 밀도를 함수로 기술한다. 예제는 끝점을 `[0, 1]`로 제한한다. 왼쪽 끝점은 오른쪽 끝점을 넘을 수 없으므로 선택 가능한 영역의 넓이는 `0.5`이고, 균등 밀도에는 `2`를 넣어야 한다.
`bel(0, 0.5)`는 `0.25`를 반환하며, 구간의 4분의 1이 왼쪽 절반에 완전히 들어옴을 뜻한다.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(0, 0.5), 6)
0.25

```

## 매끄러운 밀도의 적분 정밀도 조정하기 {#usage-dstz.evpiece.continuous.IntervalEvidence.\_\_init\_\_}

[`IntervalEvidence.__init__` · 원리와 인자 보기](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__)

먼저 기본값 `panels=2`로 계산한 다음 분할 수를 두 배로 늘려 관심 있는 질의 결과가 안정적인지 비교한다.
각 구간은 Gauss–Kronrod로 오차를 추정하며 적응적으로 세분한다. 구성 시에는 표본점과 세 꼭짓점만 확인하므로 좁은 봉우리나 국소적인 음수 값은 놓칠 수 있다.
예제는 지지 영역을 `[0, 2]`로 바꾸어 끝점 쌍의 선택 가능 면적을 `2`로 만들고, 상수 밀도 `0.5`면 총질량이 `1`이 된다.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 2, lambda l, r: 0.5, panels=3)
>>> round(e.bel(0, 2), 8)
1.0

```

## 밀도와 구간 질량 구분하기 {#usage-dstz.evpiece.continuous.IntervalEvidence.density}

[`IntervalEvidence.density` · 원리와 인자 보기](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density)

사용자 정의 밀도 함수를 확인할 때는 끝점 쌍을 전달한다. 예제는 `(0.2, 0.8)`에서 `2.0`을 반환한다.
밀도는 1보다 커도 단일 끝점 쌍의 확률은 여전히 0이다. 어떤 범위 안에 드는 질량을 계산하려면 `bel`을 쓰라.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda l, r: 2).density(0.2, 0.8)
2.0

```

## 목표 범위 안에 완전히 드는 질량 계산하기 {#usage-dstz.evpiece.continuous.IntervalEvidence.bel}

[`IntervalEvidence.bel` · 원리와 인자 보기](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel)

측정 범위 전체가 허용 구간 안에 있어야 할 때 `bel`을 사용한다. 예제는 `[-1, 0.5]`를 질의한다. 끝점은 `[0, 1]`에만 놓일 수 있으므로 유효 범위는 `[0, 0.5]`다. 반환값 `0.25`는 양쪽 끝점이 모두 이 범위에 있는 구간만 세며 `0.5`를 넘는 구간은 세지 않는다.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(-1, 0.5), 6)
0.25

```

## 질의와 적어도 한 점을 공유하는 질량 계산하기 {#usage-dstz.evpiece.continuous.IntervalEvidence.pl}

[`IntervalEvidence.pl` · 원리와 인자 보기](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl)

측정 범위가 어떤 값을 포함할 수 있는지 알고 싶다면 그 값을 질의의 두 끝점으로 모두 전달한다. 예제에서 구간의 절반이 `0.5`를 덮으므로 `pl(0.5, 0.5)`는 `0.5`를 반환한다.
같은 데이터에서 `bel(0.5, 0.5)`는 0이다. 연속 밀도에는 그 점에 집중된 질량이 없기 때문이다.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> ranges = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(ranges.pl(0.5, 0.5), 6), ranges.bel(0.5, 0.5)
(0.5, 0.0)

```

## 대상 구간 전체를 포함하는 질량 질의하기 {#usage-dstz.evpiece.continuous.IntervalEvidence.q}

[`IntervalEvidence.q` · 원리와 인자 보기](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q)

한 번의 측정이 `0.25`부터 `0.75`까지의 모든 값을 함께 담아야 할 때 `q`를 사용한다.
왼쪽 끝점은 `[0, 0.25]`, 오른쪽 끝점은 `[0.75, 1]`에만 놓일 수 있다. 예제의 밀도는 `2`이므로 조건을 만족하는 구간은 `2 × 0.25 × 0.25 = 0.125`를 차지한다.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).q(0.25, 0.75), 6)
0.125

```

## 융합 뒤의 충돌 비율 확인하기 {#usage-dstz.evpiece.continuous.IntervalEvidence.combine}

[`IntervalEvidence.combine` · 원리와 인자 보기](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine)

두 독립 정보원이 같은 끝점 분포를 가지면 같은 분포 객체로 융합을 예시할 수 있다. 예제에서 구간 쌍의 3분의 1은 교차하지 않는다. `normalize=False`이면 전체 지지 영역의 비어 있지 않은 질량은 약 `0.666667`이다.
기본 정규화 뒤에는 이 값이 `1.0`이지만, `conflict`로 정규화 전의 충돌을 확인할 수 있다. 높은 충돌에서는 부동소수점 정밀도의 영향으로 `conflict`가 `1.0`으로 보일 수 있다. 공통도와 도함수를 단계별로 합치고 분할 수는 두 정보원 중 큰 값을 쓴다.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> source = IntervalEvidence(0, 1, lambda left, right: 2)
>>> raw = source.combine(source, normalize=False)
>>> normalized = source.combine(source)
>>> round(raw.bel(0, 1), 6), round(normalized.bel(0, 1), 6)
(0.666667, 1.0)
>>> round(normalized.conflict, 6)
0.333333

```

## 내부 구현

이 보조 함수들은 소스를 읽거나 디버깅할 때 참고합니다.

### 구간 데이터의 형식 확인 {#usage-dstz.evpiece.continuous._finite}

[`_finite` · 원리와 인자 보기](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite)

끝점 또는 밀도 오류를 조사할 때는 먼저 읽어 들인 값을 따로 확인한다. 예제는 정수 `2`를 `2.0`으로 바꾼다.
입력이 불리언 표시이거나 무한대이면 원래 기록으로 돌아가 이유를 확인해야 한다.

```pycon
>>> from dstz.evpiece.continuous import _finite
>>> _finite(2)
2.0

```

### 단일 끝점에 대해 적분하기 {#usage-dstz.evpiece.continuous.IntervalEvidence._integrate}

[`IntervalEvidence._integrate` · 원리와 인자 보기](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate)

끝점 적분을 디버깅할 때는 먼저 손으로 계산할 수 있는 일변수 함수로 상한과 하한을 확인한다. 예제는 `x`를 0에서 1까지 적분하며, 반환값 `0.5`는 직선과 가로축이 이루는 삼각형의 넓이와 같다.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda l, r: 2)
>>> round(e._integrate(lambda x: x, 0, 1), 8)
0.5

```

### 적분 절점에서 밀도 확인하기 {#usage-dstz.evpiece.continuous.IntervalEvidence._value}

[`IntervalEvidence._value` · 원리와 인자 보기](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value)

적분기는 이미 왼쪽·오른쪽 끝점의 순서를 정했으므로 콜백이 반환하는 값만 확인한다.

```pycon
>>> from dstz import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda x, y: 6 * x)._value(0.5, 0.8)
3.0

```

### 0에서 멀리 떨어진 작은 구간 다루기 {#usage-dstz.evpiece.continuous.IntervalEvidence._sample}

[`IntervalEvidence._sample` · 원리와 인자 보기](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample)

원점이 아주 큰 타임스탬프라고 생각해 보라. 측정 오프셋을 더할 때 낮은 비트가 반올림되면 인접 좌표의 밀도로 선형 변화를 복원한다. 왼쪽 아래에서 오른쪽 위로 가는 대각선을 따라 격자를 나누어 표본이 항상 왼쪽 끝점 ≤ 오른쪽 끝점을 만족하게 한다. 곡률이 큰 밀도는 먼저 타임스탬프를 시작점 기준 초로 바꾸는 것이 좋다.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(1e9, 1e9 + 1, lambda x, y: 6 * (x - 1e9))
>>> round(e._sample(1e9, 0.1, 1e9, 0.2), 10)
0.6

```

### 교집합의 왼쪽 끝점에 대해 적분하기 {#usage-dstz.evpiece.continuous.IntervalEvidence._left_mass}

[`IntervalEvidence._left_mass` · 원리와 인자 보기](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass)

`a`를 국소 원점으로 쓴다. 적분 구간의 길이는 끝점 차이로 직접 주어지고, 밀도 함수에 전달할 때만 원점을 더한다. 이렇게 하면 `a`가 커도 분할 절점 사이의 거리를 유지할 수 있다.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._left_mass(0, 0.5, None), 6)
0.75

```

### 좁은 질의 구간의 질량 확인하기 {#usage-dstz.evpiece.continuous.IntervalEvidence._slice}

[`IntervalEvidence._slice` · 원리와 인자 보기](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice)

첫째 그룹을 직접 적분해 거의 같은 두 공통도를 빼는 일을 피한다. 예제는 왼쪽 끝점을 `0.25`에 고정하고 오른쪽 끝점을 `0.25`에서 `0.75`까지 적분해 경계 밀도 `1`을 얻는다.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._slice(0, 0.25, 0.75)[1], 6)
1.0

```

### 반복 융합 뒤의 국소 밀도 확인하기 {#usage-dstz.evpiece.continuous.IntervalEvidence._terms}

[`IntervalEvidence._terms` · 원리와 인자 보기](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms)

교집합 지지 영역 안에서 끝점을 고르고 `density`로 마지막 항을 읽는다. 두 균등 정보원의 정규화하지 않은 밀도는 $16x(1-y)$이며 $(0.25,0.75)$에서 1이다.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(e.combine(e, False).density(0.25, 0.75), 6)
1.0

```

### 단일점 질의 확인하기 {#usage-dstz.evpiece.continuous._interval}

[`_interval` · 원리와 인자 보기](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval)

단일점 질의를 확인할 때는 같은 값을 두 끝점에 전달한다. 예제에서 두 `1`은 모두 `1.0`으로 바뀌고 구간은 여전히 유효하다. 끝점 순서 오류는 왼쪽 끝점이 오른쪽 끝점보다 클 때만 발생한다.

```pycon
>>> from dstz.evpiece.continuous import _interval
>>> _interval(1, 1)
(1.0, 1.0)

```
