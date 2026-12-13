"""随机排列集的邻接编码、子序列限制和左右交。

依据 Cheng 等（2026）《Adjacency matrix encoding for random permutation set》
（DOI 10.1016/j.cja.2026.104569）第 3–5 节。矩阵的行列共用同一有序识别框架。
离散路径用 Python 索引处理，输出数组跟随当前后端。
"""

from __future__ import annotations

from collections.abc import Sequence
from numbers import Real
from typing import Any

from dstz.core.atom import Element
from dstz.element.permutation import left_intersection
from dstz.math.backend import as_array


def _labels(items: Element | Sequence) -> tuple:
    """读取一个有序、无重复的标签序列。

    Usage:
        检查排列中的标签

        将排列焦元交给此函数，读出其原始顺序。框架也按同一规则检查。

    Args:
        items: 可哈希标签的有序序列，或包装该序列的元素。

    Returns:
        tuple: 标签按输入次序组成的元组，允许为空。

    Raises:
        TypeError: 输入无序或标签不可哈希。
        ValueError: 标签重复。

    References:
        Cheng 等（2026），DOI 10.1016/j.cja.2026.104569，第 2.3 节。

    Examples:
        >>> from dstz import Element
        >>> from dstz.element.adjacency import _labels
        >>> _labels(Element(('B', 'A')))
        ('B', 'A')
    """
    values = items.value if isinstance(items, Element) else items
    if not isinstance(values, Sequence):
        raise TypeError('框架和排列必须是有序序列')
    labels = tuple(values)
    if len(set(labels)) != len(labels):
        raise ValueError('框架和排列中均不得出现重复标签')
    return labels


def encode_adjacency(event: Element | Sequence, frame: Sequence) -> Any:
    """将排列编码为存在矩阵与直接后继矩阵之和。空排列对应全零矩阵。

    Usage:
        在固定框架中记录一份局部排名

        各份排名共用同一行列顺序。例中 B 排在 A 前，因此第二行第一列为 1。

    Args:
        event: 无重复的有序标签或排列焦元，可为空。
        frame: 非空、无重复、含全部候选标签的有序框架。

    Returns:
        Any: 当前后端的二值方阵，形状为 `(len(frame), len(frame))`，类型为 float64。

    Raises:
        ValueError: 框架为空、标签重复或排列含框架外的标签。
        TypeError: 序列无序或标签不可哈希。

    References:
        Cheng 等（2026），DOI 10.1016/j.cja.2026.104569，式 (12)–(16)。

    Examples:
        >>> from dstz.element.adjacency import encode_adjacency
        >>> encode_adjacency(('B', 'A'), ('A', 'B')).tolist()
        [[1.0, 0.0], [1.0, 1.0]]
    """
    labels = _labels(frame)
    order = _labels(event)
    indices = {label: i for i, label in enumerate(labels)}
    if not labels or not set(order).issubset(indices):
        raise ValueError('识别框架须非空且覆盖排列中的所有标签')
    rows = [[0] * len(labels) for _ in labels]
    previous = None
    for label in order:
        current = indices[label]
        rows[current][current] = 1
        if previous is not None:
            rows[previous][current] = 1
        previous = current
    return as_array(rows)


def _binary_square(matrix: Any) -> list:
    """在读取路径前检查方阵尺寸和二值约束。

    Usage:
        读取离散矩阵的原始条目

        先检查原始值再提取边，避免将小数取整后误判为合法路径。

    Args:
        matrix: 正阶二值方阵，可传嵌套序列或支持 `tolist()` 的数组。

    Returns:
        list: 按行存放原始条目的列表。

    Raises:
        ValueError: 输入不是正阶二值方阵。

    References:
        Cheng 等（2026），DOI 10.1016/j.cja.2026.104569，定义 3、4。

    Examples:
        >>> from dstz.element.adjacency import _binary_square
        >>> _binary_square(((1, 0), (0, 0)))
        [[1, 0], [0, 0]]
    """
    rows = matrix.tolist() if hasattr(matrix, 'tolist') else matrix
    if not isinstance(rows, (list, tuple)) or not rows:
        raise ValueError('需要正阶方阵')
    for row in rows:
        if not isinstance(row, (list, tuple)) or len(row) != len(rows):
            raise ValueError('矩阵的行数和列数必须相等')
        if any(not isinstance(value, Real) or value not in (0, 1) for value in row):
            raise ValueError('矩阵条目只能为 0 或 1')
    return [list(row) for row in rows]


