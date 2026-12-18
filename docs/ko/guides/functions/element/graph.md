# 방향 그래프 생성 및 병합

[`dstz.element.graph` API](../../../api/element/graph.md)

## 방향 간선으로 후보 사이의 관계 기록하기 {#usage-dstz.element.graph.Graph}

[`Graph` · 원리와 인자 보기](../../../api/element/graph.md#dstz.element.graph.Graph)

관측에 선후 관계와 연결 간선이 없는 후보가 함께 들어 있다면, 모든 꼭짓점과 알려진 방향 간선을 따로 모은다.
예제에는 간선이 하나뿐이지만 세 꼭짓점이 모두 그래프에 들어 있다.
그래프를 요소로 감싸면 그래프 전체에 질량을 할당할 수 있다.

```pycon
>>> from dstz.element.graph import Graph
>>> graph = Graph(['a', 'b', 'c'], [('a', 'b')])
>>> len(graph.edges), sorted(graph.vertices)
(1, ['a', 'b', 'c'])

```

## 간선이 없는 꼭짓점이 보존되는지 확인하기 {#usage-dstz.element.graph.Graph.\_\_init\_\_}

[`Graph.__init__` · 원리와 인자 보기](../../../api/element/graph.md#dstz.element.graph.Graph.__init__)

간선 목록에서 그래프를 만들기 전에, 간선 목록에 나타나지 않는 노드까지 포함한 완전한 꼭짓점 목록을 준비한다.
예제는 a에서 b로만 연결하지만 꼭짓점 집합을 확인해도 `True`를 얻어 c도 저장되었음을 보여 준다.
`features`로 꼭짓점별 판단도 따로 기록할 수 있다. 두 번째 그래프에서 A의 값은 `0`,
B의 값은 `0.25`, C는 기록되지 않았다. A를 읽으면 `0`이 나오며 빠진 C와 구분할 수 있다.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('abc', [('a', 'b')]).vertices == frozenset('abc')
True
>>> dict(Graph('ABC', features={'A': 0, 'B': 0.25}).features)['A']
0

```

## 작업 단계를 인접 의존 관계로 바꾸기 {#usage-dstz.element.graph.Graph.from_order}

[`Graph.from_order` · 원리와 인자 보기](../../../api/element/graph.md#dstz.element.graph.Graph.from_order)

단계 순서를 알면 서로 다른 단계 이름을 실행 순서대로 넘긴다.
예제는 a 다음의 b가 a에서 b로 향하는 간선 하나와 같음을 확인한다.
단계 이름에 여러 문자가 들어 있으면 문자별로 나뉘지 않도록 목록으로 넘긴다.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab') == Graph('ab', [('a', 'b')])
True

```

## 두 절차에서 일치하는 방향 찾기 {#usage-dstz.element.graph.Graph.intersection}

[`Graph.intersection` · 원리와 인자 보기](../../../api/element/graph.md#dstz.element.graph.Graph.intersection)

절차를 비교하기 전에 단계 이름을 맞춘 다음 두 그래프의 교집합을 구한다.
예제에서 양쪽에 a와 b가 있지만 연결 방향이 반대이므로 결과는 두 꼭짓점만 있고 간선은 없는 그래프와 같다.
공통 단계가 전혀 없는지 판단할 때는 꼭짓점 집합을 확인한다.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab').intersection(Graph.from_order('ba')) == Graph('ab')
True

```

## 여러 기록에 나타나는 단계 모으기 {#usage-dstz.element.graph.Graph.union}

[`Graph.union` · 원리와 인자 보기](../../../api/element/graph.md#dstz.element.graph.Graph.union)

두 부분 절차를 정리할 때 각자 관측한 꼭짓점과 간선을 따로 그래프에 넣은 다음 합집합을 구한다.
예제에서 두 고립 꼭짓점이 모두 보존되며, 결과는 a와 b만 포함하는 그래프와 같다.
선후 관계까지 추론하려면 간선을 보완할 추가 증거가 필요하다.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('a').union(Graph('b')) == Graph('ab')
True

```

## 내부 구현

이 보조 함수들은 소스를 읽거나 디버깅할 때 참고합니다.

### 두 그래프가 같은 꼭짓점에 내리는 다른 판단 확인하기 {#usage-dstz.element.graph.Graph._merge_features}

[`Graph._merge_features` · 원리와 인자 보기](../../../api/element/graph.md#dstz.element.graph.Graph._merge_features)

그래프 교집합이나 합집합을 호출할 때 양쪽 값을 처리하는 규칙을 넘긴다. 한쪽에만 나타난 값은 그대로 보존하며,
양쪽 모두 값이 할당되지 않은 꼭짓점은 빠진 채로 둔다.

```pycon
>>> from dstz import Graph
>>> a = Graph('x', features={'x': 1})
>>> b = Graph('x', features={'x': 0})
>>> dict(a.intersection(b, feature_rule=lambda node, x, y: min(x, y)).features)
{'x': 0}

```
