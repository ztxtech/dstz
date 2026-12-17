# 20　质量向量的两种频谱

!!! abstract "本章要点"
    - **问题**：能否找到一组坐标，使合取或对称差这类合并按坐标独立进行且变换可逆、结果能还原为质量向量。
    - **引导**：哪一组坐标能把未归一化合取的配对化为逐点相乘？把两份谱逐点相乘再反变换，得到的究竟是对称差还是交集？
    - **做法**：合取在公共函数坐标下逐项相乘；对称差用 Walsh–Hadamard 矩阵（也是傅里叶变换在标准频点的特例）。
    - **边界**：两项构造都需要约定原子顺序来排列下标；Walsh 谱乘积（及标准频点上的傅里叶乘积）对应对称差而非交集。

**本章结构**

```mermaid
mindmap
  root((质量向量的两种频谱))
    20.1 Walsh–Hadamard 变换
      原子固定下标
      符号矩阵可逆
    20.2 傅里叶频点
      一个频点两个实约束
      格点对应四行
    20.3 谱乘积
      合取用公共函数
      Walsh 谱乘积给对称差
    边界
      原子换序重排下标
      连续焦元未处理
```

### 前文回顾

第 2 单元把质量换成公共函数 $Q(A)=\sum_{B\supseteq A}m(B)$，即把包含 $A$ 的焦元质量相加；未归一化合取在它上面变成逐项相乘 $Q_{\cap}(S)=Q_1(S)Q_2(S)$。以第 2 单元的算例为例，$Q(\varnothing)=1$、$Q(\{a\})=0.9$、$Q(\{b\})=0.6$、$Q(\{a,b\})=0.5$，两份质量表相同、相互独立的证据把 $Q$ 值逐项相乘再反演，$\{a\}$ 的质量为 $0.9^2-0.5^2=0.56$，空集为 $1-0.9^2-0.6^2+0.5^2=0.08$。第 4 单元的合取按交集逐对配对，按全部 $2^n$ 个子集（含空集与零质量项）计，两原子的 4 项要算 16 对，三原子的 8 项要算 64 对；按非空焦元计则分别为 9 对与 49 对；第 17 单元改用树节点，第 18 单元改用抽样，分别以结构假设和随机误差换取规模。

这些方法都停在按子集组织的坐标上。公共函数的正反变换各需 $O(n2^n)$ 次运算，仍未与另一组可逆坐标并列；给每个焦元指定一个固定下标，用一组正负号系数构成变换，并确认这种坐标下逐项相乘还原的是交集还是对称差，此前没有定义。

### 此前的局限

- **配对成本**：按全部子集（含空集与零质量项）计，两原子 4 项、16 次配对；三原子 8 项、64 次，原子每加一配对数乘四。按非空焦元计则为 9 对与 49 对。
- **子集求和**：读出 $\operatorname{Bel}(A)$ 还要对 $A$ 的子集再求和一次。
- **合取不可分解**：$m_{\cap}(S)$ 由两张表整体决定，不存在只依赖 $m_1(S)$ 与 $m_2(S)$ 的公式。
- **既有绕行**：第 17 单元换树节点、第 18 单元用抽样，代价是结构假设或随机误差。
- **公共函数坐标未与谱对照**：第 2 单元已用公共函数把合取化成逐项相乘，正反变换各需 $O(n2^n)$，未与谱变换并列。

### 本单元的洞察

- **合取按坐标相乘**：未归一化合取下，都支持 $S$ 当且仅当各自都包含 $S$，故 $Q_{\cap}(S)=Q_1(S)Q_2(S)$。
- **合取代价**：$Q$ 与 $m$ 由 zeta/Möbius 相连，需两次正变换、一次反演（各 $O(n2^n)$）与 $2^n$ 次乘法。
- **对称差走群运算**：$(\mathbb{Z}_2)^n$ 上字符为 $(-1)^{|S\cap X|}$，按 $(S,X)$ 排成 Walsh–Hadamard 矩阵，由正交性可逆，对称差卷积在谱上化为逐点相乘。
- **两者操作数不同**：谱乘积还原出 $X\triangle Y$ 而非 $X\cap Y$；都只支持 $A$ 时谱乘积给空集，合取给 $A$（20.3）。

