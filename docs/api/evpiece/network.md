::: dstz.evpiece.network

## 局部函数

这些函数仅在外层函数内可用。示例通过外层函数调用。

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `_join.connect(rows: set, candidates: set)` {#dstz.evpiece.network._join.connect data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;_join.connect'}

保留共享列取值一致的行对。

设 $S$ 为共享列，$E$ 为右侧独有列，$\Vert$ 表示拼接。右表按共享列建索引。

$$
A\bowtie B=\{u\Vert v_E:u\in A,\ v\in B,\ u_S=v_S\}
$$

[查看用法 · 找出同名列没有匹配行的原因][usage-dstz.evpiece.network._join.connect]

**Args**

- rows (set): 左焦元的元组集合，每行按左表列序排列。
- candidates (set): 右焦元的元组集合，每行按右表列序排列。

**Returns**

set: 合并后的行集合，无匹配时为空集。

**Raises**

- IndexError: 行缺少共享列或应追加的列。

**References**

本包 `dstz/evpiece/network.py @ v0.0.8` 的 `_join` 传入两侧列位置，
`connect` 只追加右侧独有列，避免复制同名列。

**Examples**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()
```
