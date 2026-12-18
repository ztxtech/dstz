# 알고리즘 검증과 재현

먼저 [마이그레이션 대응표](../guides/coverage.md)를 읽어 버전과 수학적 규약을 확인한 다음, [개발 환경](index.md)의 명령으로 테스트를 실행한다. 희소 분포를 비교할 때는 초점 요소를 하나씩 맞춘다. 벡터를 비교할 때는 프레임 안 원자의 순서도 고정한다.

참조 라이브러리는 연구와 테스트에만 사용한다. `pyds`는 BSD 3-Clause, `pybelief`와 나열한 Python `evclust`는 MIT, 나열한 R `ibelief`와 `dst`는 GPL 2 이상, R `evclust`는 GPL 3을 사용한다. DSTZ는 공식을 독립적으로 구현하며, 기본 패키지를 설치해도 이 라이브러리들이 끌려오지 않는다. 상류 각 버전의 라이선스에 따라 그 코드와 데이터를 사용한다.

## 재현 가능한 수치 비교

- `tests/test_reference.py`는 난수 시드 `240213058`로 세 원자 닫힌 세계 질량 함수 64쌍을 생성한다. `pybelief`와 부분집합별로 Bel, Pl, Q와 다섯 가지 연산을 대조하고, 두 가지 확률 변환, 개방 세계 BetP, 충돌 질량, 두 가지 정보량도 비교한다.
- 같은 파일은 시드 `20080508`로 단순 지지 함수 32쌍을 생성하고, `pyds`와 접속 결합, 정규화 접속 결합, 이접 결합, 정규 가중치, 신중한 접속 결합을 비교하며 일반화 베이즈, 역 BetP, IDM도 비교한다. 두 비교의 절대 오차 허용치는 모두 `1e-12`이다. 1보다 큰 일반화 가중치, 극히 작은 전체집합 질량, 완전 충돌은 이 패키지에서 따로 테스트한다.
- `tests/test_markov.py`는 손 계산, `pyds`의 명시적 이접 결합, 단일점 예측으로 복합 상태를 대조한다. Python 3.9부터 `pyds` 0.7의 `markov`는 복합 상태에 `|=`를 사용할 때 사전의 제자리 병합으로 대체된다. 사전 `{a,b}`의 질량이 1이고 전이 `a → x`와 `b → y`가 확정적일 때, 상류를 직접 호출하면 질량이 각각 1인 단일점 두 개가 나온다. DSTZ는 이접 결합 의미론에 따라 `{x,y}`에 질량 1을 준다.
- `tests/test_sampling.py`는 일반화 베이즈 표본 추출 빈도를 정확한 분포와 비교한다. 우도 `1e-300`과 `3e-300`에서는 `1 − 공집합 질량`을 직접 계산하면 정밀도를 잃는다. 구현은 남은 가설 중 적어도 하나가 선택될 확률을 뒤에서 앞으로 재귀하고, 처음 선택되기 전까지는 그 조건 아래에서 표본을 뽑는다.
- `tests/test_network.py`는 이진 변수의 전체 결합 열거와 국소 소거를 항목별로 비교하고, 독립 성분 사이의 충돌도 테스트한다. 비어 있지 않은 경로 두 개의 질량이 `1e-400`과 `2e-400`일 때 기본 모드에서도 비율 1 대 2를 복원한다. 소거는 Almond(1989) *Fusion and Propagation of Graphical Belief Models* 52–53쪽과 R `dst`의 `peeling.R`을 참고하며, 변수 순서와 [관계 표현](architecture.md)은 DSTZ가 정의한다.
- 다른 패키지와의 대조는 문서, 내보내기 목록, 관련 소스 코드에 근거한다. `ibelief`에서는 `DST.R`, `ConflictPCR6.R`, `decisionDST.R`, `LCPrinciple.R`을, `dst`에서는 `extmin.R`과 `elim.R`도, R `evclust`에서는 `ecm.R`을 확인했다. R 패키지와 Python `evclust`는 항목별로 실행하지 않았다.

## 주제별로 원문 읽기

### 충돌, 상관된 출처, 분해

