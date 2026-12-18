# 집합, 순열, 그래프, 수치 백엔드

같은 세 원자 A, B, C라도 집합은 어떤 원소가 포함되는지를, 순열은 그 순서까지, 그래프는 분기와 합류를 나타낼 수 있습니다. 먼저 초점 요소의 의미를 정하고, 다음으로 초점 요소 사이의 연산을 고르며, 마지막으로 빈 결과를 어떻게 처리할지 정합니다.

## 각 초점 요소에는 고유한 진리표가 있다

두 센서가 세 스위치 A, B, C를 감시합니다. 첫 기록은 A와 B 중 하나가 켜져 있다는 것만 알며, 둘째 기록은 A와 B가 모두 켜져 있음을 확인합니다. 두 기록 모두 C를 배제합니다. 관련된 스위치만 `{A, B}`로 쓰면 두 기록의 차이가 사라집니다.

[![“A 또는 B” 행은 특징 (0, 0, −1)과 질량 0.2를 가진다. “A 그리고 B” 행은 특징 (+1, +1, −1)과 질량 0.8을 가진다.](../assets/features.png){ .lesson-figure }](../assets/features.png)

[Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913)의 2.4절에 있는 균형 삼진법 규약에서 `−1`은 거짓, `0`은 절반만 참, `1`은 참을 뜻합니다. 어떤 판단이 `1`에 이르지 않았다는 것만 안다면 여전히 `0`과 `−1`의 두 가능성이 남습니다. 아래에서는 논문 표 2의 미정 상태와 식 (14)의 동시 발생 상태를 한 예에 함께 둡니다.

| 기록 | A | B | C | 기록 전체에 할당한 질량 |
| --- | ---: | ---: | ---: | ---: |
| A, B 미정 | 0 | 0 | −1 | 0.2 |
| A, B 동시에 켜짐 | 1 | 1 | −1 | 0.8 |

무작위 그래프 집합에서는 각 행이 하나의 그래프입니다. 여기서는 같은 정점 집합을 쓰고, 해당 행의 판단을 `features`에 기록합니다. 어느 정점의 값이든 바꾸면 그 그래프에만 질량을 할당할 수 있습니다. 관측이 없는 정점은 특징을 생략할 수 있지만 명시적인 `0`은 고유한 의미를 가집니다.

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, ternary_features
>>> either = Graph("ABC", features=ternary_features("ABC", {"A", "B"}))
>>> both = Graph("ABC", features={"A": 1, "B": 1, "C": -1})
>>> readings = Evidence({Element(either): 0.2, Element(both): 0.8})
>>> [(dict(k.value.features)["A"], m) for k, m in readings.items()]
[(0, 0.2), (1, 0.8)]

```

`ternary_features`는 집합 초점 요소를 전이 가능 믿음 모델(TBM)에 따라 변환합니다. 단일 원소 초점 요소의 원소에는 `1`, 다중 원소 초점 요소의 각 원소에는 `0`, 프레임의 나머지 명제에는 `−1`을 줍니다. “동시 발생”을 나타내려면 `both`처럼 그 행을 직접 지정합니다.

논문 식 (14)의 첫 행도 C를 절반만 참으로 남기며 부호는 `(0, 0, 0)`입니다. 이 행과 둘째 행을 집합으로 투영하면 질량 `0.2`가 `{A, B, C}`에 할당된다는 것을 볼 수 있습니다.

```pycon
>>> from dstz.evpiece import ternary_mass
>>> pending = Graph("ABC", features=ternary_features("ABC", set("ABC")))
>>> original = Evidence({Element(pending): 0.2, Element(both): 0.8})
>>> ternary_mass(original) == {Element(set("ABC")): 0.2, Element(set("AB")): 0.8}
True

```

그래프 교집합은 유지할 정점과 간선을 결정합니다. 공통 정점의 두 판단을 어떻게 합칠지는 `feature_rule`이 지정합니다. 아래에서는 이 예에만 두 판단 중 작은 값을 취하도록 정합니다. 첫 기록과 둘째 기록을 교집합하면 A와 B에 중간값이 남습니다. `graph_rule`은 같은 결과의 질량을 합산합니다.

```pycon
>>> from functools import partial
>>> operation = partial(Graph.intersection, feature_rule=lambda node, x, y: min(x, y))
>>> result = graph_rule(readings, Evidence({Element(either): 1.0}), operation)
>>> result == {Element(either): 1.0}
True
>>> sensor = Graph("ABC", features={"A": 0.35, "B": -0.1})
>>> dict(sensor.features)["A"]
0.35

