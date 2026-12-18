::: dstz.evpiece.frame

## ローカル関数

これらの関数は外側の関数内でのみ利用できます。例では、その外側の関数を通して呼び出します。

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `refinement.expand(atoms: set)` {#dstz.evpiece.frame.refinement.expand data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;refinement.expand'}

粗い焦点要素が選んだ細分化ブロックを統合する。

$$
R(A)=\bigcup_{a\in A}R(a)
$$

[使い方を見る · 粗い焦点要素を展開したときにどの下位クラスが含まれるか確認する][usage-dstz.evpiece.frame.refinement.expand]

**引数**

- atoms (set): 粗い原子の集合。空でもかまいません。各原子は外側の `mapping` のキーでなければなりません。

**返り値**

set: 細かい原子の集合。

**例外**

- ValueError: 写像が粗い焦点要素を覆っていません。

**参考文献**

Shafer（1976）、DOI 10.1515/9780691214696-008。
本パッケージ `dstz/evpiece/frame.py @ v0.0.8` の `refinement` は `expand` を `_transform` に渡します。

**例**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True
```

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `marginalization.project(atoms: set)` {#dstz.evpiece.frame.marginalization.project data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;marginalization.project'}

組のうち外側の `axis` が指す成分を取り出す。

$$
\pi_i(A)=\{x_i:(x_0,x_1)\in A\}
$$

[使い方を見る · 複数行の射影で重複を正しく除けるか判断する][usage-dstz.evpiece.frame.marginalization.project]

**引数**

- atoms (set): 積の枠組みにおける二つの組の集合。空集合を許します。

**返り値**

set: 重複を除いた座標値の集合。

**例外**

- TypeError: 二つの組ではない原子が含まれています。

**参考文献**

本パッケージ `dstz/evpiece/frame.py @ v0.0.8` の `marginalization` は `project` で
行の幅を検査し、続いて `_transform` で射影した質量を累積します。

**例**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True
```
