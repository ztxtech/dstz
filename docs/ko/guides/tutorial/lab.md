# 종합 실험　전달된 예보

내일 야외 배송이 있습니다. 지붕이 있는 차량으로 바꾸면 비용이 7.5단위 더 듭니다. 오픈 차량은 비가 오면 10을 잃고 비가 오지 않으면 0을 잃습니다. 의사결정자는 BetP로 기대 비용을 계산합니다. 레이더와 지상국이 각각 관측 하나씩을 제공하고, 플랫폼은 레이더의 원시 기록을 전달했습니다. 세 메시지를 모두 독립 관측으로 취급하면 차량 선택은 어떻게 달라질까요?

[![레이더 보고서 R7이 직접 전달과 플랫폼 경유로 두 번 도착합니다. 지상국 보고서 S3는 한 번 도착합니다.](../../assets/forwarded.png){ .lesson-figure }](../../assets/forwarded.png)

이 실험은 반복 관측이 결정에 미치는 영향을 세 가지로 검증합니다.

1. 독립된 두 기록으로 충돌, 비의 하한과 상한, 기대 비용을 구합니다.
2. 푸시를 세 번째 독립 정보원으로 세면 차량 선택이 바뀔까요?
3. 최종 질량 벡터만 보고 복사된 메시지가 어느 것인지 찾을 수 있을까요?

## 1단계　먼저 정보원과 프레임을 고정하기

여기서는 두 원시 관측의 생성 과정을 독립으로 보고, 프레임은 비와 맑음입니다. 각 메시지에 채널, 원시 관측 번호, 질량 표를 차례로 기록합니다. 원시 관측 번호로 중복을 제거할 때는 먼저 같은 번호 아래의 질량 표가 일치하는지 확인합니다.

```pycon
>>> from functools import reduce
>>> from dstz import Element, Evidence, Graph, bel, pl, ds_rule
>>> from dstz.evpiece import conjunctive_rule, conflict_mass
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> messages = [("雷达", "R7", radar), ("地面站", "S3", station), ("平台", "R7", radar)]
>>> unique = {}
>>> for channel, origin, observation in messages:
...     if origin in unique and unique[origin] != observation:
...         raise ValueError("同一观测出现两个版本")
...     unique[origin] = observation
>>> len(messages), len(unique)
(3, 2)
>>> raw = reduce(conjunctive_rule, unique.values())
>>> valid = reduce(ds_rule, unique.values())
>>> round(raw[Element(set())], 3), round(bel(rain, valid), 4), round(pl(rain, valid), 4)
(0.18, 0.5122, 0.8537)

```

## 2단계　다른 계산 경로로 결과 확인하기

희소 경로는 초점 요소별로 교집합을 구합니다. 벡터 경로는 이진 인덱스 순서로 배열하고 공통도 함수의 곱으로 접속 결합을 구현합니다. 여기 있는 세 결합 함수는 매번 두 입력을 받습니다. `reduce`는 먼저 앞의 두 입력을 합친 다음 나머지 관측을 차례로 합칩니다. 항목별로 대조할 때는 공집합을 포함한 네 성분을 모두 비교해야 합니다.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors, mass_vector
>>> frame = ["雨", "晴"]
>>> arrays = [mass_vector(m, frame) for m in unique.values()]
>>> via_vector = reduce(combine_vectors, arrays)
>>> via_vector.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> float(abs(via_vector - mass_vector(raw, frame)).max()) < 1e-12
True

```

두 벡터의 길이가 같아도 각 위치가 어떤 날씨를 뜻하는지 확인해야 합니다. 레이더의 순서는 비, 맑음으로 두고 지상국의 순서만 맑음, 비로 바꾸어 접속 결합을 다시 계산합니다.

```pycon
>>> wrong_order = mass_vector(station, ["晴", "雨"])
>>> combine_vectors(arrays[0], wrong_order).round(4).tolist()
[0.0, 0.72, 0.0, 0.28]

