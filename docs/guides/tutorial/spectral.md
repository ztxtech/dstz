# 20　质量向量的两种频谱

给定 $m(A)=0.3$、$m(B)=0.2$、$m(AB)=0.5$。A 出现在八成的质量里，为什么变换后对应的一项是负数？

## 20.1　Walsh–Hadamard 变换在数什么 {#walshhadamard}

固定原子顺序 A、B。A 占最低位，B 占下一位。按整数下标 0、1、2、3 依次存空集、A、B、AB。对每个查询集合 $S$，与它重合奇数个原子的焦元取负号，偶数个取正号。

$$
W(S)=\sum_X(-1)^{|S\cap X|}m(X).
$$

| 查询 | 空集 | A | B | AB | 加权和 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 空集 | +1 | +1 | +1 | +1 | 1 |
| A | +1 | −1 | +1 | −1 | −0.6 |
| B | +1 | +1 | −1 | −1 | −0.4 |
| AB | +1 | −1 | −1 | +1 | 0 |

```pycon
>>> import numpy as np
>>> import dstz
>>> m = [0.0, 0.3, 0.2, 0.5]
>>> spectrum = dstz.walsh_hadamard_transform(m)
>>> np.round(spectrum.tolist(), 4).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> recovered = dstz.walsh_hadamard_transform(spectrum, inverse=True)
>>> np.testing.assert_allclose(recovered.tolist(), m, rtol=0, atol=1e-12)
>>> np.round(recovered.tolist(), 4).tolist()
[0.0, 0.3, 0.2, 0.5]

```

A 这一行算的是 $0.2-0.8$。最后一行的 0 表示奇、偶两组质量各占一半，此时 AB 本身仍有 0.5。上表的符号矩阵自乘得到四倍单位阵，所以逆变换再做一次加减并除以 4。浮点相消会留下约 $10^{-17}$ 的尾数，核对原向量时用绝对误差；舍入只用于显示。[Cheng 与 Deng，Walsh–Hadamard 变换](https://doi.org/10.1007/978-3-032-41960-6_30)

[![Even overlap contributes 0.2 and odd overlap contributes −0.8, giving a Walsh coefficient of −0.6.](../../assets/parity.png){ .lesson-figure }](../../assets/parity.png)

## 20.2　傅里叶变换的一个频点能恢复什么 {#fourier}

给 A、B 各一个角频率，单位为弧度。每个焦元按它包含的原子累加相位。以本例为例，

$$
F(u,v)=0.3e^{-iu}+0.2e^{-iv}+0.5e^{-i(u+v)}.
$$

```pycon
>>> value = dstz.fourier_transform(m, [0.5, 1.0])
>>> print(f'{complex(value.item()):.4f}')
0.4067-0.8109j
>>> expected = 0.3*np.exp(-0.5j) + 0.2*np.exp(-1j) + 0.5*np.exp(-1.5j)
>>> np.testing.assert_allclose(value.item(), expected, atol=1e-12)

```

这个复数是一次加权和。要恢复四格质量，让两个频率都在 0 和 $\pi$ 中取值。此时相位因子只剩正负号，恰好得到前面的四行。注意两个数组的排列方式。网格第一轴是 A，第二轴是 B，直接按行读会先看到 B 的频点。

```pycon
>>> grid = [[[0, 0], [0, np.pi]], [[np.pi, 0], [np.pi, np.pi]]]
>>> samples = dstz.fourier_transform(m, grid)
>>> samples.real.round(4).tolist()
[[1.0, -0.4], [-0.6, 0.0]]
>>> np.testing.assert_allclose(samples.T.reshape(-1), spectrum, atol=1e-12)
>>> back = dstz.inverse_fourier_transform(samples, 2)
>>> np.testing.assert_allclose(back, m, rtol=0, atol=1e-12)

```

## 20.3　谱相乘后，算到的是哪一种组合 {#_1}

若两份证据都只支持 A，交集是 A，对称差却是空集。用这一对输入就能辨别乘的是公共函数还是 Walsh 谱。

```pycon
>>> certain = [0.0, 1.0, 0.0, 0.0]
>>> w = dstz.walsh_hadamard_transform(certain)
>>> dstz.walsh_hadamard_transform(w*w, inverse=True).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> dstz.combine_vectors(certain, certain).tolist()
[0.0, 1.0, 0.0, 0.0]

```

两次负号相乘变正，所以同一个原子出现两次就抵消了。试着把第二份改成只支持 B，预测哪一个坐标会得到 1。再读[傅里叶变换原文](https://doi.org/10.1016/j.ins.2025.122818)、[频谱源码](../../api/math/matrix/spectral.md)和[更密网格的示例](../matrix.md)。

## 20.4　相关资源 {#resources}

用 [SciPy 的 `hadamard`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.hadamard.html) 生成四阶符号矩阵 `H = hadamard(4)`。把本章质量按空集、A、B、AB 排成向量 `m`，比较 `H @ m` 与手算结果，再用 `H @ (H @ m) / 4` 恢复原向量。

## 20.5　参考文献（References） {#references}

1. Ruolan Cheng, Yong Deng (2026). [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30). *BELIEF 2026*, 291–299.
2. Ruolan Cheng, Yong Deng (2026). [Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818). *Information Sciences*, 728, 122818.

[下一单元　排列编码与排序决策](ranking.md) · [学习路线](index.md)
