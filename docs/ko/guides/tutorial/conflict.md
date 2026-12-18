# 5　충돌, 신뢰성 및 중복 정보원

!!! abstract "단원 핵심"
    - **문제**: 대응시킨 뒤의 공집합 질량 0.18은 무엇을 뜻하며, 충돌이라고 할 수 있는가? 정보원이 중복되거나 틀이 불완전할 때 같은 표를 어떻게 읽어야 하는가?
    - **길잡이**: 공집합 질량은 어디로 갈 수 있고, 각 행선지는 충돌을 어디로 옮기는가? 공집합의 크기, 두 증거의 피그니스틱 확률 분포(BetP 벡터) 사이 거리, Jousselme 거리는 각각 무엇을 재는가? 그중 하나만으로 충돌의 존재를 판정할 수 있는가? 같은 기록을 두 번 전달할 때 왜 독립 정보원으로 셀 수 없는가?
    - **방법**: 공집합 질량의 네 행선지를 비교하고, Liu의 $\operatorname{difBetP}$와 Jousselme 거리로 각각 측정하며, $m(\Omega)>0$일 때는 신중한 접속 결합으로 중복 정보원을 제거한다.
    - **경계**: 충돌 측정과 처리는 분리한다. 배분은 정보원 묶음에 의존하고 할인 계수는 외부에서 주어진다. Dempster 정규화 규칙은 $K=1$일 때 정의되지 않지만, 공집합을 남기거나 다른 처리 규칙을 쓰면 계속 계산할 수 있다.

**단원 구성**

```mermaid
mindmap
  root((충돌, 신뢰성, 중복 정보원))
    5.1 네 가지 행선지
      공집합에 남김과 전체 집합으로 이동
      합집합에 주기와 비례 재분배
    5.2 결합 순서
      쌍별 결합은 배분을 바꿈
      여러 정보원을 한 번에 전달
    5.3-5.5 공존, 열린 틀, 위상
      공존할 수 있으면 충돌은 논쟁이 아님
      공집합은 틀이 불완전함을 뜻할 수 있음
      복소 질량의 합과 크기를 구분
    5.6-5.7 중복 제거와 할인
      신중한 접속 결합은 더 작은 가중치를 취함
      반복 입력은 증폭되지 않음
      할인은 중복 제거를 대신하지 못함
```

### 이전 내용 복습

4단원에서는 두 보고의 후보 집합을 하나씩 짝지어 곱하고, 곱을 교집합별로 모았다. 레이더는 비에 0.6, 전체 집합에 0.4를 주었고, 지상국은 맑음에 0.3, 전체 집합에 0.7을 주었다. 네 쌍의 곱 중 교집합이 공집합인 한 쌍이 $K=0.6\times0.3=0.18$을 만들고, 나머지 세 쌍은 교집합에 따라 비 0.42, 맑음 0.12, 전체 집합 0.28로 배정되었다. 양립 조건 아래에서 비공집합 항들을 $1-K=0.82$로 나누면 비의 질량은 $0.42/0.82\approx0.5122$가 된다. 4단원은 이접 결합으로 교집합을 합집합으로 바꾸는 방법도 보여 주었으며, 이 예에서는 전체 집합 1만 얻었다.

4단원은 공집합 질량을 다루는 두 가지 방법만 보여 주었다. 비정규화 접속 결합은 공집합에 남기고, Dempster 규칙은 공집합 항을 분자에서 빼고 비공집합 질량 합계 $1-K$를 분모로 쓴다. $0.18$ 자체가 무엇을 뜻하는지, 충돌로 볼 수 있는지, 이 두 방법 외에 어떤 배치가 있는지는 답하지 않았다. 또한 쌍별 곱은 독립 추출을 요구하므로 중복 정보원이나 신뢰성의 영향을 둘 자리가 없었다. 이 장은 먼저 공집합 질량의 네 행선지를 비교하고, 이어서 이러한 정보원 문제를 다룬다.

### 이전 내용의 한계