```

순서를 바꾸면 지상국이 맑음에 할당한 0.3이 비에 대한 지지로 해석됩니다. 원래 서로 배타적이던 두 항이 이제 같은 결과를 가리키므로 충돌이 0.18에서 0으로 줄어듭니다. 이때 비의 질량은 $1-0.4\times0.7=0.72$입니다. 따라서 벡터 연산은 모든 정보원이 같은 원자 순서를 사용하도록 요구합니다.

## 3단계　결정을 바꾸는 메시지 추적하기

```pycon
>>> counted_twice = ds_rule(valid, radar)
>>> for fused in (valid, counted_twice):
...     probability = betp(fused)[Element("雨")]
...     cost = probability * 10
...     print(round(probability, 4), round(cost, 2), "带顶棚" if cost > 7.5 else "敞篷")
0.6829 6.83 敞篷
0.861 8.61 带顶棚
>>> duplicate_pair = ds_rule(radar, radar)
>>> round(duplicate_pair[rain], 2), round(conflict_mass(duplicate_pair, station), 3)
(0.84, 0.252)

```

같은 레이더 기록을 두 개의 독립 증거로 결합하면 비의 질량은 0.6에서 $1-0.4^2=0.84$로 늘어납니다. 여기에 지상국 관측까지 결합하면 충돌은 0.18에서 0.252가 됩니다. 비의 정규화 전 질량은 $0.84\times0.7=0.588$, 전체 집합은 $0.16\times0.7=0.112$입니다. BetP는 $(0.588+0.112/2)/0.748$입니다. 같은 기록을 한 번 더 세는 것만으로 기대 비용이 7.5를 넘습니다.

## 4단계　증거와 출처 기록을 함께 읽기

```pycon
>>> provenance = Graph({"R7", "S3", "雷达", "地面站", "平台"},
...                    [(origin, channel) for channel, origin, _ in messages])
>>> sorted(target for origin, target in provenance.edges if origin == "R7")
['平台', '雷达']

```

여기서 그래프의 간선은 “어느 원시 기록이 어느 메시지를 만들었는가”를 기록합니다. 정말 독립인 두 기기가 우연히 똑같은 숫자를 보고할 수도 있으며, 최종 벡터로는 이 두 경우를 구분할 수 없습니다. 중복 제거 근거는 관측 식별자에서 나옵니다. 출처 관계 자체도 불확실하다면 [그래프 집합 실험](graphset.md)처럼 후보 출처 그래프에 질량을 할당할 수 있지만, 각 그래프 아래에서 의존성을 어떻게 다룰지도 따로 설명해야 합니다.

## 변형: 다른 레이더가 우연히 같은 값을 줄 때

이번에는 플랫폼이 다른 레이더 R8의 독립 관측을 전달합니다. 그 질량은 우연히 R7과 같습니다. 앞 네 단계의 변수를 그대로 사용해 이번의 네 성분과 차량 선택을 예측하세요.

```pycon
>>> independent = {**unique, "R8": Evidence({rain: 0.6, sky: 0.4})}
>>> raw_three = reduce(conjunctive_rule, independent.values())
>>> vectors = [mass_vector(m, frame) for m in independent.values()]
>>> vector_three = reduce(combine_vectors, vectors)
>>> len(independent), vector_three.round(4).tolist()
(3, [0.252, 0.588, 0.048, 0.112])
>>> float(abs(vector_three - mass_vector(raw_three, frame)).max()) < 1e-12
True
>>> fused_three = reduce(ds_rule, independent.values())
>>> cost_three = 10 * betp(fused_three)[Element("雨")]
>>> round(cost_three, 2), "带顶棚" if cost_three > 7.5 else "敞篷"
(8.61, '带顶棚')

