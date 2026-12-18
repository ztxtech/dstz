# 2　질량, 공통도와 반전

!!! abstract "단원 핵심"
    - **문제**: 질량에서 누적한 경계나 상위집합 합이 주어졌을 때, 각 집합에 독립적으로 배분된 질량을 어떻게 복원하고, 두 증거의 접속 결합을 항별 연산으로 바꿀 수 있는가?
    - **길잡이**: 부분집합 합은 교집합에 대해 항별로 분해되지 않는다. 어떤 양의 묶음이면 접속 결합이 항별 곱셈이 되는가? 또 이 새로운 좌표와 원래 질량은 어떻게 서로 환산되는가?
    - **방법**: Möbius 반전으로 경계에서 질량으로 돌아가고, 공통도 함수로 질량에서 상위집합 합으로 돌아간다. 접속 결합은 $Q$에서 항별로 곱한 뒤 반전한다.
    - **경계**: 표준 전개식은 $m(\varnothing)=0$을 가정하며, 빈 집합 질량은 2.5절에서 다룬다. 환산은 여전히 $2^n$ 항을 순회한다.

**단원 구성**

```mermaid
mindmap
  root((질량, 공통도와 반전))
    2.1 부분집합을 상위집합으로
      공통도는 항별로 곱한다
      접속 결합이 곱셈이 된다
    2.2 Pl과 Q의 차이
      교차와 포함
      최대 차이는 1
    2.3 결합 행렬
      두 행렬을 열별로 대조한다
    2.4 반전 검사
      음수 질량 판별
      단조성만으로는 부족하다
    2.5 빈 집합을 포함한 두 관례
      총질량과 비어 있지 않은 두 관점
    경계와 비용
      빈 집합 관례
      순회 규모
```

### 이전 내용 복습

제1단원은 각 기록이 서로 양립하는 날씨 조합을 가리키게 하고, 같은 집합으로 사상되는 기록의 확률을 더해 질량을 얻었다: 0.42는 $\{雨\}$에, 0.18은 $\{晴\}$에, 0.40은 $\{雨,晴\}$에 들어간다. 사건을 조회할 때 완전히 사건 안에 있는 초점 요소의 질량을 더하면 믿음이, 사건과 교차하는 초점 요소의 질량을 더하면 개연성이 얻어지므로, 비의 하한과 상한은 $\operatorname{Bel}(雨)=0.42$, $\operatorname{Pl}(雨)=0.82$로 읽힌다.

두 경계는 모두 질량 표 전체에서 항별로 누적한 것이므로 경계 하나를 읽을 때마다 초점 요소를 훑어야 한다. 누적된 경계만으로는 어떤 집합이 자기 몫으로 얼마를 받았는지 보이지 않는다. 경계에서 질량으로 돌아가려면 또 한 번 반전해야 하고, 두 증거를 합치려면 다시 쌍별로 교집합을 구해야 하며, 쌍의 수는 초점 요소 수의 제곱으로 늘어난다. 이 장이 묻는 것은 이 경계들에서 각 집합에 독립적으로 배분된 질량을 반전해 낼 수 있는지, 그리고 두 증거의 접속 결합을 항별 연산으로 바꾸는 다른 양의 묶음으로 바꿀 수 있는지이다.

### 이전 내용의 한계

이원 틀 $\Omega=\{a,b\}$을 예로 들면 네 집합의 질량, 두 경계, 공통도 함수는 한 표가 된다:

| 사건 | 질량 $m$ | 믿음 Bel | 개연성 Pl | 공통도 $Q$ |
| --- | ---: | ---: | ---: | ---: |
| 빈 집합 | 0 | 0 | 0 | 1 |
| {a} | 0.4 | 0.4 | 0.9 | 0.9 |
| {b} | 0.1 | 0.1 | 0.6 | 0.6 |
| {a,b} | 0.5 | 1 | 1 | 0.5 |

