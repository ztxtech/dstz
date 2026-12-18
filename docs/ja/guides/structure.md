# 集合、順列、グラフ、数値バックエンド

同じ 3 つの原子 A、B、C でも、集合はどれが属するかを表し、順列はその順序も表し、グラフは分岐と合流を表せます。まず焦点要素の意味を定め、次に焦点要素間の演算を選び、最後に空の結果をどう扱うかを決めます。

## 各焦点要素が独自の真理値表を持つ

2 台のセンサーが 3 つのスイッチ A、B、C を監視します。1 つ目の記録は A と B の一方がオンだとだけ分かっており、2 つ目の記録は A と B が両方オンだと確認しています。どちらの記録も C を排除しています。関係するスイッチだけを `{A, B}` と書くと、2 つの記録の違いが失われます。

[![「A または B」の行は特徴量 (0, 0, −1)、質量 0.2。「A かつ B」の行は特徴量 (+1, +1, −1)、質量 0.8。](../assets/features.png){ .lesson-figure }](../assets/features.png)

[Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913) の 2.4 節にある平衡三進法の規約では、`−1` は偽、`0` は半真、`1` は真を表します。ある判断が `1` に達していないとだけ分かっている場合、まだ `0` と `−1` の 2 通りが残ります。次に、論文の表 2 にある未確定状態と式 (14) にある同時発生状態を同じ例に置きます。

| 記録 | A | B | C | 記録全体に割り当てる質量 |
| --- | ---: | ---: | ---: | ---: |
| A、B は未確定 | 0 | 0 | −1 | 0.2 |
| A、B が同時にオン | 1 | 1 | −1 | 0.8 |

ランダムグラフ集合では、各行が 1 つのグラフです。ここでは同じ頂点集合を使い、その行の判断を `features` に記録します。いずれかの頂点の値を変えれば、そのグラフだけに質量を割り当てられます。観測のない頂点は特徴量を省けますが、明示的な `0` には固有の意味があります。

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, ternary_features
>>> either = Graph("ABC", features=ternary_features("ABC", {"A", "B"}))
>>> both = Graph("ABC", features={"A": 1, "B": 1, "C": -1})
>>> readings = Evidence({Element(either): 0.2, Element(both): 0.8})
>>> [(dict(k.value.features)["A"], m) for k, m in readings.items()]
[(0, 0.2), (1, 0.8)]

```

`ternary_features` は集合焦点要素を移行可能信念モデル（TBM）に従って変換します。単一要素の焦点要素の要素には `1`、複数要素の焦点要素の各要素には `0`、枠組み内の残りの命題には `−1` を割り当てます。「同時発生」を表すには、`both` のようにその行を直接与えます。

論文の式 (14) の第 1 行も C を半真のまま残し、符号は `(0, 0, 0)` です。この行と第 2 行を集合へ射影すると、`0.2` の質量が `{A, B, C}` に割り当てられていることが分かります。

```pycon
>>> from dstz.evpiece import ternary_mass
>>> pending = Graph("ABC", features=ternary_features("ABC", set("ABC")))
>>> original = Evidence({Element(pending): 0.2, Element(both): 0.8})
>>> ternary_mass(original) == {Element(set("ABC")): 0.2, Element(set("AB")): 0.8}
True

```

グラフ交差は残す頂点と辺を決めます。共通の頂点に対する 2 つの判断をどう統合するかは `feature_rule` が指定します。以下ではこの例に限り、2 つの判断の小さい方を採ります。1 つ目と 2 つ目の記録を交差すると、A と B には中間の値が残ります。`graph_rule` は同じ結果の質量を加算します。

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

演算は頂点、左の値、右の値を受け取るため、頂点ごとに異なる規則を使えます。焦点要素ごとに規則を選ぶには、`graph_rule` の `operation` の中で 2 つのグラフの `features` を読み、その後にグラフ交差かグラフ和を呼びます。両側が異なる値を与え、規則を指定していない場合は `ValueError` を送出します。片側だけが値を与えた場合は、その頂点が結果に残る限りその値を保ちます。

浮動小数点の特徴量には連続した測定値を記録できます。観測自体が区間で、左右の端点にも不確かさがある場合は、[区間焦点要素の密度積分](evidence.md#interval-evidence)を行えます。

### 三値記録から妥当性関数を計算する

論文の表 5 では、A と B がそれぞれひび割れとコーティング欠陥の検出を表します。5 種類の検出記録の 2 つの欄は、どちらも `1`、`−1`、`0` で検出、排除、判定保留を表します。各行にはそれぞれの確率があります。ひび割れの妥当性関数を計算するには、各行で値が `0` または `1` の欄を集めて集合にし、同じ集合の確率を加算します。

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

最後の 3 行はすべて A と B を残し、質量の合計は `0.85` です。これに A だけを残す `0.10` を加えると `Pl(A) = 0.95` になります。この手順は 3 種類の記録を 1 つの集合にまとめますが、検出と保留を区別する必要があるときは元の `records` を見返せます。

同じ記録群で表 6 の三値接頭符号も確認できます。各行の出現確率から平均符号長を計算し、単位は記録 1 件当たりの三進桁数です。ビット単位の Shannon エントロピーを `log₂ 3` で割ると、同じ単位のエントロピーが得られます。

```pycon
>>> import math
>>> from dstz.math.stat.moment import shannon_entropy
>>> words = {(0, 0): "0", (1, 0): "1", (1, 1): "20", (1, -1): "21", (-1, 1): "22"}
>>> round(sum(p * len(words[row]) for row, p in rows.items()), 2)
1.35
>>> round(shannon_entropy(records) / math.log2(3), 3)
1.288

