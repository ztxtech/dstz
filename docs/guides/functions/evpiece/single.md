# 折扣与概率转换

[`dstz.evpiece.single` 的 API](../../../api/evpiece/single.md)

## 将复合事件的支持分给单个类别 {#usage-dstz.evpiece.single.pignistic_probability_transformation}

[`pignistic_probability_transformation` · 查看原理和参数](../../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation)

需要为每个类别计算期望收益时，可先把复合焦元的质量平均分给成员。
第一例中 A 已有 0.4，再分到 0.3，因此 A 和 B 分别得到 0.7 和 0.3。
第二例先排除 0.8 的冲突，A 在剩余部分占 1.0，报告结果时应同时说明排除了多少冲突。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import pignistic_probability_transformation
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> {str(k): round(v, 2) for k, v in pignistic_probability_transformation(ev).items()}
{'A': 0.7, 'B': 0.3}
>>> source = Evidence({Element(set()): 0.8, Element('A'): 0.2})
>>> pignistic_probability_transformation(source, normalize_conflict=True)[Element('A')]
1.0

```

## 从现有报告中整理出现过的类别 {#usage-dstz.evpiece.single.get_fod}

[`get_fod` · 查看原理和参数](../../../api/evpiece/single.md#dstz.evpiece.single.get_fod)

导入数据时，先检查复合类别是否用集合表示。示例中集合给出两个类别 A 和 B，
字符串 AB 则只给出一个类别。若业务目录还有从未出现的类别，
后续需要完整框架的运算应直接使用业务目录。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import get_fod
>>> sorted(get_fod(Evidence({Element({'A', 'B'}): 1.0})))
['A', 'B']
>>> sorted(get_fod(Evidence({Element('AB'): 1.0})))
['AB']

```

## 按信息源的可信程度降低单点支持 {#usage-dstz.evpiece.single.shafer_discounting}

[`shafer_discounting` · 查看原理和参数](../../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting)

若决定保留某来源八成的支持，就把可信度设为 0.8，并核对全集是否包含所有可能类别。
示例中 A 从 0.6 降到 0.48，全集原有质量缩放后再加上 0.2，最终为 0.52。
增加的部分表示尚不能确定类别，不能全部算给 B。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import shafer_discounting
>>> ev = Evidence({Element({'A'}): 0.6, Element({'A', 'B'}): 0.4})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in shafer_discounting(ev, 0.8).items())
[(['A'], 0.48), (['A', 'B'], 0.52)]

```

## 查看每个类别得到多少相容支持 {#usage-dstz.evpiece.single.contour_transformation}

[`contour_transformation` · 查看原理和参数](../../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation)

想筛掉已被报告排除的类别时，可逐个查看单点似然度。
例中报告只支持红色，用包含 red 的单点集合查询得到 1.0。
若多个类别同时出现在同一焦元中，读数可能同时很高，不能直接相加当作总概率。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import contour_transformation
>>> contour_transformation(Evidence({Element('red'): 1.0}))[Element({'red'})]
1.0

```

## 按各类别的相容支持比例分配概率 {#usage-dstz.evpiece.single.plausibility_transformation}

[`plausibility_transformation` · 查看原理和参数](../../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation)

希望复合焦元对每个成员都先贡献完整支持时，可先计算单点似然度，再统一归一化。
例中 A 的似然度为 1，B 为 0.5，因此 A 的概率约为 0.667。
取值时使用标量 A 包装的键，和查询轮廓函数时的集合键不同。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import plausibility_transformation
>>> source = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> round(plausibility_transformation(source)[Element('A')], 3)
0.667

```

## 比较大小不同的焦元在变换后的权重 {#usage-dstz.evpiece.single.temperature_transformation}

[`temperature_transformation` · 查看原理和参数](../../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation)

当单点和复合焦元质量相同，想突出按子集数平摊后支持更集中的焦元，可选大于 1 的指数。
例中两个焦元原本各占一半，指数取 2 后，单点 A 占 0.75，复合焦元占 0.25。
这里的 0.75 仍是焦元质量，需要分类概率时还要做概率变换。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import temperature_transformation
>>> ev = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in temperature_transformation(ev, 2.0).items())
[(['A'], 0.75), (['A', 'B'], 0.25)]

```

## 从三值记录计算一个命题的似然度 {#usage-dstz.evpiece.single.ternary_mass}

[`ternary_mass` · 查看原理和参数](../../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass)

每条记录用同一组顶点，并逐个给出真、假或半真。先将这些记录投影到集合，
再用 `pl` 累加与目标相交的质量。下面的两行都没有排除 A。

```pycon
>>> from dstz import Element, Evidence, Graph, pl
>>> from dstz.evpiece import ternary_mass
>>> both = Graph('AB', features={'A': 1, 'B': 1})
>>> missing = Graph('AB', features={'A': 0, 'B': 1})
>>> projected = ternary_mass(Evidence({Element(both): 0.4, Element(missing): 0.6}))
>>> pl(Element('A'), projected)
1.0

```
