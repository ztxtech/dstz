# エントロピー、情報量、モーメントを計算する

[`dstz.math.stat.moment` の API](../../../../api/math/stat/moment.md)

## 情報量の二乗の重み付き平均を計算する {#usage-dstz.math.stat.moment.high_order_moment}

[`high_order_moment` · 仕組みと引数を見る](../../../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment)

情報量の大きな焦点要素に統計でより大きな重みを与えるには、情報量を値関数に選び、次数を 2 にします。例の 3 つの焦点要素の情報量は 1、2、2 です。ビット数の二乗を質量で重み付けすると 2.5 になります。平均まわりの情報量の変動を見るには、先に平均を引く information_var を使ってください。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import high_order_moment, information_content
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> high_order_moment(ev, information_content, 2)
2.5
>>> high_order_moment({}, information_content, 1)
0

```

## 候補クラスがまだ区別されていないときの不確実性を測る {#usage-dstz.math.stat.moment.deng_entropy}

[`deng_entropy` · 仕組みと引数を見る](../../../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy)

記録からクラスが A か B のどちらかまでしか特定できないとき、両方を含む集合に全質量を置きます。この集合には空でない部分集合が 3 つあるので、焦点要素が 1 つだけでも Deng エントロピーは約 1.585 ビットです。入力前に質量 0 のプレースホルダー項目を削除してください。そうしないと、単一の焦点要素の情報量を計算するときにエラーになります。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import deng_entropy
>>> round(deng_entropy({Element({'A', 'B'}): 1.0}), 4)
1.585
>>> deng_entropy({})
0

```

## 原子数から最大 Deng エントロピーを直接計算する {#usage-dstz.math.stat.moment.max_deng_entropy}

[`max_deng_entropy` · 仕組みと引数を見る](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy)