```

## 交差の仕方を焦点要素に決めさせる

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

グラフ交差は共通の頂点と辺を残します。1 つ目のグラフには `A → C` の辺がないため、交差後は孤立した 2 頂点だけが残ります。一方、順列の左交差は B を除き、結果の中で A と C を隣り合わせにします。この違いにより、2 種類の交差は互いに代用できません。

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

1. **2 つの焦点要素をどう演算するか？** `combine_focals` は 2 つの焦点要素の元の値を `operation` に渡し、各ペアについて 1 つの結果を得ます。上の例では `Graph.intersection` でグラフ交差を求めています。
2. **2 つの質量（mass）をどう統合するか？** [`combine_focals`](../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) は焦点要素の各ペアの質量を掛け、同じ結果の積を加算します。質量の統合方法を変えるには、質量計算用の関数を別に書く必要があります。

1 対の順列が複数の候補順序を生むことがあり、`wang_orthogonal_rule` はその対の質量の積を各候補へ均等に分けます。`graph_rule` は既定で非空のグラフの質量の和で正規化し、`normalize=False` を渡すと衝突を残します。グラフは頂点が 1 つでも残っていれば空ではありません。

## 隣接行列で順列を表す

対角成分は現れた項目を記録し、非対角成分は隣り合う 2 項だけを結びます。`A → B → C` から B を取り除いても、順列は A が C より前にあると断定できるため、A と C に制限するときは経路をつなぎ直す必要があります。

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

2 つの順列はどちらも A と C を含むため、支持集合の妥当性は 1 です。さらに両者の前後関係も一致することを求めると、0.7 だけが残ります。
複数の得点群がある場合は、[sample_rankings、fuse_rankings、rps_marginal](functions/evpiece/rps.md)を使って観測から順列証拠を生成し、信頼性に従って統合し、位置別に質量を割り当てられます。ここでは得点が高いものほど前に並びます。[Cheng ら、定義 9–12 と 6.2 節](https://doi.org/10.1016/j.cja.2026.104569)

## 得点区間からグラフ上の順序を推論する

1 群目では A と B の値域が 2 で重なり、2 群目ではそれらを分けられます。`score_evidence` は区間の重なりからグラフ証拠を生成します。ここで矢印は低得点から高得点へ向かい、`ranking_decision` は低い順から高い順への経路を返します。

```pycon
>>> from dstz import eprm, pattern_fusion
>>> from dstz.evpiece import score_evidence, ranking_pattern, ranking_decision
>>> group1 = score_evidence({"A": [1, 2], "B": [2, 3], "C": [4]})
>>> group2 = score_evidence({"A": [1], "B": [2], "C": [3]})
>>> sorted(eprm([group1, group2], ranking_pattern, ranking_decision))
[('A', 'B', 'C')]

