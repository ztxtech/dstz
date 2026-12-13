# 保留候选项的次序

[`dstz.element.permutation` 的 API](../../../api/element/permutation.md)

## 列出两个候选的所有非空排名 {#usage-dstz.element.permutation.permutation_set}

[`permutation_set` · 查看原理和参数](../../../api/element/permutation.md#dstz.element.permutation.permutation_set)

需要同时考虑只选一个和选出两个的情形时，传入两项候选并保留默认设置。
示例列出四种结果，其中 A 在前与 B 在前各算一种。
若还需表示冲突，可开启空排列选项。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import permutation_set
>>> s = {Element('A'), Element('B')}
>>> sorted(x.value for x in permutation_set(s))
[('A',), ('A', 'B'), ('B',), ('B', 'A')]

```

## 按主名单顺序筛选共同候选 {#usage-dstz.element.permutation.left_intersection}

[`left_intersection` · 查看原理和参数](../../../api/element/permutation.md#dstz.element.permutation.left_intersection)

将需要保留名次的名单放在左边，另一份名单只用来筛选。
第一例中 3 仍在 2 前面，第二例中两个 1 都因右侧未收录而被删除。
若对调两份名单，保留下来的次序可能变化。

```pycon
>>> from dstz.element.permutation import left_intersection
>>> left_intersection((1, 3, 2), (2, 3))
(3, 2)
>>> left_intersection((1, 1, 2), (2,))
(2,)

```

## 合并两份排名并识别并列项 {#usage-dstz.element.permutation.order_code_intersection}

[`order_code_intersection` · 查看原理和参数](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection)

两份排名都需要反复读取，先把一次性迭代器转成元组。
第一例中 c 的合并位置早于 b，因此只有一种结果。
第二例中 a 和 b 并列，得到两条单项候选，分配质量时要考虑两条结果。

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('b', 'c'), ('c', 'a', 'b'))
[('c', 'b')]
>>> order_code_intersection('ab', 'ba')
[('a',), ('b',)]

```

## 内部实现

这些辅助函数供阅读源码和调试时参考。

### 核对排列展开前的标签顺序 {#usage-dstz.element.permutation._raw_atoms}

[`_raw_atoms` · 查看原理和参数](../../../api/element/permutation.md#dstz.element.permutation._raw_atoms)

当排名中混有包装元素和原始标签时，检查传给排列构造器的成员是否已解包。
示例读出 B、A，表明第一项去掉包装后仍排在前面。
若输入已经是集合，无法据此恢复最初的排名。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import _raw_atoms
>>> _raw_atoms([Element('B'), 'A'])
['B', 'A']

```

### 追查并列位置产生的多条结果 {#usage-dstz.element.permutation.order_code_intersection.swap_key_value}

[`order_code_intersection.swap_key_value` · 查看原理和参数](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value)

调试顺序码交时，可用两份完全相反的颜色排名触发内部的分组步骤。
红、蓝都落在位置码 1，同组每次只选一种颜色，因此外层调用得到两个单项元组。
这一步发生在函数内部，可从返回的候选顺序检查分组效果。

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]

```
