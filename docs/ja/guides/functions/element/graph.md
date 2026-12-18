# 有向グラフを構築・統合する

[`dstz.element.graph` の API](../../../api/element/graph.md)

## 有向辺で候補の関係を記録する {#usage-dstz.element.graph.Graph}

[`Graph` · 仕組みと引数を見る](../../../api/element/graph.md#dstz.element.graph.Graph)

観測に前後関係と、線で結ばれない候補が同時に含まれるなら、すべての頂点と既知の有向辺を別々に集める。
例には辺が一つしかないが、三つの頂点はすべてグラフに含まれる。
グラフを要素として包めば、グラフ全体に質量を割り当てられる。

```pycon
>>> from dstz.element.graph import Graph
>>> graph = Graph(['a', 'b', 'c'], [('a', 'b')])
>>> len(graph.edges), sorted(graph.vertices)
(1, ['a', 'b', 'c'])

```

## 辺のない頂点が保たれるか確認する {#usage-dstz.element.graph.Graph.\_\_init\_\_}

[`Graph.__init__` · 仕組みと引数を見る](../../../api/element/graph.md#dstz.element.graph.Graph.__init__)

辺表からグラフを作る前に、辺表に現れないノードも含めて完全な頂点一覧を用意する。
例は a から b だけを結び、頂点集合を確認しても `True` を得る。c も保存されたことが分かる。
`features` で頂点ごとの判断も記録できる。二つ目のグラフでは A の値が `0`、
B の値が `0.25`、C は記録されていない。A を読むと `0` が得られ、欠けている C と区別できる。

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('abc', [('a', 'b')]).vertices == frozenset('abc')
True
>>> dict(Graph('ABC', features={'A': 0, 'B': 0.25}).features)['A']
0

```

## 操作手順を隣接依存関係に変える {#usage-dstz.element.graph.Graph.from_order}

[`Graph.from_order` · 仕組みと引数を見る](../../../api/element/graph.md#dstz.element.graph.Graph.from_order)

手順の順序が分かっているときは、互いに異なる手順名を実行順に渡す。
例では a の次が b であることが、a から b へ向かう一つの辺と等しいことを確認する。
手順名が複数文字を含むときは、文字ごとに分割されないようリストで渡す。

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab') == Graph('ab', [('a', 'b')])
True

```

## 二つの手順で一致する方向を見つける {#usage-dstz.element.graph.Graph.intersection}

[`Graph.intersection` · 仕組みと引数を見る](../../../api/element/graph.md#dstz.element.graph.Graph.intersection)

手順を比べる前に手順名をそろえ、それから二つのグラフの交差を取る。
例では双方に a と b があるが、結ぶ方向が逆なので、結果は二つの頂点だけを含む辺なしグラフに等しい。
共通の手順がまったくないかを判断するときは頂点集合を確認する。

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab').intersection(Graph.from_order('ba')) == Graph('ab')
True

```

## 複数の記録に現れる手順をまとめる {#usage-dstz.element.graph.Graph.union}

[`Graph.union` · 仕組みと引数を見る](../../../api/element/graph.md#dstz.element.graph.Graph.union)

二つの部分的な手順を整理するとき、それぞれで観測された頂点と辺を別々のグラフに入れ、次に和集合を取る。
例では二つの孤立頂点がどちらも保たれ、結果は a と b だけを含むグラフに等しい。
前後関係まで推論するには、辺を補う追加証拠が必要である。

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('a').union(Graph('b')) == Graph('ab')
True

```

## 内部実装

この補助関数は、ソースコードを読むときやデバッグに使います。

### 二つのグラフが同じ頂点に下す異なる判断を確認する {#usage-dstz.element.graph.Graph._merge_features}

[`Graph._merge_features` · 仕組みと引数を見る](../../../api/element/graph.md#dstz.element.graph.Graph._merge_features)

グラフ交差やグラフ和を呼ぶとき、両側の値を処理する規則を渡す。片側に一度だけ現れる値はそのまま保ち、
どちら側にも値が割り当てられていない頂点は欠けたままにする。

```pycon
>>> from dstz import Graph
>>> a = Graph('x', features={'x': 1})
>>> b = Graph('x', features={'x': 0})
>>> dict(a.intersection(b, feature_rule=lambda node, x, y: min(x, y)).features)
{'x': 0}

```
