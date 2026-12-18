---
title: Deng 엔트로피의 공식과 Python 계산 · 증거 이론의 불확실성
description: 같은 초점 요소 집합으로 섀넌 엔트로피, 가중 Hartley 비특이성, Deng 엔트로피를 계산하고, 세 척도가 후보 집합의 크기를 어떻게 다루는지 비교하며, 최대 엔트로피 분포를 유도합니다.
image: assets/entropy.png
---

# 12 불확실성과 정보량

!!! abstract "이 장의 핵심"
    - **문제**: 하나의 질량 함수는 얼마나 불확실한가. 초점 요소 라벨의 퍼짐과 초점 요소 내부의 후보 수를 함께 아우르는 하나의 수가 필요하다.
    - **안내 질문**: 초점 요소 라벨의 퍼짐과 초점 요소 내부의 후보 수는 각각 어떤 양으로 쓸 수 있는가? 한 항은 라벨 퍼짐만, 다른 항은 내부 규모만 세게 하려면 로그 안에 무엇을 넣어야 하는가? 내부 상태 수는 언제 부분집합 수로, 언제 순열 수로 세는가?
    - **방법**: $H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$로 두 항을 한 식에 더하고, $g(A)$는 사용자가 지정한다.
    - **경계**: 초점 요소는 비어 있지 않고, 질량은 정규화되어 있으며, 양의 질량을 가진 초점 요소에 대해서만 합하고, 로그의 밑은 2이다. 상한은 허용되는 초점 요소족에도 의존한다.

**이 장의 구조**

```mermaid
mindmap
  root((불확실성과 정보량))
    12.1 두 확률 실험
      라벨의 퍼짐 H
      내부 규모 N
    12.2 내부 상태 수
      공집합이 아닌 부분집합 세기
      순서 있는 사건은 순열로
    12.3-12.4 최대 엔트로피와 상한
      질량은 상태 수에 비례
      상한은 초점 요소족에 따라 달라짐
    12.5 분산과 온도
      정보량 분산
      온도 변환
    경계와 비용
      세는 기준을 통일해야 함
```

### 이전 내용 돌아보기

앞의 열한 단원에서는 증거를 질량 함수 $m$으로 씁니다. 질량은 여러 후보 집합(초점 요소)에 배분되고, 각 초점 요소의 질량 합은 1입니다. 사건 $A$를 조회할 때 $A$ 안에 완전히 들어 있는 초점 요소의 질량을 더하면 하한 $\operatorname{Bel}(A)$가, $A$와 교차하는 초점 요소의 질량을 더하면 상한 $\operatorname{Pl}(A)$가 얻어집니다(제 1단원). 레이더가 비에 0.6, 전체 집합에 0.4를 주면 비의 하한은 0.6, 상한은 1로 읽히고, 지상국은 맑음에 0.3, 전체 집합에 0.7을 줍니다. 제 4단원은 두 보고의 초점 요소를 짝지어 곱하고 교집합으로 모읍니다. 교집합이 공집합인 질량을 $K=0.6\times0.3=0.18$로 기록하고, 비어 있지 않은 항을 각각 $1-K=0.82$로 나눕니다. 제 7단원부터 제 11단원까지는 우도, 규칙, 관계 표, 최근접 이웃, 네트워크 출력에서 그런 표를 만듭니다.

이 측정값들은 모두 하나의 사건이나 한 쌍의 입력에 대한 계산입니다. 하한과 상한은 사건마다 부분집합 표를 훑고, 충돌 질량은 짝지은 뒤 교집합이 공집합인 부분만 측정합니다. 어느 것도 증거 전체의 불확실성을 나타내는 하나의 수가 아닙니다. 질량이 여러 초점 요소에 흩어져 있으면 어느 초점 요소가 걸렸는지 맞히기 어렵고, 질량이 하나의 큰 초점 요소에 모여 있으면 그 안의 어느 후보가 답인지 맞히기 어렵습니다. 지금까지 이 두 불확실성에는 각자의 정의도, 둘을 한 식에 쓰는 방법도 없었습니다. 초점 요소 내부를 몇 개의 상태로 셀지도 정의되지 않았습니다.

