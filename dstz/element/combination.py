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

    Args:
        value: 集合、标量或包装这两类取值的 `Element`，字符串表示一个原子。

    Returns:
        set: 焦元的原子集合。允许将二元组放在集合内表示积空间原子。

    Raises:
        TypeError: 传入图、排列或其他非集合容器。

    Examples:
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

    `simple_space` 里的元素通常是 `Element`，而用户也可能直接传入裸标量
    （如 `{'a', 'b'}`）。两种写法都要能展开成“只含原始原子”的容器，否则
    `Element.value` 会退化成“装着 `Element` 的容器”，与 `Element({'a'})`
    这类示例用法不一致（`bel`、`pl` 会对 `.value` 直接调用 `issubset`、
    `intersection`，装着 `Element` 时会报 `AttributeError`）。

    Args:
        items (Iterable): 待展开的元素序列，成员可以是 `Element` 或裸标量。

    Returns:
        list: 与输入等长的列表，`Element` 成员被替换为其 `.value`，其余成员
            原样保留。

    Examples:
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
    """生成由前 `n` 个大写字母组成的单元素空间。

    第 i 个元素的取值是 `chr(ord('A') + i)`，即从 `'A'` 开始按字母表顺序
    取连续的大写字母。函数不校验 `n`：
        - `n <= 0` 时返回空集合；
        - `n > 26` 时 `chr` 会给出字母表之外的字符（如 `'['`）。
    因为取值不可哈希的情况不会出现，返回的 `set` 天然去重。

    Args:
        n (int): 元素个数，作为 `range()` 的上界使用。

    Returns:
        set: 由 `Element` 组成的集合，元素取值为 `'A'`、`'B'` 等。

    Raises:
        ValueError: `n` 过大，使 `chr()` 收到的码位超出 Unicode 允许范围时
            由 `chr()` 抛出，本函数不拦截。

    Example:
        >>> sorted(str(x) for x in simple_space(3))
        ['A', 'B', 'C']
    """
    return {Element(chr(ord('A') + i)) for i in range(n)}


def powerset(simple_space, allow_empty=False) -> set:
    """求给定元素集合的幂集，每个子集包装成一个 `Element`。

    对参数中的元素做 `itertools.combinations`，按子集大小从 `start_index`
    枚举到 `len(simple_space)`，再把每个组合里的**原始原子**收集成 `set` 后
    包进 `Element`，最后用集合推导式收集，因此结果无序且重复子集自动合并。

    取值的成员是原始原子而不是 `Element`：输入若为 `{Element('A'),
    Element('B')}`，输出的 `Element({'A', 'B'})` 与手工构造的写法完全一致，
    于是 `bel`、`pl`、`q` 可以直接对 `.value` 做 `issubset`、`intersection`
    运算，不必再处理嵌套包装。

    参数名 `simple_space` 与模块级同名函数相互遮蔽，函数体内它指的是传入的
    集合，不会调用上面的 `simple_space`。

    Args:
        simple_space (set): 参与求幂集的元素集合，需要支持 `len()` 与
            `itertools.combinations`（即可迭代）；成员可以是 `Element`，也可以
            是裸标量。
        allow_empty (bool, optional): 为 `True` 时把空集计入结果，此时
            组合从大小 0 开始枚举。默认为 `False`。

    Returns:
        set: 由 `Element` 组成的集合，每个 `Element.value` 是参数的一个子集
            （由原始原子构成的 `set`）；`allow_empty=True` 时包含
            `Element(set())`。

    Example:
        >>> s = {Element('A'), Element('B')}
        >>> sorted(tuple(sorted(x.value)) for x in powerset(s, allow_empty=True))
        [(), ('A',), ('A', 'B'), ('B',)]
    """
    res = []
    start_index = 0 if allow_empty else 1
    for r in range(start_index, len(simple_space) + 1):
        res.extend(combinations(simple_space, r))
    return {Element(set(_raw_atoms(element))) for element in res}