```

이번 비용은 3단계에서 복사를 잘못 세었을 때 계산한 8.61과 정확히 같습니다. 차이는 수집 기록으로 돌아가 찾아야 합니다. R8에는 자체 측정 과정이 있지만, 플랫폼이 R7을 전달한 경우에는 전송 채널이 하나 늘었을 뿐입니다. 실제로는 번호가 달라도 두 장비가 상류 데이터를 공유하는지 확인해야 합니다.

## 심화: 출처 그래프에도 불확실성이 있을 때 차량을 바꿀 시점 {#uncertain-source}

플랫폼은 관측 번호를 잃어버렸습니다. 로그는 R7 전달과 독립적인 R8 두 해석만 허용합니다. 결정을 내리려면 플랫폼 메시지가 R8에서 왔을 확률을 추정하고, 차량 선택이 바뀌는 임계 확률을 구해야 합니다.

출처 확률을 추정하려면 추가 수집 기록이나 모형이 필요합니다. 아래에서는 먼저 임계 확률을 구합니다. 위의 `provenance`를 전달 경우에 사용하고 R8을 나타내는 그래프를 따로 만듭니다. 이 두 그래프를 서로 배타적이고 빠짐없는 완전한 경우로 두고, 각 그래프의 질량은 기록을 읽은 뒤 그 경우에 할당한 확률로 합니다. 각 그래프 아래에서는 앞에서 구한 조건부 기대 비용을 그대로 사용합니다.

```pycon
>>> independent_graph = Graph({"R7", "S3", "R8", "雷达", "地面站", "平台"},
...                           [("R7", "雷达"), ("S3", "地面站"), ("R8", "平台")])
>>> copy_case, new_case = Element(provenance), Element(independent_graph)
>>> cost_two = 10 * betp(valid)[Element("雨")]
>>> costs = {copy_case: cost_two, new_case: cost_three}
>>> for p in (0.3, 0.4):
...     scenarios = Evidence({copy_case: 1 - p, new_case: p})
...     expected = sum(weight * costs[case] for case, weight in scenarios.items())
...     print(p, round(expected, 2), "带顶棚" if expected > 7.5 else "敞篷")
0.3 7.36 敞篷
0.4 7.54 带顶棚

```

$p$를 R8 경우의 확률이라 합시다. 오픈 차량의 기대 비용은 $(1-p)C_2+pC_3$이며, $C_2$와 $C_3$는 각각 두 번, 세 번의 독립 관측에서 얻습니다. 이를 7.5와 같다고 두고 반올림하지 않은 비용으로 임계점을 구합니다.

[![플랫폼이 독립 관측을 가질 확률이 0.3767일 때 두 기대 비용이 교차합니다.](../../assets/vehicle-cost.png){ .lesson-figure }](../../assets/vehicle-cost.png)

```pycon
>>> threshold = (7.5 - cost_two) / (cost_three - cost_two)
>>> round(threshold, 4)
0.3767

```

$p$가 반올림하지 않은 임계값과 정확히 같으면 두 차량의 기대 비용은 같습니다. 위 코드는 같을 때 오픈 차량을 고릅니다.

**구간 결정.** 로그가 $p$를 $[0.3,0.4]$로만 제한할 수 있다면 이 범위는 임계점을 가로지릅니다. 두 차량은 각각 양립 가능한 확률의 일부에서 더 저렴합니다. [최악 기대 손실 최소화](decisions.md) 기준을 쓰면 오픈 차량의 최악 비용은 약 7.54이고 지붕 있는 차량은 항상 7.5이므로 지붕 있는 차량을 선택합니다. 이어서 $p$가 0.3 이하임을 확인할 수 있으면 구간 전체에서 오픈 차량이 더 저렴합니다.

여기서는 두 그래프 아래의 비용을 가중 평균합니다. 두 [그래프의 교집합](graphset.md#partial-graphs)을 직접 구하면 플랫폼을 향하는 간선 두 개가 모두 사라지고 공통 기록만 남아, 어느 비용을 써야 하는지 읽을 수 없습니다.

**소스 코드를 읽을 때 확인할 세 가지.** [접속 결합이 어떻게 누적되는지](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals), [벡터가 어떻게 곱해지고 역변환되는지](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors), [BetP가 공집합을 어떻게 처리하는지](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation). 다른 연구의 구현을 확인하려면 [원 논문과 재현 실험](../../development/validation.md)에서 이어 가세요.

## 관련 자료 {#resources}

[BFTA 2025 2강 · 불일치 측정](https://www.bfasociety.org/BFTA2025/index.html#programme)에서 공개 강의 자료를 제공합니다. 플랫폼이 전달한 보고를 한 번 세고, 다시 두 번 세어 보세요. 공집합 질량과 최종 행동이 어떻게 달라지는지 비교하세요.

## 참고문헌 (References) {#references}

1. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
2. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
3. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.

[논쟁으로 연구 계보 읽기](traditions.md) · [고전 선집 장별 안내](classics.md) · [학습 경로](index.md)