```

決定前の各グラフと質量を見るには、`pattern_fusion([group1, group2], ranking_pattern)` を呼びます。
与えられた順序でペアごとに統合し、各段階で非空事象の総質量で割ります。完全な衝突のときは `ValueError` を送出します。
詳しい規約は[パターン融合と決定](functions/evpiece/eprm.md)および [Zhan ら、3.5 節とアルゴリズム 1–5](https://arxiv.org/abs/2402.13058v2)を参照してください。

## NetworkX でランダムグラフ集合を拡張する

ランダムグラフ集合（Random Graph Set、RGS）では、1 つのグラフが 1 つの焦点要素であり、質量はグラフ全体に割り当てます。`A → B → C` と `A → C` はどちらも A から C に到達できます。融合結果にこの共通の到達関係を残すには、`graph_rule` の `operation` に、2 つのグラフを受け取って 1 つのグラフを返す関数を渡すだけです。

この例の任意依存関係 NetworkX は `python -m pip install networkx` でインストールできます。有向グラフにすべての頂点を先に追加してから辺を追加すると、孤立点と辺の向きを保てます。[`transitive_closure`](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_closure.html)で到達可能な頂点対に辺を補い、`reflexive=None` で自己ループを作らないようにします。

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

3 列は順に、1 本の辺だけを持つグラフ `A → C`、A と C の 2 つの孤立点だけを持つグラフ、空グラフの元の質量です。

1 行目の矢印は直接の経路を表します。2 つの直接経路が交差するときだけ辺が残り、質量は `0.4 × 0.75 = 0.30` です。連鎖と直接経路を交差すると孤立した 2 頂点だけが残り、`0.6 × 0.75 = 0.45` になります。2 行目の矢印は到達可能性を表し、B を経由する経路も含むため、`A → C` の質量は `0.30 + 0.45 = 0.75` になります。

D だけのグラフは 1 つ目の証拠にある 2 つのグラフのどちらとも頂点を共有しないため、2 つの衝突はどちらも `0.25` です。D を A に替えて例を再実行してみてください。このとき 2 行の衝突はいずれもゼロになり、`reachable.get(Element(Graph({"A"})), 0.0)` から、頂点 A だけを持つグラフが得た `0.25` を読み取れます。

いずれかの情報源が支持する到達関係を残すには、最初に 2 つ目の証拠の A を元の例の D に戻し、次に `common_reachability` の `intersection` を `union` に替えます。

## 接続関係を描く

`plot_focals` は順列証拠またはグラフ証拠を受け取ります。焦点要素ごとに 1 つのサブプロットを質量順に描きます。下の 1 つ目のグラフでは、A と B の間に両方向の辺があり、D は孤立点です。最後の焦点要素には頂点がなく、0.1 の衝突を残します。

```pycon
>>> from dstz import plot_focals
>>> network = Graph("ABCD", [("A", "B"), ("B", "A"), ("B", "C")])
>>> graphs = Evidence({Element(network): 0.55, Element(shortcut): 0.35, Element(Graph(())): 0.1})
>>> drawing = plot_focals(graphs)
>>> len(drawing.axes), len(plot_focals(left).axes)
(3, 1)

```

![質量が順に 0.55、0.35、0.1 の 3 つのグラフ焦点要素。4 頂点のグラフ、連鎖、空グラフをそれぞれ表す。](structured.png)

`drawing.savefig("graphs.svg")` で保存します。ここでは小さいグラフを見せるために短いラベルを使っていますが、複雑なネットワークは分けて表示するのが適しています。

## 配列を使う価値があるとき

各証拠の焦点要素が数個だけなら、疎な `Evidence` を優先します。すでに一括のベクトルがあり、最後の軸が二進部分集合の順に並んでいるなら、高速メビウス変換を使えます。枠組み `["A", "B"]` では、添字 0、1、2、3 が順に空集合、A、B、全体集合を表します。2 つのベクトルは同じ原子順序を使う必要があります。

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

`use_backend("numpy")` の名前を `torch` または `jax` に替えれば切り替えられます。入れ子にでき、ブロックを出ると元の設定に戻ります。`combine_vectors` の先頭の次元はブロードキャストできますが、最後の軸の長さは一致しなければなりません。配列インターフェースは計算グラフを保ち、疎な `Evidence` に戻ると Python の浮動小数点を使います。

`powerset_transform` の `commonality` は上位集合の和を、`implicability` は下位集合の和を求めます。どちらも空集合の項を保つため、前者のゼロ番目の項は総質量、後者のゼロ番目の項は衝突です。従来のスカラー照会 `dstz.q` は空集合の質量を除き、`q(∅)` は非空の質量の和です。この 2 つの定義を混用すると、逆変換で衝突が失われます。

`belief_transform` は Bel または Pl を一括で計算します。どちらも空集合の質量を直接記録しないため、逆変換では既知の総質量から全体集合の値を引いて衝突を復元します。総質量の既定値は 1 で、正規化されていないデータを扱うときは `total_mass` を渡します。

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> bounds = belief_transform(fused, domain="plausibility")
>>> [round(value, 2) for value in bounds.tolist()]
[0.0, 0.7, 0.4, 0.82]
>>> restored = belief_transform(bounds, domain="plausibility", inverse=True)
>>> [round(value, 2) for value in restored.tolist()]
[0.18, 0.42, 0.12, 0.28]

```

