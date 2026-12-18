# 16　힌트 모델, 인식 논리 및 감사

!!! abstract "단원 핵심"
    - **문제**: 읽기와 답 집합의 대응은 장치 상태에 따라 달라진다. 이 가정에 기반한 대응을 질량으로 어떻게 등록하는가?
    - **길잡이**: 장치 가설 아래에서 읽기는 어떤 답 집합에 대응하는가? 북구에 있다는 사실을 아는 것으로 구체적인 거점을 안다고 할 수 있는가? 같은 출처의 증빙을 두 개의 독립 증거로 취급하면 감사 위험이 과대평가되는가, 과소평가되는가?
    - **방법**: (가설, 확률, 양립 가능한 답 집합) 세 항목으로 등록하고, 같은 답 집합의 확률을 합산한다. 인식 논리는 $\operatorname{Bel}(E)=P(K(E))$로 쓴다.
    - **경계**: 상태 확률과 양립 관계는 모두 따로 등록해야 한다. 정보원 중복 제거는 이름으로 하므로 같은 출처가 이름만 바꾸면 찾아내지 못한다.

**단원 구성**

```mermaid
mindmap
  root((힌트 모델과 감사))
    16.1 힌트 모델
      가설에 양립 관계를 부여
      답 집합별로 확률 합산
    16.2 인식 논리
      A 또는 B를 앎
      어느 쪽인지 앎
    16.3 감사 위험
      독립 증빙끼리 곱함
      사본은 한 번만 셈
    경계와 비용
      등록은 추가 가정
      이름이 같을 때만 중복 제거
```

### 이전 내용 복습

1단원은 각 기록을 다가 함수 $\Gamma$로 후보 집합에 대응시키고, 같은 집합에 대응하는 기록의 확률을 합해 질량 $m(B)=P\{s:\Gamma(s)=B\}$를 얻었다. 사건 안에 완전히 들어가는 질량을 더해 하계를, 사건과 겹치는 질량을 더해 상계를 구했으며, 비 기록은 0.42와 0.82로 읽혔다. 4단원은 두 보고를 쌍별로 곱해 교집합별로 모으고 비공집합 항을 $1-K$로 나누었다. 15단원은 두 기계의 관측을 같은 잠재 난수 $U\in\{1,2,3,4\}$의 네 등확률 값으로 썼다. A를 관측하면 양립하는 1, 2, 3만 남겨 등확률로 정규화하고, $\operatorname{Bel}(\{new\})=2/3$, $\operatorname{Pl}(\{new\})=1$을 얻었다.

이 계산들은 모두 읽기를 곧장 표지로 취급했다. 어떤 집합을 읽으면 그 집합에 질량을 기록했고, 읽기와 답 집합의 대응은 미리 주어져 있었다. 15단원에서는 읽은 대상을 곧바로 실제 행선지로 다루었다. 읽기가 장치를 거치면 장치가 정상인지 멈춤 상태인지에 따라 같은 읽기가 다른 답 집합에 대응할 수 있는데, 멈춘 경우의 확률을 표에 둘 자리가 없었다. 이전의 Bel과 Pl은 질량만 누적할 뿐, 그 질량이 몇 개의 증빙에서 왔는지 묻지 않았다. 이 장은 먼저 장치 상태와 양립 관계를 힌트 모델로 등록하고, 이어서 감사의 정보원 중복을 다룬다.

### 이전 내용의 한계

- **읽기를 증거로 취급**: 1~15단원에서는 표지가 가리키는 집합에 질량을 기록했고(1단원의 다가 함수, 4단원의 쌍별 교집합), 읽기와 상태의 대응을 이미 아는 것으로 보았다.
- **0.2가 갈 곳이 없음**: “북구”를 읽었을 때 정상 상태와 멈춤 상태의 확률은 0.8과 0.2이다. 읽기를 곧장 $\{A,B\}$의 질량 1로 기록하면 $\operatorname{Bel}(\text{북구})$이 0.8에서 1로 올라가고, 멈춤 상태의 0.2를 따로 둘 자리가 없다.
- **두 가지 앎을 혼동**: 0.8을 $\{A,B\}$에 기록하면 $\operatorname{Bel}(\{A,B\})=0.8$이지만 $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$이다. 0.8을 A와 B에 각각 0.4로 나누면 $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0.4$가 되고 $\operatorname{Bel}(\{A,B\})$는 0.8로 남는다. $\operatorname{Bel}(\{A,B\})$만 봐서는 두 등록을 구별할 수 없고, “$\{A,B\}$ 안에 있다고 확정할 수 있음”과 “어느 쪽인지 확정할 수 있음”을 나누려면 $K(E)$가 필요하다.
- **출처를 묻지 않음**: $\operatorname{Bel}$과 $\operatorname{Pl}$은 질량만 누적한다. 두 증빙이 같은 출처이면 같은 0.2를 두 번 곱해 위험이 0.2에서 0.04로 낮아지지만 근거가 없다.

### 이 단원의 통찰

