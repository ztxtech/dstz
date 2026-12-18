---
title: 증거 심층 학습(Evidential Deep Learning)과 불확실성 추정
description: 두 분류기가 같은 확률을 낼 때 어느 쪽 증거가 더 충분한지 어떻게 판단할까? DSTZ로 네트워크 출력에서 디리클레 분포를 구성하고 EDL 손실 함수, 다중 뷰 융합, 증거 회귀를 비교한다.
image: assets/dirichlet.png
---

# 11　증거 심층 학습

!!! abstract "이 장의 요점"
    - **문제**：softmax는 차이의 비로만 결정되므로 같은 `[0.5,0.5]`가 완전한 무지에서도 나올 수 있고 방대한 증거에서도 나올 수 있다. 확률 벡터에는 총 증거량을 둘 자리가 없다.
    - **길잡이**：클래스마다 총량을 남기려면 마지막 층의 softmax를 어떤 비음수 활성화로 바꿔야 하는가. 비음수 출력에서 클래스별 지지, 하나의 미정 질량, 총 집중도를 어떻게 얻는가. 다른 손실로 학습하면 같은 예측 평균은 더 큰 집중도와 더 작은 집중도 중 어느 쪽을 선호하는가.
    - **방법**：클래스마다 비음수 증거 $e_k$를 주고 $\alpha_k=e_k+1$, $S=\sum_k\alpha_k$라 하면 $b_k=e_k/S$, $u=K/S$이며 $K$는 클래스 수이다.
    - **경계**：비음수 출력을 디리클레 매개변수로 보는 것은 모델링 선택이다. $e_k$가 얼마나 커야 하는지는 학습 목표가 정하며, 손실을 바꾸면 보정도 바뀐다.

**이 장의 구성**

```mermaid
mindmap
  root((증거 심층 학습과 불확실성))
    11.1 디리클레 분포
      음이 아닌 출력과 질량 배분
    11.2 손실과 보정
      제곱 오차
      순위와 보정
    11.3-11.5 융합
      두 인식기의 접속 결합
      두 뷰의 증거 증강
      규칙을 바꾸면 충돌의 행선지가 바뀜
    11.6 표현 가능한 초점 요소
      단일점과 전체 집합의 경계
      집합값 초점 요소
    11.7 회귀의 두 분산
      관측 잡음과 평균의 분산
```

### 앞 장 돌아보기

제10단원까지 증거는 질량 표로 쓰였고, 질량은 후보 집합(초점 요소)에 실려 표 위에서 연산되었다. 제10단원은 $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$에 따라 질의 점 $x$에서 프로토타입(대표점) $v_i$까지의 거리를 지지로 접어 넣는다. 여기서 $\alpha_i$는 최대 지지, $\gamma_i$는 거리 감쇠 강도이다. 클래스 $k$는 프로토타입의 그 클래스 소속도 $u_{ik}$에 따라 $s_i u_{ik}$를 받고 나머지 $1-s_i$는 전체집합에 남는다. 질의 점이 0과 2의 중점 1에 있을 때 두 프로토타입은 각자 자기 클래스에 0.5를 주고 전체집합에 0.5를 남긴다. 제4단원처럼 쌍별로 교집합을 구하고 공집합을 제외하면 A, B, 전체집합이 각각 $0.25/0.75=1/3$을 얻는다. 제5단원은 교집합이 빈 질량을 공집합, 전체집합, 합집합에 놓거나 양쪽에 비례해 되돌린다. 제6단원의 BetP는 비어 있지 않은 초점 요소의 질량을 그 안의 각 원자(단일 결과)에 똑같이 나누고 비어 있지 않은 총량으로 정규화한다. 예를 들어 0.40의 절반을 0.42에 더해 0.62를 얻는다.

이러한 읽기는 모두 고정된 프레임 위에 이미 쓰인 질량 표를 전제로 한다. 제10단원의 지지는 거리 함수가 직접 주며 각 매개변수는 가리킬 수 있는 양에 대응한다. 반면 네트워크 마지막 층의 출력은 성분 합이 1인 softmax 확률 벡터이다. 같은 `[0.5,0.5]`가 완전한 무지에서도 방대한 증거에서도 나올 수 있고, 벡터에는 총 증거량을 둘 자리가 없으며, 두 네트워크가 각각 확률 벡터를 낼 때 바로 쓸 수 있는 접속 결합 연산도 없다.