- **단일 원소가 아닌 질량은 반전해야 함**: 표의 Bel 열에는 0, 0.4, 0.1, 1뿐이라서 이 예에서는 단일 원소 질량을 Bel에서 바로 읽을 수 있다. 그러나 $\{a,b\}$가 자기 몫으로 얼마를 받았는지는 $\operatorname{Bel}(\{a,b\})=1$에서 두 단일 원소를 빼고 나서야 0.5임을 알 수 있다.
- **항별 누적의 규모**: 원자 세 개에 비어 있지 않은 부분집합이 7개일 때 $3^3-2^3=19$번의 덧셈과 뺄셈을 해야 한다.
- **원자 수 증가**: 원자 네 개면 65묶음, 여덟 개면 6305묶음, 스무 개면 약 $3.5\times10^{9}$묶음이다.
- **단조성은 음수가 아닌 질량을 보장하지 않음**: 2.4절에서 단일 원소 하한이 모두 0, 이원 집합 하한이 0.6, 전체 집합 하한이 1일 때 역산한 전체 집합 질량은 $1-3\times0.6=-0.8$이다.
- **대응 쌍은 남음**: 두 증거를 합치려면 쌍별로 교집합을 구해야 하며, 초점 요소 수가 각각 $p,q$이면 쌍의 수는 $pq$이고 같은 규모에서는 제곱이 된다(제4단원).

### 이 단원의 통찰

- **Möbius 반전**: $\operatorname{Bel}(A)$에서 모든 비어 있지 않은 진부분집합의 질량을 빼면 남는 것이 $m(A)$이다. 집합 크기의 오름차순으로 계산한다.
- **재귀가 닫힘**: $A$의 진부분집합은 모두 $A$보다 작으므로 각 단계는 이미 계산한 항만 쓰고, 반전 결과는 유일하다.
- **공통도 함수**: $Q(A)=\sum_{B\supseteq A}m(B)$는 합을 상위집합 합으로 바꾼다. 접속 결합은 항별 곱셈 뒤 반전하면 된다.
- **상위집합을 쓰는 이유**: 교집합이 $A$를 포함하는 것은 양쪽이 각각 $A$를 포함하는 것과 동치이다. 부분집합 합으로는 같은 결론을 얻지 못한다.

!!! important "핵심 공식"
    $$m(A)=\sum_{B\subseteq A}(-1)^{|A|-|B|}\operatorname{Bel}(B).$$

### 경계와 비용

- **반전의 전제**: 표준 전개식은 빈 집합 항이 0이라고 가정한다. $m(\varnothing)$을 복원하려면 2.5절처럼 총질량을 주어야 하고, 충돌 질량이 빈 집합에 남는 경우 두 관례에 따라 $Q(\varnothing)$을 각각 다룬다.
- **부분집합 순회 비용**: 세 표현 사이의 환산은 여전히 $2^n$ 항을 순회하며, 원자 $n$개에 $O(n2^n)$회 연산이 필요하다. 2.5절의 고속 변환도 항 수를 줄이지 않는다.
- **입력은 주어짐**: 반전은 질량 표가 이후 메시지로 바뀌지 않는다고 가정한다. 유한 틀에서는 경계와 질량이 반전으로 서로 환산되지만, 유효한 질량 함수를 얻으려면 끝점이 올바르고 Möbius 계수가 음수가 아니어야 한다(2.4절).
- **판별을 먼저**: 2.4절의 음수 값 예는 단조성만으로 부족함을 보여 준다. 먼저 Möbius 계수가 음수가 아닌지 점검해야 한다.

!!! warning "흔한 함정"
    2.4절의 하한은 단조이지만 역산하면 $-0.8$이 된다. $m(\varnothing)=0$을 충돌을 포함한 질량 표에 대입하면 $Q(\varnothing)$을 잘못 계산한다.

## 2.1　부분집합을 상위집합으로 바꾼다 {#_1}

반전은 질량을 돌려주지만, 병합은 여전히 쌍별로 교집합을 구해야 하고, 부분집합 합은 교집합에 대해 항별로 분해되지 않는다. 교집합이 $A$ 안에 들어가려고 어느 한쪽이 단독으로 $A$ 안에 있어야 할 필요는 없다. 공통도 함수가 묻는 것은 “$A$를 완전히 포함하는 후보 집합에 얼마의 질량이 주어졌는가”이다. 합에 나타나는 초점 요소를 $B$로 쓰자.

$$
Q(A)=\sum_{B\supseteq A}m(B).
$$

단일 원소를 물을 때 “교차한다”와 “포함한다”는 같다. 원자 두 개를 물을 때 Pl은 적어도 하나가 나타날 것을 요구하고 $Q$는 둘 다 나타날 것을 요구한다. 독립 정보원의 정규화 전 접속 결합에서 두 후보 집합의 교집합이 $A$를 포함하는 것은 양쪽이 각각 $A$를 포함하는 것과 정확히 같다. 그래서 두 공통도 함수를 항별로 곱한 뒤 한 번 반전하면 된다.

