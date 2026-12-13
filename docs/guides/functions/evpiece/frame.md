# 在不同框架之间转换

[`dstz.evpiece.frame` 的 API](../../../api/evpiece/frame.md)

## 将粗分类报告映射到细分类目录 {#usage-dstz.evpiece.frame.refinement}

[`refinement` · 查看原理和参数](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement)

老报告只给出了大类 a，新目录把它分成 1 和 2 时，为 a 提供这两个子类组成的块。
示例中 1.0 留在整个块上，表示只知道二者之一成立。
后续可以与细分类证据合并，无须自行给两个子类各分一半。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> refinement(Evidence({Element('a'): 1.0}), {'a': {1, 2}})[Element({1, 2})]
1.0

```

## 将细分类预测汇总为大类证据 {#usage-dstz.evpiece.frame.coarsening}

[`coarsening` · 查看原理和参数](../../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening)

汇报大类结果时，沿用细化时的目录，把大类写作键、子类集合写作值。
例中细类别 1 已经能确定属于 a，所以大类 a 得到 1.0。
如果一个焦元跨越两个大类，质量会保留在这两个大类组成的集合上。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import coarsening
>>> coarsening(Evidence({Element(1): 1.0}), {'a': {1, 2}})[Element({'a'})]
1.0

```

## 给单变量报告补上未知的另一维 {#usage-dstz.evpiece.frame.vacuous_extension}

[`vacuous_extension` · 查看原理和参数](../../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension)

想把一份单变量报告和联合报告合并时，先列出另一维所有可能取值，并对齐列顺序。
例中已知值 a 在左，右侧只有 1，因此二元组组成的单点集合得到 1.0。
右侧若还有其他取值，应把它们都列入全集，整组可能组合共用原质量。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import vacuous_extension
>>> vacuous_extension(Evidence({Element('a'): 1.0}), {1})[Element({('a', 1)})]
1.0

```

## 从两列联合记录提取一列证据 {#usage-dstz.evpiece.frame.marginalization}

[`marginalization` · 查看原理和参数](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization)

联合记录要把二元组放在集合里，再指定想保留的列。
示例保留左列，所以 a 所在的单点集合得到 1.0。若关心右列，改选坐标 1，
再用右列的取值查询结果。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> marginalization(Evidence({Element({('a', 1)}): 1.0}))[Element({'a'})]
1.0

```

## 内部实现

这些辅助函数供阅读源码和调试时参考。

### 在变换前统一单点焦元的写法 {#usage-dstz.evpiece.frame._transform}

[`_transform` · 查看原理和参数](../../../api/evpiece/frame.md#dstz.evpiece.frame._transform)

处理混用标量和集合的数据时，可先用集合构造器作为映射。
例中标量 1 变成仅含 1 的集合，查到的质量仍为 1.0。
换成自己的映射时要覆盖所有键，零质量项也会经过映射检查。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import _transform
>>> _transform(Evidence({Element(1): 1.0}), set)[Element({1})]
1.0

```

### 检查细分类别是否只有一个归属 {#usage-dstz.evpiece.frame._owners}

[`_owners` · 查看原理和参数](../../../api/evpiece/frame.md#dstz.evpiece.frame._owners)

汇总细分类别前，先按粗类别列出各自包含的细类别。
例中反查表把细类别 1 指回粗类别 a，后续可直接据此归类。
如果两个粗类别都列入了 1，先修正这份划分再做粗化。

```pycon
>>> from dstz.evpiece.frame import _owners
>>> _owners({'a': {1}})
{1: 'a'}

```

### 核对粗焦元展开后包含哪些子类 {#usage-dstz.evpiece.frame.refinement.expand}

[`refinement.expand` · 查看原理和参数](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand)

排查细化结果漏项时，通过外层细化函数传入一个只含 a 的焦元及其分块。
示例返回 True，说明展开后的同一集合里既有 1 也有 2。
若原焦元含多个大类，预期结果要取所有对应分块的并集。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True

```

### 判断多行投影后是否正确去重 {#usage-dstz.evpiece.frame.marginalization.project}

[`marginalization.project` · 查看原理和参数](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project)

通过外层边缘化函数传入两行左列相同、右列不同的数据，保留左列。
示例比较得到 True，说明两行投影后只剩一个 a。
两行原本属于同一焦元，因此只应计入一次该焦元的质量。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True

```
