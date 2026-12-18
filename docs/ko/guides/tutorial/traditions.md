# 연구의 계보　같은 증거를 어떻게 읽을까

100개의 분류 기록이 있다. 40개는 역 A(甲)를 가리키고, 10개는 역 B(乙)를 가리키며, 나머지 50개는 소포가 두 역 중 하나에 있다는 것만 확인해 준다. 코드와 수식에서는 甲, 乙, 丙을 그대로 쓴다. 같은 기록 묶음으로 역 A가 실제로 받은 비율, 증거 지지의 정도, 결정 확률을 각각 연구할 수 있다.

- 모든 기록의 후보 집합이 참값을 포함하면, A가 실제로 받는 비율은 40%와 90% 사이이다.
- 기존 기록이 A에 주는 직접 지지는 0.4이고, 다른 0.5는 당분간 두 역에 유보되어 있다.
- 어떤 소포가 역 A에 있다는 내기에 가격을 붙여야 한다면, 균등 분할 규칙으로 0.65를 얻는다.

[![Depot A receives between 40 and 90 parcels out of 100. An equal split gives 65.](../../assets/parcels.png){ .lesson-figure }](../../assets/parcels.png)

행선지가 정해지지 않은 50개 소포가 모두 역 B로 가면 A는 40개를 받는다. 모두 역 A로 가면 A는 90개를 받는다. 결정 확률 $0.65=0.4+0.5/2$는 균등 분할 관례를 도입한다. 아래 연구를 읽을 때 이 구분을 통해 각 방법의 질량이 어디서 오는지, 어떻게 갱신하는지, 최종적으로 어떤 질문에 답하는지 알아볼 수 있다.

## 통계적 추론에서 증거 지지로