### 지금까지의 한계

- **사건별 측정값**: 레이더가 비에 0.6, 전체 집합에 0.4를 줄 때 제 1단원의 Bel/Pl로는 비의 하한 0.6과 상한 1만 읽히며, 사건을 하나 읽을 때마다 부분집합 표를 훑어야 합니다. 제 4단원에서 지상국과 결합한 뒤 공집합 질량은 0.18입니다. 어느 것도 증거 전체의 불확실성에 대한 측정값이 아닙니다.
- **두 항의 방향이 반대**: 모든 질량을 $\{甲,乙\}$에 주면 라벨 퍼짐은 0, 내부 규모는 1이 됩니다. $\{甲\}$과 $\{乙\}$에 0.5씩 나누면 두 항은 1과 0이 됩니다(12.1). 두 항의 순위가 반대여서 나란히 읽어도 하나의 수가 나오지 않습니다.
- **추출 대상이 다름**: 라벨 퍼짐은 초점 요소 라벨을 추출하고, 내부 규모는 초점 요소를 뽑은 뒤 그 안에 후보가 몇 개 남는지 봅니다. 두 실험은 추출 대상이 달라, 한쪽의 더 세밀한 추정으로 다른 쪽을 채울 수 없습니다. 12.1의 예에서 두 척도의 순위는 반대입니다.
- **내부를 세지 않음**: 앞에서는 초점 요소를 원소의 집합으로만 다루었고, 크기 $k$인 초점 요소 내부에 구별 가능한 상태가 몇 개인지는 정의되지 않았습니다. 12.2에서는 부분집합 수($2^k-1$) 또는 순열 수를 $g(A)$에 넣지만, 두 기준은 서로 다른 값을 줍니다.

### 이 단원의 통찰

- **내부 상태 수**: 크기 $k$인 집합에는 $2^k-1$개의 공집합이 아닌 부분집합이 있습니다. 이 수를 $g(A)$로 삼아 $H_g$의 로그 항에 넣으면, 두 번째 항의 크기는 각 초점 요소의 $g(A)$가 결정합니다.
- **두 항의 공존**: $H(m)$은 초점 요소 라벨이 어떻게 분포하는지 세고, 내부 로그 항 $\sum_A m(A)\log_2 g(A)$는 각 초점 요소 내부에 구별 가능한 상태가 얼마나 있는지 셉니다. $H_g$에 넣으면 두 항이 한 식에서 더해지므로 별도의 합치는 함수를 고를 필요가 없습니다. $N(m)$은 $g(A)=|A|$일 때의 내부 항일 뿐이며 Deng 엔트로피의 내부 항과 같지 않습니다.
- **Deng 엔트로피**: $g(A)=2^{|A|}-1$로 둡니다. 모든 질량을 $\{甲,乙\}$에 주면 $\log_2 3\approx1.585$비트이고, 두 단일 원소로 나누면 $H=1$, $N=0$이 되어 두 항의 순위가 반대입니다.
- **순서 있는 사건**: 대신 길이 $k$인 순서 있는 사건에 들어 있는 모든 공집합이 아닌 부분 순열의 수 $\sum_{j=1}^k k!/(k-j)!$를 씁니다. 甲, 乙, 甲乙, 乙甲으로 모두 4개의 내부 상태가 되고, 같은 원소 쌍에서 2비트가 나옵니다.
- **최적 분포**: 허용되는 초점 요소족 위에서 $Z=\sum_A g(A)$, $p_g(A)=g(A)/Z$라 두면 $H_g$는 $\log_2 Z$에서 $m$과 $p_g$의 KL 발산을 뺀 것과 같으므로, 최댓값은 $\log_2 Z$입니다.

!!! important "핵심 공식"
    $$H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$$

    Deng 엔트로피는 $g(A)=2^{|A|}-1$, RPS 엔트로피는 공집합이 아닌 부분 순열의 수를 취합니다.

