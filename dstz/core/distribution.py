"""证据分布的容器：以 `Item` 为键、以浮点数为值的字典。

`Evidence` 是 `dict` 的子类，用来承载 mass function（基本概率分配）；键是
`Element` 等 `Item` 实例，值是浮点权重。类型约束只在两条路径上生效：
构造（`__init__`）与下标赋值（`__setitem__`）。
"""

from dstz.core.atom import Item


class Evidence(dict):
    """存放证据权重的字典，键为 `Item`、值为 `float`。

    每个键代表一个焦元，值是分配给该焦元的质量。构造对象和按下标赋值时，
    键必须是 `Item` 实例，值必须是 `float`，否则抛出 `TypeError`。
    例如，给一个焦元分配全部质量时应写 `1.0`，传入整数 `1` 会失败。

    `dict.update()`、`dict.setdefault()` 和 `|=` 可以绕过 `__setitem__` 的校验。
    `copy()` 返回普通 `dict`。若还需要检查键和值的类型，用 `Evidence(existing)`
    从已有映射重建对象。

    Usage:
        记录单个类别和候选组的质量

        天气预报既可能直接支持下雨，也可能只确定晴雨两种情况之一。
        将两部分质量分别记在单点集合和候选集合上，示例得到两条记录，总质量为 1。
        组合证据前还需检查每个权重是否非负。

    References:
        `dstz/core/distribution.py @ v0.0.8` 中的 `Evidence.__init__` 和
        `Evidence.__setitem__` 定义本包的存储和类型约定。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> weather = Evidence({Element({'rain'}): 0.6, Element({'rain', 'dry'}): 0.4})
        >>> len(weather), sum(weather.values())
        (2, 1.0)
    """

    def __init__(self, *args, **kwargs) -> None:
        """按 `dict` 的规则初始化，随后逐项校验键与值。

        参数原样交给 `dict.__init__`，插入完成后再遍历自身条目，先查键、
        再查值。因此非法条目抛异常时对象不会正常返回，但校验发生在插入
        之后，条目顺序决定第一个被检查到的非法项。

        Usage:
            从已有映射建立一份证据分布

            一次导入多条判断时，先把焦元包装为元素，并将权重整理成浮点数。
            示例中的 1 表示只有一条记录。
            要核对是否归一化，还需另算所有权重之和。

        Args:
            *args (object): 省略时创建空分布，也可传一个映射或键值对序列。
                键须为可哈希的 `Item`，值须为 `float`，不检查范围和总和。
            **kwargs (object): 传给 `dict` 构造器的关键字参数，字符串键不符合要求。

        Returns:
            None: 初始化当前分布。

        Raises:
            TypeError: 位置参数过多、键不可哈希、键不是 `Item` 或值不是 `float`。
            ValueError: 键值对序列中有条目的长度不为 2。

        References:
            Python `dict` 构造协议。本包 `Evidence.__setitem__` 使用相同的类型约束。
            源码见 `dstz/core/distribution.py @ v0.0.8`。

        Examples:
            >>> from dstz.core.atom import Element
            >>> from dstz.core.distribution import Evidence
            >>> len(Evidence({Element({'A'}): 1.0}))
            1
        """
        super(Evidence, self).__init__(*args, **kwargs)
        for key, value in self.items():
            if not isinstance(key, Item):
                raise TypeError('Key must be an instance of Item')
            if not isinstance(value, float):
                raise TypeError('Value must be a float')

    def __setitem__(self, key, value) -> None:
        """校验通过后写入一对键值，键为 `Item`、值为 `float`。

        先查键再查值，任一不合格都不写入；通过校验才调用 `dict` 的实现，
        已存在的键会被覆盖。

        Usage:
            逐条写入或更新已有的权重

            逐个读取传感器结果时，可先建空分布，再用同一种焦元表示逐条赋值。
            示例读回 1.0，说明这条质量已保存。
            对同一个键再次赋值会覆盖旧值，若要累计应先取出原值。

        Args:
            key (Item): 证据元素，必须是 `Item` 实例。
            value (float): 与该键关联的权重，不检查范围或有限性。

        Returns:
            None: 更新或新增一个条目。

        Raises:
            TypeError: 键不可哈希、键不是 `Item` 实例，或值不是 `float`。

        References:
            Python 映射协议 `dict.__setitem__`，字段类型由本包 `Evidence` 限定。
            源码见 `dstz/core/distribution.py @ v0.0.8`。

        Examples:
            >>> from dstz.core.atom import Element
            >>> from dstz.core.distribution import Evidence
            >>> source = Evidence()
            >>> source[Element({'A'})] = 1.0
            >>> source[Element({'A'})]
            1.0
        """
        if not isinstance(key, Item):
            raise TypeError('Key must be an instance of Item')
        if not isinstance(value, float):
            raise TypeError('Value must be a float')
        super(Evidence, self).__setitem__(key, value)

    def __getitem__(self, item) -> float:
        """按键取值，并先校验键的类型。

        只校验键，不校验值；键不存在时按 `dict` 的语义抛出 `KeyError`。
        `ev.get(item)` 不走本方法，因此不触发校验。

        Usage:
            按标签查找已有记录的权重

            查询时使用与写入时相同的标签类型，无需保留最初创建的键对象。
            示例重新包装字符串 A 仍读到 1.0。
            若缺失焦元应按零处理，可以在检查键类型后用带默认值的 get。

        Args:
            item (Item): 要取值的键，必须是 `Item` 实例。

        Returns:
            float: 该键对应的权重。

        Raises:
            TypeError: 键不可哈希或不是 `Item` 实例。
            KeyError: 键类型合法但字典中不存在该键。

        References:
            Python 映射协议 `dict.__getitem__`，本包先检查 `dstz.core.atom.Item` 类型。
            源码见 `dstz/core/distribution.py @ v0.0.8`。

        Examples:
            >>> from dstz.core.atom import Element
            >>> from dstz.core.distribution import Evidence
            >>> Evidence({Element('A'): 1.0})[Element('A')]
            1.0
        """
        if not isinstance(item, Item):
            raise TypeError('Key must be an instance of Item')
        return super(Evidence, self).__getitem__(item)
