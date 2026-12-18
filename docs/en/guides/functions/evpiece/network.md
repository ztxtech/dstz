# Infer marginal distributions from multivariate relationships

[`dstz.evpiece.network` API](../../../api/evpiece/network.md)

## Infer road condition from weather and road-surface relations {#usage-dstz.evpiece.network.infer_marginal}

[`infer_marginal` · View principle and parameters](../../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal)

Pair weather and road surface into rows in column-name order, placing indistinguishable rows in the same focal element. In the example, the road is wet whether it rains or snows, so querying only the road surface gives wet mass 1.0. After adding other reports, if you want to inspect contradictory shares, disable normalization and inspect the empty-set mass.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import infer_marginal
>>> source = Evidence({Element({('雨', '湿'), ('雪', '湿')}): 1.0})
>>> infer_marginal([(('天气', '路面'), source)], ('路面',))[Element({'湿'})]
1.0

```

## Internal implementation

These helper functions are provided for reading the source and debugging.

### Verify variable column names before joining tables {#usage-dstz.evpiece.network._check_scope}

[`_check_scope` · View principle and parameters](../../../api/evpiece/network.md#dstz.evpiece.network._check_scope)

When importing a relation table, put the column names into a tuple in their original order and first check for duplicate names and blank columns. In the example, weather and road condition are two valid names, so the return value is None and the test result is True. Next, also check the number and order of columns in the actual data rows.

```pycon
>>> from dstz.evpiece.network import _check_scope
>>> _check_scope(('天气', '路况')) is None
True

```

### Combine multiple paths leading to the same relation {#usage-dstz.evpiece.network._accumulate}

[`_accumulate` · View principle and parameters](../../../api/evpiece/network.md#dstz.evpiece.network._accumulate)

When checking the total mass of an inference result, first confirm whether the table stores ordinary mass or natural-log mass. The example writes one ordinary path into an empty table and then reads 0.5 from the table. In logarithmic mode, all paths must first be converted to logarithms; summing the values in the table directly no longer represents the total mass.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _accumulate
>>> result = Evidence()
>>> _accumulate(result, Element({(1,)}), 0.5, False)
>>> sum(result.values())
0.5

```

### Align shared columns of two sensor reports {#usage-dstz.evpiece.network._join}

[`_join` · View principle and parameters](../../../api/evpiece/network.md#dstz.evpiece.network._join)

The same physical quantity in two tables must use the same column name and unit to be matched by value. In the example, both sides support only temperature 30; after joining, they still form the same column, the same row, and unit mass, so the comparison is True. If the two column names differ, the join treats them as distinct variables.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> factor = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _join(factor, factor) == factor
True

```

### Find why shared columns have no matching rows {#usage-dstz.evpiece.network._join.connect}

[`_join.connect` · View principle and parameters](../../../api/evpiece/network.md#dstz.evpiece.network._join.connect)

Use the outer join function to pass two reports containing only the temperature column, retaining raw masses to inspect conflict. In the example, one side has only 30 and the other only 31, so no row satisfies both records and the result is the empty set. First check units and measurement precision, then determine whether the two observations are truly mutually exclusive.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()

```

### Check consistent mass after eliminating the last column {#usage-dstz.evpiece.network._project}

[`_project` · View principle and parameters](../../../api/evpiece/network.md#dstz.evpiece.network._project)

When a group of variables is irrelevant to a query, use an empty tuple as the target columns to check how much consistent mass remains in that part. In the example, the row with temperature 30 projects to the empty tuple, and the set containing it still has mass 1.0. Distinguish a zero-column table containing one row from an empty relation with no rows at all; the latter represents conflict.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _project
>>> source = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _project(source, ())[1][Element({()})]
1.0

```
