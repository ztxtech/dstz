---
title: Python으로 믿음 함수 Bel, 개연성 함수 Pl, 피그니스틱 확률 BetP 계산하기
description: 기상 관측소가 비에 준 지지도는 0.42인데 왜 상한은 0.82까지 올라갈까요? DSTZ로 믿음–개연성 구간을 계산하고 그린 뒤, 두 예보가 충돌할 때의 융합 결과를 비교합니다.
image: assets/rain-bounds.png
---

# 예보 하나로 증거 읽기

내일 가능성이 비 아니면 비 없음 두 가지뿐이라고 합시다. 기상 관측소는 비에 0.42, 비 없음에 0.18의 지지를 주었고, 나머지 0.40은 두 경우 중 하나에 속한다는 것만 알 수 있습니다. 이 마지막 부분을 어떻게 써야 할까요?

## 아직 구별할 수 없는 부분 먼저 남기기

가능한 모든 경우의 집합을 **식별 프레임**이라고 하며 Ω로 씁니다. 양의 질량을 받는 각 집합을 **초점 요소**라고 합니다. `m(Ω) = 0.40`이라고 쓰면 아직 구별할 수 없는 부분을 따로 남긴 것입니다. 이를 두 날씨에 균등하게 나누는 것은 나중에 의사결정을 할 때 선택할 수 있는 단계입니다.

```pycon
>>> from dstz import Element, Evidence, bel, pl, plot_evidence
>>> from dstz.evpiece import pignistic_probability_transformation
>>> rain = Element({"rain"})
>>> dry = Element({"dry"})
>>> sky = Element({"rain", "dry"})
>>> forecast = Evidence({rain: 0.42, dry: 0.18, sky: 0.40})
>>> round(bel(rain, forecast), 2), round(pl(rain, forecast), 2)
(0.42, 0.82)
>>> decision = pignistic_probability_transformation(forecast)
>>> round(decision[Element("rain")], 2)
0.62

```

`Bel`은 비를 완전히 지지하는 질량만 더해 0.42를 얻습니다. `Pl`은 비를 배제하지 않는 0.40까지 세므로 0.82를 얻습니다. 피그니스틱 확률 `BetP`는 그 0.40을 나누어 비에 0.20을 더합니다. 여기서 `BetP`는 마침 구간의 중점에 있지만 원자가 셋 이상이면 그렇지 않을 수 있습니다.

[![Rain has belief 0.42, plausibility 0.82 and pignistic probability 0.62.](../assets/rain-bounds.png){ .lesson-figure }](../assets/rain-bounds.png)

플롯 확장 `python -m pip install -e '.[plot]'`을 설치한 뒤 다음 한 줄을 실행합니다.

```pycon
>>> figure = plot_evidence(forecast)
>>> len(figure.axes)
2

```

![위 패널은 세 초점 요소의 질량을, 아래 패널은 Bel에서 Pl까지의 선분을 보여 주며 마름모는 BetP입니다.](evidence.png)

`figure.savefig("forecast.svg")`로 벡터 그래픽을 내보낼 수 있고 확장자는 `.pdf`나 `.png`로 바꿔도 됩니다. 충돌이 있는 결합 결과를 넘기면 그림은 공집합 질량을 보여 주고 BetP를 생략합니다. `Evidence`의 값은 부동소수점으로 표현하므로 확정적인 증거에는 `1.0`이라고 쓰세요.

## 두 예보가 충돌할 때 질량은 어디로 가는가 {#forecast-conflict}

다른 두 출처를 가져옵니다. 레이더는 비에 질량 0.6, 지상국은 비 없음에 질량 0.3을 주고, 양쪽 모두 남은 질량을 전체 집합에 줍니다. 일대일 교집합을 구하면 네 항뿐입니다.

