r"""用两个基矩阵构造幂集上的子集和与超集和变换。

一个原子对应两个子集。按空集、单元素集合的顺序排列质量，`BFRM` 计算子集和，
`QFRM` 计算超集和。

$$
B=\begin{pmatrix}1&0\\1&1\end{pmatrix}
$$

$$
Q=\begin{pmatrix}1&1\\0&1\end{pmatrix}
$$

框架有 $n$ 个原子时，对基矩阵取 $n$ 次 Kronecker 幂。两个变换都可逆。
若只需要变换后的向量，`powerset_transform` 可以省去存储整个矩阵的开销。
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
    r"""计算非空实矩阵的 Kronecker 幂。

    记输入矩阵为 $M$，从一阶单位矩阵 $K_0$ 开始，每次把结果中的每个元素替换成
    该元素与 $M$ 的乘积。

    $$
    K_{j+1}=K_j\otimes M
    $$

    Usage:
        从单个原子的变换扩展到整个框架

        手头有处理一个原子的基矩阵时，把框架中的原子数传给 `n`。示例将 `QFRM`
        扩展到两个原子，得到四行四列，第二行选中第 1 和第 3 号子集。
        只需要标准公共函数矩阵时可直接使用 `get_qfrm`。

    Args:
        matrix (array): 非空二维实数数组，通常为 `BFRM` 或 `QFRM`。
        n (int): Kronecker 幂次，必须为非负整数。

    Returns:
        Any: 当前后端形状为 `(行数 ** n, 列数 ** n)` 的矩阵，零次幂为 `[[1.0]]`。

    Raises:
        ValueError: `n` 为负数时抛出。

    References:
        [NumPy 的 Kronecker 积定义](https://numpy.org/doc/stable/reference/generated/numpy.kron.html)。
        本包调用当前后端的 `kron`。

    Examples:
        >>> from dstz.math.matrix.const import QFRM, matrix_self_kron
        >>> matrix_self_kron(QFRM, 2).shape
        (4, 4)
        >>> matrix_self_kron(QFRM, 2)[1].tolist()
        [0.0, 1.0, 0.0, 1.0]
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
    r"""生成把质量向量转换为公共函数的超集和矩阵。

    行和列按子集的二进制编码升序排列。第 $A$ 行选出包含 $A$ 的所有集合 $C$。

    $$
    (M_Qm)(A)=\sum_{C\supseteq A}m(C)
    $$

    Usage:
        看清合取时哪些质量会加在一起

        从一个原子开始检查矩阵。第一行的两个 1 会累加空集和单元素集合的质量，
        第二行只取单元素集合。要在 `matrix_rule` 中做合取，传入与框架原子数相对应的矩阵。

    Args:
        n (int): 辨识框架的原子个数，须为非负整数。

    Returns:
        Any: 当前后端形状为 `(2 ** n, 2 ** n)` 的矩阵，零阶为 `[[1.0]]`。

    Raises:
        ValueError: `n` 为负数。

    References:
        Smets（2002），[The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X(02)00066-X)。

    Examples:
        >>> from dstz.math.matrix.const import get_qfrm
        >>> get_qfrm(1).tolist()
        [[1.0, 1.0], [0.0, 1.0]]
    """
    return matrix_self_kron(QFRM, n)


def get_bfrm(n) -> Any:
    r"""生成把质量向量转换为含空集质量的子集和矩阵。

    行和列按子集的二进制编码升序排列。第 $A$ 行选出 $A$ 的所有子集 $C$。
    仅在 $m(\emptyset)=0$ 时，结果才与信任函数 `bel` 相同。

    $$
    (M_Bm)(A)=\sum_{C\subseteq A}m(C)
    $$

    Usage:
        检查析取用的子集和是否包含空集

        需要逐项复核析取时，用 `get_bfrm` 生成矩阵。示例中第一行只取空集质量，
        第二行将两个位置相加。若你要的是排除空集的信任函数，请使用 `belief_transform`。

    Args:
        n (int): 辨识框架的原子个数，须为非负整数。

    Returns:
        Any: 当前后端形状为 `(2 ** n, 2 ** n)` 的矩阵，零阶为 `[[1.0]]`。

    Raises:
        ValueError: `n` 为负数。

    References:
        Smets（2002），[The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X(02)00066-X)。

    Examples:
        >>> from dstz.math.matrix.const import get_bfrm
        >>> get_bfrm(1).tolist()
        [[1.0, 0.0], [1.0, 1.0]]
    """
    return matrix_self_kron(BFRM, n)
