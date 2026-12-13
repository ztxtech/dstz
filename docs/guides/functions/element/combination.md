# 枚举集合与子集

[`dstz.element.combination` 的 API](../../../api/element/combination.md)

## 合并标量与单点集合的记录 {#usage-dstz.element.combination.focal_set}

[`focal_set` · 查看原理和参数](../../../api/element/combination.md#dstz.element.combination.focal_set)

不同数据源可能把同一颜色写成字符串或单元素集合，汇总质量前可先统一表示。
示例确认 red 变为只含一个颜色的集合。
遇到排列时须先决定是否舍弃次序，再显式转换。

```pycon
>>> from dstz.element.combination import focal_set
>>> focal_set('red') == {'red'}
True

```

## 区分待分辨的候选与同时成立的事件 {#usage-dstz.element.combination.ternary_features}

[`ternary_features` · 查看原理和参数](../../../api/element/combination.md#dstz.element.combination.ternary_features)

固定命题的顺序，逐个焦元生成顶点特征。若已知 A 与 B 同时成立，直接给两者赋 1。
下面的记录表示 A 和 B 还有待分辨，C 已经排除。

```pycon
>>> from dstz.element.combination import ternary_features
>>> ternary_features('ABC', {'A', 'B'})
{'A': 0, 'B': 0, 'C': -1}
>>> ternary_features('ABC', 'A')
{'A': 1, 'B': -1, 'C': -1}

```

## 构造完整的三值真值表 {#usage-dstz.element.combination.ternary_codes}

[`ternary_codes` · 查看原理和参数](../../../api/element/combination.md#dstz.element.combination.ternary_codes)

先固定命题顺序，再将每行编码与命题一一配对。两项检查有九种记录，
包括同时检出、同时排除以及任一检查结果为半真的情况。

```pycon
>>> from dstz.element.combination import ternary_codes
>>> list(ternary_codes(1))
[(-1,), (0,), (1,)]
>>> len(list(ternary_codes(2)))
9

```

## 核对最大熵分布中每个焦元包含多少种状态 {#usage-dstz.element.combination.max_deng_codes}

[`max_deng_codes` · 查看原理和参数](../../../api/element/combination.md#dstz.element.combination.max_deng_codes)

固定框架大小，按位将 −1 排除，保留 0 和 1 对应的原子。
两个原子时有五种等质量编码，其中三种投影到同一双元素集合。

```pycon
>>> from dstz.element.combination import max_deng_codes
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]

```

## 为小规模手算准备字母标签 {#usage-dstz.element.combination.simple_space}

[`simple_space` · 查看原理和参数](../../../api/element/combination.md#dstz.element.combination.simple_space)

演算三个互斥假设时，传入假设数量即可得到便于书写的标签。
示例先排序才显示为 A、B、C，原集合没有固定次序。
用于向量下标时，应保存这份排好的顺序。

```pycon
>>> from dstz.element.combination import simple_space
>>> sorted(str(x) for x in simple_space(3))
['A', 'B', 'C']

```

## 列出包括空集在内的候选事件 {#usage-dstz.element.combination.powerset}

[`powerset` · 查看原理和参数](../../../api/element/combination.md#dstz.element.combination.powerset)

核对组合产生的冲突时，把两个原子放入同一框架，并开启空集选项。
例中四项依次表示空集、仅 A、两者组成的集合和仅 B。
首项显示为空元组是为了排序，实际焦元仍保存集合。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import powerset
>>> s = {Element('A'), Element('B')}
>>> sorted(tuple(sorted(x.value)) for x in powerset(s, allow_empty=True))
[(), ('A',), ('A', 'B'), ('B',)]

```

## 内部实现

这些辅助函数供阅读源码和调试时参考。

### 排查子集成员被重复包装的问题 {#usage-dstz.element.combination._raw_atoms}

[`_raw_atoms` · 查看原理和参数](../../../api/element/combination.md#dstz.element.combination._raw_atoms)

手工建立的原子和由工具生成的元素混用时，可检查组成子集之前的中间值。
例中 A 去掉了一层包装，B 原样保留，后续构造集合便能直接与原始标签比较。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import _raw_atoms
>>> _raw_atoms([Element('A'), 'B'])
['A', 'B']

```