```

연산은 정점, 왼쪽 값, 오른쪽 값을 받으므로 정점마다 다른 규칙을 쓸 수 있습니다. 초점 요소별로 규칙을 고르려면 `graph_rule`에 넘기는 `operation` 안에서 두 그래프의 `features`를 읽은 뒤 그래프 교집합이나 합집합을 호출합니다. 양쪽이 서로 다른 값을 주었는데 규칙을 지정하지 않으면 `ValueError`를 발생시킵니다. 한쪽만 값을 주면 그 정점이 결과에 남는 경우 그 값을 유지합니다.

부동소수점 특징에는 연속 측정값을 기록할 수 있습니다. 관측 자체가 구간이고 양 끝점에도 불확실성이 있으면 [구간 초점 요소의 밀도 적분](evidence.md#interval-evidence)을 할 수 있습니다.

### 삼진 기록으로 우도 계산하기

논문 표 5에서 A와 B는 각각 균열과 코팅 결함의 검출을 뜻합니다. 다섯 가지 검출 기록의 두 필드는 모두 `1`, `−1`, `0`으로 검출, 배제, 결과 보류를 나타냅니다. 각 행에는 고유한 확률이 있습니다. 균열의 우도를 계산하려면 각 행에서 값이 `0` 또는 `1`인 필드를 모아 집합으로 만들고, 같은 집합의 확률을 합산합니다.

```pycon
>>> from dstz import Element, Evidence, Graph, pl
>>> from dstz.evpiece import ternary_mass
>>> rows = {(1, -1): 0.10, (-1, 1): 0.05, (1, 1): 0.20, (1, 0): 0.25, (0, 0): 0.40}
>>> records = Evidence({Element(Graph("AB", features={"A": x, "B": y})): p
...                     for (x, y), p in rows.items()})
>>> masses = ternary_mass(records)
>>> round(masses[Element({"A", "B"})], 2), round(pl(Element("A"), masses), 2)
(0.85, 0.95)

```

마지막 세 행은 모두 A와 B를 유지하므로 질량 합계는 `0.85`입니다. 여기에 A만 남기는 `0.10`을 더하면 `Pl(A) = 0.95`가 됩니다. 이 단계는 세 기록을 한 집합으로 합치며, 검출과 보류를 구별해야 할 때는 원래 `records`를 다시 볼 수 있습니다.

같은 기록 묶음으로 표 6의 삼진 접두 부호도 확인할 수 있습니다. 각 행의 발생 확률로 평균 부호 길이를 계산하며, 단위는 체크 기록당 삼진 자릿수입니다. 비트 단위 Shannon 엔트로피를 `log₂ 3`으로 나누면 같은 단위의 엔트로피가 됩니다.

```pycon
>>> import math
>>> from dstz.math.stat.moment import shannon_entropy
>>> words = {(0, 0): "0", (1, 0): "1", (1, 1): "20", (1, -1): "21", (-1, 1): "22"}
>>> round(sum(p * len(words[row]) for row, p in rows.items()), 2)
1.35
>>> round(shannon_entropy(records) / math.log2(3), 3)
1.288

```

## 초점 요소가 교집합 방식을 결정하게 하기

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, rps_left_rule, rps_right_rule
>>> left = Evidence({Element(("A", "B", "C")): 1.0})
>>> right = Evidence({Element(("C", "A")): 1.0})
>>> next(iter(rps_left_rule(left, right))).value
('A', 'C')
>>> next(iter(rps_right_rule(left, right))).value
('C', 'A')
>>> chain = Graph.from_order(("A", "B", "C"))
>>> shortcut = Graph.from_order(("A", "C"))
>>> chain.intersection(shortcut) == Graph({"A", "C"})
True

```

그래프 교집합은 공통 정점과 공통 간선을 유지합니다. 첫 그래프에는 `A → C` 간선이 없으므로 교집합 뒤에는 고립된 정점 두 개만 남습니다. 순열의 왼쪽 교집합은 B를 걸러 내어 결과에서 A와 C가 인접하게 만듭니다. 이런 차이 때문에 두 교집합은 서로 대신할 수 없습니다.

