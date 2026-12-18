# 질문으로 논문 고르기

먼저 연구 질문을 하나 고르고, 이어서 두 문헌의 입력·가정·출력을 맞추어 본다. 둘째 열은 정독할 때 답해야 할 질문을, 셋째 열은 대응하는 연습이나 원문으로 가는 길을 제시한다. 책 이름과 논문 제목은 짧은 제목으로 적었으며, 전체 제목과 출판 정보는 페이지 끝의 [참고문헌](#references)을 참고한다. 선집의 장 번호와 쪽 번호는 [장별 안내](classics.md)에서 확인할 수 있다. 함께 볼 강의 자료, 학회 논문집, 다른 구현을 찾으려면 [강의와 소프트웨어](#resources)로 건너뛴다.

## 제1부　하한 확률과 통계적 추론

| 문헌 | 정독 질문 | 직접 확인 |
| --- | --- | --- |
| [Dempster 1967 · Upper and Lower Probabilities](https://doi.org/10.1214/aoms/1177698950) | 다가 사상의 안쪽과 바깥쪽 두 역상은 어떻게 확률의 하한과 상한을 주는가? | [네 기록으로 질량 구성](bounds.md) |
| [Dempster 1968 · A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x) | 통계적 추론의 표본 정보 가운데 어떤 부분들을 함께 결합할 수 있는가? | [두 가지 조건화 비교](conditioning.md) |
| [Shafer 1976 · A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696) | 단순 지지, 가중치, 직교합, 틀 세분화 사이에는 어떤 의존 관계가 있는가? | [접속](combination.md)과 [정준 분해](decomposition.md) |
| [Fagin과 Halpern · A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119) | 양립하는 확률을 하나씩 갱신하면 왜 더 넓은 범위가 보존되는가? | [0.4와 0.7 계산](conditioning.md) |
| [Walley 1996 · Inferences from Multinomial Data](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) | 표본 크기와 사전 강도는 각각 예측 구간에 어떻게 영향을 주는가? | [계수가 0인 후보에 자리 남기기](possibility.md) |
| [Martin과 Liu · Inferential Models](https://arxiv.org/abs/1206.4091) | 예측 무작위 집합의 타당성은 거짓 주장에 대한 지지를 어떻게 제약하는가? | [단일점 Pl에서 90% 포괄률 유도](bounds.md#calibration) |
| [Martin 2025 · Decision-Theoretic Properties of Possibilistic Inferential Models](https://proceedings.mlr.press/v290/martin25a.html) | 추론의 신뢰성 요구를 어떻게 행동 평가로 가져올 수 있는가? | 먼저 [우산을 쓸 때의 최악 기대 손실](decisions.md)을 계산한 뒤, 원문에서 Choquet 적분이 어떤 기준에 대해 행동을 평가하는지 확인한다 |
| [Cuzzolin 2021 · The Geometry of Belief Functions](https://doi.org/10.1007/978-3-030-63153-6_7) | 믿음 함수가 믿음 공간에서 차지하는 위치와, 확률 공간에서 허용하는 분포 집합의 차이는 무엇인가? | [신용 집합의 네 꼭짓점 나열](bounds.md#credal-set) |
| [Smets 2005 · Belief Functions on Real Numbers](https://doi.org/10.1016/j.ijar.2005.04.001) | 끝점 평면에서 어떤 영역이 포함, 교차, 포괄에 대응하는가? | [구간 적분](continuous.md) |

**예제.** 무작위 구간의 끝점이 $0\le l\le r\le1$을 만족하고 결합 밀도가 2라고 하자. 구간이 완전히 왼쪽 절반 안에 들어오려면 $0\le l\le r\le1/2$가 필요하며, 적분 영역은 넓이가 $1/8$인 삼각형이므로 확률은 $2\times1/8=1/4$이다. 구간이 중점을 덮으려면 $0\le l\le1/2\le r\le1$이 필요하며, 적분 영역은 넓이가 $1/4$인 직사각형이므로 확률은 $2\times1/4=1/2$이다.

## 제2부　믿음, 가능성, 행동

| 문헌 | 정독 질문 | 직접 확인 |
| --- | --- | --- |
| [Zadeh 1978 · Fuzzy Sets as a Basis for a Theory of Possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5) | 가능성 분포는 왜 최댓값으로 합집합을 평가하는가? | [포함 관계로 이어진 집합](possibility.md) |
| [Smets 1993 · Disjunctive Rule and Generalized Bayesian Theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X) | 하나의 관찰이 각 가설 아래에서 갖는 조건부 지지는 어떻게 초점 요소로 바뀌는가? | [우도의 곱 구성](possibility.md) |
| [Smets와 Kennes 1994 · The Transferable Belief Model](https://doi.org/10.1016/0004-3702%2894%2990026-4) | 언제 공집합 질량을 남기고, 언제 결정 원자에 배분하는가? | [두 층의 판단](decisions.md) |
| [Cobb과 Shenoy 2006 · Plausibility Transformation](https://doi.org/10.1016/j.ijar.2005.06.008) | 정규화한 단일점 Pl은 상대 오즈를 어떻게 바꾸는가? | [두 변환 비교](decisions.md) |
| [Dubois, Prade와 Smets 2008 · A Definition of Subjective Possibility](https://doi.org/10.1016/j.ijar.2007.01.005) | 하나의 점 확률이 여러 질량에 대응할 때 포함 관계 표현을 어떻게 고르는가? | [역 BetP](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) |
| [Jøsang 2016 · Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1) | 믿음, 미배정량, 기저율은 함께 어떻게 확률 기대를 결정하는가? | [기저율 바꾸기](deep.md#opinion), 일반 의견 연산자는 원문 참고 |
| [Denœux · Decision-Making with Belief Functions](https://arxiv.org/abs/1808.05322) | 어떤 기준은 유일한 행동을 주고, 어떤 기준은 열등한 행동만 제거하는가? | [우산 비용 바꾸기](decisions.md) |
| [Denœux · Belief Functions Induced by Random Fuzzy Sets](https://arxiv.org/abs/2004.11638v2) | 같은 모델 안에서 무작위성과 개념 경계를 어떻게 구분하는가? | [먼저 최댓값, 먼저 평균값](possibility.md#random-fuzzy) |
| [Denœux, BELIEF 2026 · Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3) | 곱 교집합의 높이는 한 쌍의 초점 요소가 표본으로 뽑힐 기회를 어떻게 바꾸는가? | [교집합의 높이 계산](possibility.md#random-fuzzy), 세 가지 표본 추출 방안은 원문 참고 |

## 제3부　충돌, 의존, 계산

| 문헌 | 정독 질문 | 직접 확인 |
| --- | --- | --- |
| [Zadeh · A Simple View of the Dempster-Shafer Theory, 재수록판](https://doi.org/10.1142/9789814261302_0033) | 왜 양쪽 모두 거의 지지하지 않는 후보가 모든 조건부 질량을 얻는가? | [만분의 일 양립항](combination.md) |
| [Yager 1987 · New Combination Rules](https://doi.org/10.1016/0020-0255%2887%2990007-7) | 충돌을 전체 집합에 넘길 때 틀의 크기는 답에 어떻게 영향을 주는가? | [세 번째 후보 도입](conflict.md) |
| [Dubois와 Prade 1988 · Representation and Combination of Uncertainty](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) | 양립하는 쌍은 교집합을, 충돌하는 쌍은 국소 합집합을 유지하게 하려면? | [충돌의 행선지 비교](conflict.md) |
| [Kennes와 Smets · Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122) | 이진 비트 하나를 따라 누적하면 왜 명시적 변환 행렬을 피할 수 있는가? | [곱셈과 반전](transforms.md) |
| [Smets 2002 · The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X) | 접속이 상위 집합 합을 곱하고 이접이 하위 집합 합을 곱하는 이유는? | [저자 원고 표 10의 두 행렬 일곱째 열 다시 계산](transforms.md#smets-table), 이어서 [행렬 대각화](../matrix.md) 참고 |
| [Jousselme, Grenier와 Bossé 2001 · A New Distance](https://doi.org/10.1016/S1566-2535%2801%2900026-4) | 서로 다른 초점 요소가 교차할 때 완전히 교차하지 않을 때보다 더 가깝게 하려면? | [교차비와 거리 비교](conflict.md#redistribution) |
| [Smarandache와 Dezert · Proportional Conflict Redistribution](https://arxiv.org/abs/cs/0408064) | 한 쌍의 충돌을 양쪽에 돌려주려면 계산에서 어떤 곱들을 남겨야 하는가? | [PCR5](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule) |
| [Martin과 Osswald · Generalization of the PCR Rule](https://arxiv.org/abs/0806.1797) | 다중 정보원 충돌에서 각 정보원은 얼마씩 차지하는가? | [여러 정보원을 한 번에 넣는 PCR6](conflict.md#redistribution) |
| [Liu 2006 · Analyzing the Degree of Conflict](https://doi.org/10.1016/j.artint.2006.05.002) | 공집합 질량만 보면 어떤 경우들이 혼동되는가? | [두 개의 동일한 보고](conflict.md) |
| [Smets 2007 · Analyzing the Combination of Conflicting Belief Functions](https://doi.org/10.1016/j.inffus.2006.04.003) | 충돌을 관찰한 뒤 어떤 모델링 가정을 다시 검토할 만한가? | [정보원 재검토](lab.md) |
| [Denœux 2008 · Non-distinct Bodies of Evidence](https://doi.org/10.1016/j.artint.2007.05.008) | 어떤 분해가 중복된 정보를 한 번만 작용하게 하는가? | [다인자 분해와 신중한 접속](decomposition.md) |
| [Cheng과 Deng · Fourier Transform of Basic Probability Assignment](https://doi.org/10.1016/j.ins.2025.122818) | 하나의 주파수점에는 몇 개의 원자 위상 기여가 들어가는가? | [복소 주파수점과 반전](spectral.md#fourier) |
| [Cheng과 Deng · Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30) | 비음의 질량에서 왜 음의 스펙트럼 값이 나올 수 있는가? | [네 줄 부호표 손으로 채우기](spectral.md) |
| [Landes와 Destercke 2025 · On the Value of Varied Evidence for Imprecise Probabilities](https://proceedings.mlr.press/v290/landes25a.html) | 가설에 대한 지지를 높이는 것과 확률 구간을 좁히는 것이 언제 다른 평가를 내리는가? | [독립 레이더와 전달 기록 비교](lab.md), 두 명제의 반례는 원문 참고 |
| [Pichon, Landes와 Destercke, BELIEF 2026 · The Variety of Evidence Thesis Holds in Evidence Theory](https://doi.org/10.1007/978-3-032-41960-6_33) | 증거 모델로 바꾸면 부분적으로 신뢰할 수 있는 정보원을 어떻게 표현하는가? 어느 가정이 결론을 바꾸는가? | 앞의 논문과 함께 읽고, 먼저 [신뢰성 할인](conflict.md)을 계산 |
| [Dezert와 Smarandache · An Introduction to DSmT](https://arxiv.org/abs/0903.0279) | 원 명제가 겹침을 허용하면 어떤 교집합이 여전히 비어 있지 않을 수 있고 어떤 것은 제약으로 배제되는가? | [래퍼 상태를 열거해 비교](conflict.md#overlap), 초멱집합 구성은 원문 참고 |
| [Shenoy와 Shafer · Axioms for Probability and Belief-Function Propagation, 선집판](https://doi.org/10.1007/978-3-540-44792-4_20) | 국소 계산은 어떤 분배 성질을 만족해야 하는가? | [변수 소거](networks.md) |
| [Sangalli, Krak과 de Campos 2025 · Conservative Inference in Credal Chains](https://proceedings.mlr.press/v290/sangalli25a.html) | Bel과 Pl을 전파해 얻은 보수 구간은 네트워크의 양립 확률을 직접 열거한 것보다 얼마나 넓은가? | [세 변수 사슬](networks.md), 신용 네트워크의 근사 알고리즘은 원문 참고 |

## 제4부　다속성 판단과 확장 표현 {#rule-papers}

| 문헌 | 정독 질문 | 직접 확인 |
| --- | --- | --- |
| [Yang 등 2006 · RIMER](https://doi.org/10.1109/TSMCA.2005.851270) | 규칙의 활성화 정도를 정하는 것과 그 후건을 정하는 것은 각각 무엇인가? | [믿음 규칙 기반의 정합, 활성화, 합성](reasoning.md#brb) |
| [Yang 등 2007 · Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606) | 훈련 표본에서 규칙 가중치, 속성 가중치, 후건 신뢰도를 어떻게 추정하는가? | [주문 점수에서 후건 역산](reasoning.md#training) |
| [Zhou 등 2010 · A Sequential Learning Algorithm for Online Constructing Belief-Rule-Based Systems](https://doi.org/10.1016/j.eswa.2009.07.067) | 새 표본이 들어올 때 규칙을 추가해야 하는가, 기존 규칙을 조정해야 하는가? | [같은 규칙을 거듭 추가할 때의 영향](reasoning.md#online) |
| [Chang 등 2013 · Structure Learning for Belief Rule Base Expert System](https://doi.org/10.1016/j.knosys.2012.10.016) | 어떤 전건과 규칙을 남겨야 하는가? | [속성 하나의 가중치를 0으로 조정](reasoning.md#activation), 구조 탐색은 원문 참고 |
| [Liu 등 2013 · A Novel Belief Rule Base Representation](https://doi.org/10.1016/j.knosys.2013.08.019) | 단일 규칙이 입력 자체의 불확실성을 어떻게 보존하게 하는가? | [전통 BRB와 EBRB의 전건](reasoning.md#extended) |
| [Yang과 Xu 2013 · Evidential Reasoning Rule for Evidence Combination](https://doi.org/10.1016/j.artint.2013.09.003) | 중요도와 신뢰성은 각각 어느 항에 들어가는가? | [두 정보원 특례 손계산](reasoning.md) |
| [Deng · Generalized Evidence Theory](https://doi.org/10.1007/s10489-015-0661-2) | 틀 밖에서도 답이 가능함을 어떻게 표현하는가? | [같은 표의 두 가지 내력](conflict.md#open-world), 일반화 조합은 원문 참고 |
| [Xiao · Generalization of Dempster–Shafer Theory](https://doi.org/10.1007/s10489-019-01617-y) | 복소 질량으로 바꾸면 진폭, 위상, 충돌을 어떻게 정의하는가? | [합과 절댓값의 순서 비교](conflict.md#complex), 복소 조합은 원문 참고 |
| [Deng · D Numbers Theory](https://arxiv.org/abs/1405.3175v1) | 지지가 8할만 배분되었을 때 정규화는 어떤 정보를 지우는가? | [식 (17)의 적분 표현 다시 계산](conflict.md#d-numbers) |
| [Deng 2022 · Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542) | 교집합이 보존하는 순서를 어느 쪽이 결정하는가? | [좌우 입력 바꾸기](graphset.md) |
| [Wang, Li와 Deng 2024 · A New Orthogonal Sum](https://doi.org/10.1016/j.fss.2024.109034) | 순서 충돌은 어떻게 여러 후보 결과를 만드는가? | [두 개의 역순 순위](ranking.md) |
| [Cheng 등 2026 · 순열의 인접 행렬 표현](https://doi.org/10.1016/j.cja.2026.104569) | 중복 점수에서 순위를 얻고 후보에 질량을 배분하려면? | [인접 부호화와 순위 매기기](ranking.md) |
| [Zhan, Li와 Deng 2024 · Random Graph Set, 프리프린트 v2](https://arxiv.org/abs/2402.13058v2) | 어떤 성질이 범용 패턴 연산에 속하고, 어떤 것이 선택한 그래프 연산자에 따라 달라지는가? | [직접 간선과 투영](graphset.md) 및 [관측되지 않은 간선](graphset.md#partial-graphs) |

## 제5부　정보량과 구조 세기

| 문헌 | 정독 질문 | 직접 확인 |
| --- | --- | --- |
| [Shannon 1948 · A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) | 확률변수의 값은 원자인가, 초점 요소인가, 내부 상태인가? | [두 표본 추출 문제 비교](information.md) |
| [Dubois와 Prade 1987 · Measures of Information](https://doi.org/10.1016/0165-0114%2887%2990088-1) | 평균 로그 기수는 왜 비특이성을 정량화할 수 있는가? | [가중 Hartley 척도](../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity) |
| [Deng 2016 · Deng Entropy](https://doi.org/10.1016/j.chaos.2016.07.014) | 크기가 2인 초점 요소가 왜 세 개의 비어 있지 않은 내부 상태에 대응하는가? | [두 원자의 최댓값 구하기](information.md) |
| [Chen과 Deng · Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975) | 순서 있는 사건을 세면 내부 상태는 어떻게 늘어나는가? | [순열 엔트로피](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) |
| [Deng과 Deng · Maximum Entropy of Random Permutation Set](https://doi.org/10.1007/s00500-022-07351-x) | 최적 분포에서 길이가 다른 사건이 왜 다른 질량을 받는가? | [프리프린트 식 (19)](https://arxiv.org/abs/2203.11941v1)와 [최대 엔트로피 분포](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution)를 대조하고, [순서 없애기](information.md#forget-order)를 시도해 본다 |
| [Zhan 등 2024 · Generalized Information Entropy and Generalized Information Dimension](https://doi.org/10.1016/j.chaos.2024.114976) | 내부 사건 생성 규칙을 바꾸면 어느 규모가 바뀌는가? | [상태 수와 엔트로피 상계 유도](information.md#maximum), 정보 차원은 원문 참고 |
| [Zhan, He와 Deng 2026 · Ternary Coding of Maximum Deng Entropy](https://doi.org/10.1016/j.fss.2026.109913) | 두 단계 부분집합 선택과 세 가지 부호화 상태는 어떻게 대응하는가? | [두 진리표](patterns.md#truth) |

## 제6부　최근접 이웃에서 신경망까지

| 문헌 | 정독 질문 | 직접 확인 |
| --- | --- | --- |
| [Denœux 1995 · A k-Nearest Neighbor Classification Rule](https://doi.org/10.1109/21.376493) | 레이블을 아는 이웃이 멀어질수록 질량의 어느 부분이 커지는가? | [질의점 이동](learning.md#knn) |
| [Denœux 2000 · A Neural Network Classifier](https://doi.org/10.1109/3468.833094) | 원형 위치, 신뢰도, 소속도는 각각 무엇을 제어하는가? | [원형 질량층](../../api/enn.md#dstz.enn.prototype_masses) |
| [Denœux와 Masson 2004 · EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) | 객체 간 거리만 있을 때 집합 분할을 어떻게 학습하는가? | 원문을 읽고 ECM의 입력 요구와 비교 |
| [Masson과 Denœux 2008 · ECM](https://doi.org/10.1016/j.patcog.2007.08.014) | 복합 클러스터와 이상치의 비용은 어떻게 경쟁하는가? | [중점 표본](learning.md) |
| [Sensoy 등 2018 · Evidential Deep Learning](https://arxiv.org/abs/1806.01768v3) | 같은 예측 평균이 서로 다른 총 농도에서 나올 수 있는가? | [분류 손실](deep.md) |
| [Amini 등 2020 · Deep Evidential Regression](https://arxiv.org/abs/1910.02600) | 예측 밀도가 두 분산을 유일하게 결정하는가? | [Student t 분포 고정](deep.md) |
| [Tong, Xu와 Denœux 2021 · An Evidential Classifier](https://arxiv.org/abs/2103.13549) | 신경 특징은 어떻게 원형층에 전달되고, 결정층은 무엇을 받는가? | [원형 출력의 차원](learning.md) |
| [Han 등 2021 · Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051) | 단일 클래스 질량과 전체 집합 질량의 비는 조합을 어떻게 단순화하는가? | [여섯 시점 훈련](../learning.md)과 [데이터 분할](../../development/validation.md) |
| [Denœux 2021 · NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) | 훈련 객체의 쌍별 관계에서 새 객체로의 사상을 어떻게 학습하는가? | 원문을 읽고 [클러스터링](learning.md)과 비교 |
| [Denœux 2022 · Regression Based on Random Fuzzy Numbers](https://doi.org/10.1007/978-3-031-17801-6_6) | 무작위 퍼지 수가 중심 위치와 퍼지성을 어떻게 함께 기술하는가? | 원문을 읽고 [정규 역감마 모델](deep.md)과 비교 |
| [Shen 등 2024 · Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160) | 데이터가 많아질 때 2차 불확실성으로 쓰는 양이 기대대로 변하는가? | [같은 평균, 다른 농도](deep.md) |
| [Juergens 등 2024 · Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html) | 서로 다른 2차 손실의 해가 유일하게 결정되는가? | 원문을 읽고 [예측 분산 분해](deep.md)와 비교 |
| [Zhou 등, BELIEF 2026 · Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9) | 분류 채널이 상호 배타적이면 네트워크는 겹칠 수 있는 초점 요소를 어떻게 출력하는가? | [삼분류의 복합 초점 요소](deep.md#power-set), Power-Set Network 훈련은 원문 참고 |

## 강의, 논문집, 소프트웨어 {#resources}

믿음 함수와 그 응용 학회(BFAS)는 그라나다에서 열린 BFTA 2025 학교의 11강 전체 강의 자료를 공개했다. 아래 강의에 맞춰 [프로그램](https://www.bfasociety.org/BFTA2025/index.html#programme)에서 PDF를 고른다. 표의 연습은 DSTZ를 사용하므로 먼저 한 번 해 보고, 이어서 강의 자료의 정의와 대조해 볼 수 있다.

| 더 파고들 질문 | 대응 강의 | 가져올 연습 |
| --- | --- | --- |
| 하나의 증거에서 여러 증거로 | 1강 기초, 2강 불일치, 3강 조합 | [같은 보고](conflict.md)의 거리는 왜 0이고 접속 충돌은 왜 0.5인가? |
| 열거를 피하려면 | 4강 그래프 모델, 10강 근사 | [세 변수 사슬](networks.md)에서 어느 단계를 정확히 소거할 수 있는가? [고충돌 표본 추출](sampling.md)은 왜 양립하는 쌍을 모두 놓칠 수 있는가? |
| 상한과 하한의 통계적 의미 | 5강 통계적 추론, 6강 부정확 확률 | [두 가지 조건화](conditioning.md)로 새 메시지가 표본 비율을 어떻게 바꾸는지 지적한다 |
| 기술 자체도 모호할 때 | 7강 무작위 집합과 무작위 퍼지 집합, 9강 일반화 증거 이론 | [최댓값과 평균값 바꾸기](possibility.md#random-fuzzy)를 하고, 잃어버린 결합 정보를 적는다 |
| 훈련과 행동 선택 | 8강 의사 결정, 11강 증거 기계 학습 | [분류 확률 고정](deep.md#view-conflict), 융합 규칙과 사람 검토 문턱값 바꾸기 |

**새 논문 따라가기.** [BFAS 역대 학회](https://www.bfasociety.org/#conferences)에서 논문집으로 들어간다. 난징 [BELIEF 2026 논문집](https://doi.org/10.1007/978-3-032-41960-6)은 논문 39편을 수록했다. 위 표의 세 편은 학회 회차로 표시했으며, 장은 2026년 10월에 올라왔고 권의 저작권 연도는 2027년이다. [부정확 확률 학회 ISIPTA 2025](https://proceedings.mlr.press/v290/)와 함께 읽을 때는 먼저 양쪽의 “정보원 독립”과 “신뢰성” 정의를 확인한다.

**같은 수를 두 번 계산하기.** [학회 소프트웨어 목록](https://www.bfasociety.org/#software)에는 TBM, iBelief, pyds, evclust 같은 도구가 실려 있다. [종합 실험](lab.md)의 원래 메시지 두 개를 가져와 먼저 DSTZ에서 공집합 질량 $K=0.18$을 얻고, 이어서 [pyds 소스](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py)에서 `conflict`를 찾는다. 이 함수는 충돌 가중치 $w=-\ln(1-K)$를 반환하며, 여기서는 약 0.19845이다. $1-\exp(-w)$로 공집합 질량을 복원할 수 있다. 직접 실험하려면 [학회 데이터셋](https://www.bfasociety.org/#datasets)에서 문제를 고르거나 [여섯 시점 실험](../learning.md)의 데이터 분할을 그대로 쓰면 된다.

## 한 편의 논문으로 튜토리얼 넓히기 {#extend}

새 논문을 읽을 때는 먼저 그 논문의 연구 질문을 기존의 [분기 실험](index.md#branches)과 맞춰 본다. 예를 들어 AB와 BA를 모두 집합으로 적으면 두 기록은 완전히 같아진다. 순서가 지지도를 어떻게 바꾸는지 연구하려면 이 기록 쌍에서 시작해 [구성원이 같을 때와 순서가 양립할 때의 지지도](ranking.md)를 각각 계산해 본다. 두 지지도의 차이가 순서에서 비롯된다면 실험에서 원래 순열을 보존해야 한다.

손으로 계산할 수 있는 입력에서 시작한다. 원문의 틀, 지표, 식의 위치, 버전, 그리고 확인하려는 출력을 밝힌다. 같은 입력으로 대조 방법을 내놓고, 조건을 하나 바꿔 두 방법이 서로 다른 답을 내게 한다. 예를 들어 상호 배타적인 원자가 두 개뿐일 때 국소 합집합이 마침 전체 집합이 될 수 있다. 세 번째 원자를 더하면 Yager와 Dubois–Prade의 차이를 검증하기 쉬워진다.

기존 구현은 [함수 사용법](../functions/index.md)을 따라 [API와 소스](../../api/index.md)까지 읽을 수 있다. 라이브러리 간 검증은 먼저 [입력과 정규화의 차이](../coverage.md)를 확인한다. 구현할 방법은 [논문 재현 입구](../paper.md)에서 원작과 기대 결과를 제시할 수 있으며, 후보 패치는 여전히 [원문 재확인과 수치 검증](../../development/paper.md)을 거쳐야 한다.

## 참고문헌 {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. A. P. Dempster (1968). [A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 30(2), 205–232.
3. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
4. Ronald Fagin, Joseph Y. Halpern (1990). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1119, 2013.
5. Peter Walley (1996). [Inferences from Multinomial Data: Learning About a Bag of Marbles](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 58(1), 3–34.
6. Ryan Martin, Chuanhai Liu (2012). [Inferential models: A framework for prior-free posterior probabilistic inference](https://arxiv.org/abs/1206.4091). *arXiv*, 1206.4091.
7. Ryan Martin (2025). [Decision-theoretic properties of possibilistic inferential models](https://proceedings.mlr.press/v290/martin25a.html). *Proceedings of Machine Learning Research*, 290, 183–195.
8. Fabio Cuzzolin (2021). [The geometry of belief functions](https://doi.org/10.1007/978-3-030-63153-6_7). *The Geometry of Uncertainty*, 323–349.
9. Philippe Smets (2005). [Belief functions on real numbers](https://doi.org/10.1016/j.ijar.2005.04.001). *International Journal of Approximate Reasoning*, 40(3), 181–223.
10. L. A. Zadeh (1978). [Fuzzy sets as a basis for a theory of possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5). *Fuzzy Sets and Systems*, 1(1), 3–28.
11. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
12. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
13. Barry R. Cobb, Prakash P. Shenoy (2006). [On the plausibility transformation method for translating belief function models to probability models](https://doi.org/10.1016/j.ijar.2005.06.008). *International Journal of Approximate Reasoning*, 41(3), 314–330.
14. Didier Dubois, Henri Prade, Philippe Smets (2008). [A definition of subjective possibility](https://doi.org/10.1016/j.ijar.2007.01.005). *International Journal of Approximate Reasoning*, 48(2), 352–364.
15. Audun Jøsang (2016). [Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1). *Springer*.
16. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
17. Thierry Denœux (2020). [Belief functions induced by random fuzzy sets: A general framework for representing uncertain and fuzzy evidence](https://arxiv.org/abs/2004.11638v2). *arXiv*, 2004.11638v2.
18. Thierry Denœux (2026). [Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3). *BELIEF 2026*, 21–28.
19. Lotfi A. Zadeh (1996). [A Simple View of the Dempster-Shafer Theory of Evidence and its Implication for the Rule of Combination](https://doi.org/10.1142/9789814261302_0033). *Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems*, 674–679.
20. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
21. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
22. Robert Kennes, Philippe Smets (1990). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1122, 2013.
23. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
24. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
25. Florentin Smarandache, Jean Dezert (2004). [Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064). *arXiv*, cs/0408064.
26. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
27. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
28. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
29. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
30. Ruolan Cheng, Yong Deng (2026). [Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818). *Information Sciences*, 728, 122818.
31. Ruolan Cheng, Yong Deng (2026). [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30). *BELIEF 2026*, 291–299.
32. Jürgen Landes, Sébastien Destercke (2025). [On the value of varied evidence for imprecise probabilities](https://proceedings.mlr.press/v290/landes25a.html). *Proceedings of Machine Learning Research*, 290, 169–182.
33. Frédéric Pichon, Jürgen Landes, Sébastien Destercke (2026). [The Variety of Evidence Thesis Holds in Evidence Theory](https://doi.org/10.1007/978-3-032-41960-6_33). *BELIEF 2026*, 319–327.
34. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
35. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
36. Marco Sangalli, Thomas Krak, Cassio de Campos (2025). [Towards conservative inference in credal networks using belief functions: the case of credal chains](https://proceedings.mlr.press/v290/sangalli25a.html). *Proceedings of Machine Learning Research*, 290, 231–241.
37. Jian-Bo Yang et al. (2006). [Belief rule-base inference methodology using the evidential reasoning approach—RIMER](https://doi.org/10.1109/TSMCA.2005.851270). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 36(2), 266–285.
38. Jian-Bo Yang et al. (2007). [Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 37(4), 569–585.
39. Zhi-Jie Zhou et al. (2010). [A sequential learning algorithm for online constructing belief-rule-based systems](https://doi.org/10.1016/j.eswa.2009.07.067). *Expert Systems with Applications*, 37(2), 1790–1799.
40. Leilei Chang et al. (2013). [Structure learning for belief rule base expert system: A comparative study](https://doi.org/10.1016/j.knosys.2012.10.016). *Knowledge-Based Systems*, 39, 159–172.
41. Jun Liu et al. (2013). [A novel belief rule base representation, generation and its inference methodology](https://doi.org/10.1016/j.knosys.2013.08.019). *Knowledge-Based Systems*, 53, 129–141.
42. Jian-Bo Yang, Dong-Ling Xu (2013). [Evidential reasoning rule for evidence combination](https://doi.org/10.1016/j.artint.2013.09.003). *Artificial Intelligence*, 205, 1–29.
43. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
44. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
45. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).
46. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
47. Ruolan Cheng et al. (2026). [Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569). *Chinese Journal of Aeronautics*, 104569.
48. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.
49. C. E. Shannon (1948). [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal*, 27(3), 379–423.
50. Didier Dubois, Henri Prade (1987). [Properties of measures of information in evidence and possibility theories](https://doi.org/10.1016/0165-0114%2887%2990088-1). *Fuzzy Sets and Systems*, 24(2), 161–182.
51. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
52. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
53. Jixiang Deng, Yong Deng (2022). [Maximum entropy of random permutation set](https://doi.org/10.1007/s00500-022-07351-x). *Soft Computing*, 26(21), 11265–11275. [arXiv:2203.11941v1](https://arxiv.org/abs/2203.11941v1).
54. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
55. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
56. T. Denœux (1995). [A k-nearest neighbor classification rule based on Dempster-Shafer theory](https://doi.org/10.1109/21.376493). *IEEE Transactions on Systems, Man, and Cybernetics*, 25(5), 804–813.
57. T. Denœux (2000). [A neural network classifier based on Dempster-Shafer theory](https://doi.org/10.1109/3468.833094). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 30(2), 131–150.
58. T. Denœux, M.-H. Masson (2004). [EVCLUS: Evidential Clustering of Proximity Data](https://doi.org/10.1109/TSMCB.2002.806496). *IEEE Transactions on Systems, Man and Cybernetics, Part B (Cybernetics)*, 34(1), 95–109.
59. Marie-Hélène Masson, T. Denœux (2008). [ECM: An evidential version of the fuzzy c-means algorithm](https://doi.org/10.1016/j.patcog.2007.08.014). *Pattern Recognition*, 41(4), 1384–1397.
60. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
61. Alexander Amini et al. (2020). [Deep Evidential Regression](https://arxiv.org/abs/1910.02600v2). *arXiv*, 1910.02600v2.
62. Zheng Tong, Philippe Xu, Thierry Denœux (2021). [An evidential classifier based on Dempster-Shafer theory and deep learning](https://arxiv.org/abs/2103.13549). *arXiv*, 2103.13549.
63. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
64. Thierry Denœux (2021). [NN-EVCLUS: Neural network-based evidential clustering](https://doi.org/10.1016/j.ins.2021.05.011). *Information Sciences*, 572, 297–330.
65. Thierry Denœux (2022). [An Evidential Neural Network Model for Regression Based on Random Fuzzy Numbers](https://doi.org/10.1007/978-3-031-17801-6_6). *BELIEF 2022*, 57–66.
66. Maohao Shen et al. (2024). [Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160). *arXiv*, 2402.06160.
67. Mira Juergens et al. (2024). [Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html). *Proceedings of Machine Learning Research*, 235, 22624–22642.
68. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
69. Thierry Denœux, Anne-Laure Jousselme, Zhi-Gang Su (eds.) (2027). [Belief Functions: Theory and Applications](https://doi.org/10.1007/978-3-032-41960-6). *BELIEF 2026*, Springer.
70. ISIPTA (2025). [Proceedings of the Fourteenth International Symposium on Imprecise Probabilities: Theories and Applications](https://proceedings.mlr.press/v290/). *Proceedings of Machine Learning Research*, 290.
71. Deng, Y. (2014). [D numbers theory: a generalization of Dempster-Shafer evidence theory](https://arxiv.org/abs/1405.3175v1). *arXiv*, 1405.3175v1.

[학습 경로](index.md) · [연구 흐름](traditions.md) · [고전 선집 장별 안내](classics.md)
