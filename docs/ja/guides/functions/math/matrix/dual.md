# 行列で証拠を統合・撤回する

[`dstz.math.matrix.dual` の API](../../../../api/math/matrix/dual.md)

## 独自の行列で結合規則を検証する {#usage-dstz.math.matrix.dual.matrix_rule}

[`matrix_rule` · 仕組みと引数を見る](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule)

行列の原子順をそのまま `fod` に渡します。例では `get_qfrm(2)` を使って合接を検証します。まず衝突 `0.75` と `A` に残る `0.25` を読み取り、結果を先頭に置いて `mul=False` とし、二つ目の証拠を撤回します。二つ目の証拠は全体集合に `0.25` を残すので、すべての超集合和はゼロより大きく、撤回後に一つ目の証拠を復元できます。二つ目が `B` だけを支持する場合、合接後には一つ目の証拠が `A` を支持したのか空集合を支持したのか区別できません。`0/0` に当たった場合は候補解しか得られません。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.const import get_qfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> matrix, frame = get_qfrm(2), ['A', 'B']
>>> result = matrix_rule(first, second, matrix, frame)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)
>>> matrix_rule(result, second, matrix, frame, mul=False) == first
True

```

## 二つの装置の不一致を保持する {#usage-dstz.math.matrix.dual.conjunctive_rule}

[`conjunctive_rule` · 仕組みと引数を見る](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule)

二つの装置が同じ対象を独立に判定するとき、まず合接を計算し、どれだけの証拠が互いに矛盾するかを確認できます。例では一つ目が `A` だけを支持し、二つ目は `B` に `0.75` を与え、残りを `A` または `B` に許しています。結果の空集合上の `0.75` が衝突で、`A` に残る質量は `0.25` です。非空質量でさらに正規化する必要がある場合は `dstz.ds_rule` を検討してください。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import conjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> result = conjunctive_rule(first, second)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)

```

## 合接結果から装置を撤回する {#usage-dstz.math.matrix.dual.de_conjunctive_rule}

[`de_conjunctive_rule` · 仕組みと引数を見る](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule)

装置を再校正するときは、その装置が以前に寄与した証拠を先に取り除けます。衝突を保持した合接結果を `ev1`、元の装置の証拠を `ev2` に渡します。例ではもう一方の装置の `A` 上の質量 `1.0` を復元します。ここで `ev2` は全体集合に `0.25` を割り当てているため、すべての超集合和は非ゼロです。ある超集合和がゼロなら、衝突を保持していても複数の証拠が同じ結果を生むことがあります。正規化後の結果だけを保存していた場合は、元の衝突量が失われています。どちらの場合も元のデータから再計算するのが望ましいです。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> combined = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> known = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> de_conjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## 少なくとも一つの装置が支持する候補を集約する {#usage-dstz.math.matrix.dual.disjunctive_rule}

[`disjunctive_rule` · 仕組みと引数を見る](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule)

少なくとも一つの装置が信頼できることは分かっても、どれかは判断できないとき、両方が挙げた候補を残せます。例では一つ目が `A` だけを選び、二つ目は `B` を選ぶか両方を許します。結合後は `{'A', 'B'}` の質量が `1.0` になり、二つの候補をまだ区別できないことを表します。これから各候補が半分ずつだと結論づけることはできません。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import disjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> disjunctive_rule(first, second)[Element({'A', 'B'})]
1.0

```

## 候補の和集合からもう一方の証拠を復元する {#usage-dstz.math.matrix.dual.de_disjunctive_rule}

[`de_disjunctive_rule` · 仕組みと引数を見る](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule)

ある情報源の元の割当と二つの選言結果が既知のとき、「結果、既知の情報源」の順に渡します。例では既知の情報源が空集合質量 `0.25` を持ち、もう一方の証拠を区別するために必要な情報を保っているので、`A` の質量 `1.0` を復元できます。既知の情報源の部分集合和にゼロが含まれる場合は、元の記録も合わせて残すのがよいでしょう。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_disjunctive_rule
>>> combined = Evidence({Element({'A'}): 0.25, Element({'A', 'B'}): 0.75})
>>> known = Evidence({Element(set()): 0.25, Element({'B'}): 0.75})
>>> de_disjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## 内部実装

この補助関数は、ソースコードを読むときやデバッグに使います。

### 逆結合のゼロ成分を調べる {#usage-dstz.math.matrix.dual._combine}

[`_combine` · 仕組みと引数を見る](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine)

`matrix_rule` をデバッグするときは、まず変換後の二つの配列を確認します。結合済みの値を左、既知の因子を右に置き、`False` を渡します。例では第一項が `0.5` と計算でき、第二項はどちらの数もゼロなので、返されるゼロは候補値にすぎません。元の証拠を扱うときは、対応する逆結合関数を直接呼び出してください。

```pycon
>>> from dstz.math.backend import as_array
>>> from dstz.math.matrix.dual import _combine
>>> _combine(as_array([1, 0]), as_array([2, 0]), False).tolist()
[0.5, 0.0]

```

### 反転結果が質量割当として使えるかを判定する {#usage-dstz.math.matrix.dual._positive_masses}

[`_positive_masses` · 仕組みと引数を見る](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses)

反転結果を確認するときは、元の原子順を渡します。例の二つの位置はそれぞれ空集合と `{'A'}` を表し、返される分布は質量 `1.0` の後者だけを保持します。負の値が許容誤差を超える場合は、行列と既知の因子を確認してください。絶対値を取ると質量割当が変わります。

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.dual import _positive_masses
>>> _positive_masses([0, 1], ['A'])[Element({'A'})]
1.0

```

### 結合規則が選ぶ変換を確認する {#usage-dstz.math.matrix.dual._standard_rule}

[`_standard_rule` · 仕組みと引数を見る](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule)

標準規則をデバッグするときは、まず `A` だけを支持する証拠で自己検査します。合接では `commonality` を使い `True` を渡します。両方とも `A` と確定しているので、結果は変わらないはずです。実データを処理するときは `conjunctive_rule` または `disjunctive_rule` を直接呼び出し、変換の選択を任せてください。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import _standard_rule
>>> source = Evidence({Element({'A'}): 1.0})
>>> _standard_rule(source, source, 'commonality', True) == source
True

```