- **충돌의 의미와 행선지가 정해지지 않음**: 4단원은 정규화로 공집합을 없애는 방법과 비정규화로 공집합에 남기는 방법만 보여 주었다. 대응 후 공집합 0.18이 무엇을 뜻하는지, 충돌이라 부를 수 있는지, 전체 집합으로 옮기거나 합집합에 주거나 비례 배분하는 일을 언제 써야 하는지에 대한 근거가 없었다.
- **독립성과 중복 정보원**: 쌍별 곱은 정보원이 독립일 때만 성립한다. 두 장치가 같은 기록을 읽으면 같은 지지를 두 번 세게 된다. a와 b가 각각 0.5일 때 Jousselme 거리(및 뒤에서 다룰 $\operatorname{difBetP}$)는 0이지만, 쌍별 충돌은 $2\times0.5\times0.5=0.5$이다.
- **정규화가 주장을 증폭함**: A는 a에 0.99, c에 0.01을 주고, B는 b에 0.99, c에 0.01을 준다. 양립 질량은 $1-K=0.0001$이고, 정규화하면 $m(\{c\})=1$이 된다. $K=1$이면 분모가 0이므로 규칙이 정의되지 않는다(4.2, 4.3).

[![두 비대각 결과가 각각 충돌에 0.25씩 기여한다.](../../assets/pairing.png){ .lesson-figure }](../../assets/pairing.png)

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conflict_mass, jousselme_distance
>>> a, b, ab = Element({"a"}), Element({"b"}), Element({"a", "b"})
>>> same = Evidence({a: 0.5, b: 0.5})
>>> conflict_mass(same, same), jousselme_distance(same, same)
(0.5, 0.0)

```

`conflict_mass`는 두 초점 요소 질량의 쌍별 곱 가운데 두 초점 요소의 교집합이 공집합인 부분의 합을 잰다. 독립성이 성립하는지는 따로 판단해야 한다. Jousselme 거리는 먼저 두 질량 벡터를 비교한 다음, 교집합과 합집합의 비로 겹치는 초점 요소에 유사도를 준다. Weiru Liu는 두 양을 함께 살펴보는데, 하나는 공집합 질량이고 다른 하나는 두 증거의 피그니스틱 확률(BetP, 6단원에서 정의) 분포 사이 거리이다.

$$
\operatorname{difBetP}(m_1,m_2)=\max_{A\subseteq\Omega}\left|\operatorname{BetP}_1(A)-\operatorname{BetP}_2(A)\right|,
$$

여기서 $\operatorname{BetP}_i(A)=\sum_{x\in A}\operatorname{BetP}_i(\{x\})$이다. 두 값이 모두 주어진 문턱값을 넘을 때만 충돌로 판정한다. 이 예에서 두 BetP 분포는 같으므로 $\operatorname{difBetP}=0$이고, 여기서 따로 계산한 Jousselme 거리도 0이다. 대조적으로 4.1의 레이더와 지상국은 BetP가 각각 비 0.8/맑음 0.2와 비 0.35/맑음 0.65이며, $\operatorname{difBetP}=0.45$이고 $K=0.18$이다. 두 숫자는 서로 다른 측면을 본다. [Liu 2006](https://doi.org/10.1016/j.artint.2006.05.002) · [Jousselme, Grenier, Bossé 2001](https://doi.org/10.1016/S1566-2535%2801%2900026-4)

### 이 단원의 통찰

- **공집합 질량은 배치할 수 있다**: 5.1은 서로 배타적인 단일 원소를 지지하며 교집합이 공집합인 두 증거로 네 행선지를 비교한다. 비정규화 접속 결합은 공집합에 남기고, Yager는 전체 집합에 주며, Dubois–Prade는 합집합에 주고, PCR5는 비례 배분한다.
- **c의 Pl이 1인 것은 Yager뿐**: 나머지 세 규칙에서는 0이다. 충돌 측정과 처리는 분리되어 있고, 처리만으로 결론이 바뀐다.
- **독립성은 따로 다룬다**: 전달과 복사는 독립성을 무너뜨린다. Denœux의 신중한 접속 결합은 먼저 양쪽을 같은 단순 지지 함수들로 분해하고, 같은 인자에는 더 작은 가중치를 취하므로 중복 입력이 증폭되지 않는다(5.6).
- **세 계층의 분업**: 측정, 중복 제거, 할인은 각자 역할이 다르며 하나의 계수로 대신할 수 없다.

!!! important "핵심 결론"
    세 개념의 정의는 다르다. 같은 두 보고에 대해 $K=0.5$이지만, 두 BetP 분포 사이 거리와 Jousselme 거리는 모두 0이다.

### 경계와 비용

- **같은 틀**: 공집합 질량과 $\operatorname{difBetP}$는 모두 같은 틀에서 계산해야 한다. 중복 정보원에서는 공집합 질량이 증폭된다. 두 피그니스틱 확률 분포가 같아 $\operatorname{difBetP}=0$일 때 $K=0.5$는 쌍별 결합의 출력일 뿐이며, Liu 2006에 따르면 충돌을 이루지 않는다.
- **모든 정보원을 한 번에 투입**: PCR6과 PCR5의 반복 적용은 결과가 다르다. 세 정보원에서는 묶는 방식에 따라 충돌이 어느 쪽으로 돌아가는지가 바뀐다(5.2).
- **신중한 접속 결합의 조건**: 분해에는 같은 틀과 전체 집합 질량이 엄격히 양수라는 조건이 필요하다. 정준 가중치는 1을 넘을 수 있고, 직접적인 확률 해석은 보통의 단순 지지 함수에만 적용된다(5.6).
- **할인과 공집합**: 할인 계수는 데이터에서 도출되지 않는다. 공집합은 틀이 가능성을 다 열거하지 못했음을 뜻할 수도 있다(5.4절). 정규화에서 어느 합계로 나누는지는 6.1절에서 다루며, 비공집합 합계로 BetP를 구하고 충돌 확인을 위해 원래 표는 보존한다.
- **인계 경계**: 이 단원은 상·하계, 행선지, 판별 기준을 인계하며, 행동 순위 매기기는 6단원에 남긴다.

!!! warning "흔한 함정"
    같은 기록을 두 번 전달할 때 a와 b가 각각 0.5인 쌍별 충돌 $K=0.5$는 a와 b의 상호 배타성과 중복 계수만 반영하며, 독립된 두 정보원 사이의 충돌로 볼 수 없다. 이 예는 $m(\Omega)=0$이므로 이 구현에서는 정준 분해를 직접 할 수 없다. 이런 증거는 한 부만 남기거나 전용 규칙을 써야 한다. 할인으로 $m(\Omega)>0$을 만들면 증거가 바뀐 것임을 밝히고 매개변수를 보고해야 하며, 중립적인 비교라고 할 수 없다.

## 5.1　하나의 충돌, 네 행선지 {#_1}

충돌 질량을 어떤 집합에 배치하려면 먼저 가장 극단적인 예를 들어 보자. 틀에 서로 배타적인 원자 a, b, c가 있다. 두 증거가 각각 a와 b를 주장한다. 두 초점 요소의 교집합은 공집합이고 충돌 질량은 1이다. 다음 네 규칙을 비교하여 어느 것이 c의 가능성을 남기는지 판단하자.

```pycon
>>> from dstz.evpiece import conjunctive_rule, yager_rule, dubois_prade_rule, pcr5_rule
>>> x, y = Evidence({a: 1.0}), Evidence({b: 1.0})
>>> frame = {"a", "b", "c"}
>>> conjunctive_rule(x, y)[Element(set())]
1.0
>>> yager_rule(x, y, frame=frame)[Element(frame)]
1.0
>>> dubois_prade_rule(x, y)[ab]
1.0
>>> split = pcr5_rule(x, y)
>>> split[a], split[b]
(0.5, 0.5)