### 경계와 비용

- **관례**: 양의 질량을 가진 초점 요소에 대해서만 합합니다. 섀넌 엔트로피, 비특이성, 순열 집합 엔트로피는 질량 0인 항을 자동으로 건너뛰지만, `deng_entropy`와 `information_var`는 입력에서 질량 0인 자리표시 항을 먼저 제거해야 하고, 그렇지 않으면 `ValueError`를 발생시킵니다. 로그의 밑은 2, 단위는 비트이며, $g(A)$는 사용자가 줍니다.
- **기준**: 같은 이원 초점 요소라도 질량이 모두 거기 모여 있을 때 집합으로 세면 1.585비트, 순열로 세면 2비트입니다. 두 증거는 같은 기준에서만 비교할 수 있습니다.
- **상한은 초점 요소족에 의존**: 세 원소에서는 집합 쪽 내부 상태가 모두 19개, 순열 쪽은 117개로 상한은 4.2479비트와 6.8704비트입니다. 하나의 삼원소 집합만 쓰면 $\log_2 7$로 집합 쪽 상한 $\log_2 19$보다 1.4406비트 적습니다. 실제로 일부 초점 요소만 나타나면 허용된 초점 요소로 $Z$를 다시 계산합니다.
- **세 척도는 강조점이 다름**: 같은 양의 세 가지 근사가 아닙니다. 12.1의 예에서 라벨 퍼짐과 내부 규모의 순위가 반대이고, 순서 있는 사건을 순열로 세면 같은 이원 초점 요소의 엔트로피가 1.585비트에서 2비트로 바뀝니다(12.2). 순열 사이의 결합과 그래프 초점 요소는 다음 단원으로 남깁니다.

!!! warning "흔히 빠지는 함정"
    부분집합 수나 순열 수를 취하면 엔트로피가 달라집니다. 같은 이원 초점 요소라도 질량이 모두 거기 모여 있을 때 집합으로 세면 1.585비트, 순열로 세면 2비트입니다. 비교하기 전에 세는 기준을 통일하세요.

## 12.1 두 가지 다른 확률 문제 {#_1}

각 척도는 하나의 확률 실험에 대응합니다. 이 절에서는 먼저 둘을 분리합니다. 하나는 초점 요소 라벨을 추출하고, 다른 하나는 초점 요소를 뽑은 뒤 그 안에 후보가 몇 개 남는지 봅니다. 초점 요소는 비어 있지 않고 질량은 정규화되어 있다고 가정합니다. 로그의 밑은 2이고 단위는 비트입니다. 양의 질량을 가진 초점 요소에 대해서만 합합니다. 초점 요소 라벨 자체를 한 번의 추출 결과로 보면, 섀넌 엔트로피는 라벨이 퍼진 정도를 측정합니다.

$$
H(m)=-\sum_A m(A)\log_2 m(A).
$$

가중 Hartley 비특이성은 초점 요소 하나가 얻어진 뒤, 그 안의 후보를 구별하는 데 필요한 로그 규모를 계산합니다.

$$
N(m)=\sum_A m(A)\log_2 |A|.
$$

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.stat.moment import shannon_entropy, nonspecificity, deng_entropy, rps_entropy
>>> pair = Evidence({Element({"甲", "乙"}): 1.0})
>>> split = Evidence({Element({"甲"}): 0.5, Element({"乙"}): 0.5})
>>> for item in (pair, split):
...     print([round(float(f(item)), 3) for f in (shannon_entropy, nonspecificity, deng_entropy)])
[0.0, 1.0, 1.585]
[1.0, 0.0, 1.0]

