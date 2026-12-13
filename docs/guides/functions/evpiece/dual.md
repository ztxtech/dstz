# 合并集合、排列和图

[`dstz.evpiece.dual` 的 API](../../../api/evpiece/dual.md)

## 用自定义集合运算组合两份报告 {#usage-dstz.evpiece.dual.combine_focals}

[`combine_focals` · 查看原理和参数](../../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals)

已经有一条处理两个集合的规则时，先确认它每次只给出一个结果。
例中把同一份只支持 A 的报告与自身求并，结果和原报告相等，所以输出 True。
若运算可能给出空集，后续要单独决定如何处理它的质量。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import combine_focals
>>> source = Evidence({Element({'A'}): 1.0})
>>> combine_focals(source, source, set.union) == source
True

```

## 在两份独立报告相容的部分做决策 {#usage-dstz.evpiece.dual.ds_rule}

[`ds_rule` · 查看原理和参数](../../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule)

先把两份报告中的类别对齐，再检查相互排斥的质量有多大。
示例中 A 与 B 的直接冲突占 0.4，剩余的 0.6 用作分母，
因此 A 的单独支持从 0.4 变成约 0.667。若还要分析冲突，先保留未归一化的合取结果。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import ds_rule
>>> ev1 = Evidence({Element({'A'}): 0.8, Element({'A', 'B'}): 0.2})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in ds_rule(ev1, ev2).items())
[(['A'], 0.667), (['A', 'B'], 0.167), (['B'], 0.167)]

```

## 保留至少一个来源支持的可能类别 {#usage-dstz.evpiece.dual.disjunctive_rule}

[`disjunctive_rule` · 查看原理和参数](../../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule)

只确定两份报告中至少一份可靠时，可以对每对候选集合求并。
例中两侧各有两个等权单点，四种配对各占 0.25，只有两侧都选 B 时才留下单点 B。
其余三项仍是复合事件，不能把每项的全部质量都记到其中一个类别上。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import disjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'C'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in disjunctive_rule(ev1, ev2).items())
[(['A', 'B'], 0.25), (['A', 'C'], 0.25), (['B'], 0.25), (['B', 'C'], 0.25)]

```

## 在合并报告时保留矛盾所占的份额 {#usage-dstz.evpiece.dual.conjunctive_rule}

[`conjunctive_rule` · 查看原理和参数](../../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule)

比较两份观测是否一致时，保留所有交集，先查看输出中的空集。
例中两份报告分别给 A 和 B 一半质量，这一对贡献了 0.25 的冲突，
其余三项各为 0.25。需要排除冲突做决策时，再对非空部分归一化。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import conjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in conjunctive_rule(ev1, ev2).items())
[([], 0.25), (['A'], 0.25), (['A', 'B'], 0.25), (['B'], 0.25)]

```

## 提取两份关系图共同支持的结构 {#usage-dstz.evpiece.dual.graph_rule}

[`graph_rule` · 查看原理和参数](../../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule)

先统一节点标识和边的方向，默认图交会保留两侧共有的顶点与边。
例中两张图都只有顶点 a，没有边，组合结果仍等于原图，所以返回 True。
若还想知道两份报告有多少质量落在无共同顶点的情形，可关闭归一化。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.element.graph import Graph
>>> from dstz.evpiece.dual import graph_rule
>>> ev = Evidence({Element(Graph('a')): 1.0})
>>> graph_rule(ev, ev) == ev
True

```

## 按第一份排名筛出双方共有的选项 {#usage-dstz.evpiece.dual.rps_left_rule}

[`rps_left_rule` · 查看原理和参数](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule)

把可信的排名放在左边，右边只提供入选名单。
示例中 1 被剔除，3 仍排在 2 前面，唯一保留下来的排列获得 1.0。
若换用右侧顺序，两个选项的排名会颠倒。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_left_rule
>>> ev1 = Evidence({Element((1, 3, 2)): 1.0})
>>> ev2 = Evidence({Element((2, 3)): 1.0})
>>> {str(k): v for k, v in rps_left_rule(ev1, ev2).items()}
{'(3, 2)': 1.0}

```

## 用旧名单过滤选项并沿用新排名 {#usage-dstz.evpiece.dual.rps_right_rule}

[`rps_right_rule` · 查看原理和参数](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule)

左侧放旧名单，右侧放最新排名，每条排名都用有序元组表示。
例中两个名单的成员相同、顺序相反，结果等于右侧的排名，因此比较为 True。
若希望保留旧排名，改用左交规则。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_right_rule
>>> left = Evidence({Element((1, 2)): 1.0})
>>> right = Evidence({Element((2, 1)): 1.0})
>>> rps_right_rule(left, right) == right
True

```

## 处理两份排名中次序相互矛盾的选项 {#usage-dstz.evpiece.dual.wang_orthogonal_rule}

[`wang_orthogonal_rule` · 查看原理和参数](../../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule)

两份排名都要参与排序时，用元组保留原位置。第一例为了展示成员而排序，
含 b 和 c 的结果占约 0.783，查看实际次序时应直接读元组。
第二例两份排名正好相反，a 与 b 的位置码相同，各自形成一个候选，平分为 0.5。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import wang_orthogonal_rule
>>> ev1 = Evidence({Element(('b', 'c')): 0.9, Element(('a',)): 0.1})
>>> ev2 = Evidence({Element(('c', 'a', 'b')): 0.4, Element(('a',)): 0.6})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in wang_orthogonal_rule(ev1, ev2).items())
[(['a'], 0.217), (['b', 'c'], 0.783)]
>>> left = Evidence({Element(('a', 'b')): 1.0})
>>> right = Evidence({Element(('b', 'a')): 1.0})
>>> sorted((key.value, mass) for key, mass in wang_orthogonal_rule(left, right).items())
[(('a',), 0.5), (('b',), 0.5)]

```

## 内部实现

这些辅助函数供阅读源码和调试时参考。

### 从组合结果中扣除冲突并重新分配 {#usage-dstz.evpiece.dual._drop_empty_and_renormalize}

[`_drop_empty_and_renormalize` · 查看原理和参数](../../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize)

需要保留原始冲突量做分析时，先记下空键的质量，再传入与焦元类型一致的空键。
例中移除 0.75 后只剩 A，原来的 0.25 归一化为 1.0。
这个操作直接修改传入的表，之后无法再从表中读出原冲突量。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import _drop_empty_and_renormalize
>>> masses = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> _drop_empty_and_renormalize(masses, Element(set()))[Element({'A'})]
1.0

```