### 지금까지의 한계

- **클래스의 상대 관계만 답함**：softmax 출력에는 상대 비율만 있고 총량 항이 없어 완전한 무지와 방대한 증거를 구별하지 못한다(두 경우는 $u=1$과 $u=0.1$에 해당할 수 있다).
- **제10단원의 읽기는 프로토타입에 의존함**：프로토타입 층은 프로토타입 위치와 소속도로 지지를 내므로 softmax 확률만 출력하는 네트워크에는 바로 쓸 수 없다.
- **두 네트워크에 공통 눈금이 없음**：두 네트워크가 각각 확률 벡터를 내도 `[0.5, 0.5]`만으로는 각자의 지지 강도를 알 수 없고 확률 벡터 사이에 접속 결합 연산도 없다. 11.3절과 11.4절에서는 각 보고를 질량으로 다시 읽은 다음 융합한다.

### 이 단원의 통찰

- **출발점**：11.1절에서는 마지막 층의 softmax를 없애고 비음수 활성화로 바꿔 클래스마다 비음수 $e_k$를 출력하고, $\alpha_k=e_k+1$, $S=\sum_k\alpha_k$를 디리클레 매개변수로 삼는다.
- **셋은 같은 출력에서**：$b_k=e_k/S$는 상대 지지, $u=K/S$는 아직 확정하지 않은 양, $S$는 총량을 나타낸다.
- **클래스로 균등하게 되돌림**：기본 비율을 균일하게, 초기 집중도를 1로 두면 전체집합 질량을 균등 분할해 디리클레 평균을 얻는다. $b_k+u/K=(e_k+1)/S$.
- **항목별로 읽힘**：$b_k$와 $u$는 그대로 Bel/Pl로 쓸 수 있고 접속 결합 규칙도 그대로 적용되며 충돌 질량도 계산할 수 있다.
- **환산으로는 눈금을 바꿀 수 없음**：softmax는 총량이 사는 눈금을 버렸고, 차이의 비에만 기대는 환산은 그것을 되살리지 못한다.

!!! important "핵심 공식"
    $$b_k=\frac{e_k}{S},\qquad u=\frac{K}{S},\qquad S=\sum_k\alpha_k,\quad \alpha_k=e_k+1$$

### 경계와 대가

- **두 증거 묶음의 손실**：11.2절은 두 증거 출력 $(0,0)$과 $(9,9)$(예측 확률은 둘 다 `[0.5,0.5]`)의 제곱 오차 손실을 계산해 각각 0.6667과 0.5238을 얻는다.
- **작은 $u$는 미확정**：작은 $u$가 더 믿을 만한지는 홀드아웃 집합에서 순위와 보정으로 따로 확인해야 한다(11.2절).
- **제곱 오차의 선호**：같은 평균에서 제곱 오차 손실은 더 큰 집중도를 보상한다. 학습 정규화, 증거 활성화 함수, 테스트 집합의 이동이 모두 관측되는 $u$에 영향을 준다(11.2절).
- **범위와 학습**：분류 헤드가 단일점과 전체집합만 받으면 질량을 $\{甲,乙\}$에 직접 줄 수 없다. 같은 예측 확률을 유지해야 한다면 질량을 단일점으로 나눠 되돌릴 수밖에 없어 단일점의 상하한이 좁아진다(11.6절). 특징 추출기를 공유하면 증강에 데이터 근거가 필요하다(11.4절).

!!! warning "흔한 실수"
    같은 `[0.5,0.5]`가 $u=1$에서도 $u=0.1$에서도 나올 수 있다. $u$만으로 순위를 매겨 검토를 요청하기 전에, 홀드아웃 집합의 오류율이 정말 $u$에 따라 변하는지 확인한다.

## 11.1　비음수 출력에서 디리클레 분포로 {#dirichlet}

확률 벡터에는 총량이 없으므로 마지막 층은 softmax를 떼고 ReLU, Softplus 같은 비음수 활성화로 바꿔 클래스마다 비음수 하나를 출력한다. Sensoy 등의 분류 모델에서 네트워크는 $K$개 클래스마다 비음수 $e_k$를 출력한다. 여기서 $K$는 클래스 수를 뜻한다. 균일 기본 비율과 단위 초기 집중도를 쓰면 각 클래스의 디리클레 매개변수는 $\alpha_k=e_k+1$이고 총 집중도는 $S=\sum_k\alpha_k$이다. 디리클레 분포는 클래스 확률 벡터 전체의 분포를 나타낸다. 그 평균은

