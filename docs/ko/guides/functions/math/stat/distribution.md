# 최대 엔트로피 분포 구성

[`dstz.math.stat.distribution` API](../../../../api/math/stat/distribution.md)

## 사용자 정의 사건 규칙으로 최대 엔트로피 기준을 만든다 {#usage-dstz.math.stat.distribution.max_entropy_distribution}

[`max_entropy_distribution` · 원리와 인자 보기](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution)

먼저 원자 공간을 고르고 다음에 사건이 순서를 구분하는지 정한다. 예는 멱집합으로 단일 원소 둘과
복합 요소 하나를 생성하며 후보 사건은 모두 셋이다. 두 단일 원소는 각각 내부 상태가 하나이고
복합 요소는 셋이므로 질량은 차례로 0.2, 0.2, 0.6이다. 내부 상태의 세기 범위만 제한하고 싶으면
필터 함수를 넘길 수 있으며 후보 사건은 그대로 유지된다.

```pycon
>>> from dstz.element.combination import powerset, simple_space
>>> from dstz.math.stat.distribution import max_entropy_distribution
>>> len(max_entropy_distribution(2, simple_space, powerset))
3
>>> ev = max_entropy_distribution(2, simple_space, powerset)
>>> sorted(round(mass, 2) for mass in ev.values())
[0.2, 0.2, 0.6]

```

## 소규모 식별 틀의 Deng 엔트로피 상한을 계산한다 {#usage-dstz.math.stat.distribution.max_deng_entropy_distribution}

[`max_deng_entropy_distribution` · 원리와 인자 보기](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution)

분포의 Deng 엔트로피가 상한에서 얼마나 떨어졌는지 판단하려면 같은 원자 수로 기준을 구성한 뒤
deng_entropy로 기준의 엔트로피를 계산한다. 원자가 두 개이면 전체 집합은 비어 있지 않은
부분집합 세 개를 포함하므로 질량 0.6을 받고 두 단일 원소가 남은 0.4를 나눈다.
원자 수가 0이면 빈 사상을 반환하므로 비교 전에 틀에 고를 수 있는 클래스가 있는지 확인한다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution
>>> round(max_deng_entropy_distribution(2)[Element({'A', 'B'})], 2)
0.6
>>> len(max_deng_entropy_distribution(0))
0

```

## 순서가 있는 사건에 최대 엔트로피 참조를 만든다 {#usage-dstz.math.stat.distribution.max_rps_entropy_distribution}

[`max_rps_entropy_distribution` · 원리와 인자 보기](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution)

순위 결과의 순열 엔트로피를 비교할 때는 순위에 참여할 수 있는 원자 수에 따라 참조 분포를 만든다.
예에서 A가 B 앞인 경우와 B가 A 앞인 경우가 각각 0.4, 두 단일 원소 순열이 각각 0.1을 차지한다.
순열 엔트로피를 계산하기 전에 튜플의 순서를 유지하며, 집합으로 바꾸면 반대 순서가 합쳐진다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_rps_entropy_distribution
>>> max_rps_entropy_distribution(2)[Element(('A', 'B'))]
0.4
>>> sorted(round(mass, 2) for mass in max_rps_entropy_distribution(2).values())
[0.1, 0.1, 0.4, 0.4]

```