```

| 규칙 | 이 쌍의 충돌에 대한 해석 | 부분 충돌일 때 |
| --- | --- | --- |
| 비정규화 접속 결합 | 둘이 동시에 성립할 수 없음을 명시한다 | 공집합에 충돌하는 질량의 곱을 모두 누적한다 |
| Yager | 판단을 철회해 전체 집합 안을 모두 미정으로 둔다 | 합쳐진 충돌을 명시적 전체 집합에 준다 |
| Dubois–Prade 혼합 규칙 | 적어도 충돌한 양쪽이 언급한 후보를 남긴다 | 충돌하는 각 쌍은 각자의 합집합으로, 양립 쌍은 여전히 교집합을 취한다 |
| PCR5 | 다투어진 질량을 양쪽에 비례 배분한다 | 두 질량이 $x,y>0$이면 곱 $xy$ 중 $x^2y/(x+y)$가 첫 항으로 돌아간다 |

이 네 결과 중 c를 포함하는 전체 집합에 충돌을 배정하는 것은 Yager 규칙뿐이므로 c의 Pl은 1이다. Dubois–Prade 규칙은 이 충돌을 {a,b}에 배정하므로 c의 Pl은 0이다.

이접은 **모든** 쌍에 합집합을 취한다. 한쪽을 {a,b}로 바꾸고 다른 쪽은 {a}로 두면 이접과 Dubois–Prade 혼합 규칙의 차이가 드러난다. 다중 정보원 PCR6은 모든 정보원을 한 번에 넘겨야 하며, 중간에 한 번 충돌을 배분하면 결과가 달라질 수 있다. [Yager 1987](https://doi.org/10.1016/0020-0255%2887%2990007-7) · [Dubois, Prade 1988](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) · [PCR5](https://arxiv.org/abs/cs/0408064) · [PCR6](https://arxiv.org/abs/0806.1797)

## 5.2　한 번의 결합과 쌍별 결합이 다른 이유 {#redistribution}

충돌을 양쪽에 돌려줄 때 각자 얼마를 받는지는 충돌에 참여한 정보원 수에 달려 있고, 결합 순서가 그 수를 바꾼다. 세 독립 정보원이 모든 질량을 각각 a, a, b에 할당한다. PCR6은 충돌 곱을 각 정보원이 충돌에 참여한 질량에 비례해 배분한다. 세 질량이 모두 1이므로 정보원마다 $1/3$을 받고, 그중 둘이 a에 해당하므로 합계는 $2/3$이다. a를 지지하는 두 보고를 먼저 결합하면 중간 결과에 a의 질량 1만 남아 원래 정보원 수를 반영할 수 없다. 그것을 b와 결합하면 양쪽이 각각 $1/2$을 받는다. 두 정보원의 PCR6은 PCR5와 같으므로 아래에서는 PCR5를 두 번 적용해 쌍별 결합을 보인다.

```pycon
>>> from dstz.evpiece import pcr6_rule, mean_rule, disjunctive_rule, florea_rule
>>> round(pcr6_rule(x, x, y)[a], 4), pcr5_rule(pcr5_rule(x, x), y)[a]
(0.6667, 0.5)
>>> uncertain = Evidence({ab: 1.0})
>>> for rule in (conjunctive_rule, disjunctive_rule, mean_rule, florea_rule):
...     result = rule(x, uncertain)
...     print([result.get(k, 0.0) for k in (a, ab)])
[1.0, 0.0]
[0.0, 1.0]
[0.5, 0.5]
[1.0, 0.0]

