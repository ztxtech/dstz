"""证据理论中的原子对象：可标识、可比较、可哈希的元素。

这里定义两个字面量（literal）层的类：
    - `Item`：抽象基类，用 `idattr` 声明的属性集合作为身份标识，统一提供
      `__eq__` 与 `__hash__`。
    - `Element`：`Item` 的具体实现，把一个取值包装成证据元素。取值形态由
      上层模块约定：Dempster-Shafer（DST）框架里 `value` 是 `set`（焦元），
      Random Permutation Set（RPS）框架里 `value` 是 `tuple`（有序排列）。
"""

from abc import ABC, abstractmethod
from typing import Any, Hashable, Iterator, Sequence


class Item(ABC):
    """以指定属性集合作为身份标识的抽象基类。

    子类必须实现 `idattr` 属性，列出参与身份判定的属性名；`__eq__` 与
    `__hash__` 都只依赖这些属性，其余属性不影响相等性与哈希。

    Usage:
        为自定义焦元选择身份字段

        需要把自定义焦元用作字典键时，先选出决定它是否相同的属性，再在子类中声明这些名字。
        例中用具体子类创建两个同名元素，集合里只剩一项，说明它们被认作同一个键。

    Attributes:
        _value (Any): 预留给子类的内部槽位，基类只把它置为 `None`，
            `Element` 并不使用它。

    References:
        Python [数据模型](https://docs.python.org/3/reference/datamodel.html#object.__hash__)
        规定相等对象的哈希值必须相等。本包用 `idattr` 统一选择比较和哈希的字段。

    Examples:
        >>> from dstz.core.atom import Element, Item
        >>> labels = [Element('A'), Element('A')]
        >>> isinstance(labels[0], Item), len(set(labels))
        (True, 1)
    """

    def __init__(self) -> None:
        """将基类的内部槽位置空。

        Usage:
            检查子类是否完成基类初始化

            排查自定义元素缺少内部属性的问题时，先确认子类构造器调用了基类初始化方法。
            例中的 True 表示预留属性已置空，实际标签 A 仍应从公开的 value 属性读取。

        **Args:** 无需传参。初始化当前 `Item` 子类实例。

        Returns:
            None: 只初始化当前对象。

        References:
            Python 数据模型 `object.__init__`。`_value` 是本包 `Item` 的预留属性。
            源码见 `dstz/core/atom.py @ v0.0.8`。

        Examples:
            >>> from dstz.core.atom import Element
            >>> Element('A')._value is None
            True
        """
        self._value = None

    @property
    @abstractmethod
    def idattr(self) -> Sequence[str]:
        """返回参与身份判定的属性名序列。

        子类必须实现本属性。列出的名字要能被 `getattr` 取到，取值可哈希
        （或可被 `frozenset()` 转换，详见 `__hash__`），因为相等性与哈希都
        按这些属性计算。

        Usage:
            确认子类声明了哪些标识字段

            设计新类型时，列出比较和哈希都需要的属性，别把显示名称等易变信息放进去。
            示例直接读取抽象属性的默认实现得到空元组，而具体元素返回包含 value 的列表，表明子类已经指定了比较依据。

        **Args:** 无需传参。读取当前 `Item` 子类声明的属性。

        Returns:
            Sequence[str]: 子类指定的属性名。基类方法体返回空元组。

        References:
            Python `abc.abstractmethod` 与 `property`，本包 `Item.__eq__` 和 `Item.__hash__`。
            源码见 `dstz/core/atom.py @ v0.0.8`。

        Examples:
            >>> from dstz.core.atom import Element, Item
            >>> Item.idattr.fget(Element('A'))
            ()
            >>> Element('A').idattr
            ['value']
        """
        return ()

    def __eq__(self, other) -> bool:
        """按 `idattr` 列出的属性比较两个对象是否相等。

        先做类型检查：`other` 必须是 `type(self)` 的实例（`isinstance`
        判定，因此子类实例也满足），否则直接返回 `False`，不返回
        `NotImplemented`，与不可比较对象比较时不会触发反向比较。随后逐项
        比较标识属性的取值。

        Usage:
            判断两条记录能否共用焦元

            合并不同来源的记录前，先把两边的标签统一成相同的取值形式。
            例中两个独立创建的集合焦元比较为真，可以用其中一个查找另一个写入的记录。
            若一边用字符串 A，另一边用只含 A 的集合，需先统一表示。

        Args:
            other (Any): 待比较的对象。

        Returns:
            bool: 类型匹配且所有标识属性取值都相等时为 `True`，否则为
                `False`。

        Raises:
            AttributeError: 声明的标识属性不存在。

        References:
            Python 数据模型 `object.__eq__`，比较字段由本包 `Item.idattr` 指定。
            源码见 `dstz/core/atom.py @ v0.0.8`。

        Examples:
            >>> from dstz.core.atom import Element
            >>> Element({'A'}) == Element({'A'})
            True
        """
        if not isinstance(other, type(self)):
            return False
        return all(getattr(self, attr) == getattr(other, attr) for attr in self.idattr)

    def __hash__(self) -> int:
        """按 `idattr` 属性的取值计算哈希值。

        逐个取标识属性，取值不可哈希时（`isinstance(value, Hashable)`
        为假，例如 `set`、`list`）先用 `frozenset(value)` 转换，再对属性
        元组求哈希。已可哈希的标量直接参与计算。作为字典键时请保持标识属性不变。

        Usage:
            核对不同录入顺序下的字典键

            两份记录可能以不同顺序列出同一组候选项，建索引时可将它们包装成集合焦元。
            示例返回 True，说明颠倒录入顺序后哈希值一致。
            哈希相同仍可能发生碰撞，判定焦元相等要用相等比较。

        **Args:** 无需传参。哈希值由当前 `Item` 的身份属性决定。

        Returns:
            int: 由标识属性元组算出的哈希值。

        Raises:
            AttributeError: 声明的标识属性不存在。
            TypeError: 属性无法转换成冻结集合，或转换后的属性元组仍不可哈希。

        References:
            Python 数据模型 `object.__hash__`，本包 `Item.idattr` 决定字段顺序。
            源码见 `dstz/core/atom.py @ v0.0.8`。

        Examples:
            >>> from dstz.core.atom import Element
            >>> hash(Element({'A', 'B'})) == hash(Element({'B', 'A'}))
            True
        """
        attrs = []
        for attr in self.idattr:
            value = getattr(self, attr)
            if not isinstance(value, Hashable):
                value = frozenset(value)
            attrs.append(value)
        return hash(tuple(attrs))


