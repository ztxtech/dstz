# 隣接行列で順列を符号化・復元する

[`dstz.element.adjacency` の API](../../../api/element/adjacency.md)

## 固定した枠で部分的な順位を記録する {#usage-dstz.element.adjacency.encode_adjacency}

[`encode_adjacency` · 仕組みと引数を見る](../../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency)

各順位は同じ行と列の順序を共有する。例では B が A より前なので、第二行第一列が 1 になる。

```pycon
>>> from dstz.element.adjacency import encode_adjacency
>>> encode_adjacency(('B', 'A'), ('A', 'B')).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```

## 隣接行列から順位を復元する {#usage-dstz.element.adjacency.decode_adjacency}

[`decode_adjacency` · 仕組みと引数を見る](../../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency)

符号化時の行と列の順にラベルを渡す。行列に活動ノードが一つだけなら、復号は単項の順列になる。

```pycon
>>> from dstz.element.adjacency import decode_adjacency
>>> decode_adjacency([[0, 0], [0, 1]], ('A', 'B')).value
('B',)

```

## 無効な順列符号化を除く {#usage-dstz.element.adjacency.is_valid_adjacency}

[`is_valid_adjacency` · 仕組みと引数を見る](../../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency)

例では二項がともに現れるが結ばれていないため、前後関係を決められない。具体的な理由が必要なら復号関数を直接呼ぶ。

```pycon
>>> from dstz.element.adjacency import is_valid_adjacency
>>> is_valid_adjacency([[1, 0], [0, 1]])
False

```

## 順位の途中にある候補を削除する {#usage-dstz.element.adjacency.restrict_adjacency}

[`restrict_adjacency` · 仕組みと引数を見る](../../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency)

第一と第三の項目を選ぶと、新しい行列は第一行第三列で二つを直接つなぐ。

```pycon
>>> from dstz.element.adjacency import encode_adjacency, restrict_adjacency
>>> matrix = encode_adjacency('ABC', 'ABC')
>>> restrict_adjacency(matrix, [[1, 0, 0], [0, 0, 0], [0, 0, 1]]).tolist()[0]
[1.0, 0.0, 1.0]

```

## 構成員が同じことと順序が同じことを区別する {#usage-dstz.element.adjacency.adjacency_contains}

[`adjacency_contains` · 仕組みと引数を見る](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains)

例の二つの構成員はともに元の順位に現れるが、順序は逆である。構成員だけを確認するには `ordered=False` を渡す。

```pycon
>>> from dstz.element.adjacency import adjacency_contains, encode_adjacency
>>> adjacency_contains(encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC'))
False

```

## 共通候補がどちらの順位を引き継ぐか決める {#usage-dstz.element.adjacency.adjacency_intersection}

[`adjacency_intersection` · 仕組みと引数を見る](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection)

左側は A を C より前に置き、右側は逆順にする。右交では C、A を得る。

```pycon
>>> from dstz.element.adjacency import adjacency_intersection, decode_adjacency, encode_adjacency
>>> a, b = encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC')
>>> decode_adjacency(adjacency_intersection(a, b, side='right'), 'ABC').value
('C', 'A')

```

## 内部実装

この補助関数は、ソースコードを読むときやデバッグに使います。

### 順列の中のラベルを確認する {#usage-dstz.element.adjacency._labels}

[`_labels` · 仕組みと引数を見る](../../../api/element/adjacency.md#dstz.element.adjacency._labels)

順列の焦点要素をこの関数へ渡し、元の順序を読み取る。枠も同じ規則で確認する。

```pycon
>>> from dstz import Element
>>> from dstz.element.adjacency import _labels
>>> _labels(Element(('B', 'A')))
('B', 'A')

```

### 離散行列の元の項目を読む {#usage-dstz.element.adjacency._binary_square}

[`_binary_square` · 仕組みと引数を見る](../../../api/element/adjacency.md#dstz.element.adjacency._binary_square)

辺を取り出す前に元の値を確認し、小数を丸めてから合法な経路と誤認しないようにする。

```pycon
>>> from dstz.element.adjacency import _binary_square
>>> _binary_square(((1, 0), (0, 0)))
[[1, 0], [0, 0]]

```