**Dempster와 무작위 집합.** 1967년의 다값 사상은 한 확률 공간을 다른 질문의 후보 답과 연결한다. 고른 사건에 대해 모든 후보가 그 안에 속할 확률이 하계를 주고, 적어도 하나의 후보가 속할 확률이 상계를 준다. Nguyen은 이 구성을 무작위 집합의 관점에서 논했다. Kohlas와 Monney의 힌트 모델은 확률을 가진 가설이 적합 관계를 통해 답을 제한하게 한다. 분류 예에서 이 모든 독법은 50개의 모호한 기록이 어떻게 형성되었는지 설명해야 한다. [Dempster 원문](https://doi.org/10.1214/aoms/1177698950) · [Nguyen](https://doi.org/10.1007/978-3-540-44792-4_5) · [Kohlas와 Monney](https://doi.org/10.1007/978-3-540-44792-4_26)

**Shafer와 믿음 함수.** 1976년의 단행본은 증거 지지, 단순 지지 함수, 가중치, 식별 틀과 그 상호 관계를 체계적으로 논한다. 경험 빈도는 질량의 한 가지 출처일 뿐이다. 전문가는 유한한 지지를 줄 수도 있다. 예를 들어 한 단서로 甲에 0.8을 주고 나머지를 전체 집합에 남긴다. 이 0.8로 다음 소포 묶음의 비율을 예측할 수 있는지는 전문가가 그 판단을 어떻게 얻고 보정했는지에 달려 있다. [Shafer 단행본](https://doi.org/10.1515/9780691214696) · [Shafer와 Tversky의 판단 설계](https://doi.org/10.1007/978-3-540-44792-4_13)

**부정확 확률과 통계적 보정.** 양립하는 가법 확률의 집합을 고정하면, 어떤 사건이든 이 분포 집합 위에서 최솟값과 최댓값을 살펴볼 수 있다. 유한 틀에서 믿음 함수는 특별한 부류의 하확률을 준다. Walley는 다항 계수 아래에서의 예측 범위를 연구했다. Fagin과 Halpern은 확률 집합을 각각 조건화하면 무엇이 얻어지는지 물었다. Martin과 Liu의 추론 모델은 예측 무작위 집합을 도입하고, 반복 표본추출 아래에서 거짓 주장이 지나치게 강한 지지를 받는 빈도를 통제할 수 있는지 묻는다. 세 연구는 각각 모델링, 갱신, 보정 문제를 제시한다. [계수 예측](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) · [조건부 믿음](https://arxiv.org/abs/1304.1119) · [추론 모델](https://arxiv.org/abs/1206.4091)

**읽은 뒤 직접 해보기.** [조건화 실험](conditioning.md)에서 새 메시지가 기존 소포를 걸러내는지, 아니면 각 기록의 양립 집합을 좁히는지 명시적으로 적어 보라. 두 답을 계산한 뒤 원문에서 조건 사건이 어느 공간에 작용하는지 다시 보라.

## Smets의 질문　확률은 언제 필요한가

Philippe Smets와 Robert Kennes는 전이 가능 믿음 모델에서 미결 지지를 믿음 층에 보존하고, 행동이 필요할 때에야 피그니스틱 확률로 바꾸는 방법을 논한다. 공집합에 질량을 허용하면 서로 모순되는 메시지를 이후 계산에 기록으로 남길 수 있다. 이 충돌을 해석할 때는 틀이 후보를 빠뜨리지 않았는지, 출처가 신뢰할 만한지, 관측 대상이 같은지도 함께 조사해야 한다. 공집합 질량의 값만으로는 어느 원인인지 판단할 수 없다. [TBM 원문](https://doi.org/10.1016/0004-3702%2894%2990026-4) · [Smets의 충돌 분석](https://doi.org/10.1016/j.inffus.2006.04.003)

왜 결정 단계까지 미결 질량을 남겨 두는가? 역 A에 사물함이 두 개, 역 B에 하나가 있다고 하자. 역 단위로 균등 분할하면 A는 미결 질량의 절반을 얻어 총확률이 0.65가 된다. 먼저 역을 사물함으로 세분화한 뒤 사물함 단위로 균등 분할하면 A는 미결 질량의 3분의 2를 얻어 총확률이 $0.4+0.5\times2/3\approx0.7333$이 된다. 두 계산은 균등 분할의 단위가 다르다. 결정 단계에서 Jaffray, Yager 등의 연구는 집합 전체 안에서 일어날 수 있는 좋은 결과와 나쁜 결과를 효용 평가에 어떻게 끌어들일지도 묻는다. 실제 손실을 염두에 두고 이 규칙들을 읽으면, 언제 점확률이 필요하고 언제 여러 행동을 남기는 편이 적절한지 보인다. [결정 리뷰](https://arxiv.org/abs/1808.05322) · [우산 실험](decisions.md)

**결합 연산을 어떻게 단순화할까?** Smets는 하나의 증거가 주어졌을 때의 결합 연산을 행렬로 쓴다. 접속 결합은 공통도 함수 좌표로, 이접 결합은 누적 부분집합 질량 좌표로 옮겨 가며 두 행렬은 각각 대각 행렬이 된다. 먼저 표 10의 결합 행렬 마지막 열에서 첫 번째 증거를 읽고, 다음으로 두 행렬의 일곱 번째 열을 손으로 계산하라. 같은 집합에 해당하는 대각 원소가 한쪽에서는 0.15, 다른 쪽에서는 0.70인 까닭은 무엇인가? [Smets 2002](https://doi.org/10.1016/S0888-613X%2802%2900066-X) · [표 10 다시 계산하기](transforms.md#smets-table)

**하나의 증거는 무엇으로 분해되는가?** [정준 분해 실험](decomposition.md)에서는 먼저 두 단순 지지 표를 하나로 결합하고, 다음으로 정규화 전후의 두 표를 각각 분해한다. 두 단점 인자는 그대로 남지만 공집합 인자는 달라진다. 이 실험을 [제15장의 내부 충돌](https://doi.org/10.1007/978-3-540-44792-4_15) 및 [신중한 접속 결합](https://doi.org/10.1016/j.artint.2007.05.008)과 함께 읽으며 두 곳의 가중치가 각각 무엇을 서술하는지 주의하라.

## 프랑스 연구의 몇 갈래

**가능성에서 퍼지 집합으로.** Zadeh는 퍼지 집합을 바탕으로 가능성 이론을 제안했다. Dubois와 Prade는 집합 관계, 가능성, 믿음 함수를 연결하고 정보량과 결합을 논했다. 유한하며 서로 포함 관계를 이루는 초점 요소들은 단점 윤곽으로 완전히 서술된다. 증거 내용 자체가 "높다", "가깝다" 같은 퍼지 개념이라면, Yen과 뒤의 Denœux는 문제를 퍼지 초점 요소와 무작위 퍼지 집합으로 밀고 나갔다. 어떤 측정값이 "높다"에 속하는 정도는 개념의 경계를 서술하고, 어느 측정값이 뽑히는지의 확률은 무작위성을 서술한다. 둘은 동시에 나타날 수 있다. [가능성 이론](https://doi.org/10.1016/0165-0114%2878%2990029-5) · [Yen](https://doi.org/10.1007/978-3-540-44792-4_21) · [Denœux](https://arxiv.org/abs/2004.11638)

**센서 충돌에서 출처 의존으로.** 같은 틀 안에서 서로 배타적인 두 답의 교집합은 공집합이다. Yager는 충돌을 전체 집합으로 옮기고, Dubois와 Prade는 혼합 규칙에서 국소 합집합을 남긴다. Smarandache, Dezert, 그리고 Martin, Osswald 등은 충돌의 비례 재분배를 논한다. 같은 이미지가 두 분류기에 들어가는 경우 문제는 증거의 재사용에 있을 수도 있다. Denœux는 독립적이지 않은 출처에서 출발해 신중한 접속 결합을 연구했다. 먼저 정보 출처를 확인한 뒤 충돌의 행선지를 골라야 한다. [비례 재분배](https://arxiv.org/abs/0806.1797) · [출처 중첩](https://doi.org/10.1016/j.artint.2007.05.008) · [비교 실험](conflict.md)

**거리에서 학습으로.** Compiègne의 관련 연구에서 Denœux는 이웃을 증거 출처로 해석하고, 나아가 원형으로 신경망을 구성했다. Masson과 Denœux의 ECM은 클러스터의 부분집합을 경쟁시킨다. NN-EVCLUS는 객체 특징에서 질량 할당으로의 사상을 학습하며, 객체 사이의 비유사도와 출력 질량 사이의 충돌을 비교한다. 재현할 때는 먼저 지도 신호가 레이블, 클러스터 중심, 아니면 객체 사이의 쌍 관계에서 오는지 물어야 한다. [최근접 이웃](https://doi.org/10.1109/21.376493) · [ECM](https://doi.org/10.1016/j.patcog.2007.08.014) · [NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) · [같은 중점의 두 해석](learning.md)

## 중국 학자와 협력 팀이 제기한 질문

| 연구 질문 | 서로 견주어 읽을 수 있는 연구 | 무엇으로 구별하는가 |
| --- | --- | --- |
| 속성마다 다른 가중치를 줄 수 있는가? | Jian-Bo Yang, Dong-Ling Xu의 ER 규칙, Yang, Jun Liu 등의 RIMER | ER은 가중치와 신뢰성을 동시에 다루고, RIMER는 입력을 믿음 분포를 가진 규칙 후건에 추가로 맞춰야 한다. [다속성 실험](reasoning.md) |
| 두 증거가 정말 상반된 의견인가? | Weiru Liu의 충돌 분석과 Smets의 충돌 진단 | 질량이 여러 초점 요소에 퍼진 같은 표를 자신과 결합해도 공집합에 양의 질량이 생길 수 있다. 결정 분포를 비교하거나 출처를 검사하면 서로 다른 원인을 구별할 수 있다. [Liu 2006](https://doi.org/10.1016/j.artint.2006.05.002) |
| 공집합이나 질량의 의미를 어떻게 바꿀 수 있는가? | Yong Deng의 일반화 증거 이론, Fuyuan Xiao의 복소 질량 | 전자는 틀이 완전하다는 가정을 완화하고, 후자는 수치 영역을 바꾼다. 읽을 때 정규화, 충돌, 결정 정의를 각각 확인하라. [일반화 증거](https://doi.org/10.1007/s10489-015-0661-2) · [복소 증거](https://doi.org/10.1007/s10489-019-01617-y) |
| 초점 요소 내부의 선택을 어떻게 측정하는가? | Deng 엔트로피, Chen과 Deng의 순열 집합 엔트로피, Zhan 등의 일반화 정보 엔트로피와 정보 차원 | 질량 분포를 고정하고, 하나의 초점 요소가 나타내는 내부 상태 수만 바꾼 뒤 최댓값을 유도한다. [정보량 실험](information.md) |
| 순서와 연결 관계가 중요하다면? | Deng의 무작위 순열 집합, Wang 등의 직교합, Zhan, Li, Deng의 무작위 그래프 집합 | 같은 세 노드에서 먼저 순서를 맞바꾸고, 다음으로 한 변을 바꾼다. 두 기록이 언제 같은 초점 요소로 합쳐져야 하는지 검증한다. [그래프 집합 실험](graphset.md) |
| 다중 모델·다중 뷰 출력은 어떻게 하나의 계산에 들어가는가? | Tong, Xu, Denœux의 증거 분류기, Han 등의 신뢰할 수 있는 다중 뷰 분류 | 하나는 원형 거리에서 질량을 생성하고, 다른 하나는 각 뷰의 비음수 출력에서 Dirichlet 모수를 구성한다. 공통분모는 뒤의 결합 계산이다. [딥러닝 실험](deep.md) |

이 연구들은 여러 나라와 팀에 걸쳐 있다. 저자로 논문을 찾을 때는 같은 성을 가진 저자도 주의해야 한다. 선집 편집자 Liping Liu, 충돌을 연구한 Weiru Liu, RIMER에 참여한 Jun Liu는 위 문헌에서 각기 다른 이름으로 서명했다.

## 계산 구조와 증거 구조

Shenoy와 Shafer는 매번 결합 공간을 명시적으로 펼치지 않아도 되도록 국소 계산을 어떻게 조직할지 연구했다. 무작위 그래프 집합은 네트워크 자체를 질량을 지닌 후보로 다룬다. 여기서 검증 하나를 할 수 있다. 추론 그래프의 소거 순서를 바꿔도 정확한 결과는 수학적으로 같아야 한다. 초점 요소 그래프의 한 변을 바꾸면 "직접 연결되어 있는가"에 대한 답은 완전히 달라질 수 있다. [전파 공리](https://doi.org/10.1007/978-3-540-44792-4_20) · [무작위 그래프 집합 preprint](https://arxiv.org/abs/2402.13058v2)

또 다른 확장은 원자 값을 실수축에 놓는다. 구간 $[l,r]$을 후보로 두면 질량은 양 끝점이 이루는 삼각형 위에 분포할 수 있다. Bel은 목표 범위에 완전히 들어가는 부분을 적분하고, Pl은 교집합이 있는 부분을 적분한다. 원자 공간의 변화, 그래프 구조의 변화, 질량의 수치 영역 변화는 각기 다른 구현 비용을 가진다. [실수축 위의 Smets 믿음 함수](https://doi.org/10.1016/j.ijar.2005.04.001) · [구간 적분 예](../evidence.md#interval-evidence)

## 다음 논문을 읽을 때

[선집 제28장](https://doi.org/10.1007/978-3-540-44792-4_28)과 [분류 EDL 원문](https://arxiv.org/abs/1806.01768v3)을 견주어 읽어 보라. 클래스 수를 3으로 고정하고, {甲,乙}에 질량의 일부를 주어 丙이 전체 집합에서만 지지를 받게 하라. 일반 믿음 함수는 이를 직접 표현할 수 있지만, 표준 균등 기저율 EDL 분류 헤드는 단점과 전체 집합만 가진다. 둘은 같은 BetP를 낼 수 있으면서도 서로 다른 결합 정보를 보존한다. [세 클래스 예](deep.md#power-set)로 甲에 준 두 질량의 구간을 계산한 뒤, Zhou 등이 BELIEF 2026에서 제안한 [Power-Set Network](https://doi.org/10.1007/978-3-032-41960-6_9)를 읽으며 복합 초점 요소를 어떻게 다루는지 보라.

## 관련 자료 {#resources}

[BFAS 역대 학술대회](https://www.bfasociety.org/#conferences)는 연도별로 학술대회 입구를 나열한다. "같은 출처에서 나온 두 보고를 어떻게 결합할까" 같은 질문을 하나 골라, 다른 해의 논문을 비교하고 저자가 출처 독립성에 어떤 가정을 두었는지 살펴보라.

## 참고 문헌 (References) {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.
3. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
4. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
5. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
6. Peter Walley (1996). [Inferences from Multinomial Data: Learning About a Bag of Marbles](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 58(1), 3–34.
7. Ronald Fagin, Joseph Y. Halpern (1990). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1119, 2013.
8. Ryan Martin, Chuanhai Liu (2012). [Inferential models: A framework for prior-free posterior probabilistic inference](https://arxiv.org/abs/1206.4091). *arXiv*, 1206.4091.
9. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
10. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
11. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
12. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
13. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
14. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
15. L. A. Zadeh (1978). [Fuzzy sets as a basis for a theory of possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5). *Fuzzy Sets and Systems*, 1(1), 3–28.
16. John Yen (2008). [Generalizing the Dempster–Shafer Theory to Fuzzy Sets](https://doi.org/10.1007/978-3-540-44792-4_21). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 529–554.
17. Thierry Denœux (2020). [Belief functions induced by random fuzzy sets: A general framework for representing uncertain and fuzzy evidence](https://arxiv.org/abs/2004.11638v2). *arXiv*, 2004.11638v2.
18. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
19. T. Denœux (1995). [A k-nearest neighbor classification rule based on Dempster-Shafer theory](https://doi.org/10.1109/21.376493). *IEEE Transactions on Systems, Man, and Cybernetics*, 25(5), 804–813.
20. Marie-Hélène Masson, T. Denœux (2008). [ECM: An evidential version of the fuzzy c-means algorithm](https://doi.org/10.1016/j.patcog.2007.08.014). *Pattern Recognition*, 41(4), 1384–1397.
21. Thierry Denœux (2021). [NN-EVCLUS: Neural network-based evidential clustering](https://doi.org/10.1016/j.ins.2021.05.011). *Information Sciences*, 572, 297–330.
22. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
23. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
24. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
25. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
26. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.
27. Philippe Smets (2005). [Belief functions on real numbers](https://doi.org/10.1016/j.ijar.2005.04.001). *International Journal of Approximate Reasoning*, 40(3), 181–223.
28. Philippe Smets, Robert Kennes (2008). [The Transferable Belief Model](https://doi.org/10.1007/978-3-540-44792-4_28). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 693–736.
29. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
30. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
31. Jian-Bo Yang, Dong-Ling Xu (2013). [Evidential reasoning rule for evidence combination](https://doi.org/10.1016/j.artint.2013.09.003). *Artificial Intelligence*, 205, 1–29.
32. Jian-Bo Yang et al. (2006). [Belief rule-base inference methodology using the evidential reasoning approach—RIMER](https://doi.org/10.1109/TSMCA.2005.851270). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 36(2), 266–285.
33. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
34. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
35. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
36. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).
37. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
38. Zheng Tong, Philippe Xu, Thierry Denœux (2021). [An evidential classifier based on Dempster-Shafer theory and deep learning](https://arxiv.org/abs/2103.13549). *arXiv*, 2103.13549.
39. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
40. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
41. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
42. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
43. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
44. T. Denœux (2000). [A neural network classifier based on Dempster-Shafer theory](https://doi.org/10.1109/3468.833094). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 30(2), 131–150.

[고전 선집 장별 안내](classics.md) · [주제별 문헌 목록](papers.md) · [학습 경로](index.md)
