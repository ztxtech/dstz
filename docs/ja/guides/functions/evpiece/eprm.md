# パターン演算子で証拠を融合し、順位を推定する

[`dstz.evpiece.eprm` の API](../../../api/evpiece/eprm.md)

## 報告の組を情報源の順に融合する {#usage-dstz.evpiece.eprm.pattern_fusion}

[`pattern_fusion` · 仕組みと引数を見る](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion)

まず各情報源を同じ事象空間へ写す。集合交差を使うと、例の B は A と衝突するので、
残りの質量はすべて A に割り当てられる。演算子は交換律や結合律を満たさなくてよく、
3 番目の報告は最初の 2 つを正規化した結果と組み合わされる。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import pattern_fusion
>>> first = Evidence({Element({'A'}): 0.25, Element({'B'}): 0.75})
>>> second = Evidence({Element({'A'}): 1.0})
>>> pattern_fusion([first, second], set.intersection) == second
True

```

## 同じ融合結果に決定規則を選ぶ {#usage-dstz.evpiece.eprm.eprm}

[`eprm` · 仕組みと引数を見る](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm)

集合証拠では、既定で最大ピグニスティック確率により決定し、例では `criterion` を使って最大信念に切り替える。
順位グラフ証拠では、`ranking_pattern` と `ranking_decision` をそれぞれ渡す。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import eprm
>>> source = Evidence({Element({'A'}): 0.8, Element({'B'}): 0.2})
>>> eprm([source, source], set.union, preferences={'criterion': 'bel'}) == {Element({'A'})}
True

```

## 観測値がどの候補項目を区別できるか調べる {#usage-dstz.evpiece.eprm.score_interval_counts}

[`score_interval_counts` · 仕組みと引数を見る](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts)

各項目は自身の最小値と最大値を境界とする。次の例ではスコア 2 が 2 回現れ、2 回とも
A と B に同時に命中するので、両者からなる群が 2 回加算される。すべての項目に命中する値はアルゴリズム 2 に従って飛ばす。

```pycon
>>> from dstz.evpiece.eprm import score_interval_counts
>>> counts = score_interval_counts({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> counts[frozenset('AB')], counts[frozenset('A')]
(2, 3)

```

## 複数のスコア組を質量付き半順序へ変換する {#usage-dstz.evpiece.eprm.score_evidence}

[`score_evidence` · 仕組みと引数を見る](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence)

例の 3 つの単一項目群は同じ鎖を生成して合計 7 になる。A と B をまとめた 2 回分は、
ともに C を指す 2 本の辺を与える。先に `score_interval_counts` で各群の回数を確認できる。

```pycon
>>> from dstz import Element, Graph
>>> from dstz.evpiece.eprm import score_evidence
>>> source = score_evidence({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> source[Element(Graph.from_order('ABC'))] == 7 / 9
True

```

## 方向が分かれる順位を統合する {#usage-dstz.evpiece.eprm.ranking_pattern}

[`ranking_pattern` · 仕組みと引数を見る](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern)

2 つのグラフが A が B より前と支持し、1 つのグラフが逆方向を支持するなら、一緒に数えると A から B への辺が残る。
`pattern_fusion` では毎回 2 つのグラフだけを渡し、各回は単純グラフを出力するので、前回の票数は零に戻る。

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import ranking_pattern
>>> ab, ba = Graph.from_order('AB'), Graph.from_order('BA')
>>> ranking_pattern(ab, ba) == Graph(())
True
>>> ranking_pattern(ab, ab, ba) == ab
True

```

## 証拠に支持された局所順序を抽出する {#usage-dstz.evpiece.eprm.ranking_decision}

[`ranking_decision` · 仕組みと引数を見る](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision)

A、B がともに C より前でも、A と B を比較できなければ、例は 2 つの経路を保つ。
複数のグラフが同じく最適なら、先にまとめて `ranking_pattern` を呼ぶ。孤立項目は順位を与えない。
単一の勝者グラフでも始点と終点で絞り、異なる経路の共有辺から近道ができてしまうのを避ける。

```pycon
>>> from dstz import Element, Evidence, Graph
>>> from dstz.evpiece.eprm import ranking_decision
>>> graph = Graph('ABC', [('A', 'C'), ('B', 'C')])
>>> sorted(ranking_decision(Evidence({Element(graph): 1.0})))
[('A', 'C'), ('B', 'C')]

```

## 内部実装

この補助関数は、ソースコードを読むときやデバッグに使います。

### 辺のないグラフと空グラフを区別する {#usage-dstz.evpiece.eprm._empty_pattern}

[`_empty_pattern` · 仕組みと引数を見る](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern)

グラフに頂点がまだあるなら、汎用融合はそれを保持する。スカラー 0 も有効な事象である。

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import _empty_pattern
>>> _empty_pattern(Graph('A')), _empty_pattern(Graph(())), _empty_pattern(0)
(False, True, False)

```

### 融合または決定の前に零質量事象を除く {#usage-dstz.evpiece.eprm._pattern_source}

[`_pattern_source` · 仕組みと引数を見る](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source)

まず分布全体を確認し、その後の積和で不正な入力が相殺されるのを防ぐ。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import _pattern_source
>>> source = Evidence({Element(()): 0.0, Element(('A',)): 1.0})
>>> len(_pattern_source(source, lambda order: not order))
1

```

### 同長の最長経路の最後の 1 歩を見つける {#usage-dstz.evpiece.eprm._longest_predecessors}

[`_longest_predecessors` · 仕組みと引数を見る](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors)

トポロジカル順に距離を伝播する。ある頂点に同長の複数経路で到達できるなら、すべての最適前駆を保つ。

```pycon
>>> from dstz.evpiece.eprm import _longest_predecessors
>>> graph = {'A': {'B', 'C'}, 'B': {'C'}, 'C': set()}
>>> _longest_predecessors('A', graph, 'ABC')['C']
{'B'}

```

### 中間項目をまたぐ近道を削除する {#usage-dstz.evpiece.eprm._longest_edges}

[`_longest_edges` · 仕組みと引数を見る](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges)

すでに A から B、B から C の経路があるなら、C への直接辺は削除される。まずトポロジカル順に
各始点からの最大距離を計算し、次に終点から逆にたどり、すべての経路の列挙を避ける。

```pycon
>>> from dstz.evpiece.eprm import _longest_edges
>>> kept = _longest_edges({('A', 'B'), ('B', 'C'), ('A', 'C')})
>>> sorted(kept)
[('A', 'B'), ('B', 'C')]

```