```

첫 행에는 초점 요소가 하나뿐이므로 $H=0$입니다. 이 초점 요소는 원소 둘을 포함하므로 $N=\log_2 2=1$입니다. 둘째 행에서는 두 초점 요소가 같은 확률로 나타나므로 $H=1$입니다. 각 초점 요소가 원소를 하나만 포함하므로 $N=0$입니다. 셋째 열은 다음 절의 Deng 엔트로피입니다. [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) · [Dubois와 Prade 1987](https://doi.org/10.1016/0165-0114%2887%2990088-1)

[![섀넌 엔트로피와 비특이성은 이원 초점 요소와 두 단일 원소의 순위를 반대로 매긴다.](../../assets/entropy.png){ .lesson-figure }](../../assets/entropy.png)

## 12.2 내부 구조를 식에 넣기 {#_2}

두 항이 분리되어 있으면 증거를 평가할 때 실험을 직접 하나 골라야 합니다. 하나의 식에 쓰려면 내부 상태 수가 어디서 오는지 먼저 밝혀야 합니다. 크기 $k$인 집합에는 $2^k-1$개의 공집합이 아닌 부분집합이 있습니다. Deng 엔트로피는 이 수를 정보량 정의에 넣습니다. 고른 내부 상태 수를 $g(A)$로 나타내고 아래 식을 전개하면, 앞의 섀넌 항과 내부 상태 수의 로그를 질량으로 가중한 항이 보입니다. 여기서 내부 항 $\sum_A m(A)\log_2 g(A)$는 $g(A)=|A|$일 때 $N(m)$과 같습니다. Deng 엔트로피는 $g(A)=2^{|A|}-1$을 취하며, 그 내부 항은 $N(m)$과 다릅니다.

$$
H_g(m)=-\sum_A m(A)\log_2\frac{m(A)}{g(A)}
=H(m)+\sum_A m(A)\log_2 g(A).
$$

$g(A)=2^{|A|}-1$로 두면 이원 집합의 세 공집합이 아닌 부분집합은 甲, 乙 두 단일 원소와 집합 자체입니다. 모든 질량이 그 집합에 모여 있을 때 Deng 엔트로피는 $\log_2 3\approx1.585$비트입니다. 중복 원소가 없는 순서 있는 사건에서 공집합이 아닌 부분 순열을 모두 세면, 길이 $k$인 사건은 $\sum_{j=1}^k k!/(k-j)!$개의 상태를 줍니다. 甲, 乙, 甲乙, 乙甲으로 모두 네 개이므로 2비트입니다. 이 선택은 척도가 초점 요소 내부의 구조를 어떻게 보는지를 보여 줍니다. [Deng 2016](https://doi.org/10.1016/j.chaos.2016.07.014) · [Chen과 Deng의 순열 집합 엔트로피](https://doi.org/10.1080/03610926.2023.2173975)

```pycon
>>> ordered = Evidence({Element(("甲", "乙")): 1.0})
>>> round(rps_entropy(ordered), 3)
2.0
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution, max_rps_entropy_distribution
>>> unordered_max = max_deng_entropy_distribution(2)
>>> ordered_max = max_rps_entropy_distribution(2)
>>> sorted(round(v, 3) for v in unordered_max.values())
[0.2, 0.2, 0.6]
>>> sorted(round(v, 3) for v in ordered_max.values())
[0.1, 0.1, 0.4, 0.4]