def decode_adjacency(matrix: Any, frame: Sequence | None = None) -> Element:
    """从唯一的起点沿直接后继解码，同时验证路径覆盖全部活动节点。

    Usage:
        从邻接矩阵还原排名

        按编码时的行列顺序传入标签。若矩阵只有一个活动节点，解码得到单项排列。

    Args:
        matrix: 正阶二值方阵，对角线为存在标记，非对角线为直接后继关系。
        frame: 与矩阵同阶的有序框架，默认用从零开始的行号。

    Returns:
        Element: 以元组保存原始排列，全零矩阵还原为空元组。

    Raises:
        ValueError: 框架重复或尺寸不符、矩阵非二值、存在环、分支、断路或边连接缺席节点。
        TypeError: 框架无序或标签不可哈希。

    References:
        Cheng 等（2026），DOI 10.1016/j.cja.2026.104569，命题 2、3、7 和注 2。

    Examples:
        >>> from dstz.element.adjacency import decode_adjacency
        >>> decode_adjacency([[0, 0], [0, 1]], ('A', 'B')).value
        ('B',)
    """
    rows = _binary_square(matrix)
    labels = range(len(rows)) if frame is None else _labels(frame)
    if len(labels) != len(rows):
        raise ValueError('框架大小与矩阵阶数不符')
    active = {i for i, row in enumerate(rows) if row[i]}
    successor = {}
    incoming = set()
    for i, row in enumerate(rows):
        for j, value in enumerate(row):
            if not value or i == j:
                continue
            if i not in active or j not in active:
                raise ValueError('缺席节点不能连接边')
            if i in successor or j in incoming:
                raise ValueError('每个节点最多有一个前驱和一个后继')
            successor[i] = j
            incoming.add(j)
    if not active:
        return Element(())
    starts = active - incoming
    if len(starts) != 1:
        raise ValueError('非空排列必须恰有一个起点')
    current = starts.pop()
    path = []
    while current is not None:
        path.append(labels[current])
        current = successor.get(current)
    if len(path) != len(active):
        raise ValueError('存在与主路径分离的环')
    return Element(tuple(path))


def is_valid_adjacency(matrix: Any) -> bool:
    """检查矩阵是否恰好编码一个排列事件。

    Usage:
        筛掉无效的排列编码

        例中两项都出现却没有连接，不能确定先后顺序。需要具体原因时直接调用解码函数。

    Args:
        matrix: 待检查的嵌套序列或后端数组。

    Returns:
        bool: 全零方阵或一条覆盖全部活动节点的有向简单路径返回 `True`。

    References:
        Cheng 等（2026），DOI 10.1016/j.cja.2026.104569，命题 3 和注 2。

    Examples:
        >>> from dstz.element.adjacency import is_valid_adjacency
        >>> is_valid_adjacency([[1, 0], [0, 1]])
        False
    """
    try:
        decode_adjacency(matrix)
    except ValueError:
        return False
    return True