$$
\mathbb{E}[p_k]=\frac{\alpha_k}{S}.
$$

단일 클래스 질량을 $b_k=e_k/S$, 전체집합 질량을 $u=K/S$라 하면 전체집합 질량을 균등 분할해 정확히 같은 평균을 얻는다.

$$
b_k+\frac{u}{K}=\frac{e_k+1}{S}.
$$

```pycon
>>> from dstz import Element, edl
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> opinions = edl.dirichlet([[0, 0], [9, 9]])
>>> opinions.probability.tolist(), opinions.uncertainty.tolist()
([[0.5, 0.5], [0.5, 0.5]], [[1.0], [0.1]])
>>> m = edl.to_evidence([9, 9], ["甲", "乙"])
>>> m[Element({"甲"})], m[Element({"甲", "乙"})], betp(m)[Element("甲")]
(0.45, 0.1, 0.5)

```

입력의 두 증거 행은 각각 $(0,0)$과 $(9,9)$이고, 단위 초기 집중도를 더하면 $(1,1)$과 $(10,10)$이 된다. 두 행의 총 집중도는 각각 2와 20이므로 전체집합 질량은 각각 $2/2=1$과 $2/20=0.1$이다. 첫 행의 확률 벡터는 이진 분류 선분 위에 균일하게 분포하고, 둘째 행은 중점 근처에 집중한다. 둘 다 A에 50%의 예측 확률을 준다. 클래스 레이블 하나만 얻었다면 주변 우도 $p(y\mid\alpha)=\alpha_y/S$로 두 예측을 점수 매겼을 때 둘 다 $1/2$로 같다. 더 작은 $u$를 더 믿을 만하다고 해석하려면 독립적인 검증이 여전히 필요하다. [Sensoy, Kaplan, Kandemir 2018, 식 (1)–(5)](https://arxiv.org/abs/1806.01768v3)

[![Beta(1, 1)은 균등 분포이다. Beta(10, 10)은 같은 평균 0.5 주변에 집중된다.](../../assets/dirichlet.png){ .lesson-figure }](../../assets/dirichlet.png)

가로축은 모델이 A 클래스에 주는 확률, 세로축은 확률 밀도를 나타낸다. 이진 분류에서 A 클래스 확률의 주변 분포가 그림의 베타 분포이다.

### 11.1.1　주관 논리의 기본 비율 {#opinion}

이진 의견은 지지, 반대, 미정을 $(b,d,u)$로 쓰고 셋의 합은 1이다. 미정 부분을 기본 비율 $a$에 따라 A에 배정하면 투영 확률은 $b+au$이다. 균등 분할했을 때 둘 다 A에 0.5를 주는 두 의견을 비교해 보자. A의 기본 비율을 0.5에서 0.8로 옮기면 어느 쪽이 더 크게 영향을 받는가? [Jøsang, Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1)

```pycon
>>> for support, unknown in [(0.0, 1.0), (0.45, 0.1)]:
...     print([round(support + base * unknown, 2) for base in (0.5, 0.8)])
[0.5, 0.8]
[0.5, 0.53]

```

투영 확률의 변화량은 $(0.8-0.5)u$이다. 두 의견의 미정 질량은 각각 1과 0.1이므로 변화량은 각각 0.3과 0.03이다. 여기서는 의견을 고정하고 투영 규약만 바꾼다. 위의 `edl.dirichlet`는 클래스마다 1을 더하는 균일한 초기 집중도를 쓴다($\alpha_k=e_k+1$).

## 11.2　손실을 바꾸면 어떻게 되는가 {#loss}

11.1절은 $u$를 증거가 부족한 정도로 읽지만, $e_k$가 얼마나 커야 하는지는 학습 목표가 정한다. 손실을 바꾸면 보정이 바뀌므로 다른 목적 함수와 대조한다. 참 클래스가 A이고 레이블 벡터가 $y=(1,0)$이라 하자. 예측 확률의 기대 제곱 오차를 구하면 각 클래스의 기여는 평균 편차의 제곱과 디리클레 분산을 포함한다. $\mu_k=\alpha_k/S$라 두자.

$$
\mathcal L=\sum_k (y_k-\mu_k)^2+\sum_k\frac{\mu_k(1-\mu_k)}{S+1}.
$$

두 예측의 첫째 항은 둘 다 0.5이고 둘째 항은 각각 $0.5/3$과 $0.5/21$이다. 여기서는 `mse`를 쓰고 KL 정규화를 끈다.

```pycon
>>> outputs = [[0, 0], [9, 9]]
>>> labels = [[1, 0], [1, 0]]
>>> edl.classification_loss(outputs, labels, kind="mse", kl_weight=0).round(4).tolist()
[0.6667, 0.5238]

```

같은 평균에서 이 목표는 더 큰 집중도를 보상한다. 학습 때 어떤 정규화를 더하는지, 증거 활성화 함수를 어떻게 고르는지, 테스트 집합이 어떻게 이동하는지가 관측되는 $u$에 모두 영향을 줄 수 있다. 오류를 식별할 수 있는지 확인하려면 학습 집합과 모델을 고정하고 $u$가 낮은 순으로 정렬한 뒤 홀드아웃 집합에서 잔존 표본 비율과 오류율의 관계를 그리고, 최대 예측 확률이 높은 순으로 정렬한 경우와 비교한다. 확률 보정은 같은 확률 구간 안의 정확도를 따로 확인해야 한다. [Shen 등의 EDL 분석](https://arxiv.org/abs/2402.06160) · [Juergens 등의 이차 손실 분석](https://proceedings.mlr.press/v235/juergens24a.html)

## 11.3　두 인식기가 하나의 판단을 내는 방법 {#classifiers}

한 모델의 증거가 있어도 두 보고를 하나로 합쳐야 하는데, 확률 벡터 사이에는 접속 결합 연산이 없다. [선집 제27장](https://doi.org/10.1007/978-3-540-44792-4_27)은 문자 인식에서 분류기 조합을 다룬다. 두 인식기가 모두 문자 A를 읽었다고 하고, 두 보고를 지지도 0.8, 0.6인 단순 지지 함수로 나타낸다. 출처가 독립이면 두 보고가 전체집합에 남기는 질량은 $0.2\times0.4=0.08$이다. 나머지 세 교집합은 모두 A이므로 A의 질량은 $1-0.08=0.92$이다.

```pycon
>>> from dstz import Evidence, ds_rule
>>> character, alphabet = Element({'甲'}), Element({'甲', '乙'})
>>> reader1 = Evidence({character: 0.8, alphabet: 0.2})
>>> reader2 = Evidence({character: 0.6, alphabet: 0.4})
>>> round(ds_rule(reader1, reader2)[character], 2)
0.92

```

두 인식기가 같은 전처리 결과를 공유하면 얼룩 하나가 둘을 동시에 틀리게 만들 수 있다. 먼저 얼룩이 있는 표본에서 결합 오분류 빈도와 두 오분류 빈도의 곱을 비교해 독립 가정이 합리적인지 판단한다. 다음 절에서는 각 뷰의 증거량에서 질량을 직접 구성하는 현대적 다중 뷰 모델을 쓴다.

## 11.4　두 뷰 병합하기 {#tmc}

항목별 교집합으로도 합칠 수 있지만 조합 수가 양쪽 초점 요소 수의 곱만큼 늘어나 클래스가 많으면 전부 열거해야 한다. 단일점과 전체집합만 남기면 융합된 증거를 텐서 안에서 직접 계산할 수 있다. 두 뷰의 클래스 $k$ 증거를 각각 $e_k$, $f_k$라 하자. 접속 결합 뒤 단일 클래스 질량은 “단일 클래스와 같은 단일 클래스”, “단일 클래스와 전체집합”, “전체집합과 단일 클래스” 세 항에서 나온다. $b_k=e_k/S$와 $u=K/S$에서 증거량은 질량비 $K b_k/u$로 복원된다. 위 세 항의 합을 두 전체집합 질량의 곱으로 나누면 정규화 인자가 상쇄된다. 여기에 클래스 수를 곱하면

$$
e_k^{\mathrm{fused}}=e_k+f_k+\frac{e_k f_k}{K}.
$$

```pycon
>>> views, classes = [[2, 0], [0, 2]], ["甲", "乙"]
>>> fused = edl.fuse_views(views)
>>> fused.tolist()
[2.0, 2.0]
>>> first, second = (edl.to_evidence(v, classes) for v in views)
>>> edl.to_evidence(fused, classes) == ds_rule(first, second)
True
>>> edl.fuse_views([[2, 0], [2, 0]]).tolist()
[6.0, 0.0]

```

두 뷰가 각각 A, B를 지지할 때 각 클래스의 교차항 $e_k f_k/K$는 둘 다 0이고 융합 증거는 $(2,2)$이다. 마지막 줄은 같은 뷰를 입력으로 반복했으며 A의 증거가 $2+2+2\times2/2=6$으로 늘어난다. 두 뷰가 특징 추출기를 공유하면 이 증강에 데이터 근거가 있는지 확인해야 한다. 복제한 뷰를 대조로 두어 진짜 두 번째 뷰가 주는 이득과 비교할 수 있다. [Han 등의 TMC](https://arxiv.org/abs/2102.02051) · [6뷰 데이터와 학습 구현](../learning.md)

### 11.4.1　학습 때 융합 결과만 보면 무엇을 놓치는가 {#joint-loss}

앞의 두 의견은 각각 A와 B를 지지한다. 이전 절의 증거 벡터 $[2,0]$, $[0,2]$에 각각 1을 더하면 두 뷰의 집중도 벡터는 $\alpha=[3,1]$, $[1,3]$이다. 융합 증거 $[2,2]$에 1을 더하면 $\alpha=[3,3]$이다. 참값이 A라 하고 [Han 등, 식 (8)–(11)](https://arxiv.org/abs/2102.02051v1)에 따라 KL 정규화를 잠시 끈다. 각 의견의 손실은 $\psi(S)-\psi(\alpha_{\text{甲}})$이다. 매개변수가 양의 정수일 때 $\psi(i+1)-\psi(i)=1/i$를 쓰면 $\alpha_{\text{甲}}$부터 $S-1$까지 역수의 합만 구하면 된다.

```pycon
>>> alphas = [[3, 1], [1, 3], [3, 3]]
>>> losses = [sum(1/i for i in range(a, a+b)) for a, b in alphas]
>>> [round(value, 4) for value in losses]
[0.3333, 1.8333, 0.7833]
>>> round(sum(losses), 4)
2.95

```

융합 손실 0.7833만 보면 어느 뷰가 틀린 클래스에 증거를 줬는지 알 수 없다. 공동 학습은 세 손실을 모두 계산하며 두 번째 뷰가 가장 크게 기여한다. [다중 뷰 학습 예제](../learning.md)에서 `multiview_loss`로 KL 정규화를 다시 넣을 수 있다.

## 11.5　융합 규칙을 바꾸면 분류 확률도 바뀌는가 {#view-conflict}

융합 규칙을 바꾸면 달라지는 것은 충돌 질량이 어디로 가는지이며, 전체집합을 균등 분할한 뒤의 결정 확률은 이에 반응하지 않을 수 있다. 의견이 반대인 두 뷰로 돌아간다. 각 뷰는 질량의 절반을 자기가 지지하는 클래스에 주고 나머지 절반을 전체집합에 남긴다. 네 교집합 쌍 중 하나가 비어 있어 충돌량은 0.25이다. Yager 규칙을 써서 이 부분을 전체집합으로 옮기고 두 모델의 출력을 본다.

```pycon
>>> from dstz.evpiece import yager_rule
>>> normalized = ds_rule(first, second)
>>> transferred = yager_rule(first, second, frame=set(classes))
>>> for result in (normalized, transferred):
...     print(betp(result)[Element("甲")], round(result[Element(set(classes))], 4))
0.5 0.3333
0.5 0.5

```

Dempster 규칙은 비어 있지 않은 세 질량을 각각 0.75로 나누어 전체집합 질량을 $0.25/0.75=1/3$로 만든다. Yager 규칙은 충돌을 전체집합에 더해 전체집합 질량을 $0.25+0.25=0.5$로 만든다. 두 결과 모두에서 A와 B의 질량은 대칭이고 전체집합 질량을 균등 분할한 뒤 A의 결정 확률은 둘 다 0.5이다. 전체집합 질량이 0.4를 넘으면 사람의 검토를 요청하는 시스템이라면 두 번째 결과만 검토로 간다. 이 임계값은 연습을 위한 가정이다. [제5단원의 결합 규칙](conflict.md)으로 돌아가 0.25의 충돌이 각각 어디로 들어갔는지 찾아본다.

## 11.6　3-class 분류에서 네트워크가 “A 또는 B”를 단독으로 표현할 수 있는가 {#power-set}

클래스마다 증거 하나와 전체집합을 두면 질량을 둘 수 있는 곳은 단일점과 전체집합뿐이므로 “A 또는 B”에 질량을 주려면 초점 요소가 단일점이 아니도록 허용해야 한다. 세 번째 클래스 C가 더해진 뒤 “A 또는 B”에 0.6의 질량을 주고 나머지 0.4를 전체집합에 남기고 싶다고 하자. 단일 클래스와 전체집합만 허용하는 분류 헤드로 바꾸면 예측 확률을 유지하면서 원래 상하한도 유지할 수 있는가?

```pycon
>>> from dstz import Evidence, bel, pl
>>> pair = Element({"甲", "乙"})
>>> group = Evidence({pair: 0.6, Element({"甲", "乙", "丙"}): 0.4})
>>> restricted = edl.to_evidence([2.25, 2.25, 0], ["甲", "乙", "丙"])
>>> class_a = Element({"甲"})
>>> for result in (group, restricted):
...     print([round(betp(result)[Element(k)], 4) for k in "甲乙丙"])
...     print(round(float(bel(class_a, result)), 2), round(float(pl(class_a, result)), 2))
[0.4333, 0.4333, 0.1333]
0.0 1.0
[0.4333, 0.4333, 0.1333]
0.3 0.7

```

두 번째 배분은 0.6을 A와 B에 균등하게 나누고 전체집합 질량을 0.4로 유지한다. $e_k=K b_k/u$를 거꾸로 풀면 두 클래스의 증거량은 모두 $3\times0.3/0.4=2.25$이다. A의 결정 확률은 여전히 $0.3+0.4/3\approx0.4333$이지만 A의 하한은 0.3으로 올라가고 상한은 $0.3+0.4=0.7$로 내려간다. 첫 번째의 세 단일점 하한을 유지하려면 두 번째의 세 단일점 질량은 모두 0이어야 하고, 1을 전체집합에 줄 수밖에 없어 C의 예측 확률이 3분의 1로 밀려 올라간다. 이 모순은 출력으로 허용되는 초점 요소에서 나온다. 이 예를 들고 Zhou 등이 BELIEF 2026에서 제안한 Power-Set Network를 읽으며, 분류 채널이 교차할 수 있는 초점 요소에 어떻게 대응하는지, 저자들이 불확실성 선별을 어떻게 평가하는지 확인한다. [논문 초록과 원문](https://doi.org/10.1007/978-3-032-41960-6_9)

## 11.7　회귀 변형　같은 예측 분포를 두 분산으로 나눌 수 있는가 {#regression}

연속 출력에는 증거를 배정할 클래스가 없고, 예측 분산은 관측 잡음과 평균의 불확실성을 섞는다. 정규-역감마 모델에서 매개변수는 차례로 위치 $\gamma$, 평균 정밀도 가중치 $\nu$, 형상 $\alpha$, 척도 $\beta$이다. 예측 분포는 자유도 $2\alpha$의 Student t 분포이고 위치는 $\gamma$, 척도 제곱은 $\beta(1+\nu)/(\nu\alpha)$이다. $\gamma=0,\alpha=2$라 하고 서로 다른 두 $\nu,\beta$ 쌍을 시도한다.

```pycon
>>> for params in ([0, 1, 2, 1], [0, 3, 2, 1.5]):
...     prediction = edl.regression_prediction(params)
...     print(float(prediction.aleatoric), float(prediction.epistemic))
1.0 1.0
1.5 0.5

```

**풀이.** 두 쌍 모두 자유도 4, 척도 제곱 1이다. 자유도가 $d>2$일 때 Student t 분포의 분산은 척도 제곱에 $d/(d-2)$를 곱한 것과 같으므로 이 예의 총분산은 둘 다 2이다. 그러나 데이터 잡음 분산 $\beta/(\alpha-1)$과 평균 분산 $\beta/[\nu(\alpha-1)]$으로의 분해는 다르다. 두 매개변수 쌍은 완전히 같은 예측 분포를 주면서 다른 분해를 가지므로, 예측 분포만으로도 같은 관측의 우도만으로도 분산 분해를 유일하게 정할 수 없으며 반복 측정, 학습 표본 수의 변화, 추가 가정이 필요하다. 분해를 검증하려면 고정된 입력에서 반복 측정을 하고 학습 표본 수를 바꿔 두 항의 반응을 관찰한다. [Amini 등 2020](https://arxiv.org/abs/1910.02600)

### 11.7.1　예측 분포가 같으면 회귀 손실도 같은가 {#der-loss}

위의 두 매개변수 쌍을 그대로 쓴다. 예측 밀도가 같으므로 같은 관측에 대한 음의 로그 우도도 같다. [Amini 등, 식 (8)–(10)](https://arxiv.org/abs/1910.02600v2)은 여기에 $\lambda |y-\gamma|(2\nu+\alpha)$를 더한다. $\lambda=1$로 두고 정규화 항이 둘을 구별할 수 있는지 보자.

```pycon
>>> for y in (0, 1):
...     print([abs(y - gamma)*(2*nu + alpha)
...            for gamma, nu, alpha, beta in ([0, 1, 2, 1], [0, 3, 2, 1.5])])
[0, 0]
[4, 8]

```

예측이 정확히 맞을 때 두 매개변수 쌍의 손실은 같다. 절대 편차가 1일 때 정규화 항은 각각 4와 8이고 두 번째 쌍의 총손실은 4만큼 높다. [회귀 학습 예제](../learning.md)에서 `regression_loss`로 정규화 계수가 0과 1일 때의 총손실을 비교할 수 있다.

[분류 출력 사용법](../functions/edl.md#usage-dstz.edl.dirichlet)에서 [dirichlet](../../api/edl.md#dstz.edl.dirichlet), [classification_loss](../../api/edl.md#dstz.edl.classification_loss), [fuse_views](../../api/edl.md#dstz.edl.fuse_views)로 들어간다. 학습 중에는 백엔드 텐서를 유지한다. `to_evidence`는 단일 표본을 Python 부동 소수점으로 바꾸며 추론 뒤 조회에 알맞다. 회귀 매개변수에 대응하는 두 분산은 [regression_prediction](../../api/edl.md#dstz.edl.regression_prediction)에서 확인할 수 있다.

대가는 둘이다. 증거 크기는 손실이 정하므로 $u$는 홀드아웃 집합에서 순위와 보정으로 확인해야 한다. 분류 헤드가 단일점과 전체집합만 받으면 “A 또는 B”를 직접 나타낼 수 없고 같은 예측 확률 아래에서 단일점의 상하한이 좁아진다. 다음 장에서는 척도를 다룬다. 초점 요소 레이블 위에서 질량이 퍼진 정도와 각 초점 요소 안의 후보 수가 하나의 불확실성 숫자로 어떻게 합쳐지는지 살펴본다.

## 11.8　관련 자료 {#resources}

[PyTorch의 디리클레 분포](https://docs.pytorch.org/docs/stable/distributions.html#dirichlet)로 한 번 대조해 본다. 집중도 벡터와 그 열 배를 각각 `Dirichlet`에 넘기고 두 객체의 `mean`과 `variance`를 비교한다. 평균은 같은데 어느 쪽 표본이 더 집중하는가?

## 11.9　참고 문헌 {#references}

1. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
2. Audun Jøsang (2016). [Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1). *Springer*.
3. Maohao Shen et al. (2024). [Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160). *arXiv*, 2402.06160.
4. Mira Juergens et al. (2024). [Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html). *Proceedings of Machine Learning Research*, 235, 22624–22642.
5. Galina Rogova (2008). [Combining the Results of Several Neural Network Classifiers](https://doi.org/10.1007/978-3-540-44792-4_27). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 683–692.
6. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
7. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
8. Alexander Amini et al. (2020). [Deep Evidential Regression](https://arxiv.org/abs/1910.02600v2). *arXiv*, 1910.02600v2.
9. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
10. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.

[다음 단원　불확실성과 정보량](information.md) · [학습 경로](index.md)
