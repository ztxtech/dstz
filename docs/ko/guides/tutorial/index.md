---
title: 손으로 배우는 증거 이론 · Dempster–Shafer 이론과 Python 실습
description: 강수 확률이 같은 두 예보에서 출발해 믿음 함수를 직접 계산하고, 충돌하는 증거를 융합한 뒤, Python으로 다중 시점 융합을 구현합니다. 이 과정은 계산 예제, 연습 문제, 논문 안내를 제공합니다.
image: assets/two-stations.png
---

# 손으로 배우는 증거 이론

두 기상 관측소가 내일의 강수 확률을 모두 50%로 예보했습니다. 두 관측소는 비와 비 없음을 같은 수준으로 구별할 수 있을까요? 먼저 예보를 생성하는 데 사용한 두 기록을 비교해 보겠습니다. 표에서 각 행의 값의 합은 1이고, 각 열은 해당 판단에 할당된 지지량을 나타내며, 이를 **질량**이라고 합니다.

| 관측소 | 비를 명시적으로 지지 | 비 없음을 명시적으로 지지 | 둘 중 하나일 뿐이라고만 함 |
| --- | ---: | ---: | ---: |
| A | 0.5 | 0.5 | 0 |
| B | 0 | 0 | 1 |

두 관측소는 마지막 열의 질량을 비와 비 없음에 똑같이 나눕니다. A는 $0.5+0/2=0.5$, B는 $0+1/2=0.5$를 얻습니다. 관측을 한 번만 더 추가할 수 있다면, 어떤 관측소에 아직 구체적인 날씨에 할당되지 않은 질량이 남아 있을까요?

[![Both stations report a probability of 0.5. The compatible rain probabilities are 0.5 at A and 0 to 1 at B.](../../assets/two-stations.png){ .lesson-figure }](../../assets/two-stations.png)

마지막 열을 모두 비 없음에 할당하면 강수 확률의 하한을 얻습니다. 모두 비에 할당하면 상한을 얻습니다. 그림에서 색 띠 아래의 선분은 이 두 경계 사이의 범위를 나타냅니다. A에서는 두 끝점이 일치하고, B에서는 구간이 0에서 1까지의 모든 값을 덮습니다.

두 50%의 차이는 마지막 숫자가 아니라 그것을 만들어 낸 기록에 있습니다. A의 기록은 "비"와 "맑음"을 따로 적었고, B의 기록은 "둘 중 하나"라고만 적었습니다. 점 확률은 그 한 번의 균등 분할 결과를 보존하지만, 기록이 어느 정도까지 구별할 수 있는지, 즉 그 증거의 해상도를 잃습니다. 해상도를 하나의 숫자로 압축하면 몇 가지 질문에 더 이상 답할 수 없습니다. 둘 다 50%라면 어느 쪽이 더 신뢰할 만한가(5, 8단원). 두 기록이 같아 보인다면 정말로 서로를 뒷받침하는 것인지, 아니면 마침 같은 숫자로 나누어진 것뿐인지(7, 12단원). 합쳐진 결론 가운데 얼마나 많은 부분이 관측에서 왔고, 얼마나 많은 부분이 "어떤 가능성이 배제되었다"는 것뿐인지(4단원). 그리고 마지막 숫자만으로 행동의 순서를 정할 수 있는지, 아니면 두 끝점을 함께 남겨야 하는지(6단원). 이러한 답들은 모두 기록의 구조에 적혀 있으며, 균등 분할을 하는 순간 더 이상 보존되지 않습니다.

질량을 후보 집합 위로 옮기는 것은 해상도를 기록에 다시 저장하는 것과 같습니다. 각 후보 집합이 각자의 지지량을 기록하고, 마지막 숫자는 이 지지량들을 집합의 원소 수로 고르게 나눈 뒤 합한 값이 됩니다. 그 대가는 기록이 한 줄의 숫자에서 부분 집합 표로 바뀌고, 두 출처의 지지량을 직접 더할 수 없게 되며, 같은 초점 요소가 여러 질의의 경계에 동시에 들어간다는 것입니다(예를 들어 $\{雨,晴\}$은 $\operatorname{Bel}(\Omega)$에도, $\operatorname{Pl}(\{雨\})$에도 포함됩니다). 따라서 Bel은 가법성을 만족하지 않으며 Pl과 쌍으로 읽어야 합니다. 이어지는 단원들은 이 대가가 가져오는 문제를 하나씩 다룹니다.

