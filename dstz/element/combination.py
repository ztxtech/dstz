"""由单元素空间派生幂集（powerset）的工具函数。

这里提供 Dempster-Shafer 建模最常用的两步：先造一个简单的字母空间，再求它
的幂集；幂集里的每个焦元都被包装成 `Element`，其 `value` 是一个 `set`。
"""

from collections.abc import Hashable, Iterable, Iterator
from itertools import combinations, product

from dstz.core.atom import Element, atom_set
from dstz.element.graph import Graph


def focal_set(value: object) -> set:
    """将 DST 焦元规整为原子集合，阻止排列或图被隐式投影。

    Usage:
        合并标量与单点集合的记录

        不同数据源可能把同一颜色写成字符串或单元素集合，汇总质量前可先统一表示。
        示例确认 red 变为只含一个颜色的集合。
        遇到排列时须先决定是否舍弃次序，再显式转换。

    Args:
        value (object): `set`、`frozenset`、可哈希标量或包装它们的 `Element`。
            字符串与字节串各表示一个原子。

    Returns:
        set: 焦元的原子集合。允许将二元组放在集合内表示积空间原子。

    Raises:
        TypeError: 传入图、排列、其他不支持的容器或不可哈希的原子。

    References:
        `dstz/element/combination.py @ v0.0.8` 的焦元类型限制及 `dstz.core.atom.atom_set`。

    Examples:
        >>> from dstz.element.combination import focal_set
        >>> focal_set('red') == {'red'}
        True
    """
    if isinstance(value, Element):
        value = value.value
    if isinstance(value, Graph) or (hasattr(value, "__iter__") and not isinstance(
            value, (set, frozenset, str, bytes))):
        raise TypeError("DST 需要集合或标量，请先显式投影 RPS 排列或图焦元")
    return atom_set(value)


def _raw_atoms(items) -> list:
    """取出元素序列里的原始原子取值。

    只解包一层，使 `powerset` 生成的子集可以与手工构造的 `Element({'A'})` 比较。

    Usage:
        排查子集成员被重复包装的问题

        手工建立的原子和由工具生成的元素混用时，可检查组成子集之前的中间值。
        例中 A 去掉了一层包装，B 原样保留，后续构造集合便能直接与原始标签比较。

    Args:
        items (Iterable): 待展开的元素序列，成员可以是 `Element` 或裸标量。

    Returns:
        list: 按输入顺序取出 `Element` 的值，枚举等原始标签原样保留。

    References:
        `dstz/core/atom.py @ v0.0.8` 中的 `Element` 将原始标签保存到 `value`。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.element.combination import _raw_atoms
        >>> _raw_atoms([Element('A'), 'B'])
        ['A', 'B']
    """
    return [item.value if isinstance(item, Element) else item for item in items]


def ternary_features(frame: Iterable[Hashable], focal: object) -> dict[Hashable, int]:
    """把可转移信念模型（TBM）的单个非空焦元编码为三值状态。

    设 $A$ 为焦元。框架中不属于 $A$ 的命题取 $-1$。若 $A$ 只有一个成员，
    该成员取 $1$。若 $A$ 有多个成员，每个成员取 $0$（半真）。

    Usage:
        区分待分辨的候选与同时成立的事件

        固定命题的顺序，逐个焦元生成顶点特征。若已知 A 与 B 同时成立，直接给两者赋 1。
        下面的记录表示 A 和 B 还有待分辨，C 已经排除。

    Args:
        frame: 辨识框架中的互异原子，按输入顺序生成键。接受裸标签或 `Element`。
        focal: 非空集合、标量原子或其 `Element` 包装。

    Returns:
        dict[Hashable, int]: 每个命题到整数 −1、0 或 1 的映射，可作为 `Graph` 的 `features`。

    Raises:
        TypeError: 标签不可哈希，或焦元是图、排列等非集合结构。
        ValueError: 框架有重复原子、焦元为空或含有框架外的原子。

    References:
        Zhan、He 与 Deng（2026），[Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913)，
        第 4.2 节表 2 和第 4.3 节式 (14)。

    Examples:
        >>> from dstz.element.combination import ternary_features
        >>> ternary_features('ABC', {'A', 'B'})
        {'A': 0, 'B': 0, 'C': -1}
        >>> ternary_features('ABC', 'A')
        {'A': 1, 'B': -1, 'C': -1}
    """
    atoms = _raw_atoms(frame)
    members = focal_set(focal)
    if len(set(atoms)) != len(atoms):
        raise ValueError('框架中的原子不能重复')
    if not members or not members.issubset(atoms):
        raise ValueError('焦元必须是框架的非空子集')
    inside = 1 if len(members) == 1 else 0
    return {atom: inside if atom in members else -1 for atom in atoms}


