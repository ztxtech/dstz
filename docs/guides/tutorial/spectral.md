# 20　质量向量的两种频谱

两个原子的质量向量有 4 项，三个原子 8 项；Dempster 规则要把两份质量逐对配对，配对数分别是 16 和 64，原子每多一个就乘四。此前的合并结果都从这些配对里读出，要读 $\operatorname{Bel}(A)$ 还得把 A 的子集逐个加起来。

合取在这里不可分解：算 $m_{\cap}(S)$ 必须遍历全部配对，不能只看 $m_1(S)$ 与 $m_2(S)$，同一个交集可以由许多对不同焦元凑出。冲突也一样：空集上的质量可以直接读出，但要数清它由哪几对贡献，就得逐对检查 64 组配对。

换一种表示，最低要求是组合从逐对求交降成逐点运算，各坐标彼此独立相乘；逆变换还必须能从谱唯一恢复质量向量，否则乘出来的结果回不到质量。

本章的答案是：质量向量是两个元素生成的群上的函数，求交是群上的卷积，频率分解把卷积变成逐点相乘，组合于是从遍历配对变成每个频点乘一次。代价同样要算：原子顺序得事先固定，$2^n$ 个频点随原子数翻倍，连续焦元没有有限个二进制下标，频谱要先离散化，代价落在取样上。

以下先用一个例子把问题具体化。给定 $m(A)=0.3$、$m(B)=0.2$、$m(AB)=0.5$，包含 A 的焦元合计有 $0.3+0.5=0.8$ 的质量，为什么 Walsh–Hadamard 变换中 A 对应的系数是负数？

## 20.1　Walsh–Hadamard 变换在数什么 {#walshhadamard}

要让每个集合落到一个下标上，先固定原子顺序 A、B。A 占最低位，B 占下一位。按整数下标 0、1、2、3 依次存空集、A、B、AB。对每个查询集合 $S$，与它重合奇数个原子的焦元取负号，偶数个取正号。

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

查询 A 时，包含 A 的焦元取负号，其余取正号，故 $W(A)=0.2-(0.3+0.5)=-0.6$。查询 AB 时，两个单点的总质量与 AB 的质量相等，故 $W(AB)=0$。这里的系数表示偶数重合组与奇数重合组的质量之差。

符号矩阵 $H$ 对称，每行与自身的内积为 4，不同行的内积为 0，因而 $H^2=4I$。逆变换再做一次相同的加减并除以 4。浮点相消可能留下约 $10^{-17}$ 的尾数，代码在舍入前用绝对误差核对恢复的质量。[Cheng 与 Deng，Walsh–Hadamard 变换](https://doi.org/10.1007/978-3-032-41960-6_30)

[![Even overlap contributes 0.2 and odd overlap contributes −0.8, giving a Walsh coefficient of −0.6.](../../assets/parity.png){ .lesson-figure }](../../assets/parity.png)

## 20.2　傅里叶变换的一个频点能恢复什么 {#fourier}

上一小节的符号表是逐个查询手算的；这里要问，一个频点能定住多少未知量。用 $u,v$ 分别表示 A、B 的角频率，以弧度计。焦元每包含一个原子，就在指数中加上对应的相位角。AB 同时包含两个原子，其相位角为 $u+v$。代入本例的质量得到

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

一个复数只给出实部和虚部两个实数约束。若四格质量都未知，即使给定总质量为 1，通常也无法由一个频点唯一恢复它们。让 $u,v$ 各取 0 或 $\pi$，就得到四个频点。由于 $e^{-i\pi}=-1$，每个取 $\pi$ 的原子在焦元中出现一次就贡献一个负号，因而这四个频点恰好对应上表的四行。

网格第一轴是 A，第二轴是 B。按行展开时，零频点之后先读到 $(0,\pi)$，即 B 的系数，随后才是 A 的系数。转置后展开的顺序才是空集、A、B、AB。`inverse_fourier_transform` 直接接收原网格。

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

谱上逐点相乘的结果未必就是合取，先要确认它逆变换回来对应哪一种组合。对于独立抽取的焦元 $X,Y$，要使交集包含非空集合 $S$，两者都必须包含 $S$。所以未归一化合取的公共函数满足 $Q_{\cap}(S)=Q_1(S)Q_2(S)$。Walsh 谱相乘时，两个符号的乘积为

$$
(-1)^{|S\cap X|+|S\cap Y|}=(-1)^{|S\cap(X\triangle Y)|}.
$$

同时属于 $X$ 和 $Y$ 的原子在指数中贡献 0 或 2，不改变奇偶性。因此乘积谱逆变换得到对称差 $X\triangle Y$ 的质量分配。若两份证据都只支持 A，交集是 A，对称差是空集。

```pycon
>>> certain = [0.0, 1.0, 0.0, 0.0]
>>> w = dstz.walsh_hadamard_transform(certain)
>>> dstz.walsh_hadamard_transform(w*w, inverse=True).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> dstz.combine_vectors(certain, certain).tolist()
[0.0, 1.0, 0.0, 0.0]

```

第一个结果的空集质量为 1，因为两个相同集合的对称差为空。`combine_vectors` 默认计算未归一化合取，第二个结果的质量全部落在 A。若第二份改为只支持 B，对称差和交集各会把质量 1 分给哪个集合？再读[傅里叶变换原文](https://doi.org/10.1016/j.ins.2025.122818)、[频谱源码](../../api/math/matrix/spectral.md)和[更密网格的示例](../matrix.md)。

本章把组合从遍历配对换成了逐点相乘：谱上每个频点各乘一次，就得到两条证据的组合结果，不必再逐个配对。代价是谱只认集合，不认集合内部的样子。$\{A,B\}$ 和 $\{B,A\}$ 是同一个坐标，"先 B 后 A"与"先 A 后 B"两条路径给出同一行质量，冲突和合并都读不出先后。第 21 章把次序写进编码，第 22 章让同一张图结构携带各自的判断，接手的正是这里丢掉的成分。

## 20.4　相关资源 {#resources}

用 [SciPy 的 `hadamard`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.hadamard.html) 生成四阶符号矩阵 `H = hadamard(4)`。把本章质量按空集、A、B、AB 排成向量 `m`，比较 `H @ m` 与手算结果，再用 `H @ (H @ m) / 4` 恢复原向量。

## 20.5　参考文献（References） {#references}

1. Ruolan Cheng, Yong Deng (2026). [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30). *BELIEF 2026*, 291–299.
2. Ruolan Cheng, Yong Deng (2026). [Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818). *Information Sciences*, 728, 122818.

[下一单元　排列编码与排序决策](ranking.md) · [学习路线](index.md)