지금까지의 질량은 사람이나 규칙이 준 것이었습니다. 우도, 전문가 규칙, 표본, 네트워크 출력만 주어지면 질량을 만드는 일 자체가 문제가 됩니다. 정합성과 가능성, 다속성 규칙 기반, 다변량 관계표, 최근접 이웃과 프로토타입, 증거 심층 학습이 각각 하나의 구성 방법을 제공합니다(7~11단원). 만들고 나면 충돌과 비특이성을 따로 측정해야 합니다(12단원).

집합이라는 매개체는 순서도 구조도 담지 않습니다. 따라서 초점 요소를 순열 집합과 그래프 집합으로 확장해야 합니다(13단원). 융합한 뒤에는 개별 인자를 복원할 수 없고, 매개변수 자체가 불확실하며, 판독값이 힌트 관계를 통해 상태와 결합할 수도 있습니다(14~16단원). 초점 요소의 수는 원자 수에 대해 지수적으로 증가하므로 정확한 융합은 계산이 끝나지 않습니다. 계층 가정과 표본 추출이 이를 이어받습니다(17, 18단원). 초점 요소를 구간으로 잡으면 쌍의 수가 유한에서 비가산으로 바뀝니다(19단원). 유한한 경우에도 일일이 교집합을 구하는 쌍의 수는 초점 요소 수의 제곱으로 늘지만, 결합을 공통도 쪽으로 옮기면 항별 곱으로 바꿀 수 있습니다(2, 20단원). 마지막으로 구조 자체로 돌아갑니다. 경로를 저장하고 항목별로 복원할 수 있어야 하며, 같은 그래프 위의 서로 다른 판단을 따로 저장할 수 있어야 합니다(21, 22단원).

뒤의 단원을 읽는 데 필요한 것은 두 가지뿐입니다. 조건부 확률, 독립성, 기댓값 같은 확률의 기본 개념과 NumPy 배열의 슬라이싱 및 합 계산입니다. 함수해석학이나 측도론을 먼저 배울 필요는 없습니다. 적분이 나오는 곳에는 적분 변수와 지지 영역이 적혀 있으므로 정의에 따라 다시 계산할 수 있습니다.

## Python으로 확률 경계 확인하기

저장소 루트에서 `python -m pip install -e .`를 실행한 뒤 Python을 엽니다. `>>>` 뒤의 코드를 순서대로 입력하세요. 이어짐 프롬프트 `...`는 생략할 수 있습니다. 각 페이지는 새 세션에서 시작하고, 페이지 안의 코드는 구간을 나누어 이어서 실행합니다. 기본 연습은 NumPy와 DSTZ만 사용합니다. [설치 안내](../index.md)에는 플롯, 학습 및 기타 백엔드에 필요한 확장이 나와 있습니다.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> rain, dry = Element({"雨"}), Element({"晴"})
>>> sky = Element({"雨", "晴"})
>>> first = Evidence({rain: 0.5, dry: 0.5})
>>> second = Evidence({sky: 1.0})
>>> [(float(bel(rain, m)), float(pl(rain, m))) for m in (first, second)]
[(0.5, 0.5), (0.0, 1.0)]

