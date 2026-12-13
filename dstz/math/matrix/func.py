"""将整数编码还原为集合中各原子的下标。"""


def get_ones_indices(n):
    r"""找出非负整数二进制表示中所有为 1 的位，从最低位 0 开始编号。

    若返回的下标集合为 $I$，则向量下标 $n$ 可以由这些位重新构造。

    $$
    n=\sum_{i\in I}2^i
    $$

    Usage:
        把向量下标还原成候选项

        调试质量向量时，先取出非零项的下标。示例中 `5` 对应位置 `0` 和 `2`，
        如果框架是 `['A', 'B', 'C']`，这项就属于集合 `{'A', 'C'}`。
        若要还原整个分布，直接把向量和原框架交给 `from_mass_vector`。

    Args:
        n (int): 非负整数，通常落在 `0 .. 2 ** N - 1` 范围内。

    Returns:
        (list[int]): 位下标列表，升序且互不相同。`n = 0` 时为空列表。

    Raises:
        TypeError: `n` 为浮点数等非整数时，`n & 1` 无法执行。

    Note:
        负整数不受支持：`n >> 1` 对负数收敛到 -1 而不是 0，`while n` 永不结束。

    References:
        Python [整数位运算](https://docs.python.org/3/library/stdtypes.html#bitwise-operations-on-integer-types)。
        本包 `from_mass_vector` 用这些下标查找框架中的原子。

    Examples:
        >>> from dstz.math.matrix.func import get_ones_indices
        >>> get_ones_indices(0)
        []
        >>> get_ones_indices(5)  # 二进制 101
        [0, 2]
        >>> get_ones_indices(10)  # 二进制 1010
        [1, 3]
    """
    indices = []
    index = 0
    while n:
        if n & 1:
            indices.append(index)
        n >>= 1
        index += 1
    return indices
