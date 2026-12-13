"""排列集合（permutation set）与有序交、顺序码交两类运算。

随机排列集（RPS）要求焦点元素带顺序，因此这里生成的 `Element` 取值统一是
`tuple`（而不是 DST 用到的 `set`），元组次序即排列次序。模块内提供三类运算：

* `permutation_set`：把单元素空间展开成所有“子集的全排列”，是 RPS 建模入口。
* `left_intersection`：Deng 提出的排列事件左交（left intersection, LI），
  “保留左排列中在右排列里出现过的元素，保持左侧次序与重复次数”。
* `order_code_intersection`：Wang 正交和使用的顺序码交，对两侧位置码按位取大，
  同一位置码上的并列元素拆成多条候选顺序。

`left_intersection` 与 `order_code_intersection` 是两个不同算子，前者单值、
后者多值，不可互相替换。

参考：
    Deng Y. Random permutation set. International Journal of Computers,
    Communications & Control, 2022, 17(1): 4542. 其中排列事件的左交（LI）与
    右交（RI）见[定义 3.3](https://doi.org/10.15837/ijccc.2022.1.4542)，右交对右排列做同样过滤。
"""

import itertools
from itertools import combinations, permutations

from dstz.core.atom import Element


def _raw_atoms(items) -> list:
    """取出元素序列里的原始原子取值。

    `simple_space` 里的元素通常是 `Element`，而用户也可能直接传入裸标量
    （如 `{1, 2, 3}`）。两种写法都要能展开成“只含原始原子”的容器，否则
    `Element.value` 会退化成“装着 `Element` 的容器”，与
    `Element({'a'})`、`Element((1, 3, 2))` 这两类示例用法不一致。

    Usage:
        核对排列展开前的标签顺序

        当排名中混有包装元素和原始标签时，检查传给排列构造器的成员是否已解包。
        示例读出 B、A，表明第一项去掉包装后仍排在前面。
        若输入已经是集合，无法据此恢复最初的排名。

    Args:
        items (Iterable): 待展开的元素序列，成员可以是 `Element` 或裸标量。

    Returns:
        list: 按输入顺序取出 `Element` 的值，枚举等原始标签原样保留。

    References:
        `dstz/element/permutation.py @ v0.0.8` 中 `permutation_set` 的单层解包约定。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.element.permutation import _raw_atoms
        >>> _raw_atoms([Element('B'), 'A'])
        ['B', 'A']
    """
    return [item.value if isinstance(item, Element) else item for item in items]


def permutation_set(simple_space, allow_empty=False) -> set:
    r"""枚举给定空间中所有子集的所有排列，每个排列包装成一个 `Element`。

    对子集大小从 `start_index` 枚举到 `len(simple_space)`，先用
    `itertools.combinations` 取子集，再对每个子集用 `itertools.permutations`
    展开其全部顺序，最后把每个顺序元组作为 `Element` 的取值。

    对 $n$ 个互异原子，记最小排列长度为 $s$。默认 $s=1$，允许空排列时 $s=0$。
    结果中的排列数为

    $$
    N=\sum_{k=s}^n\frac{n!}{(n-k)!}.
    $$

    Usage:
        列出两个候选的所有非空排名

        需要同时考虑只选一个和选出两个的情形时，传入两项候选并保留默认设置。
        示例列出四种结果，其中 A 在前与 B 在前各算一种。
        若还需表示冲突，可开启空排列选项。

    Args:
        simple_space (set): 待展开的元素集合，需要支持 `len()` 且可迭代；
            成员可以是 `Element` 或裸标量。解包后的原子须可哈希。
        allow_empty (bool, optional): 为 `True` 时把空排列 `()` 计入结果，此时
            子集大小从 0 开始枚举。默认为 `False`。

    Returns:
        set: 由 `Element` 组成的集合，每个 `Element.value` 是一个原始原子构成的
            元组；重复出现的排列在集合中自动合并。

    Raises:
        TypeError: 输入缺少长度、不可迭代或原子不可哈希。

    References:
        Deng（2022），[Random permutation set](https://doi.org/10.15837/ijccc.2022.1.4542)，定义 3.1。空排列选项见
        `dstz/element/permutation.py @ v0.0.8`。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.element.permutation import permutation_set
        >>> s = {Element('A'), Element('B')}
        >>> sorted(x.value for x in permutation_set(s))
        [('A',), ('A', 'B'), ('B',), ('B', 'A')]
    """
    res = []
    start_index = 0 if allow_empty else 1
    for r in range(start_index, len(simple_space) + 1):
        for subset in combinations(simple_space, r):
            res.extend(permutations(subset))
    return {Element(tuple(_raw_atoms(perm))) for perm in res}


def left_intersection(a, b) -> tuple:
    r"""求两个排列事件的左交（left intersection, LI）。

    从左到右保留 $a$ 中也出现在 $b$ 的项。记 $B$ 为右侧元素构成的集合。

    $$
    \operatorname{LI}(a,b)=(a_i)_{1\le i\le |a|,\ a_i\in B}.
    $$

    Usage:
        按主名单顺序筛选共同候选

        将需要保留名次的名单放在左边，另一份名单只用来筛选。
        第一例中 3 仍在 2 前面，第二例中两个 1 都因右侧未收录而被删除。
        若对调两份名单，保留下来的次序可能变化。

    Args:
        a (Iterable): 左侧可哈希元素序列，决定结果的次序与重复次数。
        b (Iterable): 右侧可哈希元素序列，只用于成员判断。

    Returns:
        tuple: 左交结果；两侧没有公共元素时返回空元组 `()`。

    Raises:
        TypeError: 任一侧不可迭代或元素不可哈希。

    References:
        Deng（2022），[Random permutation set](https://doi.org/10.15837/ijccc.2022.1.4542)，定义 3.3。保留重复项是
        `dstz/element/permutation.py @ v0.0.8` 对一般序列的处理。

    Examples:
        >>> from dstz.element.permutation import left_intersection
        >>> left_intersection((1, 3, 2), (2, 3))
        (3, 2)
        >>> left_intersection((1, 1, 2), (2,))
        (2,)
    """
    right = set(b)
    return tuple(x for x in a if x in right)