def restrict_adjacency(matrix: Any, selector: Any) -> Any:
    """删除未选节点，按原路径重连相邻的保留节点。

    对一条简单路径，式 (22) 中每一条非零路径项恰好对应两个连续保留节点。
    沿路径筛选后重编码即可跨过任意多个被删节点。

    Usage:
        删除排名中间的候选

        选择第一和第三项后，新矩阵在第一行第三列直接连接这两项。

    Args:
        matrix: 形状 `(n, n)` 的合法排列编码。
        selector: 同阶二值对角矩阵，只能选中原排列中存在的节点。

    Returns:
        Any: 当前后端的同阶 float64 子序列编码，允许全零。

    Raises:
        ValueError: 编码无效或选择矩阵违反尺寸、对角或支持集约束。

    References:
        Cheng 等（2026），DOI 10.1016/j.cja.2026.104569，式 (22)、例 2。

    Examples:
        >>> from dstz.element.adjacency import encode_adjacency, restrict_adjacency
        >>> matrix = encode_adjacency('ABC', 'ABC')
        >>> restrict_adjacency(matrix, [[1, 0, 0], [0, 0, 0], [0, 0, 1]]).tolist()[0]
        [1.0, 0.0, 1.0]
    """
    mask = _binary_square(selector)
    frame = range(len(mask))
    order = decode_adjacency(matrix, frame).value
    if any(sum(row) != row[i] for i, row in enumerate(mask)):
        raise ValueError('选择矩阵必须是对角矩阵')
    selected = {i for i, row in enumerate(mask) if row[i]}
    if not selected.issubset(order):
        raise ValueError('只能选取原排列中的节点')
    return encode_adjacency(left_intersection(order, selected), frame)


def adjacency_contains(matrix: Any, candidate: Any, *, ordered: bool = True) -> bool:
    """按子序列或支持集判断前一个编码是否包含后一个编码。

    Usage:
        区分成员相同和次序相同

        例中两个成员都在原排名中，但顺序相反。只检查成员可传 `ordered=False`。

    Args:
        matrix: 作为容器的排列编码，形状 `(n, n)`。
        candidate: 待检查的同框架排列编码。
        ordered: 默认 `True` 检查相对顺序，`False` 只要求支持集包含。

    Returns:
        bool: 满足所选包含关系时为真，空排列被任一合法排列包含。

    Raises:
        ValueError: 任一编码无效或矩阵阶数不同。

    References:
        Cheng 等（2026），DOI 10.1016/j.cja.2026.104569，式 (23)、(24)。

    Examples:
        >>> from dstz.element.adjacency import adjacency_contains, encode_adjacency
        >>> adjacency_contains(encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC'))
        False
    """
    order = decode_adjacency(matrix).value
    part = decode_adjacency(candidate, range(len(matrix))).value
    if ordered:
        return left_intersection(order, part) == part
    return set(part).issubset(order)


def adjacency_intersection(left: Any, right: Any, *, side: str = 'left') -> Any:
    """取共同支持集，按指定侧的路径重连并输出邻接矩阵。

    Usage:
        决定共同候选沿用哪一份排名

        左侧把 A 排在 C 前，右侧顺序相反。按右交得到 C、A。

    Args:
        left: 左排列的 `(n, n)` 邻接编码。
        right: 同框架的右排列编码。
        side: `'left'`（默认）继承左序，`'right'` 继承右序。

    Returns:
        Any: 当前后端的同阶 float64 编码。双方没有共同成员时返回全零矩阵。

    Raises:
        ValueError: 方向无效、矩阵非法或两侧阶数不一致。

    References:
        Cheng 等（2026），DOI 10.1016/j.cja.2026.104569，式 (34)、(35)。

    Examples:
        >>> from dstz.element.adjacency import adjacency_intersection, decode_adjacency, encode_adjacency
        >>> a, b = encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC')
        >>> decode_adjacency(adjacency_intersection(a, b, side='right'), 'ABC').value
        ('C', 'A')
    """
    if side not in ('left', 'right'):
        raise ValueError("side 必须为 'left' 或 'right'")
    first = decode_adjacency(left).value
    frame = range(len(left))
    second = decode_adjacency(right, frame).value
    if side == 'right':
        first, second = second, first
    return encode_adjacency(left_intersection(first, second), frame)