class Element(Item):
    """把单个取值包装成证据元素的基本单位。

    身份完全由 `value` 决定。`Element` 本身不校验取值类型，取值形态由使用
    场景约定：DST 中以 `set` 承载焦元（如 `Element({'A', 'B'})`），RPS 中以
    `tuple` 承载有序排列（如 `Element((1, 3, 2))`）。

    Usage:
        区分候选集合和有序候选名单

        只知道答案在 A 和 B 之间时用集合，需要记录谁排在前面时用元组。
        例中交换成员顺序后，集合焦元仍相等，排列焦元却不同。
        建分布前先确定任务是否需要保留次序。

    Attributes:
        value (Any): 元素承载的取值，默认 `None`。

    References:
        `dstz/core/atom.py @ v0.0.8` 中的 `Item` 定义相等性，`Element.idattr` 选择 `value`。

    Examples:
        >>> from dstz.core.atom import Element
        >>> Element({'A', 'B'}) == Element({'B', 'A'})
        True
        >>> Element(('A', 'B')) == Element(('B', 'A'))
        False
    """

    def __init__(self, value=None) -> None:
        """初始化 `Element` 并保存取值。

        Usage:
            把已有排名保存为排列焦元

            把排名按先后顺序整理成元组，再交给构造器，避免集合丢掉名次。
            读回的元组中 B 仍排在 A 前面。
            若改用可变集合，创建元素后切勿原地修改已用作键的集合。

        Args:
            value (Any, optional): 元素取值，原样保存，不做拷贝、不做类型
                检查。默认为 `None`。

        Returns:
            None: 将取值保存在当前对象上，作为字典键时应保持该取值不变。

        References:
            本包 `Item.__init__` 初始化基类属性，`Element.idattr` 指定取值为身份标识。
            源码见 `dstz/core/atom.py @ v0.0.8`。

        Examples:
            >>> from dstz.core.atom import Element
            >>> Element(('B', 'A')).value
            ('B', 'A')
        """
        super(Element, self).__init__()
        self.value = value

    @property
    def idattr(self) -> list:
        """返回身份标识属性名。

        Usage:
            排查附加信息为何不影响去重

            给元素附上备注后，如果两条记录仍合并到同一个键，可以查看参与比较的字段。
            示例列表中只有 value，说明即使备注不同，只要取值相同，两个同类型元素仍相等。

        **Args:** 无需传参。读取当前 `Element` 的身份属性名。

        Returns:
            list: 字符串列表，固定为 `['value']`，即相等性与哈希只取决于 `value`。

        References:
            本包 `Item.idattr` 抽象属性及 `Item.__eq__`、`Item.__hash__` 的约定。
            源码见 `dstz/core/atom.py @ v0.0.8`。

        Examples:
            >>> from dstz.core.atom import Element
            >>> Element(1).idattr
            ['value']
        """
        return ['value']

    def __str__(self) -> str:
        """返回取值的文本形式，不带 `Element(...)` 外壳。

        Usage:
            把单个天气标签显示在图例中

            展示预测类别时，可将元素转换成文本再交给图例。
            示例得到 rain，省去了包装类名。
            同名文本可能来自不同类型，后续查权重时应保留原元素。

        **Args:** 无需传参。显示当前 `Element` 的取值，集合的显示顺序不固定。

        Returns:
            str: `str(self.value)` 的结果。

        References:
            Python 数据模型 `object.__str__` 和内置函数 `str`。
            源码见 `dstz/core/atom.py @ v0.0.8`。

        Examples:
            >>> from dstz.core.atom import Element
            >>> str(Element('rain'))
            'rain'
        """
        return str(self.value)

    def __repr__(self) -> str:
        """返回与 `__str__` 完全一致的表示。

        因此 `Element` 被放进 set、dict、tuple 时，显示的是裸取值而不是
        `Element(...)`，调试输出依赖这一行为。

        Usage:
            在调试输出中辨认排列次序

            检查一批排列时，可先看单个元素在容器中的显示形式。
            例中的括号和逗号表明底层元组把 2 放在 1 之前。
            若要从记录恢复对象，应另用证据序列化接口保存类型信息。

        **Args:** 无需传参。使用当前 `Element` 的字符串表示。

        Returns:
            str: `str(self.value)` 的结果。

        References:
            Python 数据模型 `object.__repr__`。本包直接复用 `Element.__str__`。
            源码见 `dstz/core/atom.py @ v0.0.8`。

        Examples:
            >>> from dstz.core.atom import Element
            >>> repr(Element((2, 1)))
            '(2, 1)'
        """
        return self.__str__()

    def __len__(self) -> int:
        """返回 `len(self.value)`，使 `len(element)` 可用。

        本类未定义 `__bool__`，真值判断因此走本方法：`Element(set())` 与
        `Element(())` 为假，非空取值则为真。

        Usage:
            统计一个集合焦元含几个候选

            准备将质量均分给各候选时，先用集合表示候选，再检查元素长度。
            示例中的 2 表示红、蓝各占一个位置。
            空集的长度为零，均分前要先处理冲突。

        **Args:** 无需传参。当前 `Element` 的取值须支持 `len()`。

        Returns:
            int: `value` 的长度，对 set 即基数值。

        Raises:
            TypeError: `value` 不支持 `len()` 时（如 `int`）由内置 `len()`
                直接抛出，本方法不拦截。

        References:
            Python 数据模型 `object.__len__` 和真值检测协议。
            源码见 `dstz/core/atom.py @ v0.0.8`。

        Examples:
            >>> from dstz.core.atom import Element
            >>> len(Element({'red', 'blue'}))
            2
        """
        return len(self.value)

    def __iter__(self) -> Iterator[Any]:
        """按 `value` 的成员逐个产出，字符串与不可迭代取值都产出空序列。

        只要 `value` 有 `__iter__` 且不是 `str` 就逐个 `yield`；其余情况
        直接结束且不抛异常，所以 `list(Element('AB'))` 和
        `list(Element(3))` 都是空列表。字符串取值需要按整体
        （`element.value`）使用，不会被拆成字符。

        Usage:
            按原顺序逐项读取排列标签

            需要依次处理颜色排名时，把颜色放在元组中再遍历元素。
            示例按原顺序读出 red 和 blue，字符串和整数则得到空列表。
            读取单个标签时直接访问 value，以免误把标量当作空焦元。

        **Args:** 无需传参。遍历当前 `Element` 的取值，`bytes` 按字节遍历。

        Yields:
            Any: `value` 中的一个成员。

        Returns:
            Iterator[Any]: 调用时返回生成器，遍历结束时生成器返回 `None`。

        References:
            Python 迭代协议 `object.__iter__` 和 `yield from`，字符串处理遵循本包约定。
            源码见 `dstz/core/atom.py @ v0.0.8`。

        Examples:
            >>> from dstz.core.atom import Element
            >>> list(Element(('red', 'blue')))
            ['red', 'blue']
            >>> list(Element('AB')), list(Element(3))
            ([], [])
        """
        if hasattr(self.value, '__iter__') and not isinstance(self.value, str):
            yield from self.value


