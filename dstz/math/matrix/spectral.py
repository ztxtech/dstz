"""基本概率分配的傅里叶谱和 Walsh–Hadamard 谱，沿用 mass_vector 的子集位序。"""

from typing import Any

from dstz.math.backend import array_namespace, as_array, checked


def fourier_transform(values: Any, omega: Any) -> Any:
    r"""在给定角频率上计算基本概率分配的傅里叶变换。

    $$
    F_m(\omega)=\sum_{A\subseteq\Theta} m(A)
    \exp\left(-i\sum_{j\in A}\omega_j\right).
    $$

    逐位合并不含和含第 $j$ 个原子的两项，每个频点耗时 $O(2^n)$。
    空集质量对每个频点都有相同贡献。

    Usage:
        查看一份证据在多个频点的响应

        按框架顺序给每个原子一个角频率。示例先在原点读出总质量，再把第一个
        频率调到 π，此时包含第一个原子的质量都变号。要为一批质量扫描同一组频点，
        可以给质量数组增加一个长度为一的频点轴。

    Args:
        values: 实数质量向量，形状 `(..., 2**n)`，沿用 `mass_vector` 的顺序。
        omega: 形状 `(..., n)` 的实数角频率，单位为弧度，前导维与质量批次广播。

    Returns:
        Any: 广播后的每个位置对应一个 `complex128` 频谱值。

    Raises:
        ValueError: 缺少末轴，或质量向量长度与频率维数不匹配。

    References:
        Cheng 与 Deng，[Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818)，式 (22)–(23)。

    Examples:
        >>> from math import pi
        >>> from dstz.math.matrix.spectral import fourier_transform
        >>> spectrum = fourier_transform([0, .4, .3, .3], [[0, 0], [pi, 0]])
        >>> spectrum.real.round(6).tolist()
        [1.0, -0.4]
    """
    with array_namespace() as arrays:
        terms = as_array(values)
        angles = as_array(omega, like=terms)
        if not terms.ndim or not angles.ndim or terms.shape[-1] != 1 << angles.shape[-1]:
            raise ValueError("n 个角频率需要长度为 2**n 的质量向量")
        if angles.shape[-1] == 0:
            return terms[..., 0] + 1j * angles.sum(-1)
        phases = arrays.exp(-1j * angles)
        for j in range(angles.shape[-1]):
            terms = terms[..., ::2] + phases[..., j:j + 1] * terms[..., 1::2]
        return terms[..., 0]


def inverse_fourier_transform(samples: Any, n: int) -> Any:
    r"""从一个周期的等距频率网格恢复质量向量。

    式 (24) 的积分对二进制指示向量只涉及各轴的 0 和 1 次谐波。
    每轴取 $k_j\geq 2$ 个等距点 $2\pi t/k_j$，$t=0,\ldots,k_j-1$，
    则离散正交性保证精确恢复。

    Usage:
        从复数采样值还原各个焦元的质量

        按框架次序排列频率轴，每轴从零开始，末端不重复采样 2π。
        示例的四个频点相隔 π/2。若每轴只取零和 π 且已经按子集下标展平，
        可直接对实数谱调用 `walsh_hadamard_transform` 并设置 `inverse=True`。

    Args:
        samples: 形状 `(..., k1, ..., kn)` 的实数或复数频谱，末尾 n 轴按原子顺序排列。
        n: 非负整数，表示原子数。零个原子时每个样本只有空集质量。

    Returns:
        Any: 形状 `(..., 2**n)` 的双精度实数质量向量，保留浮点舍入误差。

    Raises:
        ValueError: 维数无效、频点不足或恢复系数的虚部绝对值超过 `1e-10`。

    References:
        Cheng 与 Deng，[Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818)，
        式 (24)、(35)。本实现用完整周期的等距求和计算积分。

    Examples:
        >>> from dstz.math.matrix.spectral import inverse_fourier_transform
        >>> inverse_fourier_transform([1, .25-.75j, -.5, .25+.75j], 1).tolist()
        [0.25, 0.75]
    """
    with array_namespace() as arrays:
        grid = as_array(samples, complex_values=True)
        if not isinstance(n, int) or isinstance(n, bool) or not 0 <= n <= grid.ndim:
            raise ValueError("原子数应为不超过采样数组维数的非负整数")
        batch = tuple(grid.shape[:grid.ndim - n])
        if n:
            if min(grid.shape[-n:]) < 2:
                raise ValueError("每个频率轴至少需要两个采样点")
            grid = arrays.fft.ifftn(grid, None, tuple(range(-n, 0)))
            grid = grid[(...,) + (slice(2),) * n]
            # 展平时最后一轴变化最快，把第一个原子放到最低位。
            for j in range(n // 2):
                grid = arrays.swapaxes(grid, j - n, -1 - j)
        vector = grid.reshape((*batch, 1 << n))
        return checked(vector.real, arrays.abs(vector.imag) <= 1e-10, "频谱恢复出了复数质量")


def walsh_hadamard_transform(values: Any, *, inverse: bool = False) -> Any:
    r"""计算实数 Walsh–Hadamard 谱，或从全谱恢复质量。

    $$
    \widehat m(B)=\sum_{A\subseteq\Theta}(-1)^{|A\cap B|}m(A).
    $$

    每轮对相差一个二进制位的两项求和与差。每条向量耗时 $O(n2^n)$，
    工作空间为 $O(2^n)$。正变换不缩放，逆变换除以 $2^n$。

    Usage:
        一次计算所有零和 π 组成的频点

        按子集下标放入质量，返回值的同一下标表示哪些原子的频率取 π。
        示例里第一个原子的谱值为负，因为包含它的质量占 0.8。
        反演时要保留负数和第零项。

    Args:
        values: 形状 `(..., 2**n)` 的实数质量或谱向量，第一个原子对应最低位。
        inverse: 默认 `False` 返回频谱，`True` 从频谱还原质量。

    Returns:
        Any: 与输入形状相同的双精度实数数组，保留批次和求导关系。

    Raises:
        ValueError: 缺少子集轴或其长度不是二的幂。

    References:
        Cheng 与 Deng，[Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30)，
        式 (9)–(14) 和例 2。

    Examples:
        >>> from dstz.math.matrix.spectral import walsh_hadamard_transform
        >>> spectrum = walsh_hadamard_transform([0, .3, .2, .5])
        >>> spectrum.round(6).tolist()
        [1.0, -0.6, -0.4, 0.0]
        >>> walsh_hadamard_transform(spectrum, inverse=True).round(6).tolist()
        [0.0, 0.3, 0.2, 0.5]
    """
    with array_namespace() as arrays:
        result = as_array(values)
        shape = tuple(result.shape)
        if not shape or not shape[-1] or shape[-1] & (shape[-1] - 1):
            raise ValueError("最后一维的长度必须是二的幂")
        width = 1
        while width < shape[-1]:
            pairs = result.reshape((*shape[:-1], shape[-1] // (2 * width), 2, width))
            lower, upper = pairs[..., 0, :], pairs[..., 1, :]
            result = arrays.stack((lower + upper, lower - upper), -2).reshape(shape)
            width *= 2
        return result / shape[-1] if inverse else result