```pycon
>>> first = Evidence({Element(chain): 1.0})
>>> second = Evidence({Element(shortcut): 1.0})
>>> graph_rule(first, second, Graph.union)[Element(chain.union(shortcut))]
1.0
>>> from dstz.evpiece import combine_focals
>>> combined = combine_focals(first, second, Graph.intersection)
>>> combined[Element(Graph({"A", "C"}))]
1.0

```

1. **두 초점 요소를 어떻게 연산하는가?** `combine_focals`는 두 초점 요소의 원래 값을 `operation`에 넘겨 쌍마다 결과 하나를 얻습니다. 위 예에서는 `Graph.intersection`으로 그래프 교집합을 구합니다.
2. **두 질량(mass)을 어떻게 합치는가?** [`combine_focals`](../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals)는 초점 요소 쌍의 질량을 곱한 뒤 같은 결과의 곱을 합산합니다. 질량을 합치는 방식을 바꾸려면 질량 계산 함수를 따로 작성해야 합니다.

한 쌍의 순열은 여러 후보 순서를 낳을 수 있으며, `wang_orthogonal_rule`은 그 쌍의 질량 곱을 각 후보에 똑같이 나눕니다. `graph_rule`은 기본적으로 비어 있지 않은 그래프의 질량 합으로 정규화하고, `normalize=False`를 넘기면 충돌을 보존합니다. 그래프는 정점이 하나라도 남아 있으면 비어 있지 않습니다.

## 인접 행렬로 순열 표현하기

대각 항목은 어떤 원소가 나타났는지를 기록하고, 비대각 항목은 인접한 두 원소만 연결합니다. `A → B → C`에서 B를 제거해도 순열은 A가 C보다 앞선다고 단정할 수 있으므로, A와 C로 제한할 때는 경로를 다시 이어야 합니다.

```pycon
>>> from dstz import Element, Evidence, encode_adjacency, decode_adjacency, rps_measures
>>> from dstz.element.adjacency import adjacency_intersection
>>> abc = encode_adjacency("ABC", "ABC")
>>> ca = encode_adjacency("CA", "ABC")
>>> decode_adjacency(adjacency_intersection(abc, ca), "ABC").value
('A', 'C')
>>> decode_adjacency(adjacency_intersection(abc, ca, side="right"), "ABC").value
('C', 'A')
>>> rankings = Evidence({Element(("A", "C")): .7, Element(("C", "A")): .3})
>>> scores = rps_measures("AC", rankings)
>>> scores["pl_sup"], scores["pl_oc"]
(1.0, 0.7)

```