def order_code_intersection(a, b) -> list[tuple]:
    r"""求两个有序序列的公共元素，并按合并后的位置码把它们排成若干顺序。

    记 $p_a(x)$ 和 $p_b(x)$ 为公共元素 $x$ 在两个序列中最后出现的下标，
    下标从零开始。合并位置码为

    $$
    c(x)=\max\{p_a(x),p_b(x)\}.
    $$

    1. 先按 `a` 的顺序、再按 `b` 的顺序记录每个元素的出现下标，同一个元素在
       同侧重复出现时保留全部下标；随后对每个元素只取这些下标的最大值，作为
       它在合并顺序中的位置码（即两侧位置码按位取大）。
    2. 删掉只出现在一侧的元素（对称差），只保留交集。
    3. 按位置码把元素分组（位置码相同的元素落到同一组），组按位置码升序排列，
       再对各组做 `itertools.product`，把每一条组合路径拼成元组返回。

    第 3 步的产物是“每组各出一个元素”的元组，而不是组内元素的全排列。所以
    当多个公共元素的位置码相同时（例如两个序列互为逆序），它们会分散到不同的
    返回元组里，任一返回元组都不含全部公共元素。返回值因此是一组候选顺序，
    而不是唯一的合并结果；调用方（`wang_orthogonal_rule`）据此把质量平摊到
    多条候选上。

    Usage:
        合并两份排名并识别并列项

        两份排名都需要反复读取，先把一次性迭代器转成元组。
        第一例中 c 的合并位置早于 b，因此只有一种结果。
        第二例中 a 和 b 并列，得到两条单项候选，分配质量时要考虑两条结果。

    Args:
        a (Sequence): 可重复遍历的左序列，成员须可哈希，允许为空。
        b (Sequence): 可重复遍历的右序列，成员须可哈希，允许为空。
            两侧均须多次遍历，传入一次性迭代器会丢失数据。

    Returns:
        list[tuple]: 候选顺序的列表，元组里装的是公共元素本身（不是下标）。
            交集为空时返回 `[()]`，因为 `itertools.product()` 无参数时产出一个
            空元组。

    Raises:
        TypeError: 序列不可迭代或元素不可哈希。

    References:
        Wang、Li 与 Deng（2024），《A new orthogonal sum in Random Permutation Set》，
        DOI `10.1016/j.fss.2024.109034`。重复项取末次下标是本包约定。

    Examples:
        >>> from dstz.element.permutation import order_code_intersection
        >>> order_code_intersection(('b', 'c'), ('c', 'a', 'b'))
        [('c', 'b')]
        >>> order_code_intersection('ab', 'ba')
        [('a',), ('b',)]
    """

    def swap_key_value(input_dict) -> dict:
        """把“元素 -> 位置码”的字典翻转为“位置码 -> 元素列表”。

        同一个位置码对应多个元素时，这些元素按它们在原字典中的插入顺序追加到
        列表里，供调用方据此分组。

        Usage:
            追查并列位置产生的多条结果

            调试顺序码交时，可用两份完全相反的颜色排名触发内部的分组步骤。
            红、蓝都落在位置码 1，同组每次只选一种颜色，因此外层调用得到两个单项元组。
            这一步发生在函数内部，可从返回的候选顺序检查分组效果。

        Args:
            input_dict (dict): 公共元素到非负整数位置码的映射，可为空。

        Returns:
            dict: 新字典，键是原字典的值，值是由原字典的键组成的列表。

        Raises:
            TypeError: 位置码不可哈希。

        References:
            `dstz/element/permutation.py @ v0.0.8` 中 `order_code_intersection` 的分组步骤。
            通过外层函数观察两个元素同属位置码 1 时的候选顺序。

        Examples:
            >>> from dstz.element.permutation import order_code_intersection
            >>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
            [('red',), ('blue',)]
        """
        output_dict = {}
        for key, value in input_dict.items():
            if value not in output_dict:
                output_dict[value] = [key]
            else:
                output_dict[value].append(key)
        return output_dict

    res = {}
    excluded_samples = set(a).union(set(b)) - set(a).intersection(set(b))

    # 先记录元素在 a 中的全部下标
    for idx, sample in enumerate(a):
        if sample not in res:
            res[sample] = [idx]
        else:
            res[sample].append(idx)

    # 再补上元素在 b 中的下标，两侧下标合在一起取最大值
    for idx, sample in enumerate(b):
        if sample not in res:
            res[sample] = [idx]
        else:
            res[sample].append(idx)

    # 逐键改值，字典大小不变，因此可在遍历 keys() 时原地更新
    for sample in res.keys():
        res[sample] = max(res[sample])

    for sample in excluded_samples:
        if sample in res:
            res.pop(sample)

    # 按位置码分组：键相同的元素进入同一个列表
    res = swap_key_value(res)
    # 组间按位置码升序排列，保证顺序来自 a、b 的合并结果
    res = [res[key] for key in sorted(res.keys())]
    # 每组取一个元素，拼出全部候选顺序
    res = [tuple(order) for order in itertools.product(*res)]
    return res
