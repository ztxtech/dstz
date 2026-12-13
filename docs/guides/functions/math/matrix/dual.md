# 用矩阵合并与撤回证据

[`dstz.math.matrix.dual` 的 API](../../../../api/math/matrix/dual.md)

## 用自选矩阵验证一条组合规则 {#usage-dstz.math.matrix.dual.matrix_rule}

[`matrix_rule` · 查看原理和参数](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule)

把矩阵的原子顺序原样传给 `fod`。示例用 `get_qfrm(2)` 验证合取，
先读出冲突 `0.75` 和留给 `A` 的 `0.25`，再把结果放在第一位，设 `mul=False` 撤回第二份证据。
第二份证据给全集保留了 `0.25`，所以每个超集和都大于零，撤回后可以找回第一份证据。
若它只支持 `B`，合取后就无法区分第一份证据支持 `A` 还是空集。遇到 `0/0` 时只能得到候选解。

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

## 保留两台设备的分歧 {#usage-dstz.math.matrix.dual.conjunctive_rule}

[`conjunctive_rule` · 查看原理和参数](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule)

两台设备独立判断同一目标时，可以先算合取，查看有多少证据互相矛盾。
示例中第一台只支持 `A`，第二台把 `0.75` 给了 `B`，其余部分允许 `A` 或 `B`。
结果中空集的 `0.75` 就是冲突，留给 `A` 的质量为 `0.25`。
需要进一步按非空质量归一化时，再考虑 `dstz.ds_rule`。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import conjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> result = conjunctive_rule(first, second)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)

```

## 从合取结果中撤回一台设备 {#usage-dstz.math.matrix.dual.de_conjunctive_rule}

[`de_conjunctive_rule` · 查看原理和参数](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule)

设备需要重新标定时，可以先移除它之前贡献的证据。把保留了冲突的合取结果传给
`ev1`，原设备的证据传给 `ev2`。示例恢复出另一台设备对 `A` 的质量为 `1.0`。
这里 `ev2` 给全集分配了 `0.25`，每个超集和都非零。若某个超集和为零，
即使保留了冲突，也可能有多份证据产生同一结果。若只保存了归一化结果，原来的冲突量
已经丢失。这两种情况都建议从原始数据重新计算。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> combined = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> known = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> de_conjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## 汇总至少一台设备支持的候选项 {#usage-dstz.math.matrix.dual.disjunctive_rule}

[`disjunctive_rule` · 查看原理和参数](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule)

当你只能确定至少一台设备可靠，又无法判断是哪一台时，可以保留两边给出的候选。
示例中第一台只选 `A`，第二台选 `B` 或者允许两者。合并后 `{'A', 'B'}` 的质量为 `1.0`，
表示还无法区分这两个候选，不能据此断言它们各占一半。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import disjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> disjunctive_rule(first, second)[Element({'A', 'B'})]
1.0

```

## 从候选并集中还原另一份证据 {#usage-dstz.math.matrix.dual.de_disjunctive_rule}

[`de_disjunctive_rule` · 查看原理和参数](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule)

已知某个来源的原始分配和两者的析取结果时，按“结果、已知来源”的顺序传入。
示例中已知来源有 `0.25` 的空集质量，保留了辨别另一份证据所需的信息，
因而可以恢复出 `A` 的质量为 `1.0`。若已知来源的子集和含零，最好同时保留原始记录。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_disjunctive_rule
>>> combined = Evidence({Element({'A'}): 0.25, Element({'A', 'B'}): 0.75})
>>> known = Evidence({Element(set()): 0.25, Element({'B'}): 0.75})
>>> de_disjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## 内部实现

这些辅助函数供阅读源码和调试时参考。

### 排查逆组合中的零分量 {#usage-dstz.math.matrix.dual._combine}

[`_combine` · 查看原理和参数](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine)

调试 `matrix_rule` 时，先看变换后的两个数组。把已合成的值放在左边，
已知因子放在右边，传 `False`。示例中第一项能算出 `0.5`，
第二项两个数都是零，返回的零只是一个候选值。拿到原始证据时请直接调用对应的逆组合函数。

```pycon
>>> from dstz.math.backend import as_array
>>> from dstz.math.matrix.dual import _combine
>>> _combine(as_array([1, 0]), as_array([2, 0]), False).tolist()
[0.5, 0.0]

```

### 判断反演结果能否作为质量分配 {#usage-dstz.math.matrix.dual._positive_masses}

[`_positive_masses` · 查看原理和参数](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses)

检查反演结果时，传入原来的原子顺序。示例的两个位置分别代表空集和 `{'A'}`，
返回的分布只保留了质量为 `1.0` 的后者。若负值超过容差，回头核对矩阵和已知因子，
直接取绝对值会改变质量分配。

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.dual import _positive_masses
>>> _positive_masses([0, 1], ['A'])[Element({'A'})]
1.0

```

### 核对组合规则选用的变换 {#usage-dstz.math.matrix.dual._standard_rule}

[`_standard_rule` · 查看原理和参数](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule)

调试标准规则时，先拿一份只支持 `A` 的证据做自检。合取要用 `commonality`
并传 `True`，两次都确定为 `A`，结果应保持不变。处理业务数据时可直接用
`conjunctive_rule` 或 `disjunctive_rule`，由它们选择变换。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import _standard_rule
>>> source = Evidence({Element({'A'}): 1.0})
>>> _standard_rule(source, source, 'commonality', True) == source
True

```