```

## 12.3 최대 엔트로피일 때 초점 요소의 질량은 내부 상태 수에 따라 어떻게 변하는가 {#_3}

두 증거를 비교하는 것 외에도 이 장에는 아직 하나의 최적화 문제가 남아 있습니다. 초점 요소족이 정해졌을 때 어떤 질량 분포가 가장 불확실한가 하는 문제입니다. 허용되는 유한한 초점 요소족과 양수 $g(A)$를 고정합니다. $Z=\sum_A g(A)$라 하고 $p_g(A)=g(A)/Z$라 둡니다. $g(A)=Zp_g(A)$를 다시 대입하면

$$
H_g(m)=\log_2 Z-D_{\mathrm{KL}}(m\Vert p_g).
$$

가 됩니다. 여기서

$$
D_{\mathrm{KL}}(m\Vert p_g)=\sum_{A:\,m(A)>0}m(A)\log_2\frac{m(A)}{p_g(A)}.
$$

입니다. 여기의 KL 발산은 밑이 2이고, 음이 아니며, 두 분포가 같을 때만 0입니다. 따라서 최댓값은 $\log_2 Z$이고, 최적 질량은 상태 수에 비례합니다. 두 원소일 때 세 공집합이 아닌 집합 초점 요소의 $g$는 차례로 $1$, $1$, $3$이라 $Z=5$이고, 순열의 가중치는 $1$, $1$, $4$, $4$라 $Z=10$입니다. 따라서 집합 분포의 정규화 분모는 5, 순열 분포의 분모는 10입니다. [최대 순열 집합 엔트로피](https://arxiv.org/abs/2203.11941) · [일반화 정보 엔트로피와 정보 차원에 관한 Zhan 등의 연구](https://doi.org/10.1016/j.chaos.2024.114976)

## 12.4 한 초점 요소의 엔트로피와 전체 틀의 상한 {#maximum}

앞 절의 최적 분포는 초점 요소족이 이미 정해져 있다고 가정합니다. 초점 요소족을 열어 두면 상한은 틀의 규모에 대한 함수가 됩니다. 세 원소가 하나의 초점 요소를 이루고 질량이 1이라고 합시다. 이 초점 요소는 7개의 공집합이 아닌 부분집합을 가지며, Deng 엔트로피는 $\log_2 7$입니다. 질량을 틀의 임의의 공집합이 아닌 부분집합에 배분할 수 있다면 상한은 얼마나 더 올라갈까요?

| 초점 요소 크기 | 집합 수 × 집합당 상태 수 | 순열 수 × 순열당 상태 수 |
| --- | ---: | ---: |
| 1 | 3 × 1 | 3 × 1 |
| 2 | 3 × 3 | 6 × 4 |
| 3 | 1 × 7 | 6 × 15 |
| 합계 | 19 | 117 |

집합 열은 다른 방법으로도 셀 수 있습니다. 초점 요소 $S$를 고르고, 그 안에서 공집합이 아닌 $T$를 고릅니다. 각 원소에는 세 가지 행선지가 있습니다. $S$ 밖, $S$ 안이지만 $T$ 밖, $T$ 안입니다. $T$가 공집합인 경우를 빼면 $3^n-2^n$을 얻습니다. $S$ 밖을 $-1$(거짓), $S$ 안이지만 $T$ 밖을 $1$(참), $T$ 안을 $0$(반쯤 참)이라 적으면 [최대 Deng 엔트로피의 삼진 부호화](../structure.md)에서 각 행에 0이 적어도 하나 있어야 하는 이유를 알 수 있습니다. 이 제약은 여기의 세기 문제에서 나오며, 일상 관측을 기록할 때는 완전히 참이거나 거짓인 판단을 그대로 둘 수 있습니다.

세 가지 확인 방법을 비교합니다. 먼저 표의 합계에 로그를 취하고, 다음으로 원소 수만 넘겨 상한을 구하고, 마지막으로 상한에 도달하는 분포를 생성해 항별로 엔트로피를 계산합니다.

```pycon
>>> import math
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> [round(math.log2(count), 4) for count in (19, 117)]
[4.2479, 6.8704]
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(deng_entropy(max_deng_entropy_distribution(3)), max_deng_entropy(3))
True
>>> math.isclose(rps_entropy(max_rps_entropy_distribution(3)), max_rps_entropy(3))
True
>>> round(max_deng_entropy(3) - math.log2(7), 4)
1.4406