- [Dempster 1967](https://doi.org/10.1214/aoms/1177698950)은 다가 사상이 유도하는 상하 확률을 다룬다. Shafer의 *A Mathematical Theory of Evidence*(1976) 제6장은 [프레임 변환](../api/evpiece/frame.md)과 함께 읽을 수 있다.
- [Yager 1987](https://doi.org/10.1016/0020-0255(87)90007-7)은 충돌을 전체집합으로 옮긴다. [Dubois와 Prade 1988](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x)은 국소 충돌을 해당 합집합으로 옮긴다. [PCR5](https://arxiv.org/abs/cs/0408064)와 [PCR6](https://arxiv.org/abs/0806.1797)은 충돌을 관련 초점 요소에 비례해 되돌려 준다. PCR6은 각 출처의 초점 요소 조합을 직접 열거한다. 쌍별로 접어 넣으면 일반적으로 결과가 달라진다.
- [Florea 대칭 가중치](https://arxiv.org/abs/0806.1640)의 식 (15)–(16)은 완전 충돌에서 이접 결합을 취한다. `ibelief`의 규칙 7은 다른 로그 가중치를 사용한다. `mean_rule`은 질량을 직접 평균한다. [Jousselme 거리](https://doi.org/10.1016/S1566-2535(01)00026-4)는 집합의 교집합과 합집합의 비로 초점 요소의 유사도를 잰다. [융합과 척도](../api/evpiece/fusion.md)를 참고한다.
- [Denœux 2008](https://doi.org/10.1016/j.artint.2007.05.008)은 출처가 겹칠 때의 결합을 다룬다. [정준 분해](../api/evpiece/decomposition.md)는 로그 공통도 함수에 뫼비우스 반전을 적용하며 전체집합에 양의 질량이 있어야 한다. 신중한 접속 결합은 항목별로 가중치의 최솟값을 취한다. [Kennes와 Smets의 빠른 변환](https://arxiv.org/abs/1304.1122)도 참고한다.
- Smets(1993)의 *Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem*과 Walley(1996)의 *Inferences from Multinomial Data: Learning About a Bag of Marbles*는 [우도나 빈도로부터 증거 생성하기](../api/evpiece/sampling.md)에 대응한다. Dubois, Prade, Smets(2008)의 *A definition of subjective possibility*는 [역 BetP](../api/evpiece/decision.md)에 대응한다.

### 순열, 그래프, 정보량

- [Deng 2022](https://doi.org/10.15837/ijccc.2022.1.4542)는 무작위 순열 집합(RPS)을 제안했다. 좌교집합과 우교집합은 각각 한쪽의 순서를 보존한다. [Wang, Li, Deng 2024](https://doi.org/10.1016/j.fss.2024.109034)의 새 직교합은 후보 순서가 여러 개 나타나면 질량을 똑같이 나눈다.
- [Zhan, Li, Deng, 무작위 그래프 집합 프리프린트 v2](https://arxiv.org/abs/2402.13058v2)의 4.2, 4.3절은 그래프 집합과 그래프 연산을 다룬다. 이 패키지는 자기 루프가 없는 단순 유향 그래프를 사용하며 기본적으로 공통 정점과 공통 간선을 남긴다. 3.5절 식 (21)–(22)와 알고리즘 1의 분모 표기는 비어 있지 않은 질량의 합이 1이라는 요구와 비교할 때 모호하다. 여기서는 비어 있지 않은 질량의 합으로 정규화하며, 단위 입력에서는 `1−K`와 같다. 사용자 정의 그래프 연산의 교환성과 결합성은 호출자가 확인한다. [그래프 집합 실험](../guides/tutorial/graphset.md)에서 고립 정점과 빈 그래프의 질량을 다시 계산할 수 있다.
- [Shannon 엔트로피](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), [가중 Hartley 비특이성](https://doi.org/10.1016/0165-0114(87)90088-1), [Deng 엔트로피](https://doi.org/10.1016/j.chaos.2016.07.014), [RPS 엔트로피](https://arxiv.org/abs/2203.11941)는 각각 서로 다른 종류의 불확실성을 측정한다. [정보량과 모멘트](../api/math/stat/moment.md)와 [최대 엔트로피 분포](../api/math/stat/distribution.md)를 참고한다.

### 증거 학습

| 방법 | 논문 및 구현 근거 | 이 패키지의 선택 |
| --- | --- | --- |
| 분류 EDL | [Sensoy 등 2018](https://arxiv.org/abs/1806.01768v3) 식 (1)–(5), [저자 예제](https://github.com/muratsensoy/muratsensoy.github.io/blob/master/uncertainty.ipynb) | 균일 기본 비율, 세 위험 중 하나를 선택, KL 가중치는 호출자가 전달. 저자 예제의 `mse_loss`는 학습 스텝에 따라 어닐링된다 |
| 회귀 EDL | [Amini 등 2020](https://arxiv.org/abs/1910.02600) 식 (5), (7)–(10), [저자 손실 함수](https://github.com/aamini/evidential-deep-learning/blob/d1d8e395fb083308d14fa92c5ce766e97b2a066a/evidential_deep_learning/losses/continuous.py) | 단일 대상 정규-역감마, 샘플별 손실과 두 분산 항을 반환. 예측 밀도만으로는 분산 분해를 유일하게 정할 수 없다 |
| 프로토타입 증거 네트워크 | [Denœux 2000](https://doi.org/10.1109/3468.833094), [Tong 등 II-B절](https://arxiv.org/abs/2103.13549), [저자 코드](https://github.com/tongzheng1992/E-CNN-classifier) `libs` 트리 `fe324eb3a873` | 제약을 적용한 매개변수를 직접 받고, 각 프로토타입이 질량 할당 하나를 생성하며, 전체집합과 전체집합의 교집합은 한 번만 센다. 희소 DS와 항목별로 대조 |
| 다중 뷰 TMC | [Han 등 2021](https://arxiv.org/abs/2102.02051), [저자 모델](https://github.com/hanmenghan/TMC/blob/a3272b8746861c76a3461943b5eee51df5b5a8fe/TMC%20ICLR/model.py) | 클래스별 점화식이 쌍별 충돌 행렬을 대신하고 각 뷰와 융합 손실을 유지한다. [6뷰 학습 예제](../guides/learning.md)가 같은 데이터 분할을 사용한다 |
| 증거 클러스터링 | [Masson과 Denœux 2008](https://doi.org/10.1016/j.patcog.2007.08.014), R `evclust` 2.0.3 `R/ecm.R` | 초기 중심은 호출자가 고르고, 거리 0은 똑같이 나누며, 특이 시스템은 의사역행렬로 최소 이동을 구하고, 최대 좌표 변화로 수렴을 판정한다 |

## 6뷰 필기 숫자 실험

[학습 튜토리얼](../guides/learning.md)에 따라 데이터를 내려받고 `example.multiview`를 실행한다. 스크립트는 원본 파일을 SHA-256으로 검증한다. 여섯 특징 묶음의 차원은 차례로 240, 76, 216, 47, 64, 6이다. 1,600개 학습 샘플과 400개 테스트 샘플을 그대로 쓰며, 테스트 집합에서 클래스마다 40개이다. 저자의 `data.py`는 두 데이터셋을 각각 스케일하지만, 이 예제에서는 학습 집합의 최솟값과 범위만으로 두 데이터셋을 변환한다.

| 구성 | CPU 1회 실행 결과 |
| --- | --- |
| Python 3.12.13, PyTorch 2.15.0, 배정밀도, 난수 시드 42 | 390 / 400 정답, 정확도 97.5% |
| Adam, 학습률 0.01, 배치 128, 20 에포크 | 평균 전체집합 질량 0.2341, 다중 클래스 Brier 점수 0.1338 |

Brier 점수는 먼저 클래스별로 예측 확률과 원-핫 레이블의 제곱 오차를 더한 다음 샘플에 대해 평균한다. 단일 시드는 학습 파이프라인을 확인하는 데 쓴다. 모델의 우열을 비교하려면 일관된 전처리, 여러 번의 독립 학습, 대조군, 보정 평가가 필요하다.

## 후속 검증

1. **라이브러리 간 상호 운용.** 외부 JSON 필드와 더 많은 빈도 기반 추정법을 대조하고, 같은 프레임에서 질량이 0인 원자, 공집합, 복합 초점 요소를 검증한다.
2. **큰 프레임과 네트워크 추론.** 서로 다른 소거 순서의 최대 메모리, 소요 시간, 오차를 비교한다. 그래프 경로는 먼저 다중 간선, 가중치, 충돌 의미론을 정의한다.
3. **학습과 평가.** 복합 초점 요소 출력, 관계형 증거 클러스터링, 더 많은 데이터셋으로 확장한다. 일관된 분할과 계산 예산 아래에서 확률 보정, 거부 성능, 예측 구간 포함률을 비교하고 CPU와 가속기 결과를 따로 보고한다.