集合値の証拠のエントロピーを理論上限と比べるには、フレーム全体の原子数を渡します。3 つの原子は 19 個の等質量状態に対応します。各集合の最適質量も必要な場合は、小さなフレームで `max_deng_entropy_distribution` を呼び出します。

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy
>>> [round(max_deng_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 2.3219, 4.2479]

```

## 質量が異なる焦点要素間にどれだけ分散しているかを比べる {#usage-dstz.math.stat.moment.shannon_entropy}

[`shannon_entropy` · 仕組みと引数を見る](../../../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy)

質量がいくつの異なる選択肢に分けられ、その分け方がどれほど均等かだけを見るときは、各選択肢をキーとします。次の例では 2 つの単一クラスにそれぞれ半分ずつ質量があり、エントロピーは 1 ビットです。すべての質量を両方のクラスを含む 1 つの集合へ移すと、選択肢は 1 つだけになり、エントロピーは 0 まで下がります。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import shannon_entropy
>>> shannon_entropy({Element('A'): 0.5, Element('B'): 0.5})
1.0

```

## 各証拠が残す選択肢の数を定量化する {#usage-dstz.math.stat.moment.nonspecificity}

[`nonspecificity` · 仕組みと引数を見る](../../../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity)

注釈者が代替ラベルの集合しか与えられないときは、代替ラベルを同じ集合に入れ、その集合全体の質量を保ちます。例では全質量が二択の集合へ向かうので、非特異性は 1 ビットです。2 つの単一クラスに半分ずつ分けると、各証拠が残す選択肢は 1 つだけになり、この指標は 0 になります。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import nonspecificity
>>> nonspecificity({Element({'A', 'B'}): 1.0})
1.0

```

## 順序付き証拠の不確実性を評価する {#usage-dstz.math.stat.moment.rps_entropy}

[`rps_entropy` · 仕組みと引数を見る](../../../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy)

順序結果を記録するときは、順序をタプルで保存し、逆の順序にも別々に質量を割り当てます。例では A が B より前になるタプルに全質量が置かれています。この 2 つの原子からは、1 要素の順列が 2 個、すべての原子を使う順列が 2 個できます。4 つの内部状態は 2 ビットに対応し、この 1 件の記録を手作業で 4 件に分ける必要はありません。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import rps_entropy
>>> rps_entropy({Element(('A', 'B')): 1.0})
2.0

```

## 順序を保つときのエントロピー上限を計算する {#usage-dstz.math.stat.moment.max_rps_entropy}

[`max_rps_entropy` · 仕組みと引数を見る](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy)

順序付けに参加できる原子の総数を入力します。3 つの原子では、長さ別にまとめた内部状態数は合計で `3 × 1 + 6 × 4 + 6 × 15 = 117` です。各順序の最適質量を確認するには、小さなフレームで `max_rps_entropy_distribution` を呼び出します。

```pycon
>>> from dstz.math.stat.moment import max_rps_entropy
>>> [round(max_rps_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 3.3219, 6.8704]

```

## 異なる焦点要素の情報量がどれだけ離れているかを確かめる {#usage-dstz.math.stat.moment.information_var}

[`information_var` · 仕組みと引数を見る](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

平均情報量が近い 2 つの分布を比べるときは、それぞれの質量の和が 1 であることを先に確かめ、そのうえで情報量の分散を比べます。例では 3 つの単一クラスの情報量が 1、2、2 ビットで、加重平均 1.5 との差はどれも 0.5 ビットなので、分散は 0.25 平方ビットです。空のマッピングも 0 を返すので、分散が 0 のときは入力に実際にデータがあるか先に確認してください。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_var
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> information_var(ev)
0.25
>>> information_var({})
0

```

## 単一クラスの事象と順序付き事象の情報量を比べる {#usage-dstz.math.stat.moment.information_content}

[`information_content` · 仕組みと引数を見る](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_content)

まず数える内部状態を決め、その焦点要素に元の分布で割り当てられた質量を渡します。質量が同じ 0.5 でも、単一クラス A には内部状態が 1 つだけあり、情報量は 1 ビットです。順序付きの A と B に順列生成器を選ぶと、4 つの内部状態により情報量が 3 ビットに増えます。既定のべき集合のままでは一つの順序を数え落とします。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_content
>>> information_content(Element('A'), 0.5)
1.0
>>> from dstz.element.permutation import permutation_set
>>> information_content(Element(('A', 'B')), 0.5, event_generator=permutation_set)
3.0

```

## 情報量が分布の平均より大きい焦点要素を見つける {#usage-dstz.math.stat.moment.central_information_content}

[`central_information_content` · 仕組みと引数を見る](../../../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content)

同じ質量割り当てから焦点要素と対応する質量を取り、平均を計算するために完全な分布も保持します。単一クラスが 1 つだけなら偏差は 0 です。2 番目の例では A の情報量が 1 ビットで平均 1.5 より小さいので、結果は負の 0.5 ビットです。平均より情報量の大きい項目を選ぶには、偏差が正の焦点要素を残します。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import central_information_content
>>> central_information_content(Element('A'), 1, {Element('A'): 1})
0.0
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> central_information_content(Element('A'), 0.5, ev)
-0.5

```

## 内部実装

この補助関数は、ソースコードを読むときやデバッグに使います。

### 最大エントロピーの入力範囲を確認する {#usage-dstz.math.stat.moment._check_frame_size}

[`_check_frame_size` · 仕組みと引数を見る](../../../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size)

データ中の異なる原子の個数を数えてから上限を計算します。原子が 1 つでも実現可能な状態は 1 つあります。空のフレームには、正の質量を割り当てられる空でない焦点要素がありません。

```pycon
>>> from dstz.math.stat.moment import _check_frame_size
>>> _check_frame_size(1) is None
True

```

### エントロピー計算で飛ばされる質量 0 の項目を確認する {#usage-dstz.math.stat.moment._positive_items}

[`_positive_items` · 仕組みと引数を見る](../../../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items)

統計関数をデバッグするとき、この内部ジェネレーターを反復すると、どの項目が実際に和へ入るか確認できます。例では A の質量が 0 なので、出力は質量 1 の B だけです。空のマッピングからは何も出力されません。データ全体を確認するには最後まで反復してください。後方の項目にある不正値は、そこまで読んだ時点で初めてエラーになります。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import _positive_items
>>> ev = {Element('A'): 0.0, Element('B'): 1.0}
>>> [(key.value, mass) for key, mass in _positive_items(ev)]
[('B', 1.0)]
>>> list(_positive_items({}))
[]

```

### 順列焦点要素の内部状態数を確認する {#usage-dstz.math.stat.moment._rps_state_count}

[`_rps_state_count` · 仕組みと引数を見る](../../../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count)

焦点要素に含まれる異なる原子の数を渡します。3 つの原子からは、1 要素の順列が 3 個、2 要素の順列が 6 個、すべての原子を使う順列が 6 個でき、合計 15 個です。

```pycon
>>> from dstz.math.stat.moment import _rps_state_count
>>> [_rps_state_count(k) for k in range(4)]
[0, 1, 4, 15]

```