def ternary_codes(n: int) -> Iterator[tuple[int, ...]]:
    r"""枚举 $n$ 个命题的全部 $3^n$ 种三值判断。

    Usage:
        构造完整的三值真值表

        先固定命题顺序，再将每行编码与命题一一配对。两项检查有九种记录，
        包括同时检出、同时排除以及任一检查结果为半真的情况。

    Args:
        n: 命题数，须为正整数。

    Returns:
        Iterator[tuple[int, ...]]: 按 −1、0、1 的字典序逐行返回三值编码。

    Raises:
        TypeError: 命题数为布尔值或非整数。
        ValueError: 命题数小于 1。

    References:
        Zhan、He 与 Deng（2026），[Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913)，
        第 3.3 节和式 (18)。

    Examples:
        >>> from dstz.element.combination import ternary_codes
        >>> list(ternary_codes(1))
        [(-1,), (0,), (1,)]
        >>> len(list(ternary_codes(2)))
        9
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError('命题数必须是整数')
    if n < 1:
        raise ValueError('命题数必须为正')
    return product((-1, 0, 1), repeat=n)


def max_deng_codes(n: int) -> Iterator[tuple[int, ...]]:
    r"""逐个生成最大 Deng 熵对应的等质量三进制编码。

    长度为 $n$ 的编码中至少有一位为 $0$。去掉仅含 $-1$ 与 $1$ 的编码后，
    剩余数量为

    $$
    N=3^n-2^n.
    $$

    Usage:
        核对最大熵分布中每个焦元包含多少种状态

        固定框架大小，按位将 −1 排除，保留 0 和 1 对应的原子。
        两个原子时有五种等质量编码，其中三种投影到同一双元素集合。

    Args:
        n: 辨识框架中的原子数，须为正整数。

    Returns:
        Iterator[tuple[int, ...]]: 按 −1、0、1 的字典序逐行返回长度为 `n` 的整数元组，按需枚举。

    Raises:
        TypeError: 输入为布尔值或非整数。
        ValueError: 输入小于 1。

    References:
        Zhan、He 与 Deng（2026），[Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913)，
        第 4.4 节表 3–4。通用三值状态允许全确定的编码。

    Examples:
        >>> from dstz.element.combination import max_deng_codes
        >>> list(max_deng_codes(2))
        [(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]
    """
    return (code for code in ternary_codes(n) if 0 in code)


def simple_space(n) -> set:
    """从大写字母 A 开始，按连续 Unicode 码位生成单元素空间。

    第 `i` 个元素取 `chr(ord('A') + i)`，下标从 0 开始。

    Usage:
        为小规模手算准备字母标签

        演算三个互斥假设时，传入假设数量即可得到便于书写的标签。
        示例先排序才显示为 A、B、C，原集合没有固定次序。
        用于向量下标时，应保存这份排好的顺序。

    Args:
        n (int): 非正数返回空集，1 至 26 只生成大写英文字母，超过 26 会继续生成
            `[` 等字符，最大可用值为 `0x110000 - ord('A')`。

    Returns:
        set: 由 `Element` 组成的集合，元素取值为 `'A'`、`'B'` 等。

    Raises:
        ValueError: `n` 过大，使 `chr()` 收到的码位超出 Unicode 允许范围时
            由 `chr()` 抛出，本函数不拦截。

    References:
        `dstz/element/combination.py @ v0.0.8` 的示例命名约定，使用 Python `ord` 与 `chr`。

    Examples:
        >>> from dstz.element.combination import simple_space
        >>> sorted(str(x) for x in simple_space(3))
        ['A', 'B', 'C']
    """
    return {Element(chr(ord('A') + i)) for i in range(n)}


def powerset(simple_space, allow_empty=False) -> set:
    r"""求给定元素集合的幂集，每个子集包装成一个 `Element`。

    对参数中的元素做 `itertools.combinations`，按子集大小从 `start_index`
    枚举到 `len(simple_space)`，再把每个组合里的**原始原子**收集成 `set` 后
    包进 `Element`，最后用集合推导式收集，因此结果无序且重复子集自动合并。

    设 $\Omega$ 为解包后的原子集合。默认略去空集，返回的子集数为

    $$
    N=2^{|\Omega|}-1.
    $$

    Usage:
        列出包括空集在内的候选事件

        核对组合产生的冲突时，把两个原子放入同一框架，并开启空集选项。
        例中四项依次表示空集、仅 A、两者组成的集合和仅 B。
        首项显示为空元组是为了排序，实际焦元仍保存集合。

    Args:
        simple_space (set): 参与求幂集的元素集合，需要支持 `len()` 与
            `itertools.combinations`（即可迭代）；成员可以是 `Element`，也可以
            是裸标量。解包后的原子须可哈希。
        allow_empty (bool, optional): 为 `True` 时把空集计入结果，此时
            组合从大小 0 开始枚举。默认为 `False`。

    Returns:
        set: 由 `Element` 组成的集合，每个 `Element.value` 是参数的一个子集
            （由原始原子构成的 `set`）；`allow_empty=True` 时包含
            `Element(set())`。

    Raises:
        TypeError: 输入缺少长度、不可迭代或原子不可哈希。

    References:
        Shafer（1976），《A Mathematical Theory of Evidence》。默认省略空集是
        `dstz/element/combination.py @ v0.0.8` 的约定。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.element.combination import powerset
        >>> s = {Element('A'), Element('B')}
        >>> sorted(tuple(sorted(x.value)) for x in powerset(s, allow_empty=True))
        [(), ('A',), ('A', 'B'), ('B',)]
    """
    res = []
    start_index = 0 if allow_empty else 1
    for r in range(start_index, len(simple_space) + 1):
        res.extend(combinations(simple_space, r))
    return {Element(set(_raw_atoms(element))) for element in res}
