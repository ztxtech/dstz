::: dstz.evpiece.frame

## 局部函数

这些函数仅在外层函数内可用。示例通过外层函数调用。

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `refinement.expand(atoms: set)` {#dstz.evpiece.frame.refinement.expand data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;refinement.expand'}

合并粗焦元选中的细分块。

$$
R(A)=\bigcup_{a\in A}R(a)
$$

[查看用法 · 核对粗焦元展开后包含哪些子类][usage-dstz.evpiece.frame.refinement.expand]

**Args**

- atoms (set): 粗原子集合，可为空。各原子必须是外层 `mapping` 的键。

**Returns**

set: 细原子集合。

**Raises**

- ValueError: 映射未覆盖粗焦元。

**References**

Shafer（1976），DOI 10.1515/9780691214696-008。
本包 `dstz/evpiece/frame.py @ v0.0.8` 的 `refinement` 将 `expand` 传给 `_transform`。

**Examples**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True
```

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `marginalization.project(atoms: set)` {#dstz.evpiece.frame.marginalization.project data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;marginalization.project'}

提取二元组中外层 `axis` 指定的分量。

$$
\pi_i(A)=\{x_i:(x_0,x_1)\in A\}
$$

[查看用法 · 判断多行投影后是否正确去重][usage-dstz.evpiece.frame.marginalization.project]

**Args**

- atoms (set): 积框架的二元组集合，允许空集。

**Returns**

set: 去重后的坐标值集合。

**Raises**

- TypeError: 存在非二元组原子。

**References**

本包 `dstz/evpiece/frame.py @ v0.0.8` 的 `marginalization` 用 `project`
检查行宽，再由 `_transform` 累加投影质量。

**Examples**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True
```