```

뒤의 네 줄은 양립하는 a와 ab로 바꾼 경우이다. 교집합은 a를 남기고, 합집합은 ab를 남기며, 평균은 두 보고 중 하나를 같은 확률로 고르는 것과 같다. Florea의 대칭 가중은 충돌이 0일 때 교집합을 돌려주고, 충돌이 커질수록 합집합의 비중을 높인다. 규칙은 교집합과 합집합을 $m(C)=[(1-K)m_\cap(C)+K m_\vee(C)]/(1-K+K^2)$로 가중한다. 두 번째 보고를 절반은 b, 절반은 ab를 지지하도록 바꾸면 충돌은 0.5가 되고 a의 질량은 $(1-0.5)\times0.5/(1-0.5+0.5^2)=1/3$이 된다. [Florea 등](https://doi.org/10.1016/j.inffus.2008.08.007) · [가중치 규약](../coverage.md)

```pycon
>>> partial = Evidence({b: 0.5, ab: 0.5})
>>> round(florea_rule(x, partial)[a], 4)
0.3333
>>> round(jousselme_distance(x, uncertain), 4), jousselme_distance(x, y)
(0.7071, 1.0)

```

마지막 줄은 초점 요소가 각각 단일 원소인 두 보고를 비교한다. 이때 거리의 제곱은 1에서 교집합과 합집합의 비를 뺀 값이다. a와 ab의 교집합과 합집합의 비는 1/2이고, a와 b는 0이다. 서로 다른 두 집합이라도 공통 원소가 있으면 그 겹침을 거리에 드러낸다.

## 5.3　두 서술이 동시에 성립할 수 있을 때 {#overlap}

위의 네 행선지는 모두 a와 b가 상호 배타적이라고 가정한다. 두 서술이 본래 공존할 수 있다면 교집합이 공집합이라는 전제가 성립하지 않고, 충돌 질량도 실제 논쟁을 가리키지 않는다. a와 b를 “부서지기 쉬움”과 “냉장 필요”로 바꾸어 보자. 두 센서가 각각 하나씩 확인한다. 이때 교집합이 공집합이라는 판단은 여전히 성립하는가?

Dezert와 Smarandache의 DSmT는 명제에서 출발하여 교집합과 합집합으로 만든 식을 유지할 수 있다. 자유 모델은 두 항목의 교집합을 남기고, 혼합 모델은 영역 제약에 따라 일부 경우를 배제할 수 있다. 원문을 읽을 때는 먼저 모델이 어떤 교집합을 공집합으로 정했는지 찾고, 그다음 결합 규칙을 살펴본다. [DSmT 입문](https://arxiv.org/abs/0903.0279) 아래 예에서는 먼저 명제를 배타적인 포장 상태로 세분한 다음, 세분한 틀에서 보통 집합 교집합과 Dempster 규칙으로 계산한다. DSmT 자유·혼합 모델의 결합 공식은 이 페이지에서 전개하지 않는다.

이 작은 예는 네 가지 배타적인 포장 상태로 이해할 수 있다. 세 상태에는 지지가 있고, 네 번째인 “둘 다 아님”은 두 센서가 모두 배제해 질량이 0이다. 각 원자는 완전한 서술이며, 두 센서가 각각 그중 둘을 남긴다. 이렇게 하면 보통 집합 연산으로 대조할 수 있다.

```pycon
>>> fragile = Element({"只易碎", "两者兼有"})
>>> chilled = Element({"只需冷藏", "两者兼有"})
>>> sensor_one = Evidence({fragile: 1.0})
>>> sensor_two = Evidence({chilled: 1.0})
>>> conflict_mass(sensor_one, sensor_two)
0.0
>>> ds_rule(sensor_one, sensor_two)[Element({"两者兼有"})]
1.0