```

각 쌍은 강수 확률의 하한과 상한을 이 순서대로 보여 줍니다. A의 구간 너비는 0이고 B의 구간 너비는 1입니다. 두 날씨를 더 구별하는 것이 목표라면 먼저 B에 관측을 추가해야 합니다. 균등 분할 규칙은 의사결정에 쓸 수 있는 숫자를 제공하지만, 동시에 두 기록의 구별 능력 차이를 그 숫자에서 지워 버립니다.

코드에서 B의 두 끝점을 설명하려면 먼저 [지지도 조회 방법](../functions/math/func.md)을 읽고, 다음으로 [bel](../../api/math/func.md#dstz.math.func.bel)과 [pl](../../api/math/func.md#dstz.math.func.pl)의 소스를 펼쳐 보세요. 예제에서 "맑음"은 비가 오지 않는 모든 경우를 뜻합니다. B의 유일한 후보 집합인 `{雨, 晴}`은 두 날씨를 모두 포함하므로 비를 확정할 수 없어 `bel`은 0을 셉니다. 이 집합은 `{雨}`와 교집합이 있으므로 비가 올 가능성이 남아 있고, `pl`은 전체 질량 1을 셉니다.

저장소의 Markdown을 직접 읽을 때도 앞의 Python 세션에서 `import inspect`를 입력한 뒤 `print(inspect.getsource(bel))`를 실행하면 이 컴퓨터에서 실제로 호출되는 함수를 볼 수 있습니다. 한 페이지의 입력과 예상 출력을 하나씩 대조하려면 저장소 루트에서 다음 명령을 실행하고, `lab.md`를 Python 예제가 있는 아무 단원 파일로 바꾸면 됩니다.

```bash
python -m doctest -v docs/guides/tutorial/lab.md
```

처음에 의존성에 따라 나열한 단원 순서는 하나의 직선입니다. 아래 세 표는 이 직선을 바꾸지 않고 입구만 바꿉니다. 목표에 따라 길을 고르는 표는 검증 가능한 결과를 빨리 내기 위한 출발점을 주고, 연구 분야에 따라 실험을 찾는 표는 단원을 방향별로 다시 배열하며, 순서대로 자율 학습하는 표는 직선을 단원 번호로 되돌리고 각 단원이 답할 질문과 해당 구현을 나열합니다. "리뷰 작성 또는 세미나 준비" 행이 단원 수열 밖의 가이드 페이지 세 개를 가리키는 경우를 제외하면, 모든 화살표의 출발점은 이 직선 위에 있습니다.

## 목표에 따라 길 고르기

| 출발점 | 추천 순서 | 학습 후 스스로 확인할 수 있는 결과 |
| --- | --- | --- |
| 증거 이론을 처음 접함 | [상하 확률](bounds.md) → [두 출처 융합](combination.md) → [의사결정](decisions.md) → [종합 실험　전달된 예보](lab.md) | 충돌과 두 가지 의사결정을 손으로 계산하고, 왜 다른지 설명한다 |
| 확률론을 배웠음 | [상하 확률](bounds.md) → [역변환](transforms.md) → [조건화](conditioning.md) → [가능성, 개연성, 우도와 계수](possibility.md) | 같은 증거에 대해 두 가지 갱신 의미론 아래 서로 다른 답을 구성한다 |
| 정보 융합과 추론을 다룸 | [두 출처 융합](combination.md) → [충돌과 의존성](conflict.md) → [다속성 평가](reasoning.md) → [국소 전파](networks.md) | 중복 출처를 식별하고, 신뢰성과 중요도를 구분하며, 주변 분포를 추적한다 |
| 기계 학습을 다룸 | [의사결정](decisions.md) → [최근접 이웃, 프로토타입, 군집화](learning.md) → [심층 학습](deep.md) → [학습 실습](../learning.md) | 네트워크 출력으로 질량을 다시 계산하고 독립적인 보정 검사를 설계한다 |
| 새로운 사건 표현을 연구함 | [정보량](information.md) → [순열과 그래프 집합](graphset.md) → [종합 실험　전달된 예보](lab.md) | 순서를 제거하면 최대 엔트로피 분포가 어떻게 바뀌는지 설명하고, 출처 그래프의 확률이 의사결정에 어떤 영향을 주는지 계산한다 |
| 리뷰를 쓰거나 세미나를 준비함 | [연구 흐름](traditions.md) → [고전 선집 장별 안내](classics.md) → [질문으로 논문 고르기](papers.md) | 두 원본을 대조하여 어떤 가정에서 갈라지는지 지적한다 |

## 연구 분야에 따라 실험 찾기 {#branches}

| 방향 | 직접 비교해 볼 수 있는 두 질문 |
| --- | --- |
| 랜덤 집합, 기본 믿음 할당, 부정확 확률 | [관측에서 상하 확률 얻기](bounds.md) · [양립하는 확률을 하나씩 갱신하기](conditioning.md) |
| 통계적 추론과 모수 모델 | [표본에서 기계 역추론하기](inference.md) · [빈도로 다음 관측 예측하기](possibility.md) |
| 지식 표현과 감사 | [힌트 모델과 인식 논리](hints.md#knowledge) · [공유 자격 증명 추적하기](hints.md#audit) |
| 믿음 함수의 표현과 분해 | [공통도에서 질량 역변환하기](transforms.md) · [정준 분해와 철회](decomposition.md) |
| 증거 거리, 충돌, 다중 출처 융합 | [거리가 0일 때의 충돌](conflict.md) · [혼합 규칙과 PCR5](conflict.md#_1) · [다중 출처 충돌 재분배](conflict.md#redistribution) |
| 일반화 증거 이론과 복소 믿음 할당 | [프레임 밖의 질량](conflict.md#open-world) · [위상과 진폭](conflict.md#complex) |
| D 수와 불완전 할당 | [적분값과 할당된 부분의 균등 분할 비교](conflict.md#d-numbers) |
| 출처 의존성과 신뢰성 | [신중한 접속 결합과 할인](conflict.md) · [내부 충돌 가중치](decomposition.md#internal) |
| 전이 가능 믿음 모델과 의사결정 | [BetP와 최악 손실](decisions.md) · [주관 논리의 기준율](deep.md#opinion) |
| 가능성, 퍼지 집합, 연속 증거 | [랜덤 퍼지 집합의 소속도](possibility.md#random-fuzzy) · [실수축의 구간 밀도](continuous.md) |
| 증거 추론과 믿음 규칙 기반(BRB) | [입력에서 후건 합성하기](reasoning.md#brb) · [확장 믿음 규칙 기반](reasoning.md#extended) |
| 믿음 규칙 기반 학습 | [표본에서 후건 적합하기](reasoning.md#training) · [분포와 혼합 출력](reasoning.md#distribution-training) · [계층 규칙의 전파](reasoning.md#hierarchical) · [온라인으로 규칙 추가](reasoning.md#online) |
| 계층 가정, 증거 네트워크, 동적 모델 | [트리에서 융합](hierarchy.md) · [변수 소거와 Markov 예측](networks.md) |
| 수치 계산과 근사 추론 | [결합 행렬](transforms.md#smets-table) · [조건부 중요도 표본 추출](sampling.md) |
| 스펙트럼 분석 | [Walsh–Hadamard 부호표](spectral.md) · [푸리에 표본 추출과 역변환](spectral.md#fourier) |
| 정보 측도와 엔트로피 | [Shannon 엔트로피, 비특이성, Deng 엔트로피](information.md) · [온도 변환과 정보량 분산](information.md#temperature) |
| 증거 분류, 신경망, 군집화 | [이웃과 프로토타입 선택](learning.md#knn) · [복합 군집과 이상점](learning.md) |
| 증거 심층 학습 | [Dirichlet 분류와 증거 회귀](deep.md) · [다중 시점 융합](deep.md#view-conflict) |
| 무작위 순열 집합 | [인접 행렬과 순위 의사결정](ranking.md) · [순서를 잊은 뒤의 엔트로피](information.md#forget-order) |
| 무작위 그래프 집합과 증거 패턴 추론 | [그래프 교집합과 미관측 간선](graphset.md#partial-graphs) · [삼값 특징과 점수 그래프](patterns.md) |

## 순서대로 자율 학습하기

| 단원 | 답할 질문 | 해당 구현 |
| --- | --- | --- |
| [1 다값 사상에서 상하 확률로](bounds.md) | 하나의 관측이 왜 집합 전체를 지지할 수 있는가? | `bel`, `pl` |
| [2 질량, 공통도, 역변환](transforms.md) | 상하한 표에서 원래 질량을 복원할 수 있는가? | `q`, `belief_transform` |
| [3 어떤 사건을 알게 된 뒤](conditioning.md) | 불가능한 세계를 먼저 걸러내는가, 아니면 확률을 하나씩 갱신하는가? | `conditioning`, `refinement` |
| [4 두 메시지는 어떻게 결합되는가](combination.md) | 곱, 교집합, 정규화는 각각 어떤 가정을 도입하는가? | `conjunctive_rule`, `ds_rule` |
| [5 충돌, 신뢰성, 중복 출처](conflict.md) | 같은 의견 두 개도 충돌을 낼 수 있는가? | `conflict_mass`, `cautious_rule` |
| [6 믿음에서 행동으로](decisions.md) | 공집합 질량을 남긴 뒤 우산을 챙길지 어떻게 결정하는가? | `pignistic_probability_transformation`, `decide` |
| [7 가능성, 개연성, 우도와 계수](possibility.md) | 같은 단일점 지지에 몇 가지 증거가 대응하는가? | `inverse_pignistic`, `generalized_bayes`, `from_histogram` |
| [8 다속성 평가와 믿음 규칙 기반(BRB)](reasoning.md) | 가중치와 신뢰성이 같은 숫자는 무엇을 뜻하는가? | `shafer_discounting`, `rule_activation`, `brb_inference` |
| [9 다변량 전파와 상태 예측](networks.md) | 비에서 노면으로 추론할 때 날씨를 언제 소거하는가? | `infer_marginal`, `markov_predict` |
| [10 최근접 이웃, 프로토타입, 군집화](learning.md) | 표본이 두 군집 사이에 있을 때 망설임을 어떻게 표현하는가? | `prototype_masses`, `evidential_cmeans` |
| [11 증거 심층 학습](deep.md) | 같은 분류 확률일 때 모델은 정보를 얼마나 더 출력할 수 있는가? | `dirichlet`, `fuse_views`, `regression_prediction` |
| [12 불확실성과 정보량](information.md) | 초점 요소의 수, 크기, 내부 구조는 각각 얼마나 기여하는가? | `nonspecificity`, `deng_entropy`, `rps_entropy` |
| [13 집합에서 순열과 그래프 집합으로](graphset.md) | 중간 노드를 제거하면 새로운 간선이 생기는가? | `rps_left_rule`, `Graph.intersection`, `graph_rule` |
| [14 정준 분해, 내부 충돌, 증거 철회](decomposition.md) | 두 단순 지지를 결합한 뒤 원래 인자를 되찾을 수 있는가? | `canonical_weights`, `from_canonical_weights` |
| [15 표본에서 매개변수 추론하기](inference.md) | 두 기계의 우도를 알고 있는데 왜 세 가지 질량표를 만들 수 있는가? | `generalized_bayes`, `ds_rule` |
| [16 힌트 모델, 인식 논리, 감사](hints.md) | 소포가 북구에 있다는 것은 알지만 어느 지점에 있는지 안다고 말할 수 있는가? | `Evidence`, `bel`, `pl` |
| [17 계층 가정과 희소 융합](hierarchy.md) | 구를 넘어서는 보고는 트리의 어떤 연산을 무너뜨리는가? | `conjunctive_rule`, `q` |
| [18 근사 계산과 고충돌 표본 추출](sampling.md) | 충돌 표본을 100번 뽑았다고 두 보고가 완전히 모순된다고 단언할 수 있는가? | `monte_carlo_conjunctive`, `monte_carlo_bayes` |
| [19 연속 증거와 구간 겹침](continuous.md) | 랜덤 구간이 한 점과 정확히 같을 때와 그 점을 덮을 때 확률 차이는 얼마인가? | `IntervalEvidence` |
| [20 질량 벡터의 두 스펙트럼](spectral.md) | 음의 스펙트럼 값은 어디서 오며, 어떤 주파수 점으로 질량을 복원할 수 있는가? | `walsh_hadamard_transform`, `fourier_transform` |
| [21 순열 인코딩과 순위 의사결정](ranking.md) | 구성원이 같고 순서가 반대인 두 순위를 어떻게 결합하는가? | `encode_adjacency`, `wang_orthogonal_rule` |
| [22 그래프 특징과 패턴 추론](patterns.md) | 구조가 같은 두 그래프가 서로 다른 판단을 표현할 수 있는가? | `ternary_mass`, `pattern_fusion`, `eprm` |
| [종합 실험　전달된 예보](lab.md) | 의사결정 결과에서 최초 출처까지 거슬러 갈 수 있는가? | 희소, 벡터, 그래프의 세 표현 비교 |

각 단원을 공부할 때는 먼저 문제 설정에서 중간량을 손으로 계산한 뒤, 코드를 실행해 확인합니다. 변형 문제를 풀 때는 조건을 하나만 바꾸고, 그것이 공식의 어느 항에 영향을 주는지 지적하세요. 예를 들어 4단원에서 두 보고의 유일한 공통 후보를 제거하고 정규화 분모가 어떻게 바뀌는지 관찰합니다.

각 페이지 끝의 [참고 문헌](#references)에는 원문이 실려 있습니다. 제목을 클릭하면 찾아볼 수 있습니다. 더 많은 부속 자료는 [공개 강좌, 논문집, 소프트웨어](papers.md#resources)를 참고하세요. 강좌에서 아직 다루지 않은 연구 방향에 이르면 [논문 한 편과 계산 예제 하나](papers.md#extend)로 튜토리얼을 확장할 수 있습니다. 방법을 DSTZ에 추가하려면 [논문 재현 절차](../paper.md)에 따라 제출하세요. 기존 코드와의 수치 대조는 [알고리즘 검증과 재현](../../development/validation.md)에 있습니다.

## 관련 자료 {#resources}

[BFTA 2025 공개 강좌](https://www.bfasociety.org/BFTA2025/index.html#programme)의 제1강은 믿음 함수를 소개하고, 제2·3강은 충돌과 결합을 다룹니다. 12단원에 이르면 [정보 이론 강의 자료와 Python 계산 예제](information.md#resources)를 따라 엔트로피와 KL 발산을 다시 계산할 수 있습니다.

## 참고 문헌(References) {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
3. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