[![Bel은 {a}의 부분집합을 합산한다. Q는 {a}의 상위집합을 합산한다. 두 합은 0.4와 0.9이다.](../../assets/subset-sums.png){ .lesson-figure }](../../assets/subset-sums.png)

```pycon
>>> from dstz.math.matrix.transforms import belief_transform, powerset_transform
>>> mass = [0.0, 0.4, 0.1, 0.5]
>>> belief = belief_transform(mass)
>>> belief.tolist()
[0.0, 0.4, 0.1, 1.0]
>>> belief_transform(belief, inverse=True).round(4).tolist()
[0.0, 0.4, 0.1, 0.5]
>>> common = powerset_transform(mass)
>>> common.round(4).tolist()
[1.0, 0.9, 0.6, 0.5]
>>> powerset_transform(common * common, inverse=True).round(4).tolist()
[0.08, 0.56, 0.11, 0.25]

```

벡터 첨자는 이진 순으로 배열된다. 최하위 비트가 a, 둘째 비트가 b이므로 첨자 3은 전체 집합이다. 마지막 줄은 두 질량 표가 같고 서로 독립인 증거의 정규화 전 접속 결합을 정확히 계산한다. 단일 원소 a를 예로 들면 교집합이 a를 포함하는 질량은 $0.9^2=0.81$이고, 교집합이 전체 집합인 $0.5^2=0.25$를 빼면 $0.56$이 된다. 서로 배타적인 단일 원소 대응 두 쌍은 각각 $0.4\times0.1$을 기여하므로 빈 집합 질량은 0.08이다. 두 메시지가 같은 정보원을 공유하면 [중복된 증거](conflict.md)를 참고한다.

## 2.2　워밍업　한 사건의 Pl과 공통도는 얼마나 벌어질 수 있는가 {#pl}

Bel, Pl, $Q$는 모두 질량에서 누적되며 합의 조건만 조금씩 다르다. Bel은 초점 요소가 완전히 $A$ 안에 있을 것을, Pl은 초점 요소가 $A$와 교차할 것을 요구하고(이 두 경계의 차이는 $A$ 밖의 원자를 포함하는 초점 요소에서 생긴다), $Q$는 초점 요소가 $A$를 포함할 것을 요구한다(Pl과의 차이는 $A$의 일부만 덮는 초점 요소에서 생긴다). 비어 있지 않은 사건 $A$에 대해 Pl과 $Q$의 차이는 최대 얼마나 될 수 있는가? 세 원자를 a, b, c 순으로 두고, 두 초점 요소 {a,b}와 {a,c}에 질량 0.3과 0.7을 준다. $A=\{b,c\}$로 둔다. 각 초점 요소 $B$에 대해 $B\subseteq A$, $B\cap A\ne\varnothing$, $B\supseteq A$를 차례로 확인하고 그에 따라 Bel, Pl, $Q$를 계산한다.

```pycon
>>> table = [0.0, 0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0]
>>> bc = 2 + 4
>>> lower_bc = belief_transform(table)[bc]
>>> upper_bc = belief_transform(table, domain="plausibility")[bc]
>>> common_bc = powerset_transform(table)[bc]
>>> [float(value) for value in (lower_bc, upper_bc, common_bc)]
[0.0, 1.0, 0.0]
>>> powerset_transform(table).round(3).tolist()
[1.0, 1.0, 0.3, 0.3, 0.7, 0.7, 0.0, 0.0]

```

**답.** 두 초점 요소 모두 사건 $A$ 밖의 a를 포함하므로 $\operatorname{Bel}(A)=0$이다. 각각 b와 c를 통해 $A$와 교차하므로 $\operatorname{Pl}(A)=0.3+0.7=1$이다. 두 초점 요소 모두 $A$의 원소 하나를 빠뜨리므로 $Q(A)=0$이다. 이 예에서 $A=\{b,c\}$는 비어 있지 않고 Pl과 $Q$의 차이는 최댓값 1에 이른다. $A=\varnothing$일 때는 2.5절의 관례에 따라 따로 계산한다.