```

네 번째 상태인 “둘 다 아님”은 코드의 틀에 나타나지 않으므로 질량 0을 준 것과 같다. 업무 규칙이 정말로 “둘 다”를 금지한다면 이 상태를 빼면 충돌은 1로 돌아간다. 이 예에서 결과를 바꾸는 것은 어떤 상태를 허용하느냐이다. 앞의 PCR5는 주어진 틀 안에서 이미 발생한 충돌을 배분한다.

## 5.4　후보가 빠졌을 수 있을 때 공집합은 무엇을 뜻하는가 {#open-world}

공집합 질량에는 또 다른 기원이 있다. 불가능하다고 판정한 것이 아니라 틀이 열거하지 못했다는 뜻이다. 두 분류 담당자가 a와 b에서 거점을 고르지만 실제로는 아직 등록되지 않은 거점이 하나 더 있다. 합계가 1인 두 표를 생각하자. 첫 표는 하나의 정보원에서 왔고 틀 밖의 가능성에 0.2를 남긴다. 둘째 표는 닫힌 세계의 두 정보원에서 왔으며, 하나는 a만 지지하고 다른 하나는 b에 0.2를 주고 나머지는 남긴다. 접속 결합으로 이 두 기원을 구별할 수 있는가?

```pycon
>>> empty = Element(set())
>>> outside = Evidence({empty: 0.2, a: 0.8})
>>> disagreement = conjunctive_rule(x, Evidence({b: 0.2, ab: 0.8}))
>>> outside == disagreement
True

```

[일반화 증거 이론](https://doi.org/10.1007/s10489-015-0661-2)의 열린 세계 해석에서 첫 표의 공집합 항은 틀이 불완전함을 나타낸다. 둘째 표의 0.2는 상호 배타적인 보고로 거슬러 올라갈 수 있다. 두 표의 양의 질량 항은 같지만 처리는 수집 과정에 달려 있다. 추가 거점 c가 이미 확인되었다면 틀을 명시적으로 확장해 이 항을 c에 배정하고 “a 또는 b에 있음”의 상계를 조회할 수 있다. 이 예는 표현과 의미만 비교한다. `conflict_mass`와 Jousselme 거리는 닫힌 세계 입력을 요구한다. 열린 세계 표에서 이 두 양을 계산하려면 먼저 틀을 확장하거나 공집합 항을 따로 처리해야 한다. [6단원](decisions.md)은 공집합 항을 남긴 표에서 비공집합 합계로 정규화한 BetP를 구하고, 대조로 분모를 1로 한 0.56도 따로 제시한다.

```pycon
>>> from dstz import pl
>>> expanded = Evidence({Element({'c'}): 0.2, a: 0.8})
>>> pl(ab, expanded), pl(Element({'c'}), expanded)
(0.8, 0.2)