두 순열 모두 A와 C를 포함하므로 지지 집합 개연성은 1입니다. 두 원소의 앞뒤 관계까지 일치하도록 요구하면 0.7만 남습니다.
여러 점수 묶음이 주어지면 [sample_rankings, fuse_rankings, rps_marginal](functions/evpiece/rps.md)로 관측에서 순열 증거를 만들고, 신뢰도에 따라 융합한 뒤 위치별로 질량을 할당할 수 있습니다. 여기서는 점수가 높은 원소가 앞에 옵니다. [Cheng 등, 정의 9–12 및 6.2절](https://doi.org/10.1016/j.cja.2026.104569)

## 점수 구간에서 그래프의 순서 추론하기

첫 묶음에서는 A와 B의 값 범위가 2에서 겹치고, 둘째 묶음은 이를 분리합니다. `score_evidence`는 구간의 겹침에서 그래프 증거를 만듭니다. 여기서 화살표는 낮은 점수에서 높은 점수로 향하며, `ranking_decision`은 낮은 쪽에서 높은 쪽으로 가는 경로를 반환합니다.

```pycon
>>> from dstz import eprm, pattern_fusion
>>> from dstz.evpiece import score_evidence, ranking_pattern, ranking_decision
>>> group1 = score_evidence({"A": [1, 2], "B": [2, 3], "C": [4]})
>>> group2 = score_evidence({"A": [1], "B": [2], "C": [3]})
>>> sorted(eprm([group1, group2], ranking_pattern, ranking_decision))
[('A', 'B', 'C')]

```

결정 전의 각 그래프와 질량을 보려면 `pattern_fusion([group1, group2], ranking_pattern)`을 호출합니다.
주어진 순서대로 쌍을 융합하며, 각 단계에서 비어 있지 않은 사건의 총질량으로 나눕니다. 완전한 충돌이면 `ValueError`를 발생시킵니다.
정확한 규약은 [패턴 융합과 결정](functions/evpiece/eprm.md) 및 [Zhan 등, 3.5절과 알고리즘 1–5](https://arxiv.org/abs/2402.13058v2)를 참고하세요.

## NetworkX로 무작위 그래프 집합 확장하기

무작위 그래프 집합(Random Graph Set, RGS)에서는 그래프 하나가 초점 요소 하나이고 질량은 그래프 전체에 할당됩니다. `A → B → C`와 `A → C`는 모두 A에서 C에 도달할 수 있습니다. 융합 결과가 이 공통 도달 가능성을 유지하게 하려면, 그래프 두 개를 받아 그래프 하나를 반환하는 함수를 `graph_rule`의 `operation`에 넘기면 됩니다.

이 예의 선택적 의존성 NetworkX는 `python -m pip install networkx`로 설치할 수 있습니다. 방향 그래프에 모든 정점을 먼저 추가하고 그다음에 간선을 추가하면 고립 정점과 간선 방향을 보존할 수 있습니다. [`transitive_closure`](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_closure.html)로 도달 가능한 정점 쌍에 간선을 채우며, `reflexive=None`은 자기 루프 생성을 막습니다.

```pycon
>>> import networkx as nx
>>> from dstz import Element, Evidence, Graph, graph_rule
>>> def reachability(graph: Graph) -> Graph:
...     network = nx.DiGraph()
...     network.add_nodes_from(graph.vertices)
...     network.add_edges_from(graph.edges)
...     paths = nx.transitive_closure(network, reflexive=None)
...     return Graph(paths.nodes, paths.edges, features=graph.features)
...
>>> def common_reachability(left: Graph, right: Graph) -> Graph:
...     return reachability(left).intersection(reachability(right))
...
>>> chain = Graph.from_order(("A", "B", "C"))
>>> shortcut = Graph.from_order(("A", "C"))
>>> first = Evidence({Element(chain): 0.6, Element(shortcut): 0.4})
>>> second = Evidence({Element(shortcut): 0.75, Element(Graph({"D"})): 0.25})
>>> direct = graph_rule(first, second, normalize=False)
>>> reachable = graph_rule(first, second, operation=common_reachability, normalize=False)
>>> target = Element(shortcut)
>>> isolated = Element(Graph({"A", "C"}))
>>> empty = Element(Graph(()))
>>> for result in (direct, reachable):
...     print(f"{result.get(target, 0.0):.2f}",
...           f"{result.get(isolated, 0.0):.2f}",
...           f"{result.get(empty, 0.0):.2f}")
0.30 0.45 0.25
0.75 0.00 0.25

```

세 열은 차례로 간선 하나만 있는 그래프 `A → C`, 고립 정점 A와 C만 있는 그래프, 빈 그래프의 원래 질량을 줍니다.

첫 행의 화살표는 직접 연결을 뜻합니다. 두 직접 경로가 교집합될 때만 간선이 남아 질량은 `0.4 × 0.75 = 0.30`입니다. 연쇄와 직접 경로의 교집합에는 고립 정점 두 개만 남아 `0.6 × 0.75 = 0.45`가 됩니다. 둘째 행의 화살표는 도달 가능성을 뜻하며 B를 거치는 경로도 포함하므로 `A → C`의 질량은 `0.30 + 0.45 = 0.75`입니다.

D만 있는 그래프는 첫 증거의 두 그래프 어느 쪽과도 공통 정점이 없으므로 두 충돌 질량은 모두 `0.25`입니다. D를 A로 바꾸고 예제를 다시 실행해 보세요. 그러면 두 행의 충돌 질량이 모두 0이 되고, `reachable.get(Element(Graph({"A"})), 0.0)`로 정점 A만 있는 그래프가 받은 `0.25`를 읽을 수 있습니다.

어느 출처가 지원하든 도달 관계를 유지하려면 먼저 둘째 증거의 A를 원래 예의 D로 돌려놓고, 다음으로 `common_reachability`의 `intersection`을 `union`으로 바꾸세요.

## 연결 관계 그리기

`plot_focals`는 순열 증거나 그래프 증거를 받습니다. 초점 요소마다 하위 그림이 하나씩 배치되며 질량 순으로 정렬됩니다. 아래 첫 그래프에서 A와 B 사이에는 양방향 간선이 있고 D는 고립 정점입니다. 마지막 초점 요소에는 정점이 없으며 충돌 0.1을 유지합니다.

```pycon
>>> from dstz import plot_focals
>>> network = Graph("ABCD", [("A", "B"), ("B", "A"), ("B", "C")])
>>> graphs = Evidence({Element(network): 0.55, Element(shortcut): 0.35, Element(Graph(())): 0.1})
>>> drawing = plot_focals(graphs)
>>> len(drawing.axes), len(plot_focals(left).axes)
(3, 1)

```

![질량이 차례로 0.55, 0.35, 0.1인 그래프 초점 요소 세 개. 각각 네 정점 그래프, 연쇄, 빈 그래프를 나타낸다.](structured.png)

`drawing.savefig("graphs.svg")`로 저장합니다. 여기서는 작은 그래프를 보여 주려고 짧은 레이블을 쓰지만, 복잡한 네트워크는 나누어 표시하는 편이 좋습니다.

## 배열을 쓸 만한 때

각 증거의 초점 요소가 몇 개뿐이면 희소 `Evidence`를 우선하세요. 이미 벡터 묶음이 있고 마지막 축이 이진 부분 집합 순서로 배열되어 있으면 고속 뫼비우스 변환을 쓸 수 있습니다. 프레임 `["A", "B"]`에서 인덱스 0, 1, 2, 3은 각각 공집합, A, B, 전체 집합을 나타냅니다. 두 벡터는 같은 원자 순서를 사용해야 합니다.

```pycon
>>> from dstz import get_backend, use_backend
>>> from dstz.math.matrix.transforms import mass_vector, combine_vectors, from_mass_vector
>>> frame = ["A", "B"]
>>> source = Evidence({Element({"A"}): 0.6, Element(set(frame)): 0.4})
>>> with use_backend("numpy"):
...     vector = mass_vector(source, frame)
...     fused = combine_vectors(vector, [0, 0, 0.3, 0.7])
...     print([round(value, 2) for value in fused.tolist()])
[0.18, 0.42, 0.12, 0.28]
>>> result = from_mass_vector(fused, frame, atol=1e-12)
>>> round(result[Element(set())], 2)
0.18
>>> get_backend()
'numpy'

```

`use_backend("numpy")`의 이름을 `torch` 또는 `jax`로 바꾸면 백엔드를 전환합니다. 호출을 중첩할 수 있고, 블록을 벗어나면 원래 설정으로 돌아갑니다. `combine_vectors`의 앞쪽 차원은 브로드캐스트할 수 있지만 마지막 축의 길이는 같아야 합니다. 배열 인터페이스는 계산 그래프를 보존하며, 희소 `Evidence`로 되돌아오면 Python 부동소수점을 사용합니다.

`powerset_transform`의 `commonality`는 상위 집합 합을, `implicability`는 하위 집합 합을 계산합니다. 둘 다 공집합 항목을 유지하므로 앞자의 0번 항목은 총질량이고 뒤자의 0번 항목은 충돌입니다. 예전 스칼라 조회 `dstz.q`는 공집합 질량을 배제하며 `q(∅)`는 비어 있지 않은 질량의 합입니다. 이 두 정의를 섞으면 역변환에서 충돌이 사라집니다.

`belief_transform`은 Bel 또는 Pl을 묶음으로 계산합니다. 둘 다 공집합 질량을 직접 기록하지 않으므로 역변환할 때 알려진 총질량에서 전체 집합의 값을 빼 충돌을 복원합니다. 기본 총질량은 1이며, 정규화되지 않은 데이터를 다룰 때는 `total_mass`를 넘깁니다.

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> bounds = belief_transform(fused, domain="plausibility")
>>> [round(value, 2) for value in bounds.tolist()]
[0.0, 0.7, 0.4, 0.82]
>>> restored = belief_transform(bounds, domain="plausibility", inverse=True)
>>> [round(value, 2) for value in restored.tolist()]
[0.18, 0.42, 0.12, 0.28]

```

고속 변환은 각 이진 비트를 한 번 처리하며, 벡터마다 `O(n 2ⁿ)`번의 연산과 `O(2ⁿ)` 저장 공간을 필요로 합니다. 원자 20개의 배정밀도 벡터는 8 MiB를 차지하고, 명시적 정사각 행렬은 8 TiB가 필요합니다. 실제 계산에서는 중간 배열과 그래디언트도 생깁니다. 원자가 많으면 `monte_carlo_conjunctive`로 교집합 빈도를 추정할 수 있지만, 충돌이 아주 높으면 유한한 샘플링이 양립하는 쌍에 하나도 닿지 못할 수 있습니다.

## 같은 질량, 다른 내부 상태 수

```pycon
>>> from dstz.math.stat.moment import deng_entropy, rps_entropy, shannon_entropy, nonspecificity
>>> pair = Evidence({Element(("A", "B")): 1.0})
>>> [round(measure(pair), 3) for measure in (shannon_entropy, nonspecificity, deng_entropy, rps_entropy)]
[0.0, 1.0, 1.585, 2.0]

```

질량이 초점 요소 하나에 집중되어 있으므로 질량 범주별로 계산한 Shannon 엔트로피는 0입니다. 이 초점 요소에는 원자가 둘 있으며 비특이성은 1 bit입니다. Deng 엔트로피는 비어 있지 않은 부분 집합 세 개를, RPS 엔트로피는 비어 있지 않은 순열 네 개를 셉니다. 둘은 각각 `log₂ 3`과 `log₂ 4`를 줍니다.

`ternary_codes`는 식 (18)의 완전한 삼진 공간을 내며 모두 거짓과 모두 참도 포함합니다. 최대 Deng 엔트로피를 계산할 때 논문의 표 3과 표 4는 절반만 참인 자리가 적어도 하나 있는 부호만 열거합니다. $n$개 명제에는 그러한 부호가 $3^n-2^n$개 있고 각 행의 질량은 같습니다.

```pycon
>>> from dstz import max_deng_codes, ternary_codes
>>> len(list(ternary_codes(2))), len(list(ternary_codes(3)))
(9, 27)
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]
>>> len(list(max_deng_codes(3)))
19

```

각 행에서 값이 `0` 또는 `1`인 원자를 모아 집합으로 만듭니다. 원자가 둘일 때 마지막 세 행은 모두 `{A, B}`에 해당하므로 이 집합은 `3/5`를 받고, 두 단일 원소 집합은 각각 `1/5`를 받습니다. 부호에서 논문 식 (15)를 확인하려면 각 행에 똑같이 나눈 질량을 집합으로 투영한 뒤 Deng 엔트로피를 계산합니다.

```pycon
>>> frame = "ABC"
>>> codes = list(max_deng_codes(len(frame)))
>>> uniform = Evidence({Element(Graph(frame, features=dict(zip(frame, code)))): 1 / len(codes)
...                     for code in codes})
>>> math.isclose(deng_entropy(ternary_mass(uniform)), math.log2(19))
True

```

### 원자 수만 알 때 엔트로피 상한 계산하기

상한만 필요하면 식별 프레임의 원자 수를 직접 넘깁니다. `max_deng_entropy`는 식 (15)의 $3^n-2^n$으로 상태 수를 계산합니다. `max_rps_entropy`는 순열 길이로 세며, 두 함수 모두 초점 요소를 열거하는 비용을 없앱니다.

측정 엔트로피와 상한을 비교하기 전에 초점 요소의 표현을 통일하고 같은 초점 요소에 할당된 질량을 합하세요. 예를 들어 `Element("A")`과 `Element({"A"})`가 모두 단일 원소 집합 A를 나타내고 각각 질량 `0.5`를 가진다면, 두 키를 그대로 `deng_entropy`에 넘기면 1 bit가 계산됩니다. 합친 뒤에는 A의 질량이 `1.0`이고 엔트로피는 0 bit입니다. 순열의 단일 원소도 `Element(("A",))`로 통일해야 합니다.

예를 들어 A, B, C가 임의의 순서로 나타날 수 있으면 단일 원소 순열 세 개에는 내부 상태가 각각 1개, 이원소 순열 여섯 개에는 각각 4개, 삼원소 순열 여섯 개에는 각각 15개가 있습니다. 합계는 $3\times1+6\times4+6\times15=117$이고 대응하는 최대 RPS 엔트로피는 $\log_2 117$ bit입니다. [Maximum Entropy of Random Permutation Set, 식 (19)와 표 1](https://arxiv.org/abs/2203.11941v1)

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(max_deng_entropy(3), deng_entropy(ternary_mass(uniform)))
True

```

각 초점 요소에 질량이 얼마나 배분되는지 보려면 작은 프레임에서 `dstz.math.stat.distribution`의 `max_deng_entropy_distribution` 또는 `max_rps_entropy_distribution`을 호출하세요.

다음 장에서는 [증거 모델을 훈련하는 방법](learning.md)을 설명합니다.