모든 질량을 {b,c}에 주는 메시지를 하나 더하고 접속 결합과 이접 결합을 각각 해 보자. 전자는 교집합을, 후자는 합집합을 남긴다. 두 집합의 합집합이 어떤 집합 안에 들려면 양쪽이 모두 그 안에 들어야 하므로, 이접 결합에서 곱하는 것은 부분집합 합(`implicability`), 즉 $I(A)=\sum_{B\subseteq A}m(B)$이다. 이것은 빈 집합 항도 세므로 $m(\varnothing)=0$일 때만 Bel과 같다.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> extra = [0.0] * 8
>>> extra[bc] = 1.0
>>> combine_vectors(table, extra).round(3).tolist()
[0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0, 0.0]
>>> combine_vectors(table, extra, rule="disjunctive").round(3).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0]

```

첫 줄의 두 항은 각각 b와 c에 주어진다. 둘째 줄은 어느 초점 요소에서 출발해도 합집합이 전체 집합이 된다. `extra`의 질량을 단일 원소 b로 옮기면 접속 결합 후 빈 집합에 얼마가 떨어지는가? {a,c}만이 그것과 교차하지 않으므로 충돌은 0.7이다.

## 2.3　Smets의 두 결합 행렬을 다시 계산한다 {#smets-table}

접속 결합을 $Q$에서의 항별 곱셈으로 쓰려면 외부 대조가 필요하다. 아래에서는 두 결합 행렬을 열별로 다시 계산한다. 접속 결합 행렬의 대각선은 항별로 $Q$와 같아야 하고, 이접 결합 행렬의 대각선은 항별로 부분집합 합과 같아야 한다. 원래 데이터는 [Smets의 행렬 논문](https://doi.org/10.1016/S0888-613X%2802%2900066-X)에서 가져오며, [저자 원고 제10절 표 10](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18)의 두 행렬과 대조한다. 접속 결합 행렬 $S$의 마지막 열은 이접 결합 행렬 $G$의 첫 열과 같다. 행 번호 오름차순으로 이 열을 `published`에 저장하여 첫 번째 증거의 질량 벡터로 삼는다. 여덟 위치는 차례로 빈 집합, a, b, ab, c, ac, bc, abc이며, bc는 집합 {b,c}의 약어이다.

왜 이 두 열을 읽는가? 행렬의 제$j$ 열은 두 번째 증거가 모든 질량을 제$j$ 집합에 두었을 때의 결합 결과를 준다. 어떤 집합이든 전체 집합과 교집합을 취하거나 빈 집합과 합집합을 취하면 자신이 된다. 단위 행렬의 여덟 행을 차례로 두 번째 증거로 쓰면 여덟 묶음의 결과를 한 번에 계산할 수 있다. 배열 인터페이스는 행마다 한 묶음을 출력하므로, 전치하면 원문과 열별로 대조할 수 있다.

```pycon
>>> import numpy as np
>>> published = [0.10, 0.05, 0.20, 0.15, 0.27, 0.08, 0.13, 0.02]
>>> basis = np.eye(8)
>>> S = combine_vectors([published] * 8, basis).T
>>> G = combine_vectors([published] * 8, basis, rule="disjunctive").T
>>> np.testing.assert_allclose(S[:, -1], published)
>>> np.testing.assert_allclose(G[:, 0], published)
>>> S[:, bc].round(2).tolist()
[0.15, 0.0, 0.35, 0.0, 0.35, 0.0, 0.15, 0.0]
>>> G[:, bc].round(2).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.7, 0.3]

```

**일곱째 열의 손 계산.** 첨자 6은 bc에 해당한다. 접속 결합 후 bc에 남는 질량은 bc와 abc에서 오며 $0.13+0.02=0.15$로 $Q(bc)$와 같다. 이접 결합 후 bc에 남는 질량은 빈 집합, b, c, bc에서 오며 $0.10+0.20+0.27+0.13=0.70$이다. 빈 집합의 0.10을 빼야 $\operatorname{Bel}(bc)=0.60$이 된다. bc와 교차하는 질량에는 ab, ac, abc도 더해야 하므로 $\operatorname{Pl}(bc)=0.85$이다.

```pycon
>>> round(float(belief_transform(published)[bc]), 2)
0.6
>>> round(float(belief_transform(published, domain="plausibility")[bc]), 2)
0.85
>>> np.testing.assert_allclose(np.diag(S), powerset_transform(published))
>>> np.testing.assert_allclose(np.diag(G), powerset_transform(published, domain="implicability"))