- **등록**: 힌트 모델(16.1)은 한 증거를 확률이 붙은 가설 집합으로 쓰고, 각 가설에 허용된 답 집합으로 대응하는 양립 관계 $\Gamma$를 붙인다.
- **질량은 합산에서 얻음**: 질량은 더 이상 등록의 원시적인 양이 아니라 같은 답 집합에 대응하는 가설 확률의 합이다. 정상 0.8은 $\{A,B\}$에, 멈춤 0.2는 $\{A,B,C\}$에 대응한다. 읽기가 먼저 등록할 상태를 정하고, 등록이 끝나면 양립 가능한 답 집합별로 질량을 집계한다. 읽기에 대응하는 집합을 그대로 초점 요소로 보지 않는다.
- **읽기**: $K(E)=\{s:\Gamma(s)\subseteq E\}$는 $E$를 확정할 수 있는 가설 집합이므로 $\operatorname{Bel}(E)=P(K(E))$이다. $\Gamma(\text{정상})=\{A,B\}$는 북구에 포함되므로 $\operatorname{Bel}(\text{북구})=0.8$이고, $\{A\}$나 $\{B\}$에는 포함되지 않으므로 $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$이다.
- **등록 시 세분**: 16.2에서 북구의 0.8을 모두 A에 할당하면 `bel(a)`가 0에서 0.8로 오른다. 이 증가는 모두 등록 때 추가한 가정에서 나온다.
- **감사**: 질량의 출처만 보고 $\Gamma$는 따라가지 않는다. 두 독립 증빙이 각각 전체 집합에 0.2를 남기면 교집합 후에도 양립하는 부분은 $0.2\times0.2=0.04$이다. 사본은 출처가 겹치므로 한 번만 세어 지표는 0.2로 남는다(16.3).

!!! important "핵심 공식"
    $$\operatorname{Bel}(E)=P(K(E)),\qquad K(E)=\{s:\Gamma(s)\subseteq E\}$$

### 경계와 비용

- **등록 부담**: 0.8을 계산하려면 각 상태의 비율뿐 아니라 각 상태가 어떤 답을 허용하는지도 주어야 한다. 상태 확률만으로는 부족하다(16.1).
- **모두 가정임**: 북구의 0.8을 강제로 개별 거점에 세분하도록 바꾸어도 $\operatorname{Bel}(\text{북구})$은 두 등록 모두 0.8이지만 $\operatorname{Bel}(A)$는 0에서 0.8로 바뀐다(16.2).
- **출처**: 16.3의 중복 제거는 정보원 이름으로 하며, 이름이 같으면 같은 정보원으로 본다. 이름은 다르지만 실제로 같은 출처인 증빙, 예를 들어 영수증을 베껴 쓴 재고표는 사람이 계속 추적해야 한다.
- **규모**: 장치를 하나씩 늘리면 상태와 답 집합이 함께 조합되어 초점 요소가 변수 수에 따라 빠르게 늘어난다. 다음 장은 계층 가설로 이 증가를 압축한다.

!!! warning "흔한 함정"
    읽기인 “북구”를 바로 거점 증거로 삼는 것은 장치가 정상이라고 먼저 정하는 것과 같다. $\operatorname{Bel}(\text{북구})$이 0.8에서 1로 오른다. 멈춤 상태의 질량 0.2가 표에 들어갈 자리가 있어야 한다.
## 16.1　장치 상태에서 거점 집합의 질량 유도하기 {#_1}