```

하나의 삼원소 집합만 쓰면 집합 쪽 상한보다 약 1.44비트 적습니다. [max_deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy)와 [max_rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy)를 대조해 어느 쪽이 거듭제곱의 차를 쓰고 어느 쪽이 길이로 재귀하는지 보세요. 실제로 표의 일부 초점 요소만 나타날 수 있다면 허용된 초점 요소로 $Z$를 다시 계산합니다.

## 12.5 정보량 분산과 온도 변환 {#temperature}

Deng 엔트로피는 각 초점 요소의 정보량을 질량으로 가중한 평균입니다. 같은 평균이 항별 값이 크게 다른 분포에서도 나올 수 있습니다. A와 AB가 각각 절반의 질량을 가진다고 합시다. 공집합이 아닌 부분집합 수로 고르게 나누면 A의 단위 질량은 $1/2$, AB는 $1/6$입니다. 둘에 각각 음의 로그를 취하면 정보량 차이는 $\log_2 3$비트입니다. 가중치가 같을 때 정보량 분산은 정확히 이 차의 제곱을 4로 나눈 것입니다.

```pycon
>>> from dstz.math.stat.moment import information_var
>>> from dstz.evpiece import temperature_transformation
>>> single, pair = Element({'A'}), Element({'A', 'B'})
>>> source = Evidence({single: 0.5, pair: 0.5})
>>> round(information_var(source), 4)
0.628
>>> for exponent in (0, 1, 2):
...     changed = temperature_transformation(source, exponent)
...     print(exponent, round(changed[single], 3), round(information_var(changed), 4))
0 0.25 0.0
1 0.5 0.628
2 0.75 1.8841

```

`temperature_transformation`는 각 내부 상태의 질량을 먼저 $t$제곱한 뒤 상태 수를 곱하고 정규화합니다. 따라서 이 예에서는

$$
m_t(\{A\})=\frac{(1/2)^t}{(1/2)^t+3(1/6)^t}=\frac{3^t}{3^t+3}.
$$

$t=2$일 때 두 초점 요소의 질량은 각각 0.75와 0.25이고, 단위 질량의 비는 $0.75/(0.25/3)=9$입니다. 정보량 분산은 $0.75\times0.25\times(\log_2 9)^2\approx1.8841$입니다. $t=0$일 때 네 내부 선택은 같은 가중치를 가져 정보량 분산이 0으로 내려갑니다. 앞의 이원 틀 전체의 최대 엔트로피 분포를 복원하려면 단일 원소 초점 요소 $\{B\}$도 더해야 합니다. 그것을 양의 질량으로 입력에 더한 뒤 0제곱을 취해 보세요. [온도 변환 논문](https://doi.org/10.1016/j.physa.2026.131662) · [정보량 분산 소스](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

## 12.6 연습: 최대 엔트로피를 먼저 구하고 순서를 잊으면 무엇이 나오는가 {#forget-order}

내부 상태를 어떻게 세는지가 $g(A)$를 정하고 위에서 계산한 상한도 정합니다. 순서 있는 분포를 집합으로 다시 투영하는 것은 두 세기 방식이 같은 수를 주는지 확인하는 일이 됩니다. 두 원소로 돌아갑니다. 앞의 `ordered_max`에 있는 각 순열을 집합으로 바꿉니다. 두 순서가 같은 집합으로 바뀌면 먼저 두 질량을 더한 뒤 Deng 엔트로피를 계산합니다. 결과가 `unordered_max`의 엔트로피와 같을 것이라고 예상합니까?

```pycon
>>> projected = Evidence()
>>> for order, weight in ordered_max.items():
...     key = Element(set(order.value))
...     projected[key] = projected.get(key, 0.0) + weight
>>> sorted(round(weight, 3) for weight in projected.values())
[0.1, 0.1, 0.8]
>>> round(deng_entropy(projected), 4), round(deng_entropy(unordered_max), 4)
(2.1899, 2.3219)