def atom_set(value) -> set:
    """提取 `Element.value` 中的原子，去重并忽略顺序。

    `Element.value` 有两种形态：焦点元素持有原子容器（DST 为 `set`、RPS 为
    `tuple`），单元素焦点元素也可能直接持有裸标量（`Element('A')`，例如
    pignistic 变换的结果）。两种形态都要能回答"这个元素包含哪些原子"，本函数
    统一成集合：容器取值取成员，标量取值取自身，字符串按整体处理而不拆成字符。

    Usage:
        统计标签覆盖的不同原子

        想知道多条记录共涉及哪些类别时，可先提取每个取值的原子，再求并集。
        示例返回 True，说明 red 作为一个完整标签参与统计。
        若还要比较名次，另保留原始排列，因为转换会丢掉次序。

    Args:
        value (Any): `str`、`bytes` 和无 `__iter__` 的标量视为单个原子，
            其他取值按成员展开。每个原子都须可哈希。

    Returns:
        set: 该取值对应的原子集合；标量与字符串返回单元素集合。

    Raises:
        TypeError: 原子不可哈希或取值声明了 `__iter__` 但无法迭代。

    References:
        本包 `dstz.math.func.bel` 和 `dstz.math.func.pl` 使用此集合表示。
        源码见 `dstz/core/atom.py @ v0.0.8`。

    Examples:
        >>> from dstz.core.atom import atom_set
        >>> atom_set('red') == {'red'}
        True
    """
    if isinstance(value, (str, bytes)) or not hasattr(value, '__iter__'):
        return {value}
    return set(value)