두 장치 상태는 각각 하나의 답 집합을 준다. 이제 각 양립 관계가 얼마의 질량을 차지하며 질량이 최종적으로 어느 집합에 기록되는지 정해야 한다. Kohlas와 Monney의 힌트 모델은 확률이 붙은 가설 집합과 양립 관계로 증거를 기술한다. 여기서 정상 상태이면 A와 B만 남고, 멈춤 상태이면 세 거점이 모두 가능하다. 같은 답 집합에 대응하는 상태 확률을 합하면 기본 믿음 배정을 얻는다. [선집 제26장](https://doi.org/10.1007/978-3-540-44792-4_26)

[![정상 스캐너는 A 또는 B를 허용한다. 멈춘 스캐너는 C도 허용한다.](../../assets/scanner.png){ .lesson-figure }](../../assets/scanner.png)

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> states = [('正常', 0.8, set('AB')), ('停滞', 0.2, set('ABC'))]
>>> report = Evidence()
>>> for name, probability, answers in states:
...     key = Element(answers)
...     report[key] = report.get(key, 0.0) + probability
>>> north, a, b = (Element(set(s)) for s in ('AB', 'A', 'B'))
>>> bel(north, report), pl(north, report), bel(a, report), bel(b, report)
(0.8, 1.0, 0, 0)

```

## 16.2　A 또는 B임을 아는 것으로 하나를 아는가 {#knowledge}

$\{A,B\}$에 놓인 질량 0.8만으로는 A와 B 중 어느 쪽이 정해졌는지 알 수 없다. 질량을 상태로 되돌려야 보인다. 상태 $s$가 허용하는 답 집합을 $\Gamma(s)$라 하자. 이 유한 모델에서 $K(E)=\{s:\Gamma(s)\subseteq E\}$는 사건 $E$가 성립한다고 확정할 수 있는 모든 상태이고, 따라서 $\operatorname{Bel}(E)=P(K(E))$이다. 정상 상태에서는 $\{A,B\}$ 전체가 북구 안에 있지만 단일 집합 $\{A\}$에도 $\{B\}$에도 포함되지 않는다. 멈춤 상태는 C도 허용하므로 두 상태 모두 구체적인 거점을 확정할 수 없다. [선집 제17장](https://doi.org/10.1007/978-3-540-44792-4_17)

```pycon
>>> known = {s for s, p, choices in states if choices <= set('AB')}
>>> specific = {s for s, p, choices in states if choices <= {'A'} or choices <= {'B'}}
>>> sorted(known), sorted(specific)
(['正常'], [])
>>> sum(p for s, p, choices in states if s in known)
0.8

```

따라서 “북구에 있음”을 확정할 수 있는 상태의 확률은 0.8이며, “A에 있음” 또는 “B에 있음”을 확정할 수 있는 상태의 확률은 두 등록 모두 0이다. 등록 때 “북구” 항을 강제로 단일 거점에 세분해 북구의 0.8을 모두 A에 할당하고 전체 집합의 0.2를 남기면, 다시 계산한 `bel(a, report)`가 0에서 0.8로 오른다. 0.8을 A와 B에 각각 0.4로 나눌 수도 있으며, 이때 `bel(a)`와 `bel(b)`가 모두 0.4로 오른다. 이 변화 역시 등록 때 새로 추가한 세분 가정에서 나온다. [선집 제6장](https://doi.org/10.1007/978-3-540-44792-4_6) · [제13장](https://doi.org/10.1007/978-3-540-44792-4_13)

## 16.3　두 증빙의 감사 위험 {#audit}

Bel과 Pl은 질량만 누적할 뿐 질량이 몇 개의 문서에서 왔는지 묻지 않는다. 두 증빙이 같은 출처이면 결합은 같은 0.2를 두 번 곱해 오히려 위험을 낮춘다. “상품이 실제로 입고되었다”를 확인할 때 이 예는 $\operatorname{Pl}(\text{미입고})$, 즉 미입고와 여전히 양립하는 총질량으로 감사 위험을 잰다. 영수증은 “입고됨”에 0.8을 주고 나머지 0.2를 전체 집합에 남긴다. 두 번째 증빙은 영수증 사본일 수도 있고 같은 질량 배분을 내는 독립적으로 얻은 현장 재고표일 수도 있다. 코드는 정보원 이름으로 중복을 제거한다.

```pycon
>>> from dstz import ds_rule
>>> stored, missing, either = (Element(set(s)) for s in ('有', '无', '有无'))
>>> receipt = Evidence({stored: 0.8, either: 0.2})
>>> for origins in [('签收', '签收'), ('签收', '盘点')]:
...     records = dict.fromkeys(origins, receipt)
...     result = Evidence({either: 1.0})
...     for source in records.values():
...         result = ds_rule(result, source)
...     print(len(records), round(pl(missing, result), 2), bel(missing, result))
1 0.2 0
2 0.04 0

```

증빙의 초점 요소가 “입고됨”을 포함하는 한 교집합은 “미입고”를 배제한다. 두 독립 증빙은 모두 전체 집합 질량을 $0.2\times0.2=0.04$로 만들며, 이것이 결합 후 위험 지표이다. 사본은 한 번만 세므로 위험 지표는 0.2로 남는다. 어느 경우에도 “미입고”를 단독으로 지지하는 초점 요소가 없으므로 그 Bel은 둘 다 0이다. 재고 담당자가 영수증을 베꼈다면 양식 번호가 달라도 같은 출처로 추적해야 한다. 이 예는 한 가지 확인만 본다. 여러 계정이 통제 절차를 공유하는 경우는 [제16장 추론 시스템](https://doi.org/10.1007/978-3-540-44792-4_16), [제23장 감사 위험](https://doi.org/10.1007/978-3-540-44792-4_23), [출처가 불확실한 배송 실험](lab.md#uncertain-source)을 이어 읽는다.

남은 것은 규모이다. 이 예의 두 상태, 세 거점은 초점 요소가 둘뿐이다. 장치를 하나씩 늘리면 상태와 답 집합이 함께 조합되어 초점 요소가 변수 수에 따라 빠르게 늘어난다. 다음 장은 계층 가설로 이 증가를 압축한다.

## 16.4　관련 자료 {#resources}

[BFTA 2025 제1강](https://www.bfasociety.org/BFTA2025/index.html#programme)은 믿음 함수를 소개한다. 각 장치 상태에 대응하는 가능한 답을 집합으로 나열한 다음, 강의자료의 정의로 지지를 계산한다.

## 16.5　참고 문헌 {#references}

1. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
2. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
3. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
4. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
5. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
6. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.

[다음 단원　계층 가설과 희소 결합](hierarchy.md) · [학습 경로](index.md)