```

**해답.** 두 순서를 합치면 내부 상태가 네 개이고, 통합 후 이원 집합이 $8/10$을 차지합니다. 집합으로 직접 세면 그것은 $3/5$만 차지합니다. 차이 0.1320비트는 투영한 분포의 집합 쪽 최적 분포에 대한 KL 발산과 정확히 같습니다. 이 생각을 그래프로 확장하려면 먼저 꼭짓점 라벨을 구별할지, 간선에 방향이 있는지, 동형 그래프를 통합할지 정해야 합니다. 정하기에 따라 $g(A)$가 달라집니다.

[정보량 사용법](../functions/math/stat/moment.md)에서 [deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy)와 [rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy)로 이어 가며 내부 상태의 세기 방식을 비교해 보세요. 이어서 [max_entropy_distribution](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution)을 읽고 사건 생성기가 가중치를 어떻게 정하는지 확인해 보세요.

섀넌 엔트로피, 비특이성, Deng 엔트로피, RPS 엔트로피는 여기서 비교할 수 있지만 서로를 대체할 수는 없습니다. 남은 문제는 초점 요소 자체에 있습니다. 집합 기준의 세기는 여전히 초점 요소를 집합으로 다루므로 원소에 순서도, 연결 관계도 없습니다. 순열 세기는 내부 상태와 엔트로피에만 쓰고, 순열 사이의 결합과 그래프 초점 요소는 다음 단원으로 남깁니다.

## 12.7 관련 자료 {#resources}

- **공개 강의**　[MIT 6.441 정보 이론 강의 노트](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/pages/lecture-notes/)의 제 1장은 엔트로피에서 발산까지 다룹니다. 2.1절의 부등식을 읽은 뒤 최대 엔트로피 유도로 돌아가서 등호가 성립하는 조건을 찾아보세요.
- **무료 책**　MacKay의 [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html) 제 2장은 확률에서 시작합니다. 처음의 두 증거를 두 출처로 보고, 한 번의 추출로 얻은 초점 요소 라벨을 기록하는 데 각각 몇 비트가 필요한지 생각해 보세요.
- **교과서**　[Cover와 Thomas의 정보 이론 교과서](https://doi.org/10.1002/047174882X.ch2)의 제 2장 “엔트로피, 상대 엔트로피, 상호정보량”을 읽어 보세요. 먼저 질량에 따라 초점 요소를 하나 뽑고, 그다음 그 내부 상태에서 균일하게 하나를 뽑습니다. 엔트로피의 연쇄 법칙으로 유도해 두 번의 추출이 각각 $H_g$의 어느 항에 해당하는지 확인해 보세요.
- **Python으로 다시 계산**　[SciPy의 `entropy`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.entropy.html)로 마지막 문제를 확인합니다. 두 분포를 甲, 乙, 甲乙 순으로 배열하고, 투영한 분포를 먼저, 최대 엔트로피 분포를 다음에 넘깁니다. `base=2`를 지정하면 결과의 단위는 비트입니다.

```python
from scipy.stats import entropy

print(entropy([0.5, 0.5], base=2))  # 1.0
print(round(entropy([0.1, 0.1, 0.8], [0.2, 0.2, 0.6], base=2), 4))  # 0.132
```

## 12.8 참고문헌 (References) {#references}

1. C. E. Shannon (1948). [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal*, 27(3), 379–423.
2. Didier Dubois, Henri Prade (1987). [Properties of measures of information in evidence and possibility theories](https://doi.org/10.1016/0165-0114%2887%2990088-1). *Fuzzy Sets and Systems*, 24(2), 161–182.
3. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
4. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
5. Jixiang Deng, Yong Deng (2022). [Maximum entropy of random permutation set](https://doi.org/10.1007/s00500-022-07351-x). *Soft Computing*, 26(21), 11265–11275. [arXiv:2203.11941v1](https://arxiv.org/abs/2203.11941v1).
6. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
7. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
8. Xingyuan Chen, Tianxiang Zhan, Yong Deng (2026). [Temperature-controlled power normalization of belief function](https://doi.org/10.1016/j.physa.2026.131662). *Physica A: Statistical Mechanics and its Applications*, 696, 131662.
9. David J. C. MacKay (2003). [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html). *Cambridge University Press*, 22–40.
10. Thomas M. Cover, Joy A. Thomas (2005). [Entropy, Relative Entropy, and Mutual Information](https://doi.org/10.1002/047174882X.ch2). *Wiley*, 13–55.

[다음 단원　집합에서 순열과 그래프 집합으로](graphset.md) · [학습 경로](index.md)