```

### 5.4.1　D 수는 미배분 몫을 어떻게 보존하는가 {#d-numbers}

두 평가단이 같은 100점 만점 채점표에서 60점과 90점을 준다. 갑단은 두 점수에 각각 0.4의 지지를 주고 0.2를 미배분으로 남긴다. 을단은 두 점수에 각각 0.5를 준다. 이미 주어진 지지만으로 가중평균하면 두 평가단 모두 75점이다. 이 평균만으로 어느 평가단이 의견을 남겼는지 알 수 있는가?

[D 수 원문](https://arxiv.org/abs/1405.3175v1)의 정의 9는 합계가 1보다 작을 수 있고 후보 서술이 겹칠 수도 있다고 허용한다. 여기서는 식 (16)의 수치 단일점 경우를 택하고 공집합 항을 0으로 둔다. 식 (17)의 적분 표현은 $I(D)=\sum_i b_i v_i$이며, $b_i$는 점수, $v_i$는 그 점수에 배정된 지지량이다.

```pycon
>>> for votes in ([(60, 0.4), (90, 0.4)], [(60, 0.5), (90, 0.5)]):
...     total = sum(weight for score, weight in votes)
...     value = sum(score * weight for score, weight in votes)
...     print(round(1 - total, 1), value, value / total)
0.2 60.0 75.0
0.0 75.0 75.0

```

세 열은 차례로 미배분 몫, 적분값, 배분된 몫으로 계산한 평균이다. 갑단의 적분값은 을단의 75점보다 15점 낮다. 이는 을단과의 산술적 비교일 뿐이며 우연히 $0.2\times75$와 같을 뿐, 미배분 몫 자체가 어떤 점수를 준 것은 아니다. 처음 두 열을 남겨야 “모두가 60점을 줌”과 “지지의 80%만 배분했고 배분된 부분의 평균이 75점”을 구별할 수 있다.

## 5.5　질량 자체가 위상을 가질 때 {#complex}

앞 절들은 모두 질량이 실수이며 항별로 더할 수 있다고 가정했다. [복소 믿음 배정](https://doi.org/10.1007/s10489-019-01617-y)은 질량을 크기와 위상을 가진 복소수로 적는다. Python 복소수로 두 원소 예를 만들어 공집합 질량은 0으로 두고, 두 단일 원소의 허수부가 서로 상쇄되게 한다. “먼저 더한 뒤 크기를 취하기”와 “먼저 크기를 취한 뒤 더하기”를 확인한다.

```pycon
>>> masses = [0.5 + 0.5j, 0.5 - 0.5j]
>>> sum(masses), abs(sum(masses)), round(sum(map(abs, masses)), 4)
((1+0j), 1.0, 1.4142)

```

두 복소 질량의 크기는 모두 1보다 작지만 크기의 합은 $1.4142>1$이므로 크기를 그대로 확률처럼 더할 수 없다. 두 질량을 실수 0.5로 바꾸면 위상차가 사라져 두 순서가 일치한다. 여기서는 Python으로 복소 질량의 제약을 확인한다. DSTZ의 `Evidence`는 실수 질량을 저장한다. [푸리에 변환](spectral.md#fourier)에 나타나는 복소수는 실수 질량에 주파수 인자를 곱해 생긴다.

## 5.6　한 번 전달하면 신뢰가 얼마나 커지는가 {#_2}

여기서 중복 정보원의 결과가 드러난다. 접속 결합은 두 보고가 독립적일 것을 요구하는데, 전달과 복사는 바로 이 조건을 깨뜨린다. 새 보고가 a에 0.6을 배정하고 나머지를 전체 집합에 남긴다. 두 독립 정보원이 모두 이렇게 보고하면 a를 확인할 수 없는 것은 둘 다 전체 집합에 판단을 남긴 경우뿐이므로, a를 명시적으로 지지하는 질량은 $1-0.4^2=0.84$이다. 같은 메시지를 두 번 전달한 것뿐이라면 정보원 기록만으로 중복을 제거할 근거가 이미 있다.

정보원이 부분적으로 겹칠 수 있을 때 Denœux의 신중한 접속 결합은 먼저 양쪽을 같은 단순 지지 함수들로 분해한다. 이 예에서는 인자 하나만 있으면 된다. 그 인자는 전체 집합에 질량 $w=0.4$, $\{a\}$에 질량 $1-w=0.6$을 준다. 독립 접속 결합은 두 가중치를 곱하고, 신중한 접속 결합은 같은 인자에 더 작은 가중치를 취한다. 같은 가중치를 중복 입력해도 최솟값은 그 가중치 자신이다.

```pycon
>>> from dstz.evpiece import cautious_rule, canonical_weights, shafer_discounting
>>> report = Evidence({a: 0.6, ab: 0.4})
>>> round(canonical_weights(report)[a], 2)
0.4
>>> [round(m[a], 2) for m in (ds_rule(report, report), cautious_rule(report, report))]
[0.84, 0.6]
>>> discounted = shafer_discounting(report, 0.8)
>>> round(discounted[a], 2), round(discounted[ab], 2)
(0.48, 0.52)