[![The area of each cell equals the product of the two source masses.](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

| 레이더 | 지상국 | 교집합 | 질량 곱 |
| --- | --- | --- | ---: |
| 비 | 비 없음 | 공집합 | 0.18 |
| 비 | Ω | 비 | 0.42 |
| Ω | 비 없음 | 비 없음 | 0.12 |
| Ω | Ω | Ω | 0.28 |

```pycon
>>> from dstz.evpiece import conjunctive_rule, ds_rule, yager_rule, pcr5_rule
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conjunctive_rule(radar, station)[Element(set())], 2)
0.18
>>> for rule in (ds_rule, yager_rule, pcr5_rule):
...     fused = rule(radar, station)
...     print([round(fused[key], 4) for key in (rain, dry, sky)])
[0.5122, 0.1463, 0.3415]
[0.42, 0.12, 0.46]
[0.54, 0.18, 0.28]

```

- Dempster 규칙은 비어 있지 않은 질량을 0.82로 나눕니다. 완전히 충돌할 때는 정규화할 질량이 없어 함수가 `ValueError`를 발생시킵니다.
- Yager는 충돌한 0.18을 전체 집합에 줍니다. 프레임에 눈도 포함되면 `frame={"rain", "dry", "snow"}`를 명시적으로 전달해야 합니다.
- Dubois–Prade는 충돌한 각 쌍을 그 두 초점 요소의 합집합에 줍니다. 프레임에 눈이 있어도 이 충돌 쌍은 여전히 `{rain, dry}`에만 갑니다.
- 2출처 PCR5는 0.6과 0.3의 비율에 따라 0.18을 0.12와 0.06으로 나누어 양쪽에 각각 더합니다.

각 보고에 초점 요소가 천 개씩 있다면 모든 쌍을 나열해야 할까요? [Smets의 행렬법과 빠른 결합](matrix.md)은 같은 예보로 교집합 계산을 원소별 곱으로 바꾸는 방법과 결과에서 이 0.18의 충돌을 복원하는 방법을 보여 줍니다.

## 두 예보가 사실 같은 레이더에서 온 경우

같은 메시지가 두 번 전달되면 독립 증거로 그대로 융합할 때 비에 대한 지지가 0.6에서 0.84로 커집니다. 신중한 접속 결합은 먼저 증거를 단순 지지 인자로 분해한 뒤 각 인자의 작은 가중치를 취합니다. 같은 입력을 다시 융합해도 결과는 변하지 않습니다.

```pycon
>>> from dstz.evpiece import canonical_weights, cautious_rule, from_canonical_weights
>>> weights = canonical_weights(radar)
>>> round(weights[rain], 2)
0.4
>>> restored = from_canonical_weights(weights, sky.value)
>>> [round(source[rain], 2) for source in (restored, ds_rule(radar, radar), cautious_rule(radar, radar))]
[0.6, 0.84, 0.6]

```

여기서 가중치 0.4는 이 인자가 전체 집합에 남기는 질량을 나타냅니다. 일반적으로 정준 가중치는 1을 넘을 수 있습니다. 현재 구현은 양쪽이 같은 프레임에 있고 전체 집합 질량이 모두 엄격히 양수일 것을 요구합니다. 신중한 접속 결합은 공집합 충돌을 보존합니다.

## 프레임 바꾸기

예보가 날씨만 알고 아직 바람 세기를 관측하지 않았다면 각 날씨 원자를 모든 바람 등급과 짝지어 줍니다. 이를 **공허 확장**이라고 합니다. 다시 날씨 좌표로 투영하면 원래 분포를 복원합니다.

```pycon
>>> from dstz.evpiece import vacuous_extension, marginalization, refinement, coarsening
>>> joint = vacuous_extension(forecast, {"calm", "windy"})
>>> marginalization(joint) == forecast
True
>>> mapping = {"rain": {"drizzle", "shower"}, "dry": {"dry"}}
>>> coarsening(refinement(forecast, mapping), mapping) == forecast
True

```

곱 프레임에서 `Element({("rain", "calm")})`은 하나의 쌍 원자로 이루어진 집합을 뜻합니다. `Element(("rain", "calm"))`이라고 직접 쓰면 순서가 있는 순열을 뜻하며 의미가 다릅니다.

## 손에 우도만 있을 때

같은 관측의 조건부 우도가 비 오는 날에는 0.6, 맑은 날에는 0.3이라고 합시다. 일반화 베이즈 정리는 비 단일 원소에 정규화 전 질량 `0.6 × (1 − 0.3) = 0.42`를, 공집합에 질량 `0.4 × 0.7 = 0.28`을 줍니다. 비어 있지 않은 항을 남기고 정규화하면 비 단일 원소의 질량은 `0.42 / 0.72`입니다.

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> likelihoods = {"rain": 0.6, "dry": 0.3}
>>> exact = generalized_bayes(likelihoods)
>>> estimate = monte_carlo_bayes(likelihoods, 10000, seed=42)
>>> round(exact[rain], 4), round(estimate[rain], 4)
(0.5833, 0.5874)

```

정확한 방법은 불확실한 가설의 모든 조합을 열거합니다. 프레임이 크면 직접 표본 추출할 수 있습니다. 기본적으로 비어 있지 않은 집합만 뽑으며 `normalize=False`를 전달하면 공집합도 빈도에 포함합니다. `seed`를 고정하면 한 번의 표본 추출을 재현할 수 있지만 표본 오차는 없애지 못합니다.

## 구간 관측의 적분과 융합 {#interval-evidence}

예보가 가능한 강수량 구간 $[l,r]$(단위는 밀리미터)을 준다고 합시다. 왼쪽과 오른쪽 끝점 자체에도 불확실성이 있습니다. 두 끝점의 결합 밀도를 $f(l,r)$로 쓰고 단위는 제곱밀리미터당입니다. $0\leq l\leq r\leq 1$인 삼각형 위에서 상수 밀도 2의 적분은 정확히 1입니다.

목표 범위 $[a,b]$에 대해 믿음 `bel`은 완전히 그 안에 들어가는 구간을 더합니다. 아래 식은 목표가 지지 영역 안에 있다고 가정합니다.

$$
\operatorname{Bel}([a,b])=\int_a^b\int_l^b f(l,r)\,dr\,dl.
$$

개연성 `pl`은 목표와 교집합이 있는 구간을, 공통도 `q`는 목표 전체를 덮는 구간을 더합니다. 같은 예보 모델에서 두 독립 관측은 각각 삼각형에서 한 쌍의 끝점을 뽑는 것으로 볼 수 있습니다. 융합할 때는 두 구간의 교집합을 취합니다.

```pycon
>>> from dstz import IntervalEvidence
>>> rain_range = IntervalEvidence(0, 1, lambda left, right: 2.0)
>>> round(rain_range.bel(0.25, 0.75), 7), round(rain_range.q(0.25, 0.75), 7)
(0.25, 0.125)
>>> raw = rain_range.combine(rain_range, normalize=False)
>>> round(raw.conflict, 6), round(raw.bel(0, 1), 6)
(0.333333, 0.666667)
>>> fused = rain_range.combine(rain_range)
>>> round(fused.bel(0.25, 0.75), 7), round(fused.pl(0.25, 0.75), 7)
(0.5, 0.8984375)

```

두 관측에서는 `1/3`의 질량이 빈 교집합에 떨어집니다. 기본적으로는 비어 있지 않은 교집합만 정규화하며, `conflict`는 이번 정규화 전의 충돌량을 기록합니다. 완전히 충돌할 때는 `normalize=False`를 전달해 원래 결과를 볼 수 있습니다.

세 번째 독립 관측을 더합니다. 세 구간에 공통 교집합이 있는 것은 세 왼쪽 끝점이 모두 세 오른쪽 끝점보다 앞에 있을 때와 그때뿐이며, 끝점이 같을 확률은 0입니다. 여섯 끝점을 작은 것부터 정렬했을 때 앞의 세 개가 서로 다른 관측에서 나올 확률은 $(4/5)(2/4)=2/5$입니다. 세 관측의 총 충돌을 구하려면 각 단계에서 원래 질량을 보존합니다.

```pycon
>>> triple = raw.combine(rain_range, normalize=False)
>>> round(triple.bel(0, 1), 6), round(triple.conflict, 6)
(0.4, 0.6)
>>> round(fused.combine(rain_range).conflict, 6)
0.4

```

마지막 줄은 먼저 앞의 두 관측에서 얻은 비어 있지 않은 결과를 정규화합니다. 세 번째를 더할 때 양립 조건부 확률은 $(2/5)/(2/3)=3/5$이고 이 단계의 충돌은 $2/5$입니다.

여기서는 [Smets의 실수축 위 믿음 함수](https://doi.org/10.1016/j.ijar.2005.04.001)를 사용합니다. `IntervalEvidence`는 유한 범위의 매끄러운 끝점 밀도에 적용됩니다. 단일점이나 대각선 전체에 집중된 질량은 따로 모델링해야 합니다. 수치 적분은 기본적으로 각 차원을 두 구간에서 시작하고 7점 Gauss와 15점 Kronrod 공식의 추정을 비교하며, 차이가 크면 구간을 반으로 나눕니다. 좁은 봉우리는 여전히 표본점 사이에 떨어질 수 있으니 초기 구간 수 `panels`를 늘려 결과가 안정적인지 확인하세요.

타임스탬프를 다룰 때는 먼저 공통 시작 시각을 빼고 경과한 초로 끝점을 나타내는 것을 권합니다. 적분기는 국소 좌표에서 구간을 나눕니다. 시작점을 다시 더할 때 오프셋이 반올림되면 인접한 부동소수점 좌표에서 밀도를 선형 보간합니다. 봉우리가 인접한 부동소수의 간격보다 좁으면 콜백 함수로 그 봉우리를 설명하기 어렵습니다.

다음으로 [초점 요소 구조와 수치 백엔드](structure.md)를 배우거나, 이 예보로 [노면 상태를 추론](network.md)할 수 있습니다.
