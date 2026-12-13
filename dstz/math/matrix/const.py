"""矩阵法的变换矩阵常量。

矩阵法把 mass 函数写成 2^n 维向量，先左乘变换矩阵进入另一个域，在域内逐点运算，
再左乘逆矩阵回到 mass 域。这里给出 n = 1（单个单元素）时的两个基矩阵，高维版本由
`matrix_self_kron` 反复做 Kronecker 积得到：

    BFRM = [[1, 0], [1, 1]]
    QFRM = [[1, 1], [0, 1]]

与 `dstz.math.matrix.dual` 的用法对应，BFRM 用于析取（含空集的子集和，
implicability），QFRM 用于合取（超集和，commonality），`de_*` 在同一个域内
做逐点除法。两个基矩阵的行列式都是 1，故任意次 Kronecker 幂都可逆，这是 `de_*`
规则成立的前提。
"""

from typing import Any

from dstz.math.backend import array_namespace, as_array, constant

BFRM = constant([
    [1, 0],
    [1, 1]])

QFRM = constant([
    [1, 1],
    [0, 1]])


def matrix_self_kron(matrix, n) -> Any:
    """计算矩阵的 n 次 Kronecker 幂。

    从 1x1 单位矩阵出发反复调用当前后端的 `kron`，等价于把 `matrix` 与自己做 n 次
    Kronecker 积；输入为 2x2 时结果形状为 `(2 ** n, 2 ** n)`。n = 0 时按定义返回
    1x1 单位矩阵，保证返回值始终可直接参与矩阵运算。

    Args:
        matrix (array): 参与 Kronecker 积的实矩阵，通常为 `BFRM` 或 `QFRM`。
        n (int): Kronecker 幂次，必须为非负整数。

    Returns:
        Any: 当前后端形状为 `(行数 ** n, 列数 ** n)` 的矩阵，零次幂为 `[[1.0]]`。

    Raises:
        ValueError: `n` 为负数时抛出。

    Example:
        >>> matrix_self_kron(QFRM, 2).shape
        (4, 4)
        >>> matrix_self_kron(QFRM, 0).tolist()
        [[1.0]]
    """
    if n < 0:
        raise ValueError(f"Kronecker 幂次必须为非负整数，实际为 {n}")
    with array_namespace() as arrays:
        factor = as_array(matrix)
        result = arrays.ones_like(factor[:1, :1])
        for _ in range(n):
            result = arrays.kron(result, factor)
        return result


def get_qfrm(n) -> Any:
    """生成帧大小为 n 的公共函数关系矩阵 QFRM。

    返回 `QFRM` 的 n 次 Kronecker 幂，形状为 `(2 ** n, 2 ** n)`。按字典序把
    mass 向量写成 `m`、commonality 向量写成 `q`，则 `q = M_Q · m`，其中
    `M_Q` 即本函数返回值。

    Args:
        n (int): FoD 中单元素的个数。

    Returns:
        Any: 当前后端形状为 `(2 ** n, 2 ** n)` 的矩阵，零阶为 `[[1.0]]`。

    Examples:
        >>> get_qfrm(1).tolist()
        [[1.0, 1.0], [0.0, 1.0]]
    """
    return matrix_self_kron(QFRM, n)


def get_bfrm(n) -> Any:
    """生成框架大小为 n 的子集和矩阵 BFRM。

    返回 `BFRM` 的 n 次 Kronecker 幂，形状为 `(2 ** n, 2 ** n)`。按字典序把
    mass 向量写成 `m`，则 `M_B @ m` 为含空集质量的子集和（implicability）。
    仅 `m(∅) = 0` 时它等于 `bel`。

    Args:
        n (int): FoD 中单元素的个数。

    Returns:
        Any: 当前后端形状为 `(2 ** n, 2 ** n)` 的矩阵，零阶为 `[[1.0]]`。

    Examples:
        >>> get_bfrm(1).tolist()
        [[1.0, 0.0], [1.0, 1.0]]
    """
    return matrix_self_kron(BFRM, n)