```

마지막 두 검사는 방금 bc에 대한 추론을 모든 집합에 적용한 것이다. 원문의 표 11, 12로 계속 가거나, [행렬법과 고속 결합](../matrix.md)과 [combine_vectors 소스](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors)를 대조하여 접속 결합과 이접 결합이 서로 다른 변환 방향을 고르는 줄을 찾아보라.

## 2.4　표를 거꾸로 검사한다 {#_2}

반전에는 또 다른 용도가 있다. 어떤 하한 묶음이 주어졌을 때 역산한 질량에 음수가 있으면, 그 수치들은 어떤 음수가 아닌 배분에서도 나올 수 없다. A, B, C 세 단일 원소의 하한을 모두 0, 임의의 두 개를 합친 하한을 0.6, 전체 집합 하한을 1로 둔다. 이 하한 묶음은 집합이 커질수록 단조이지만, 음수가 아닌 질량에서 생성될 수 있는가?

```pycon
>>> lower = [0.0, 0.0, 0.0, 0.6, 0.0, 0.6, 0.6, 1.0]
>>> recovered = belief_transform(lower, inverse=True)
>>> round(float(recovered[-1]), 2)
-0.8

```

**답.** 세 이원 집합이 각각 0.6을 필요로 하므로 전체 집합에 남는 것은 $1-3\times0.6=-0.8$뿐이다. 단조성만으로는 표가 질량 함수로 표현될 수 있음을 보장할 수 없다. 유한 틀에서는 끝점이 올바르고 Möbius 계수가 모두 음수가 아닐 때 정규화된 믿음 함수가 된다. 더 나아가 단일 원소 하한을 0.2로 바꾸면 각 이원 집합이 여전히 독점적으로 0.2를 필요로 하고 전체 집합은 여전히 0.2가 모자란다.

## 2.5　빈 집합을 포함한 두 관례 {#_3}

반전 전개식은 $m(\varnothing)=0$을 가정하지만, 실제 데이터에서는 빈 집합이 충돌 질량을 띠는 경우가 많다. 빈 집합 항을 어떤 관례로 계산할지 먼저 밝혀야 한다. 벡터 인터페이스 `powerset_transform`은 모든 항을 유지하므로 $Q(\varnothing)$은 총질량과 같다. DSTZ의 희소 [q](../../api/math/func.md#dstz.math.func.q)는 비어 있지 않은 초점 요소만 누적한다. 아래 예에서 둘의 차이는 정확히 충돌이다. `belief_transform`은 주어진 총질량으로 빈 집합 항을 복원하며, 총질량의 기본값은 1이다. 총질량이 1이 아니면 `total_mass=`로 넘긴다.

```pycon
>>> from dstz import Element, q
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> raw = [0.25, 0.5, 0.0, 0.25]
>>> q(Element(set()), from_mass_vector(raw, ["a", "b"])), float(powerset_transform(raw)[0])
(0.75, 1.0)
>>> belief_transform(belief_transform(raw), inverse=True).tolist()
[0.25, 0.5, 0.0, 0.25]

```

[belief_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform)에서 [powerset_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform)까지 따라간다. 매 회차는 이진 한 자리만 처리하며 정방향에서는 더하고 역방향에서는 뺀다. 원자 $n$개에는 $O(n2^n)$회 연산이 필요하고 $2^n$개의 수도 저장해야 한다. 초점 요소가 적으면 희소 표를 직접 순회할 수 있다. [Chateauneuf와 Jaffray, 선집 제19장](https://doi.org/10.1007/978-3-540-44792-4_19) · [고속 변환 원문](https://arxiv.org/abs/1304.1122)

해결되지 않은 것은 규모와 전제이다. 세 표현의 환산은 여전히 $2^n$ 항 위에서 항별로 진행하며, 빈 집합 항은 여전히 속한 관례에 따라 따로 다뤄야 한다. 이 결론들은 모두 증거가 이미 주어졌다고 가정한다. 새 메시지가 도착한 뒤 질량을 어떻게 갱신하는지는 다음 장이 넘겨받는 문제이다.

## 2.6　관련 자료 {#resources}

[BFAS 소프트웨어 목록](https://www.bfasociety.org/#software)은 여러 믿음 함수 구현을 소개한다. 그중 TBM 도구 상자로 표 10을 다시 계산하기 전에 빈 집합의 위치, 부분집합 순서, 행과 열 방향을 먼저 맞춘다.

## 2.7　참고 문헌 {#references}

1. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
2. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
3. Robert Kennes, Philippe Smets (1990). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1122, 2013.

[다음 단원　한 사건을 알게 된 후](conditioning.md) · [학습 경로](index.md)
