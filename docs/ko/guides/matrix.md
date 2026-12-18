# Smets의 행렬법과 빠른 결합

레이더는 비를 예보하고 지상국은 맑음을 예보한다. [두 예보의 교집합 표](evidence.md#forecast-conflict)에서 충돌 0.18을 계산했다. 네 칸만 있으면 칸을 하나씩 채우기가 편하다. 두 보고가 각각 1,024개의 초점 요소를 가졌다고 하자. 그러면 백만 칸이 넘는 표를 채워야 한다. 결과의 각 항을 직접 계산할 수는 없는가?

Smets의 방법은 질문을 바꾼다. 각 집합 $A$에 대해 먼저 교집합이 $A$를 **포함하는지** 묻고, 그다음 교집합이 **정확히 $A$와 같은** 질량을 복원한다. 앞의 질문은 두 정보원이 따로 답할 수 있고, 마지막에 같은 위치의 수를 곱한다.

## 먼저 대조할 답을 남긴다

두 정보원이 독립적이고 같은 시간, 같은 장소의 날씨를 말한다고 가정하자. 레이더는 비에 0.6, 지상국은 맑음에 0.3을 주고, 나머지 질량은 각각 전체 집합에 남긴다. $R$은 비, $D$는 맑음, $\Omega=\{R,D\}$라 하자. 기본 NumPy 백엔드를 사용해 코드를 순서대로 실행한다.

```pycon
>>> import numpy as np
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule, disjunctive_rule
>>> from dstz.math.matrix.transforms import mass_vector, powerset_transform, combine_vectors
>>> frame = ["雨", "晴"]
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element(set(frame))
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> left, right = mass_vector(radar, frame), mass_vector(station, frame)
>>> left.tolist(), right.tolist()
([0.0, 0.6, 0.0, 0.4], [0.0, 0.0, 0.3, 0.7])
>>> reference = mass_vector(conjunctive_rule(radar, station), frame)
>>> reference.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

네 위치는 차례로 공집합, 비, 맑음, 전체 집합이다. `conjunctive_rule`은 초점 요소를 쌍별로 교집합하고, 같은 교집합을 내는 곱을 합산한다. “비와 맑음이 만나는” 쌍만 교집합이 없으므로 첫 항은 $0.6\times0.3=0.18$이다. 두 질량 벡터는 같은 `frame`을 써야 하며, 그렇지 않으면 비와 맑음의 위치가 어긋난다.

## 왜 공통도 함수로 바꾸면 바로 곱셈이 되는가

[![공통도 행을 곱하고 반전하면 질량 0.18, 0.42, 0.12, 0.28이 얻어진다.](../assets/vectors.png){ .lesson-figure }](../assets/vectors.png)

두 보고가 주는 후보 집합을 $B,C$라 하자. 교집합이 지정한 집합 $A$를 포함하려면 양쪽 모두 $A$를 포함해야 한다.

$$
B\cap C\supseteq A
\quad\Longleftrightarrow\quad
(B\supseteq A)\land(C\supseteq A).
$$

한 보고에서 $A$를 포함하는 모든 초점 요소의 질량을 더하면 공통도 함수 $q(A)$를 얻는다. 독립성 때문에 각 초점 요소 쌍의 결합 질량은 두 질량의 곱이 된다. 따라서 모든 쌍에 대한 합을 분리할 수 있다.

$$
\begin{aligned}
q_{\cap}(A)&=\sum_{B\cap C\supseteq A}m_1(B)m_2(C)\\
&=\left(\sum_{B\supseteq A}m_1(B)\right)
  \left(\sum_{C\supseteq A}m_2(C)\right)\\
&=q_1(A)q_2(A).
\end{aligned}
$$

예를 들어 레이더가 주는 두 초점 요소는 모두 비를 허용하지만, 지상국의 전체 집합만 비를 허용한다. 접속 결합 후 비를 허용하는 질량은 $1\times0.7=0.7$이며, 여기에는 두 날씨를 모두 허용하는 0.28도 포함된다.

| 포함해야 할 집합 | 레이더 $q_1$ | 지상국 $q_2$ | 양쪽 모두 포함 $q_{\cap}$ |
| --- | ---: | ---: | ---: |
| 공집합 | 1 | 1 | 1 |
| 비 | 1 | 0.7 | 0.7 |
| 맑음 | 0.4 | 1 | 0.4 |
| 전체 집합 | 0.4 | 0.7 | 0.28 |

## 이 표를 행렬로 쓰기

질량 $m$을 열벡터로 본다. 행렬 $M_q$의 행은 질의하는 집합을 나타내고, 열은 질량을 제공하는 초점 요소를 나타낸다. 열 집합이 행 집합을 포함하면 1을, 그렇지 않으면 0을 쓴다. 두 번째 행은 비와 전체 집합을 고르므로, 앞의 “비를 허용함”을 정확히 계산한다.

$$
q=M_qm,\qquad
M_q=
\begin{pmatrix}
1&1&1&1\\
0&1&0&1\\
0&0&1&1\\
0&0&0&1
\end{pmatrix}.
$$

```pycon
>>> from dstz.math.matrix.const import get_qfrm, get_bfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> Mq = get_qfrm(len(frame))
>>> q1, q2 = Mq @ left, Mq @ right
>>> q1.tolist(), q2.tolist()
([1.0, 1.0, 0.4, 0.4], [1.0, 0.7, 1.0, 0.7])
>>> product = q1 * q2
>>> product.round(4).tolist()
[1.0, 0.7, 0.4, 0.28]
>>> round(float(q1 @ q2), 4)
2.38

```

`Mq @ left`는 행렬의 각 행과 질량 벡터의 내적을 취한다. 결합에는 `q1 * q2`로 **원소별 곱**을 수행해(Hadamard 곱, $\odot$), 집합마다 답을 하나 남긴다. 두 1차원 벡터의 내적 `q1 @ q2`는 네 항을 더하며, 그 결과 2.38에서는 이미 비와 맑음을 구별할 수 없다.

### 공통도 함수에서 질량 복원하기

표 아래에서 위로 계산한다. 전체 집합에는 더 큰 상위집합이 없으므로 질량은 0.28이다. 비만 지지하는 질량은 $0.7-0.28=0.42$, 맑음만 지지하는 질량은 $0.4-0.28=0.12$이다. 전체 1에서 이 세 항을 빼면 공집합에 0.18이 남는다. 이 단계를 뫼비우스 반전이라 한다.

$$
m_{\cap}=M_q^{-1}\big((M_qm_1)\odot(M_qm_2)\big).
$$

코드는 $M_qm_{\cap}=q_{\cap}$을 직접 푼다. `matrix_rule`은 변환, 곱셈, 해법을 한 번의 호출로 묶는다.

```pycon
>>> raw = np.linalg.solve(Mq, product)
>>> raw.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> via_matrix = matrix_rule(radar, station, Mq, frame)
>>> np.testing.assert_allclose(raw, reference, atol=1e-12)
>>> np.testing.assert_allclose(mass_vector(via_matrix, frame), reference, atol=1e-12)
>>> normalized = raw[1:] / raw[1:].sum()
>>> normalized.round(4).tolist()
[0.5122, 0.1463, 0.3415]
>>> np.testing.assert_allclose(normalized, mass_vector(ds_rule(radar, station), frame)[1:])

```

접속 결합은 먼저 충돌을 보존한다. Dempster 규칙에 따라 정규화하려면 비공집합 질량을 비공집합 합계 0.82로 나누고 공집합을 0으로 설정한다. 완전 충돌에서는 비공집합 합계가 0이고, `ds_rule`은 `ValueError`를 일으킨다.

표의 첫 행에 주목하자. 모든 집합은 공집합을 포함하므로 벡터 변환의 $q(\varnothing)$은 **총질량**이며, 접속 결합 후에도 1이다. 충돌은 `raw[0]`에서 읽는다. DSTZ의 스칼라 질의 [`q`](../api/math/func.md#dstz.math.func.q)는 비공집합 초점 요소만 누적하므로, 이 예에서 공집합을 질의하면 0.82가 나온다.

### Smets의 결합 행렬은 어떻게 대각 행렬이 되는가

레이더 보고를 고정하고 “레이더와 접속 결합”을 행렬 $S_1$로 적는다. Smets는 이를 Dempster 특수화 행렬이라 부른다. 지상국이 모든 질량을 $j$번째 집합에 준다면, 접속 결합 후 그 질량은 어디로 가는가? $j$번째 열이 답을 준다. 식에서 $\operatorname{diag}(q_1)$은 $q_1$의 각 항을 대각선에 놓고 나머지를 0으로 둔다.

$$
S_1=M_q^{-1}\operatorname{diag}(q_1)M_q.
$$

```pycon
>>> S1 = np.linalg.solve(Mq, np.diag(q1) @ Mq)
>>> S1[:, 2].round(4).tolist()
[0.6, 0.0, 0.4, 0.0]
>>> np.testing.assert_allclose(S1 @ right, reference, atol=1e-12)
>>> np.testing.assert_allclose(Mq @ S1, np.diag(q1) @ Mq, atol=1e-12)

```

인덱스 2는 맑음에 해당한다. 비만 지지하는 레이더의 0.6은 맑음과 교집합하면 공집합으로 떨어지고, 남은 0.4는 맑음에 머문다. 지상국은 실제로 맑음에 0.3을 주므로 이 열은 $0.3\times0.6=0.18$의 충돌에 기여한다.

질량 좌표에서는 한 열이 질량을 여러 위치로 분배할 수 있다. 공통도 함수 좌표에서는 $M_q S_1 M_q^{-1}$이 대각선에만 값을 가진다. $j$번째 성분은 자기 계수 $q_1[j]$만 곱해진다. 이것이 원소별 곱셈의 행렬 해석이다.

## 합집합을 취할 때 어느 행렬로 바꾸는가

이접 결합은 각 초점 요소 쌍의 질량을 합집합에 준다. 합집합이 $A$ 안에 들어가려면 양쪽 모두 $A$ 안에 들어가야 한다. 따라서 공집합 질량도 포함하는 부분집합 합 $b$(implicability)로 바꾼다. 같은 부분집합 순서에서 부분집합 합 행렬 $M_b$는 정확히 $M_q$의 전치이다.

$$
b(A)=\sum_{B\subseteq A}m(B),\qquad b_{\cup}=b_1\odot b_2.
$$

```pycon
>>> Mb = get_bfrm(len(frame))
>>> np.testing.assert_array_equal(Mb, Mq.T)
>>> b1, b2 = Mb @ left, Mb @ right
>>> b1.tolist(), b2.tolist()
([0.0, 0.6, 0.0, 1.0], [0.0, 0.0, 0.3, 1.0])
>>> union = np.linalg.solve(Mb, b1 * b2)
>>> union.round(4).tolist()
[0.0, 0.0, 0.0, 1.0]
>>> np.testing.assert_allclose(union, mass_vector(disjunctive_rule(radar, station), frame))
>>> np.testing.assert_allclose(union, combine_vectors(left, right, rule="disjunctive"))

```

이번에는 네 쌍 모두의 합집합이 전체 집합이다. 충돌이 있는 입력으로 바꿀 때는 $b(A)$와 믿음 $\operatorname{Bel}(A)$를 구별해야 한다. 둘은 $m(\varnothing)$만큼 다르다. `powerset_transform(..., domain="implicability")`를 쓰면 이 항을 보존할 수 있다.

## 속도 향상은 어느 단계에서 일어나는가

명시적 행렬은 모든 계수를 확인하기에 편하다. 실제 일괄 계산에서는 `powerset_transform`이 행렬에 반복해서 나타나는 구조를 이용해 이진 비트별로 덧셈과 뺄셈을 한다. 레이더 벡터를 예로 들면 먼저 비 비트를 처리하고, 그다음 맑음 비트를 처리한다. 각 회차에서는 그 비트만 다른 두 위치를 쌍으로 묶는다.

| 단계 | 공집합 | 비 | 맑음 | 전체 집합 |
| --- | ---: | ---: | ---: | ---: |
| 초기 질량 | 0 | 0.6 | 0 | 0.4 |
| 비를 포함한 성분을 비가 없는 대응 성분에 더함 | 0.6 | 0.6 | 0.4 | 0.4 |
| 맑음을 포함한 성분을 맑음이 없는 대응 성분에 더함 | 1 | 1 | 0.4 | 0.4 |

두 번째 회차가 끝나면 네 위치는 정확히 `Mq @ left`와 같다. 반전은 각 쌍의 덧셈을 뺄셈으로 바꾼다. 여러 보고를 함께 처리하려면 부분집합을 마지막 차원에 둔다. 아래의 각 보고는 한 행을 차지하므로, 행렬곱을 확인할 때는 오른쪽에서 전치 `Mq.T`를 곱한다.

```pycon
>>> reports = np.stack([left, right])
>>> common = powerset_transform(reports, domain="commonality")
>>> np.testing.assert_allclose(common, reports @ Mq.T)
>>> fast = powerset_transform(common[0] * common[1], inverse=True)
>>> np.testing.assert_allclose(fast, reference, atol=1e-12)
>>> combine_vectors(left, right).round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

$n$개의 원자가 있으면 빠른 변환 한 번은 $n$회차를 수행하고, 매 회차에 $2^{n-1}$개 위치를 갱신한다. 정변환 두 번, 역변환 한 번, 그 사이의 $2^n$번 곱셈을 합하면 시간은 $O(n2^n)$이고 벡터마다 $O(2^n)$ 공간을 쓴다.

원자 10개를 예로 들면 두 개의 완전한 질량 표를 쌍별로 열거하려면 $4^{10}=1\,048\,576$쌍을 검사해야 한다. 수학적 단계로 세면 세 번의 변환이 합계 15,360번의 덧셈과 뺄셈을 하고, 두 공통도 함수 사이에서는 대응 성분의 곱셈이 1,024번만 필요하다. 실제 시간은 백엔드, 배열 읽기·쓰기, 배치 크기에도 좌우된다. 예를 들어 NumPy 구현은 매 회차 부호 인자도 곱한다. 처음의 두 예보는 각각 초점 요소가 두 개뿐이므로 네 번의 교집합을 직접 계산하는 편이 매우 편하다.

### 연습　세 번째 독립 보고가 도착할 때

세 번째 정보원이 비에 0.5, 전체 집합에 0.5를 준다. 먼저 충돌을 예측하자. 원래의 0.18은 공집합에 남고, 원래 맑음만 지지하던 0.12의 절반도 비와 만나므로 충돌은 0.24로 올라가야 한다. 최종 결과만 관심 있다면 공통도 함수 공간에서 계속 곱하고 마지막에 한 번만 반전하면 된다.

```pycon
>>> third = np.array([0.0, 0.5, 0.0, 0.5])
>>> all_reports = np.stack([left, right, third])
>>> joint = powerset_transform(all_reports).prod(axis=0)
>>> final = powerset_transform(joint, inverse=True)
>>> final.round(4).tolist()
[0.24, 0.56, 0.06, 0.14]
>>> np.testing.assert_allclose(final, combine_vectors(reference, third), atol=1e-12)

```

여기서 `axis=0`은 정보원을 따라 곱하면서 모든 부분집합을 보존한다. 같은 예보를 전달하면 같은 정보원의 지지를 다시 세므로, 이 방법을 쓰기 전에 메시지의 정보원을 확인해야 한다.

## 주파수가 0과 π일 때 무엇을 읽을 수 있는가

부분집합 순서 `∅, A, B, AB`를 그대로 쓴다. 원점에서는 모든 질량의 부호가 같으므로 스펙트럼 값은 1이다.
A의 주파수를 π로 맞추면 A를 포함하는 두 항의 부호가 바뀐다. 아래 예에서 A를 포함하는 질량은
`0.3 + 0.5 = 0.8`이므로, 그 주파수에서의 값은 `0.2 - 0.8 = -0.6`이다.

```pycon
>>> import numpy as np
>>> from dstz import fourier_transform, inverse_fourier_transform, walsh_hadamard_transform
>>> m = [0, .3, .2, .5]
>>> corners = np.pi * np.array([[0, 0], [1, 0], [0, 1], [1, 1]])
>>> spectrum = walsh_hadamard_transform(m)
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> np.testing.assert_allclose(fourier_transform(m, corners), spectrum, atol=1e-12)
>>> np.testing.assert_allclose(walsh_hadamard_transform(spectrum, inverse=True), m, atol=1e-12)

```

이 꼭짓점들만으로 모든 질량을 복원할 수 있다. 중간 주파수의 위상도 보려면 원자 순서대로 격자를 펼치고, 각 축을 0에서 시작해 한 주기를 등간격으로 채우며 2π의 반복을 뺀다. `indexing="ij"`는 첫 번째 축이 A, 두 번째 축이 B가 되게 한다.

```pycon
>>> axis = np.arange(4) * np.pi / 2
>>> grid = np.stack(np.meshgrid(axis, axis, indexing="ij"), axis=-1)
>>> sampled = fourier_transform(m, grid)
>>> np.testing.assert_allclose(inverse_fourier_transform(sampled, 2), m, atol=1e-12)

```

원점에서 푸리에 변환의 혼합 편미분에 $i^{|S|}$를 곱하면 $S$를 포함하는 초점 요소 질량의 합 $q(S)$가 정확히 얻어진다.
따라서 `powerset_transform(m)`으로 원점의 모든 혼합 모멘트를 한 번에 계산할 수 있다. 두 증거의 Walsh–Hadamard 스펙트럼을 곱하고 반전하면 대칭 차집합이 얻어진다. 양쪽 모두 A만 지지하면 배타적 논리는 질량을 공집합에 놓고, 동치는 전체 집합에 놓는다.

```pycon
>>> from dstz import combine_vectors
>>> certain_a = [0, 1, 0, 0]
>>> combine_vectors(certain_a, certain_a, rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors(certain_a, certain_a, rule="xnor").tolist()
[0.0, 0.0, 0.0, 1.0]

```

[Fourier transform of basic probability assignment, 식 (22)–(24), (28)–(37)](https://doi.org/10.1016/j.ins.2025.122818)과 [Walsh-Hadamard Transform of Basic Probability Assignment, 예 2, 명제 8](https://doi.org/10.1007/978-3-032-41960-6_30)을 참고한다.

## 인터페이스 선택과 원문 읽기

| 가진 데이터 | 시작 지점 |
| --- | --- |
| 초점 요소가 적은 사전 | [쌍별 교집합](functions/evpiece/dual.md#usage-dstz.evpiece.dual.conjunctive_rule)으로 충돌 보존 |
| 행렬을 행별로 확인하고 싶음 | [변환 행렬 구성](functions/math/matrix/const.md)과 [`matrix_rule`](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.matrix_rule) 사용 |
| 이미 부호화한 두 벡터 묶음 | [`combine_vectors`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.combine_vectors)로 접속 또는 이접 결합 |
| 여러 독립 보고에서 최종 질량만 필요 | [`powerset_transform`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.powerset_transform)으로 변환한 뒤 정보원을 따라 곱하고 한 번 반전 |

- P. Smets(2002), [The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). [저자 공개 원고](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18)의 3절은 빠른 변환을 다루며, 10.1절의 표 11과 12는 각각 접속 결합 행렬과 이접 결합 행렬의 대각화를 제시한다. 논문의 `QfrM`과 `BfrM`은 여기의 $M_q$와 $M_b$에 해당한다.
- R. Kennes, P. Smets(UAI 1990), [Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122). 빠른 변환과 [`powerset_transform` 구현](../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform)을 비교하며 각 회차가 어떻게 부분집합을 짝짓는지 살펴본다.