高速変換は各二進ビットを 1 回処理し、ベクトルごとに `O(n 2ⁿ)` 回の演算と `O(2ⁿ)` の記憶領域を使います。20 原子の倍精度ベクトルは 8 MiB を占め、明示的な正方行列は 8 TiB を必要とします。実際の計算では中間配列と勾配も生まれます。原子が多いときは `monte_carlo_conjunctive` で交差の頻度を推定できますが、衝突が非常に高いと有限の標本抽出では両立するペアに 1 つも当たらないことがあります。

## 同じ質量で内部状態数が異なる

```pycon
>>> from dstz.math.stat.moment import deng_entropy, rps_entropy, shannon_entropy, nonspecificity
>>> pair = Evidence({Element(("A", "B")): 1.0})
>>> [round(measure(pair), 3) for measure in (shannon_entropy, nonspecificity, deng_entropy, rps_entropy)]
[0.0, 1.0, 1.585, 2.0]

```

質量が 1 つの焦点要素に集中しているため、質量の分類ごとに数える Shannon エントロピーは 0 です。この焦点要素には 2 つの原子があり、非特異性は 1 bit です。Deng エントロピーは 3 つの非空部分集合を数え、RPS エントロピーは 4 つの非空順列を数えます。それぞれ `log₂ 3` と `log₂ 4` になります。

`ternary_codes` は式 (18) の完全な三値空間を返し、すべて偽とすべて真も含みます。最大 Deng エントロピーを計算するとき、論文の表 3 と表 4 は半真を少なくとも 1 つ含む符号だけを列挙します。$n$ 個の命題には $3^n-2^n$ 個のそのような符号があり、各行の質量は同じです。

```pycon
>>> from dstz import max_deng_codes, ternary_codes
>>> len(list(ternary_codes(2))), len(list(ternary_codes(3)))
(9, 27)
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]
>>> len(list(max_deng_codes(3)))
19

```

各行で値が `0` または `1` の原子を集めて集合を作ります。2 原子では最後の 3 行がすべて `{A, B}` に対応するため、この集合は `3/5` を得て、2 つの単一要素集合がそれぞれ `1/5` を得ます。符号から論文の式 (15) を確認するには、各行で等分した質量を集合へ射影し、その後に Deng エントロピーを計算します。

```pycon
>>> frame = "ABC"
>>> codes = list(max_deng_codes(len(frame)))
>>> uniform = Evidence({Element(Graph(frame, features=dict(zip(frame, code)))): 1 / len(codes)
...                     for code in codes})
>>> math.isclose(deng_entropy(ternary_mass(uniform)), math.log2(19))
True

```

### 原子数だけ分かっているときのエントロピー上限

上限だけが必要なら、識別枠組みの原子数を直接渡します。`max_deng_entropy` は式 (15) の $3^n-2^n$ で状態数を計算します。`max_rps_entropy` は順列の長さで数え、どちらの関数も焦点要素を列挙する費用を省きます。

実測エントロピーと上限を比べる前に、焦点要素の表現を統一し、同じ焦点要素の質量を統合します。たとえば、`Element("A")` と `Element({"A"})` がどちらも単一要素集合 A を表し、それぞれ質量 `0.5` を持つ場合、2 つのキーをそのまま `deng_entropy` に渡すと 1 bit になります。統合後に A の質量は `1.0` となり、エントロピーは 0 bit です。順列中の単一要素も `Element(("A",))` に統一します。

たとえば A、B、C があらゆる順序で現れうるとき、3 つの単一要素順列がそれぞれ 1 つの内部状態、6 つの二要素順列がそれぞれ 4 つ、6 つの三要素順列がそれぞれ 15 つを持ちます。合計は $3\times1+6\times4+6\times15=117$ で、対応する最大 RPS エントロピーは $\log_2 117$ bit です。[Maximum Entropy of Random Permutation Set、式 (19) と表 1](https://arxiv.org/abs/2203.11941v1)

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(max_deng_entropy(3), deng_entropy(ternary_mass(uniform)))
True

```

各焦点要素にどれだけ質量が配られたかを見るには、小さな枠組みで `dstz.math.stat.distribution` の `max_deng_entropy_distribution` または `max_rps_entropy_distribution` を呼びます。

次の章では[証拠モデルの訓練方法](learning.md)を説明します。
