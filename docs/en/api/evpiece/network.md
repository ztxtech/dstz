::: dstz.evpiece.network

## Local functions

These functions are available only inside the enclosing function. The examples call them through that function.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `_join.connect(rows: set, candidates: set)` {#dstz.evpiece.network._join.connect data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;_join.connect'}

Retain row pairs whose shared columns have equal values.

Let $S$ be the shared columns, $E$ the columns unique to the right, and $\Vert$ denote concatenation. Index the right table by shared columns.

$$
A\bowtie B=\{u\Vert v_E:u\in A,\ v\in B,\ u_S=v_S\}
$$

[View usage · Find why shared columns have no matching rows][usage-dstz.evpiece.network._join.connect]

**Arguments**

- rows (set): Tuple set of the left focal element; each row is ordered by the left table's columns.
- candidates (set): Tuple set of the right focal element; each row is ordered by the right table's columns.

**Returns**

set: The set of merged rows, empty if there is no match.

**Raises**

- IndexError: A row is missing a shared column or a column that should be appended.

**References**

`_join` in `dstz/evpiece/network.py @ v0.0.8` passes column positions from both sides, and `connect` appends only columns unique to the right, avoiding duplication of shared columns.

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
