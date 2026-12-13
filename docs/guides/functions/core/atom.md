# 定义和比较焦元

[`dstz.core.atom` 的 API](../../../api/core/atom.md)

## 为自定义焦元选择身份字段 {#usage-dstz.core.atom.Item}

[`Item` · 查看原理和参数](../../../api/core/atom.md#dstz.core.atom.Item)

需要把自定义焦元用作字典键时，先选出决定它是否相同的属性，再在子类中声明这些名字。
例中用具体子类创建两个同名元素，集合里只剩一项，说明它们被认作同一个键。

```pycon
>>> from dstz.core.atom import Element, Item
>>> labels = [Element('A'), Element('A')]
>>> isinstance(labels[0], Item), len(set(labels))
(True, 1)

```

## 检查子类是否完成基类初始化 {#usage-dstz.core.atom.Item.\_\_init\_\_}

[`Item.__init__` · 查看原理和参数](../../../api/core/atom.md#dstz.core.atom.Item.__init__)

排查自定义元素缺少内部属性的问题时，先确认子类构造器调用了基类初始化方法。
例中的 True 表示预留属性已置空，实际标签 A 仍应从公开的 value 属性读取。

```pycon
>>> from dstz.core.atom import Element
>>> Element('A')._value is None
True

```

## 确认子类声明了哪些标识字段 {#usage-dstz.core.atom.Item.idattr}

[`Item.idattr` · 查看原理和参数](../../../api/core/atom.md#dstz.core.atom.Item.idattr)

设计新类型时，列出比较和哈希都需要的属性，别把显示名称等易变信息放进去。
示例直接读取抽象属性的默认实现得到空元组，而具体元素返回包含 value 的列表，表明子类已经指定了比较依据。

```pycon
>>> from dstz.core.atom import Element, Item
>>> Item.idattr.fget(Element('A'))
()
>>> Element('A').idattr
['value']

```

## 判断两条记录能否共用焦元 {#usage-dstz.core.atom.Item.\_\_eq\_\_}

[`Item.__eq__` · 查看原理和参数](../../../api/core/atom.md#dstz.core.atom.Item.__eq__)

合并不同来源的记录前，先把两边的标签统一成相同的取值形式。
例中两个独立创建的集合焦元比较为真，可以用其中一个查找另一个写入的记录。
若一边用字符串 A，另一边用只含 A 的集合，需先统一表示。

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A'}) == Element({'A'})
True

```

## 核对不同录入顺序下的字典键 {#usage-dstz.core.atom.Item.\_\_hash\_\_}

[`Item.__hash__` · 查看原理和参数](../../../api/core/atom.md#dstz.core.atom.Item.__hash__)

两份记录可能以不同顺序列出同一组候选项，建索引时可将它们包装成集合焦元。
示例返回 True，说明颠倒录入顺序后哈希值一致。
哈希相同仍可能发生碰撞，判定焦元相等要用相等比较。

```pycon
>>> from dstz.core.atom import Element
>>> hash(Element({'A', 'B'})) == hash(Element({'B', 'A'}))
True

```

## 区分候选集合和有序候选名单 {#usage-dstz.core.atom.Element}

[`Element` · 查看原理和参数](../../../api/core/atom.md#dstz.core.atom.Element)

只知道答案在 A 和 B 之间时用集合，需要记录谁排在前面时用元组。
例中交换成员顺序后，集合焦元仍相等，排列焦元却不同。
建分布前先确定任务是否需要保留次序。

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A', 'B'}) == Element({'B', 'A'})
True
>>> Element(('A', 'B')) == Element(('B', 'A'))
False

```

## 把已有排名保存为排列焦元 {#usage-dstz.core.atom.Element.\_\_init\_\_}

[`Element.__init__` · 查看原理和参数](../../../api/core/atom.md#dstz.core.atom.Element.__init__)

把排名按先后顺序整理成元组，再交给构造器，避免集合丢掉名次。
读回的元组中 B 仍排在 A 前面。
若改用可变集合，创建元素后切勿原地修改已用作键的集合。

```pycon
>>> from dstz.core.atom import Element
>>> Element(('B', 'A')).value
('B', 'A')

```

## 排查附加信息为何不影响去重 {#usage-dstz.core.atom.Element.idattr}

[`Element.idattr` · 查看原理和参数](../../../api/core/atom.md#dstz.core.atom.Element.idattr)

给元素附上备注后，如果两条记录仍合并到同一个键，可以查看参与比较的字段。
示例列表中只有 value，说明即使备注不同，只要取值相同，两个同类型元素仍相等。

```pycon
>>> from dstz.core.atom import Element
>>> Element(1).idattr
['value']

```

## 把单个天气标签显示在图例中 {#usage-dstz.core.atom.Element.\_\_str\_\_}

[`Element.__str__` · 查看原理和参数](../../../api/core/atom.md#dstz.core.atom.Element.__str__)

展示预测类别时，可将元素转换成文本再交给图例。
示例得到 rain，省去了包装类名。
同名文本可能来自不同类型，后续查权重时应保留原元素。

```pycon
>>> from dstz.core.atom import Element
>>> str(Element('rain'))
'rain'

```

## 在调试输出中辨认排列次序 {#usage-dstz.core.atom.Element.\_\_repr\_\_}

[`Element.__repr__` · 查看原理和参数](../../../api/core/atom.md#dstz.core.atom.Element.__repr__)

检查一批排列时，可先看单个元素在容器中的显示形式。
例中的括号和逗号表明底层元组把 2 放在 1 之前。
若要从记录恢复对象，应另用证据序列化接口保存类型信息。

```pycon
>>> from dstz.core.atom import Element
>>> repr(Element((2, 1)))
'(2, 1)'

```

## 统计一个集合焦元含几个候选 {#usage-dstz.core.atom.Element.\_\_len\_\_}

[`Element.__len__` · 查看原理和参数](../../../api/core/atom.md#dstz.core.atom.Element.__len__)

准备将质量均分给各候选时，先用集合表示候选，再检查元素长度。
示例中的 2 表示红、蓝各占一个位置。
空集的长度为零，均分前要先处理冲突。

```pycon
>>> from dstz.core.atom import Element
>>> len(Element({'red', 'blue'}))
2

```

## 按原顺序逐项读取排列标签 {#usage-dstz.core.atom.Element.\_\_iter\_\_}

[`Element.__iter__` · 查看原理和参数](../../../api/core/atom.md#dstz.core.atom.Element.__iter__)

需要依次处理颜色排名时，把颜色放在元组中再遍历元素。
示例按原顺序读出 red 和 blue，字符串和整数则得到空列表。
读取单个标签时直接访问 value，以免误把标量当作空焦元。

```pycon
>>> from dstz.core.atom import Element
>>> list(Element(('red', 'blue')))
['red', 'blue']
>>> list(Element('AB')), list(Element(3))
([], [])

```

## 统计标签覆盖的不同原子 {#usage-dstz.core.atom.atom_set}

[`atom_set` · 查看原理和参数](../../../api/core/atom.md#dstz.core.atom.atom_set)

想知道多条记录共涉及哪些类别时，可先提取每个取值的原子，再求并集。
示例返回 True，说明 red 作为一个完整标签参与统计。
若还要比较名次，另保留原始排列，因为转换会丢掉次序。

```pycon
>>> from dstz.core.atom import atom_set
>>> atom_set('red') == {'red'}
True

```
