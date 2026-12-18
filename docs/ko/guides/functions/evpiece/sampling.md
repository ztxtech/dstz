# 관측으로 증거 생성 또는 샘플링

[`dstz.evpiece.sampling` API](../../../api/evpiece/sampling.md)

## 관측의 조건부 우도로 각 집합의 질량을 구한다 {#usage-dstz.evpiece.sampling.generalized_bayes}

[`generalized_bayes` · 원리와 인자 보기](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes)

각 가설 아래에서 관측이 나타날 우도를 채운다. 값의 합을 1로 맞출 필요는 없다.
예에서 甲은 필수로 선택되고 乙은 0.2의 확률로 참여하므로 甲만 담은 집합이 0.8을 얻는다.
둘째 예에서 정규화를 끄면 공집합의 0.75를 볼 수 있어 모든 가설이 탈락할 가능성을 확인하기에 알맞다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import generalized_bayes
>>> generalized_bayes({'甲': 1, '乙': 0.2})[Element({'甲'})]
0.8
>>> generalized_bayes({'甲': 0.25}, normalize=False)[Element(set())]
0.75

```

## 비어 있지 않은 사건이 드물 때 유효한 표본을 직접 추출한다 {#usage-dstz.evpiece.sampling.monte_carlo_bayes}

[`monte_carlo_bayes` · 원리와 인자 보기](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes)

적어도 하나의 가설이 성립하는 경우만 관심 있다면 기본 정규화 설정을 유지하고 표본 수와 시드를 기록한다.
예의 甲은 원래 우도가 극히 작지만 선택될 수 있는 유일한 가설이므로 열 번의 유효한 추출이 모두 甲이 되고
조건부 빈도는 1.0이다. 모든 가설이 탈락하는 빈도를 추정하려면 정규화를 끈다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import monte_carlo_bayes
>>> monte_carlo_bayes({'甲': 1e-30}, 10, seed=7)[Element({'甲'})]
1.0

```

## 목표 비율로 초점 요소 표본 묶음을 만든다 {#usage-dstz.evpiece.sampling.sample_focals}

[`sample_focals` · 원리와 인자 보기](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals)

무작위 변동을 연구할 때는 독립 추출을 쓰고, 작은 시연용 데이터 묶음을 만들 때는 횟수 배분을 쓴다.
첫째 예에는 甲만 있으므로 추출된 집합이 기대와 같아 출력은 True이다.
둘째 예에서 甲에는 4분의 3 질량이 있고 네 자리 중 정확히 세 자리가 甲에 배분된다. 난수 시드는 이 묶음의 순서에만 영향을 준다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import sample_focals
>>> sample_focals(Evidence({Element('甲'): 1.0}), 1)[0].value == {'甲'}
True
>>> source = Evidence({Element('甲'): 0.75, Element('乙'): 0.25})
>>> sample_focals(source, 4, quantization=True, seed=1).count(Element({'甲'}))
3

```

## 유한 번의 추출로 두 보고의 교집합을 추정한다 {#usage-dstz.evpiece.sampling.monte_carlo_conjunctive}

[`monte_carlo_conjunctive` · 원리와 인자 보기](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive)

충돌 비율도 함께 추정하려면 기본 독립 추출을 쓰고 공집합을 유지한다.
예에서 두 보고는 모두 甲만 지지하고 두 표본 쌍의 교집합은 모두 甲이므로 경험 질량은 1.0이다.
호환 표본이 적고 정규화 결과만 필요하면 정규화와 중요도 추출을 함께 켠다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import monte_carlo_conjunctive
>>> ev = Evidence({Element('甲'): 1.0})
>>> monte_carlo_conjunctive(ev, ev, 2)[Element({'甲'})]
1.0

```

## 적은 관측에서 아직 정해지지 않은 질량을 남긴다 {#usage-dstz.evpiece.sampling.from_histogram}

[`from_histogram` · 원리와 인자 보기](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram)

