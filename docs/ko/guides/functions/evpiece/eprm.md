# 패턴 연산자로 증거 융합 및 순위 추론

[`dstz.evpiece.eprm` API](../../../api/evpiece/eprm.md)

## 보고 묶음을 출처 순서대로 융합한다 {#usage-dstz.evpiece.eprm.pattern_fusion}

[`pattern_fusion` · 원리와 인자 보기](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion)

먼저 모든 출처를 같은 사건 공간으로 옮긴다. 집합 교집합을 쓰면 예의 B는 A와 충돌하므로
남은 질량이 모두 A에 배정된다. 연산자는 교환법칙이나 결합법칙을 만족할 필요가 없으며,
셋째 보고는 처음 두 보고를 정규화한 결과와 결합된다.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import pattern_fusion
>>> first = Evidence({Element({'A'}): 0.25, Element({'B'}): 0.75})
>>> second = Evidence({Element({'A'}): 1.0})
>>> pattern_fusion([first, second], set.intersection) == second
True

```

## 같은 융합 결과에 결정 규칙을 고른다 {#usage-dstz.evpiece.eprm.eprm}

[`eprm` · 원리와 인자 보기](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm)

집합 증거에서는 기본적으로 최대 피그니스틱 확률로 결정하며, 예에서는 `criterion`으로 최대 믿음으로 바꾼다.
순위 그래프 증거에서는 `ranking_pattern`과 `ranking_decision`을 각각 넘긴다.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import eprm
>>> source = Evidence({Element({'A'}): 0.8, Element({'B'}): 0.2})
>>> eprm([source, source], set.union, preferences={'criterion': 'bel'}) == {Element({'A'})}
True

```

## 관측값이 어떤 후보 항목들을 구별할 수 있는지 찾는다 {#usage-dstz.evpiece.eprm.score_interval_counts}

[`score_interval_counts` · 원리와 인자 보기](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts)

각 항목은 자기 자신의 최솟값과 최댓값을 경계로 쓴다. 다음 예에서 점수 2는 두 번 나오고 두 번 모두
A와 B에 동시에 적중하므로 두 항목으로 된 묶음이 두 번 누적된다. 모든 항목에 적중하는 값은 알고리즘 2에 따라 건너뛴다.

```pycon
>>> from dstz.evpiece.eprm import score_interval_counts
>>> counts = score_interval_counts({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> counts[frozenset('AB')], counts[frozenset('A')]
(2, 3)

```

## 여러 점수 묶음을 질량이 있는 부분 순서로 바꾼다 {#usage-dstz.evpiece.eprm.score_evidence}

[`score_evidence` · 원리와 인자 보기](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence)

예의 세 단일 항목 묶음은 같은 사슬을 만들어 합계 7이 된다. A와 B를 합친 두 번은
둘 다 C를 향하는 간선 두 개를 만든다. 먼저 `score_interval_counts`로 각 묶음의 빈도를 확인할 수 있다.

```pycon
>>> from dstz import Element, Graph
>>> from dstz.evpiece.eprm import score_evidence
>>> source = score_evidence({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> source[Element(Graph.from_order('ABC'))] == 7 / 9
True

```

## 방향이 갈리는 순위를 합친다 {#usage-dstz.evpiece.eprm.ranking_pattern}

[`ranking_pattern` · 원리와 인자 보기](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern)

두 그래프가 A가 B보다 먼저라고 지지하고 한 그래프가 반대 방향을 지지하면 함께 셀 때 A에서 B로 가는 간선이 남는다.
`pattern_fusion`에서는 매번 그래프 두 개만 넘기고 각 회차가 단순 그래프를 출력하므로 이전 회차의 투표 수는 0으로 돌아간다.

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import ranking_pattern
>>> ab, ba = Graph.from_order('AB'), Graph.from_order('BA')
>>> ranking_pattern(ab, ba) == Graph(())
True
>>> ranking_pattern(ab, ab, ba) == ab
True

```

## 증거가 지지하는 국소 순서를 추출한다 {#usage-dstz.evpiece.eprm.ranking_decision}

[`ranking_decision` · 원리와 인자 보기](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision)

A와 B가 모두 C보다 앞서더라도 A와 B를 비교할 수 없으면 예에서는 경로 두 개를 유지한다.
여러 그래프가 똑같이 최적이면 먼저 함께 `ranking_pattern`을 호출한다. 고립 항목은 순서를 주지 않는다.
단일 승자 그래프에서도 시작점과 끝점으로 걸러 서로 다른 경로의 공통 간선이 지름길을 만들지 않게 한다.

```pycon
>>> from dstz import Element, Evidence, Graph
>>> from dstz.evpiece.eprm import ranking_decision
>>> graph = Graph('ABC', [('A', 'C'), ('B', 'C')])
>>> sorted(ranking_decision(Evidence({Element(graph): 1.0})))
[('A', 'C'), ('B', 'C')]

```

## 내부 구현

이 보조 함수들은 소스를 읽거나 디버깅할 때 참고합니다.

### 간선이 없는 그래프와 빈 그래프를 구별한다 {#usage-dstz.evpiece.eprm._empty_pattern}

[`_empty_pattern` · 원리와 인자 보기](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern)

그래프에 아직 정점이 있으면 일반 융합은 그것을 유지한다. 스칼라 0도 유효한 사건이다.

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import _empty_pattern
>>> _empty_pattern(Graph('A')), _empty_pattern(Graph(())), _empty_pattern(0)
(False, True, False)

```

### 융합이나 결정 전에 질량이 0인 사건을 제외한다 {#usage-dstz.evpiece.eprm._pattern_source}

[`_pattern_source` · 원리와 인자 보기](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source)

먼저 분포 전체를 확인하여 잘못된 입력이 뒤의 곱셈 누적에서 상쇄되지 않게 한다.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import _pattern_source
>>> source = Evidence({Element(()): 0.0, Element(('A',)): 1.0})
>>> len(_pattern_source(source, lambda order: not order))
1

```

### 동률 최장 경로의 마지막 단계를 찾는다 {#usage-dstz.evpiece.eprm._longest_predecessors}

[`_longest_predecessors` · 원리와 인자 보기](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors)

위상 순서대로 거리를 전파한다. 어떤 정점에 길이가 같은 여러 경로로 도달할 수 있으면 최적 선행자를 모두 유지한다.

```pycon
>>> from dstz.evpiece.eprm import _longest_predecessors
>>> graph = {'A': {'B', 'C'}, 'B': {'C'}, 'C': set()}
>>> _longest_predecessors('A', graph, 'ABC')['C']
{'B'}

```

### 중간 항목을 건너뛰는 지름길을 제거한다 {#usage-dstz.evpiece.eprm._longest_edges}

[`_longest_edges` · 원리와 인자 보기](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges)

A에서 B를 거쳐 C로 가는 경로가 이미 있으면 C로 가는 직접 간선은 제거된다. 먼저 위상 순서대로
각 시작점에서의 최대 거리를 계산한 다음 끝점에서 거꾸로 추적하여 모든 경로를 열거하는 일을 피한다.

```pycon
>>> from dstz.evpiece.eprm import _longest_edges
>>> kept = _longest_edges({('A', 'B'), ('B', 'C'), ('A', 'C')})
>>> sorted(kept)
[('A', 'B'), ('B', 'C')]

```
