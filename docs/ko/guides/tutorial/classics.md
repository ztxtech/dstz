# 고전 선집 장별 안내

2008년 Springer가 출간한 *Classic Works of the Dempster-Shafer Theory of Belief Functions*에는 서론 1편과 선정 논문 29편이 실려 있습니다. 출판사 서지에는 편집자를 Roland R. Yager와 Liping Liu로 적었지만, 1, 11, 24장의 저자란에는 Ronald R. Yager라는 서명을 사용합니다. 개인의 논문을 찾을 때는 장에 실린 서명을 사용할 수 있습니다. [출판사 목록](https://link.springer.com/book/10.1007/978-3-540-44792-4) · [서론 서명](https://doi.org/10.1007/978-3-540-44792-4_1)

처음 읽을 때는 3, 5, 14, 25, 28, 29장 순서로 공부할 수 있습니다. [기상 관측소 기록](bounds.md)을 예로 들면, 장을 읽을 때마다 그 장에서 다루는 대상, 도입하는 가정, 계산하는 결과를 적어 두세요. 예를 들어 기록의 40%는 비와 맑음을 구분하지 못합니다. 표현을 공부할 때는 이 질량이 어느 집합에 속하는지 설명해야 합니다. 결정을 공부할 때 비로소 그것을 행동의 기대 손실 계산에 어떻게 쓰는지 설명하면 됩니다. 마지막으로 1장을 읽으며 이런 질문들의 역사적 연결을 정리하세요.

아래 표는 선집의 장 번호와 책 안의 페이지 순서를 따릅니다. 링크는 각 장을 가리키며, 짧은 제목은 읽을 때의 관점을 제시합니다. 원 논문과 후속 연구를 찾으려면 [주제별 서지](papers.md)를 보세요. 연습의 예는 이 튜토리얼을 위해 따로 설계했습니다. 믿음 함수의 분해를 공부할 때는 먼저 15장의 [내부 충돌 연습](decomposition.md#internal)으로 충돌 질량과 충돌 가중치를 구분한 다음, [정준 분해](decomposition.md)로 돌아가 정규화 전후의 인자를 확인하세요.

## 확률, 무작위 집합, 믿음 함수

| 장 및 페이지 | 저자 및 짧은 제목 | 읽을 때 던질 질문 | 대응 연습 |
| --- | --- | --- | --- |
| [1 · 1–34](https://doi.org/10.1007/978-3-540-44792-4_1) | Liu, Yager — 서론 | 편집자들은 왜 통계적 추론, 인공지능, 의사결정을 한 책에 함께 담았을까요? | [두 개의 같은 점확률](index.md) |
| [2 · 35–56](https://doi.org/10.1007/978-3-540-44792-4_2) | Dempster — 표본에서 사후 추론으로 | 표본은 어떤 제약을 제공하며, 어떤 선택을 추론자에게 남길까요? | [관측에서 모수 역추론](inference.md) |
| [3 · 57–72](https://doi.org/10.1007/978-3-540-44792-4_3) | Dempster — 다가 사상 | 원래 확률 공간의 어떤 두 사건이 각각 하한과 상한을 유도할까요? | [세 종류의 기록](bounds.md) |
| [4 · 73–104](https://doi.org/10.1007/978-3-540-44792-4_4) | Dempster — 베이즈 추론의 일반화 | 모든 질량이 단일점에 있을 때 왜 가법 확률을 되찾을 수 있을까요? | [사전분포와 두 번의 관측](inference.md) |
| [5 · 105–116](https://doi.org/10.1007/978-3-540-44792-4_5) | Nguyen — 무작위 집합 | 무작위인 것은 집합일까요, 아니면 집합 안의 한 점일까요? | [양립 가능 확률](bounds.md) |
| [6 · 117–182](https://doi.org/10.1007/978-3-540-44792-4_6) | Shafer — Bernoulli와 Lambert | 초기의 지지도 문제는 왜 가법성에 이르렀을까요? | [이접 결합을 아는 것과 각각 아는 것](hints.md#knowledge) |
| [7 · 183–196](https://doi.org/10.1007/978-3-540-44792-4_7) | Shafer — 확률 할당 | 사건에 대한 지지는 어떻게 그 증거까지 거슬러 올라갈까요? | [질량과 믿음](transforms.md) |
| [8 · 197–216](https://doi.org/10.1007/978-3-540-44792-4_8) | Barnett — 계산 방법 | 증거에 어떤 구조가 있어야 열거할 집합을 줄일 수 있을까요? | [조상 사슬 위의 누적](hierarchy.md) |
| [9 · 217–264](https://doi.org/10.1007/978-3-540-44792-4_9) | Shafer — 확률 구성 | 같은 정보에 대해 서로 다른 확률 모형을 구성하려면 각각 어떤 판단이 필요할까요? | [같은 우도에서의 세 가지 구성](inference.md#coupling) |
| [10 · 265–290](https://doi.org/10.1007/978-3-540-44792-4_10) | Shafer — 모수 모형 | 관측 모형을 알 때 모수에 대한 지지를 어떻게 나타낼까요? | [기계의 모수 모형](inference.md) |

**소그룹 토론.** 장비 번호가 붙은 관측 기록을 질량 표로 정리하세요. 원시 기록과 질량 표에서 각각 Bel과 Pl을 계산해 두 결과를 대조하세요. 두 관측이 같은 장비에서 왔다면 통합한 뒤 어떤 필드로 출처를 식별할 수 있을까요? 융합 전에 어떤 정보를 보존해야 하는지 설명하세요.

## 계산, 충돌, 지식 표현

| 장 및 페이지 | 저자 및 짧은 제목 | 읽을 때 던질 질문 | 대응 연습 |
| --- | --- | --- | --- |
| [11 · 291–310](https://doi.org/10.1007/978-3-540-44792-4_11) | Yager — 엔트로피와 특이성 | 지지가 하나의 큰 집합에 집중되어 있을 때 어떤 불확실성이 남을까요? | [두 가지 엔트로피 순서](information.md) |
| [12 · 311–344](https://doi.org/10.1007/978-3-540-44792-4_12) | Gordon, Shortliffe — 계층적 가설 공간 | 나무의 노드만 인정하면 교집합도 여전히 나무 위에 있을까요? | [교집합에 대해 닫힌 가설 나무](hierarchy.md) |
| [13 · 345–374](https://doi.org/10.1007/978-3-540-44792-4_13) | Shafer, Tversky — 판단의 언어와 설계 | 전문가에게 묻는 방식을 바꾸면 같은 세밀도의 답을 얻을 수 있을까요? | [한 지점만 적을 수 있는 설문](hints.md#knowledge) |
| [14 · 375–410](https://doi.org/10.1007/978-3-540-44792-4_14) | Dubois, Prade — 집합론적 관점 | 어떤 집합 관계가 있어야 단일점 윤곽만으로 결합 사건을 기술할 수 있을까요? | [세 개의 같은 윤곽](possibility.md) |
| [15 · 411–418](https://doi.org/10.1007/978-3-540-44792-4_15) | N. L. Zhang — 증거 가중치와 내부 충돌 | 하나의 지지 함수 안의 충돌과 두 정보원 사이의 불일치를 어떻게 구분할까요? | [두 단순 지지에서 내부 충돌 가중치 계산](decomposition.md#internal) |
| [16 · 419–434](https://doi.org/10.1007/978-3-540-44792-4_16) | Lowrance, Garvey, Strat — 추론 시스템 | 정보원, 가설, 관계를 나누어 기록하면 어떤 오류를 더 쉽게 찾을 수 있을까요? | [인수증 추적](hints.md#audit) |
| [17 · 435–448](https://doi.org/10.1007/978-3-540-44792-4_17) | Ruspini — 인식 논리 | “A 또는 B를 안다”와 “A를 알거나 B를 안다”는 어떻게 다를까요? | [지식 연산자의 작용 범위](hints.md#knowledge) |
| [18 · 449–476](https://doi.org/10.1007/978-3-540-44792-4_18) | Shafer, Logan — 계층 증거의 결합 | 나무 제약은 보존해야 할 중간 결과를 어떻게 줄일까요? | [나무 위의 정확한 접속 결합과 영역을 넘는 반례](hierarchy.md) |
| [19 · 477–498](https://doi.org/10.1007/978-3-540-44792-4_19) | Chateauneuf, Jaffray — Möbius 역변환 | 단조 하한 표는 어떤 조건에서 비음수 질량으로 역변환될 수 있을까요? | [음수 질량 반례](transforms.md) |
| [20 · 499–528](https://doi.org/10.1007/978-3-540-44792-4_20) | Shenoy, Shafer — 전파 공리 | 어떤 대수적 조건이 먼저 국소 소거하고 마지막에 사영하는 것과 동치가 될까요? | [세 변수 추론](networks.md) |

**소그룹 토론.** 12장과 18장의 “가설에 계층이 있다”는 경우와 20장의 “국소 인자가 변수를 공유한다”는 경우를 각각 작은 예로 그려 보세요. 그런 다음 [무작위 그래프 집합](graphset.md)과 비교하세요. 그래프의 노드는 가설, 변수, 아니면 관측 대상을 나타낼까요?

## 확장, 의사결정, 데이터 학습

| 장 및 페이지 | 저자 및 짧은 제목 | 읽을 때 던질 질문 | 대응 연습 |
| --- | --- | --- | --- |
| [21 · 529–554](https://doi.org/10.1007/978-3-540-44792-4_21) | Yen — 퍼지 초점 요소 | “온도가 높다”의 소속도와 관측원의 질량은 각각 무엇을 설명할까요? | [퍼지와 무작위](possibility.md#random-fuzzy) |
| [22 · 555–576](https://doi.org/10.1007/978-3-540-44792-4_22) | Jaffray — 베이즈 갱신 | 양립 가능 확률을 하나씩 갱신하면 어떤 범위가 나올까요? | [배송된 표본 선별](conditioning.md) |
| [23 · 577–618](https://doi.org/10.1007/978-3-540-44792-4_23) | Srivastava, Shafer — 감사 위험 | 두 보고서가 상류 기록 하나를 공유한다면 어디에 표시해야 할까요? | [두 증빙의 위험 계산](hints.md#audit) |
| [24 · 619–632](https://doi.org/10.1007/978-3-540-44792-4_24) | Yager — 불확실성 아래의 의사결정 | 최악의 경우에 대한 의사결정자의 태도는 선택을 어떻게 바꿀까요? | [우산 비용](decisions.md) |
| [25 · 633–664](https://doi.org/10.1007/978-3-540-44792-4_25) | Smets — 이접 결합과 일반화 베이즈 | 각 가설 아래의 관측 확률이 주어질 때 공집합 항은 어떤 사건에서 나올까요? | [이접 결합과 접속 결합](combination.md#_1) · [선택과 탈락](possibility.md#_2) |
| [26 · 665–681](https://doi.org/10.1007/978-3-540-44792-4_26) | Kohlas, Monney — 힌트 모델 | 확률이 붙은 가상 세계는 가능한 답을 어떻게 제한할까요? | [장비 상태와 양립 가능한 답](hints.md) |
| [27 · 683–692](https://doi.org/10.1007/978-3-540-44792-4_27) | Rogova — 여러 네트워크 분류기 | 어느 단계에서 네트워크 출력을 결합 가능한 증거로 해석할까요? | [문자 인식기 조합과 현대 다중 뷰 방법의 대조](deep.md#classifiers) |
| [28 · 693–736](https://doi.org/10.1007/978-3-540-44792-4_28) | Smets, Kennes — 전이 가능 믿음 모델 | 어느 층에서 공집합을 보존하고, 어느 층부터 행동에 값을 매길까요? | [BetP](decisions.md) |
| [29 · 737–760](https://doi.org/10.1007/978-3-540-44792-4_29) | Denœux — 최근접 이웃 분류 | 이웃과 분류 대상 표본 사이의 거리는 질량의 어느 부분을 바꿀까요? | [질의점으로 이웃 선택](learning.md#knn) |
| [30 · 761–786](https://doi.org/10.1007/978-3-540-44792-4_30) | Dempster — 논리주의 통계 추론 | 2장으로 돌아가면 표본, 미지량, 논리 제약은 각각 어떤 역할을 할까요? | [표본, 보조 난수, 논리 제약](inference.md) |

**시대를 넘어 비교하기.** 27장과 29장을 읽은 뒤 [프로토타입 네트워크](learning.md)와 [Dirichlet 분류](deep.md)를 학습 신호, 출력 형태, 질량을 할당하는 대상, 결합하는 가정 측면에서 비교하세요. 분류 성능을 비교하려면 같은 데이터 분할, 클래스 정의, 평가 지표를 사용하세요. 각 방법의 고유한 출력 표현을 유지하고, 그로부터 클래스 예측을 얻는 방법을 설명하세요.

## 관련 자료 {#resources}

[학회 공개 강의](papers.md#resources)에는 각 강의의 주제와 함께 실습이 있습니다. 20장의 전파 공리를 읽을 때는 먼저 4강의 그래프 모형으로 세 변수 사슬을 그린 다음, 책으로 돌아가 소거가 의존하는 조건을 찾아보세요.

## 참고문헌 (References) {#references}

1. Roland R. Yager, Liping Liu (eds.) (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4). *Springer*.
2. Liping Liu, Ronald R. Yager (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions: An Introduction](https://doi.org/10.1007/978-3-540-44792-4_1). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 1–34.
3. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
4. Arthur P. Dempster (2008). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1007/978-3-540-44792-4_3). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 57–72.
5. Arthur P. Dempster (2008). [A Generalization of Bayesian Inference](https://doi.org/10.1007/978-3-540-44792-4_4). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 73–104.
6. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.
7. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
8. Glenn Shafer (2008). [Allocations of Probability](https://doi.org/10.1007/978-3-540-44792-4_7). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 183–196.
9. Jeffrey A. Barnett (2008). [Computational Methods for A Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_8). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 197–216.
10. Glenn Shafer (2008). [Constructive Probability](https://doi.org/10.1007/978-3-540-44792-4_9). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 217–264.
11. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
12. Ronald R. Yager (2008). [Entropy and Specificity in a Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_11). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 291–310.
13. Jean Gordon, Edward H. Shortliffe (2008). [A Method for Managing Evidential Reasoning in a Hierarchical Hypothesis Space](https://doi.org/10.1007/978-3-540-44792-4_12). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 311–344.
14. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
15. Didier Dubois, Henri Prade (2008). [A Set-Theoretic View of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_14). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 375–410.
16. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
17. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
18. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
19. Glenn Shafer, Roger Logan (2008). [Implementing Dempster’s Rule for Hierarchical Evidence](https://doi.org/10.1007/978-3-540-44792-4_18). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 449–476.
20. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
21. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
22. John Yen (2008). [Generalizing the Dempster–Shafer Theory to Fuzzy Sets](https://doi.org/10.1007/978-3-540-44792-4_21). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 529–554.
23. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.
24. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.
25. Ronald R. Yager (2008). [Decision Making Under Dempster–Shafer Uncertainties](https://doi.org/10.1007/978-3-540-44792-4_24). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 619–632.
26. Philippe Smets (2008). [Belief Functions: The Disjunctive Rule of Combination and the Generalized Bayesian Theorem](https://doi.org/10.1007/978-3-540-44792-4_25). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 633–664.
27. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
28. Galina Rogova (2008). [Combining the Results of Several Neural Network Classifiers](https://doi.org/10.1007/978-3-540-44792-4_27). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 683–692.
29. Philippe Smets, Robert Kennes (2008). [The Transferable Belief Model](https://doi.org/10.1007/978-3-540-44792-4_28). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 693–736.
30. Thierry Denœux (2008). [A k-Nearest Neighbor Classification Rule Based on Dempster-Shafer Theory](https://doi.org/10.1007/978-3-540-44792-4_29). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 737–760.
31. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.

[주제별 서지](papers.md) · [연구 계보](traditions.md) · [학습 경로](index.md)