```

마지막 줄은 신뢰성 할인을 보여 준다. 정보원이 신뢰할 만할 확률이 0.8이고, 신뢰할 수 없을 때는 전체 집합만 지지한다고 하자. 할인 후 a의 질량은 $0.8\times0.6=0.48$, 전체 집합의 질량은 $0.8\times0.4+0.2=0.52$이다. 할인은 개별 정보원의 신뢰성을 나타낸다. 신중한 접속 결합은 여러 정보원 사이의 정보 겹침을 다룬다. 일반 정준 가중치는 1을 넘을 수 있으며, 직접적인 확률 해석은 보통의 단순 지지 함수에만 적용된다. DSTZ의 현재 분해는 같은 틀과 전체 집합 질량이 엄격히 양수라는 조건을 요구한다. [Denœux의 비독립 정보원 결합](https://doi.org/10.1016/j.artint.2007.05.008)

하나의 접속 결합 결과에서 여러 단순 지지를 역으로 구하려면 [정준 분해, 내부 충돌 및 증거 철회](decomposition.md)로 이어 간다.

## 5.7　변형: 사본에 신뢰성 할인을 적용하면 중복 제거를 대신하는가 {#_3}

원본과 신뢰성이 0.8인 사본을 독립 정보원으로 접속 결합하면 중복 제거를 대신할 수 있는가?

**답.** 할인은 신뢰성을 다루고, 중복 제거는 중복을 다룬다. 둘은 서로 바꿀 수 없다. 원본과 신뢰성 0.8의 사본을 독립 정보원으로 접속 결합하면 a의 질량은 $1-0.4\times0.52=0.792$로, 원본의 0.6보다 여전히 높다. [할인 방법](../functions/evpiece/single.md#usage-dstz.evpiece.single.shafer_discounting)과 [신중한 접속 결합 소스](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule)에서 각각 신뢰성 곱셈과 가중치 최솟값이 있는 곳을 찾아보자. 4.1의 레이더 0.6과 지상국 0.3으로 돌아가면, 충돌 0.18은 양쪽 질량에 비례해 돌아가 비가 $0.18\times0.6/0.9=0.12$, 맑음이 0.06을 받는다. 양립 항을 더하면 각각 0.54, 0.18이 되고 전체 집합은 0.28로 남는다. [PCR5 소스](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

이 결과들은 아직 행동 순위를 매기는 데 쓸 수 없다. Yager 규칙에서 c의 Pl은 1이고, PCR5가 돌려주는 것은 질량이지 선택이 아니며, 할인 계수도 외부에서 주어야 한다. 6단원은 이 계들에서 출발해 비교할 수 있는 수로 바꾼다.

## 5.8　관련 자료 {#resources}

[BFTA 2025 제2강 · 불일치 측정](https://www.bfasociety.org/BFTA2025/index.html#programme)은 공개 강의자료를 제공한다. 이 장의 완전히 같은 두 보고를 써서 어떤 지표가 0이고 어떤 지표가 0이 아닌지 항목별로 확인하고 차이를 설명해 보자.

## 5.9　참고 문헌 {#references}

1. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
2. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
3. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
4. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
5. Florentin Smarandache, Jean Dezert (2004). [Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064). *arXiv*, cs/0408064.
6. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
7. Mihai Cristian Florea et al. (2009). [Robust combination rules for evidence theory](https://doi.org/10.1016/j.inffus.2008.08.007). *Information Fusion*, 10(2), 183–197.
8. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
9. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
10. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
11. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
12. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
13. Deng, Y. (2014). [D numbers theory: a generalization of Dempster-Shafer evidence theory](https://arxiv.org/abs/1405.3175v1). *arXiv*, 1405.3175v1.

[다음 단원　믿음에서 행동으로](decisions.md) · [학습 경로](index.md)