아직 나타나지 않은 범주까지 포함하여 가능한 모든 범주를 먼저 빈도표에 쓴다.
예에서 비는 두 번, 건조는 0번 관측되고 사전 강도를 2로 두므로 비는 0.5를 얻고
나머지 0.5는 전체집합에 남는다. 건조 항목을 지우면 비와 전체집합이 합쳐져 결과가 1.0이 된다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import from_histogram
>>> from_histogram({"rain": 2, "dry": 0}, strength=2)[Element({"rain"})]
0.5

```

## 내부 구현

이 보조 함수들은 소스를 읽거나 디버깅할 때 참고합니다.

### 외부 표의 우도 값을 확인한다 {#usage-dstz.evpiece.sampling._probability}

[`_probability` · 원리와 인자 보기](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability)

추출 전에 입력이 0과 1 사이의 수인지 확인하고, 백분율은 먼저 100으로 나눈다.
예의 정수 1은 부동소수점 수 1.0이 되어 반드시 선택됨을 뜻한다. 불리언 표시는 1과 같아 보여도
그 의미를 먼저 확인해야 하며 확률로 직접 전달할 수 없다.

```pycon
>>> from dstz.evpiece.sampling import _probability
>>> _probability(1)
1.0

```

### 어떤 가설을 무작위로 추출해야 하는지 찾는다 {#usage-dstz.evpiece.sampling._split_likelihoods}

[`_split_likelihoods` · 원리와 인자 보기](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods)

먼저 각 가설과 조건부 우도를 한 번 나열한 다음, 비어 있지 않은 결과만 관심 있는지 정한다.
예에서 甲은 필수로 선택되고 乙은 선택될 수 없으므로 첫 항목에는 甲만 있고 둘째 항목은 빈 목록이며,
이후 다른 가설을 추출할 필요가 없다. 모든 우도가 0이면 공집합을 유지할 때만 계속할 수 있다.

```pycon
>>> from dstz.evpiece.sampling import _split_likelihoods
>>> _split_likelihoods({'甲': 1, '乙': 0}, True)
({'甲'}, [])

```

### 추출 후보와 가중치가 대응하는지 확인한다 {#usage-dstz.evpiece.sampling._population}

[`_population` · 원리와 인자 보기](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._population)

추출 결과가 이상하면 각 양의 질량 초점 요소와 가중치가 두 목록의 같은 위치에 나타나는지 확인한다.
예에는 甲 하나만 후보이고 둘째 목록에는 1.0만 있으므로 모든 추출이 甲에 적중해야 한다.
후보 순서를 바꾸면 대응하는 가중치도 함께 옮긴다.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import _population
>>> _population(Evidence({Element('甲'): 1.0}))[1]
[1.0]

```

### 한 번의 추출 실험에 독립 난수원을 준비한다 {#usage-dstz.evpiece.sampling._generator}

[`_generator` · 원리와 인자 보기](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator)

탐색적 시험에서는 시스템이 시드를 자동으로 초기화하게 할 수 있지만 재현할 실험에서는 정수 시드와 후보 순서를 고정한다.
예의 True는 독립 생성기를 얻었지만 아직 표본을 뽑지 않았음을 나타낸다.
한 실험 안에서 연속으로 뽑을 때는 이 생성기를 재사용한다. 매번 같은 시드로 다시 만들면 수열의 처음이 반복된다.

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _generator
>>> isinstance(_generator(1, None), random.Random)
True

```

### 조건부 추출에서 각 적중의 기여를 확인한다 {#usage-dstz.evpiece.sampling._conditional_hits}

[`_conditional_hits` · 원리와 인자 보기](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits)

이미 추출한 왼쪽 초점 요소 묶음에 대해 오른쪽 후보와 대응 가중치를 준비하고 호환되는 항목에서만 고른다.
예의 양쪽에는 빨강만 있고 호환 질량은 1.0이므로 한 번 적중의 가중 횟수도 1.0이다.
오른쪽 질량의 일부만 왼쪽과 호환되면 각 적중의 기여는 1보다 작아지고 마지막에 공통 정규화가 여전히 필요하다.

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _conditional_hits
>>> focal = frozenset({"red"})
>>> _conditional_hits([focal], ([focal], [1.0]), random.Random(1))[focal]
1.0

```
