::: dstz.evpiece.network

## ローカル関数

これらの関数は外側の関数内でのみ利用できます。例では、その外側の関数を通して呼び出します。

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `_join.connect(rows: set, candidates: set)` {#dstz.evpiece.network._join.connect data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;_join.connect'}

共有列の値が一致する行の対を保持します。

$S$ を共有列、$E$ を右側固有の列、$\Vert$ を連結とします。右表は共有列で索引付けします。

$$
A\bowtie B=\{u\Vert v_E:u\in A,\ v\in B,\ u_S=v_S\}
$$

[使い方を見る · 同名の列に一致する行がない原因を調べる][usage-dstz.evpiece.network._join.connect]

**引数**

- rows (set): 左焦点要素のタプル集合です。各行は左表の列順に並びます。
- candidates (set): 右焦点要素のタプル集合です。各行は右表の列順に並びます。

**返り値**

set: 統合後の行集合です。一致しなければ空集合です。

**例外**

- IndexError: 行に共有列または追加すべき列がありません。

**参考文献**

本パッケージ `dstz/evpiece/network.py @ v0.0.8` の `_join` は両側の列位置を渡し、`connect` は右側固有の列だけを追加して同名の列を複製しないようにします。

**例**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()
```
