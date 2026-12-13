# 比较和处理冲突

[`dstz.evpiece.fusion` 的 API](../../../api/evpiece/fusion.md)

## 检查两个来源是否完全互相排斥 {#usage-dstz.evpiece.fusion.conflict_mass}

[`conflict_mass` · 查看原理和参数](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass)

选归一化组合之前，先对齐类别编码并计算冲突量。
例中一个来源只认类别 1，另一个只认类别 2，返回 1.0 表示没有相容的质量。
此时归一化合取没有可用分母，可回查观测或明确选择保留冲突的规则。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conflict_mass
>>> conflict_mass(Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0}))
1.0

```

## 把无法调和的判断退回全部候选 {#usage-dstz.evpiece.fusion.yager_rule}

[`yager_rule` · 查看原理和参数](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule)

若报告发生矛盾时希望重新考虑所有类别，请传入完整框架，包括两份报告都没有提及的类别。
例中类别 1 与 2 完全冲突，所以包含 1、2、3 的全集得到 1.0。
若省略框架，类别 3 就不会出现在结果中。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import yager_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> yager_rule(a, b, {1, 2, 3})[Element({1, 2, 3})]
1.0

```

## 把分歧限制在发生冲突的候选之间 {#usage-dstz.evpiece.fusion.dubois_prade_rule}

[`dubois_prade_rule` · 查看原理和参数](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule)

两份报告都能缩小候选范围，但对具体类别判断不同时，可以保留这对报告提出的所有选项。
例中类别 1 和 2 互斥，它们组成的集合得到 1.0。
即使目录里还有类别 3，这一对冲突也不会把它带入候选。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import dubois_prade_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> dubois_prade_rule(a, b)[Element({1, 2})]
1.0

```

## 将两份报告的冲突按原支持度分回 {#usage-dstz.evpiece.fusion.pcr5_rule}

[`pcr5_rule` · 查看原理和参数](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

希望争议质量回到原来的判断上时，保留每个来源给各焦元的原始质量。
示例两侧分别以 1.0 支持不同类别，双方权重相同，因此类别 1 分得 0.5，
另一半分给类别 2。若有三个以上来源同时参与，应一次传给多源规则。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr5_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr5_rule(a, b)[Element({1})]
0.5

```

## 一次处理多份互相冲突的分类报告 {#usage-dstz.evpiece.fusion.pcr6_rule}

[`pcr6_rule` · 查看原理和参数](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule)

把所有要计入的来源一起传入，避免逐对融合改变分摊结果。
示例中两份报告只支持类别 1，另一份只支持类别 2，因此前者得到三分之二，
比较结果为 True。重复传入同一份报告也会多计一份，使用前要排查重复记录。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr6_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr6_rule(left, left, right)[Element({1})] == 2 / 3
True

```

## 依据冲突程度调节交集和并集的权重 {#usage-dstz.evpiece.fusion.florea_rule}

[`florea_rule` · 查看原理和参数](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule)

希望报告一致时保留共同判断、分歧较大时放宽候选范围，可用这条规则。
示例中两份报告完全冲突，交集部分权重降到零，类别 1 和 2 的并集得到 1.0。
若下游必须选出单个类别，还需另选决策准则。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import florea_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> florea_rule(left, right)[Element({1, 2})]
1.0

```

## 给多份分类报告建立等权平均基线 {#usage-dstz.evpiece.fusion.mean_rule}

[`mean_rule` · 查看原理和参数](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule)

对齐各份报告的类别后，把每个来源传入一次，某来源缺少的焦元按零计。
示例只给一份报告，所以类别 1 的质量仍为 1.0，可以据此核对键的写法。
如果再加入一份只支持类别 2 的报告，两个类别就各占一半。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import mean_rule
>>> mean_rule(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```

## 衡量两份含复合类别的报告差异 {#usage-dstz.evpiece.fusion.jousselme_distance}

[`jousselme_distance` · 查看原理和参数](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance)

比较两种方法的输出时，保留复合焦元并统一类别标识，这样有重叠的集合会体现出相似性。
例中同一份报告与自身的距离为 0.0，可作为一致性检查。
比较多份报告时，可按距离从小到大找出最接近参考报告的结果。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import jousselme_distance
>>> a = Evidence({Element(1): 1.0})
>>> jousselme_distance(a, a)
0.0

```

## 用已确认的条件缩小候选集合 {#usage-dstz.evpiece.fusion.conditioning}

[`conditioning` · 查看原理和参数](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning)

只有在新信息可以当作确定事实时，才把它作为条件事件。
例中原报告允许 1 或 2，确认事件为 1 后，单点 1 的质量变成 1.0。
如果条件和所有正质量焦元都不相交，应回查条件来源，无法直接归一化。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conditioning
>>> conditioning(Evidence({Element({1, 2}): 1.0}), 1)[Element({1})]
1.0

```

## 内部实现

这些辅助函数供阅读源码和调试时参考。

### 在融合前核对闭世界证据的格式 {#usage-dstz.evpiece.fusion._closed}

[`_closed` · 查看原理和参数](../../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed)

导入分类报告时，先确认所有可能类别都在框架内，空集没有正质量。
例中用标量 1 输入，再用单元素集合查询，仍能读出 1.0。
若原报告给空集分了质量，应先弄清这部分质量代表什么，再决定是否采用闭世界规则。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import _closed
>>> _closed(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```
