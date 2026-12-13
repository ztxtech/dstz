# 从多变量关系推断边缘分布

[`dstz.evpiece.network` 的 API](../../../api/evpiece/network.md)

## 从天气与路面关系推断路面状态 {#usage-dstz.evpiece.network.infer_marginal}

[`infer_marginal` · 查看原理和参数](../../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal)

把天气、路面按列名顺序配成行，无法区分的多行放进同一个焦元。
示例中无论雨还是雪，路面都湿，所以只查询路面时，湿得到 1.0。
加入其他报告后若想查看相互矛盾的份额，可关闭归一化并查看空集质量。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import infer_marginal
>>> source = Evidence({Element({('雨', '湿'), ('雪', '湿')}): 1.0})
>>> infer_marginal([(('天气', '路面'), source)], ('路面',))[Element({'湿'})]
1.0

```

## 内部实现

这些辅助函数供阅读源码和调试时参考。

### 在连接表格前核对变量列名 {#usage-dstz.evpiece.network._check_scope}

[`_check_scope` · 查看原理和参数](../../../api/evpiece/network.md#dstz.evpiece.network._check_scope)

导入关系表时，把列名按原有顺序放入元组，先排查重名和空白列。
示例中天气和路况是两个有效名称，所以返回值为 None，判断结果为 True。
接下来还要检查实际数据行的列数与顺序。

```pycon
>>> from dstz.evpiece.network import _check_scope
>>> _check_scope(('天气', '路况')) is None
True

```

### 合并通往同一关系的多条路径 {#usage-dstz.evpiece.network._accumulate}

[`_accumulate` · 查看原理和参数](../../../api/evpiece/network.md#dstz.evpiece.network._accumulate)

排查推理结果的总质量时，先确认表里存的是普通质量还是自然对数质量。
示例向空表写入一条普通路径，随后读表得到 0.5。若改用对数模式，
所有路径都要先取对数，直接对表中的值求和就不再代表总质量。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _accumulate
>>> result = Evidence()
>>> _accumulate(result, Element({(1,)}), 0.5, False)
>>> sum(result.values())
0.5

```

### 对齐两个传感器报告的共同列 {#usage-dstz.evpiece.network._join}

[`_join` · 查看原理和参数](../../../api/evpiece/network.md#dstz.evpiece.network._join)

同一物理量在两张表中要用相同列名和单位，才能按值匹配。
示例两侧都只支持温度 30，连接后仍是同一列、同一行和单位质量，所以比较为 True。
如果两列名称不一致，连接会把它们视为不同变量。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> factor = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _join(factor, factor) == factor
True

```

### 找出同名列没有匹配行的原因 {#usage-dstz.evpiece.network._join.connect}

[`_join.connect` · 查看原理和参数](../../../api/evpiece/network.md#dstz.evpiece.network._join.connect)

用外层连接函数传入两份只含温度列的报告，保留原始质量以查看冲突。
示例一侧只有 30，另一侧只有 31，没有行能同时满足两份记录，因此得到空集。
先检查单位和测量精度，再判断两份观测是否确实互斥。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()

```

### 消去最后一列后检查相容质量 {#usage-dstz.evpiece.network._project}

[`_project` · 查看原理和参数](../../../api/evpiece/network.md#dstz.evpiece.network._project)

某组变量与查询无关时，可用空元组作为目标列，检查这部分还剩多少相容质量。
例中温度 30 这一行投影后成为空元组，包含它的集合仍有 1.0 的质量。
注意区分含一行的零列表和完全没有行的空关系，后者表示冲突。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _project
>>> source = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _project(source, ())[1][Element({()})]
1.0

```