!!! important "核心公式"
    $$W(S)=\sum_X(-1)^{|S\cap X|}m(X),\qquad F(\omega)=\sum_X m(X)e^{-i\sum_{j\in X}\omega_j}$$

    $$Q_{\cap}(S)=Q_1(S)Q_2(S)\qquad(\text{未归一化合取})$$

### 边界与代价

- **原子顺序**：两种变换都需要约定原子顺序来排列输入下标；换序只重排下标与频率轴，计算结果随重排相应置换。
- **规模增长**：原子数每加一，频点由 $2^n$ 增到 $2^{n+1}$，与第 17、18 单元的规模问题同源。
- **频点数量**：一般频点给实部与虚部两个约束；按互相独立的频点计，反演 $2^n$ 个分量至少需 $2^{n-1}$ 个频点（实质量下负频率与正频率共轭，不能重复计数）。这是计数下界，本页逆变换接口要求每轴至少两个等距格点，因此标准网格 $\{0,\pi\}^n$ 用满 $2^n$ 个。
- **本章不处理**：连续焦元的离散化不在此处理；次序与结构不在集合坐标中，留给第 21、22 单元。

!!! warning "容易走偏"
    公共函数逐项相乘才是合取；Walsh 谱乘积（以及傅里叶频谱在标准频点 $\{0,\pi\}^n$ 上的乘积）给出对称差（异或）卷积，一般频点的傅里叶乘积不是异或卷积。都只支持 $A$ 时，Walsh 谱乘积把质量 $1$ 放到空集，合取把质量 $1$ 放到 $A$。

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

符号矩阵 $H$ 对称，每行与自身的内积为 4，不同行的内积为 0，因而 $H^2=4I$。逆变换再做一次相同的加减并除以 4；一般 $n$ 时 $H^2=2^n I$，逆变换除以 $2^n$，傅里叶反演也依赖每轴整周期等距格点的离散正交性。浮点相消可能留下约 $10^{-17}$ 的尾数，代码在舍入前用绝对误差核对恢复的质量。[Cheng 与 Deng，Walsh–Hadamard 变换](https://doi.org/10.1007/978-3-032-41960-6_30)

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

同时属于 $X$ 和 $Y$ 的原子在指数中贡献 0 或 2，不改变奇偶性。因此 Walsh 谱乘积逆变换得到对称差 $X\triangle Y$ 的质量分配。若两份证据都只支持 A，交集是 A，对称差是空集。

```pycon
>>> certain = [0.0, 1.0, 0.0, 0.0]
>>> w = dstz.walsh_hadamard_transform(certain)
>>> dstz.walsh_hadamard_transform(w*w, inverse=True).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> dstz.combine_vectors(certain, certain).tolist()
[0.0, 1.0, 0.0, 0.0]

```

第一个结果的空集质量为 1，因为两个相同集合的对称差为空。`combine_vectors` 默认计算未归一化合取，第二个结果的质量全部落在 A。若第二份改为只支持 B，对称差和交集各会把质量 1 分给哪个集合？再读[傅里叶变换原文](https://doi.org/10.1016/j.ins.2025.122818)、[频谱源码](../../api/math/matrix/spectral.md)和[更密网格的示例](../matrix.md)。

代价是谱只认集合，不认集合内部的样子。排列 $(A,B)$ 与 $(B,A)$ 投影到支持集后都落成集合 $\{A,B\}$ 这一项质量，“先 B 后 A”与“先 A 后 B”两条路径给出同一项质量，冲突和合并都读不出先后。第 21 单元把次序写进编码，第 22 单元让同一张图结构携带各自的判断，接手的正是这里丢掉的成分。

## 20.4　相关资源 {#resources}

用 [SciPy 的 `hadamard`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.hadamard.html) 生成四阶符号矩阵 `H = hadamard(4)`。把本章质量按空集、A、B、AB 排成向量 `m`，比较 `H @ m` 与手算结果，再用 `H @ (H @ m) / 4` 恢复原向量。

## 20.5　参考文献（References） {#references}

1. Ruolan Cheng, Yong Deng (2026). [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30). *BELIEF 2026*, 291–299.
2. Ruolan Cheng, Yong Deng (2026). [Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818). *Information Sciences*, 728, 122818.

[下一单元　排列编码与排序决策](ranking.md) · [学习路线](index.md)
