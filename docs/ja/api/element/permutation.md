::: dstz.element.permutation

## ローカル関数

これらの関数は外側の関数内でのみ利用できます。例では、その外側の関数を通して呼び出します。

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `order_code_intersection.swap_key_value(input_dict)` {#dstz.element.permutation.order_code_intersection.swap_key_value data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;order_code_intersection.swap_key_value'}

「要素 -> 位置符号」の辞書を「位置符号 -> 要素リスト」に反転する。

同じ位置符号に複数の要素が対応するとき、それらの要素を元の辞書での挿入順にリストへ追加し、呼び出し側がそれに従ってまとめられるようにする。

[使い方を見る · 並列位置から生じる複数の結果を追う][usage-dstz.element.permutation.order_code_intersection.swap_key_value]

**引数**

- input_dict (dict): 共通要素から非負整数の位置符号への写像。空でもよい。

**返り値**

dict: 新しい辞書。鍵は元の辞書の値で、値は元の辞書の鍵からなるリスト。

**例外**

- TypeError: 位置符号がハッシュ可能でない。

**参考文献**

`dstz/element/permutation.py @ v0.0.8` にある `order_code_intersection` のまとめの段階。
外側の関数を通して二つの要素が位置符号 1 を共有するときの候補順序を観察する。

**例**

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]
```
