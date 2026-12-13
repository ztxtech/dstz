# Smets 的矩阵法与快速组合

雷达说下雨，地面站说晴。我们在[两份预报的交集表](evidence.md#forecast-conflict)里算出了 0.18 的冲突。只有四格时，逐格填表很方便。假如两份报告各有 1,024 个焦元，要填一百多万格。能不能直接算出结果的每一项？

Smets 的办法是换一个问题。对每个集合 $A$，先问交集是否**包含** $A$，再还原交集**恰好等于** $A$ 的质量。前一个问题可以让两个来源各算各的，最后把同一位置的数相乘。

## 先留下一个可以核对的答案

假设两个来源独立，谈的是同一时间、同一地点的天气。雷达把 0.6 给雨，地面站把 0.3 给晴，其余质量各自留给全集。用 $R$ 表示雨，$D$ 表示晴，$\Omega=\{R,D\}$。在默认的 NumPy 后端按顺序运行各段代码。

```pycon
>>> import numpy as np
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule, disjunctive_rule
>>> from dstz.math.matrix.transforms import mass_vector, powerset_transform, combine_vectors
>>> frame = ["雨", "晴"]
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element(set(frame))
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> left, right = mass_vector(radar, frame), mass_vector(station, frame)
>>> left.tolist(), right.tolist()
([0.0, 0.6, 0.0, 0.4], [0.0, 0.0, 0.3, 0.7])
>>> reference = mass_vector(conjunctive_rule(radar, station), frame)
>>> reference.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

四个位置依次是空集、雨、晴、全集。`conjunctive_rule` 逐对求交，把相同交集的乘积加在一起。只有“雨遇到晴”这一对没有交集，所以第一项是 $0.6\times0.3=0.18$。两份质量向量要沿用同一个 `frame`，否则雨和晴的位置会错开。

## 为什么换成公共函数就能直接乘

[![Multiplying the commonalities row by row and inverting yields masses 0.18, 0.42, 0.12 and 0.28.](../assets/vectors.png){ .lesson-figure }](../assets/vectors.png)

用 $B,C$ 表示两份报告给出的候选集。想让交集包含指定集合 $A$，两边都得包含 $A$。

$$
B\cap C\supseteq A
\quad\Longleftrightarrow\quad
(B\supseteq A)\land(C\supseteq A).
$$

把一份报告中所有包含 $A$ 的焦元质量相加，得到公共函数 $q(A)$。独立性让每对焦元的联合质量等于两项的乘积。于是可以把对所有配对的求和拆开。

$$
\begin{aligned}
q_{\cap}(A)&=\sum_{B\cap C\supseteq A}m_1(B)m_2(C)\\
&=\left(\sum_{B\supseteq A}m_1(B)\right)
  \left(\sum_{C\supseteq A}m_2(C)\right)\\
&=q_1(A)q_2(A).
\end{aligned}
$$

例如，雷达给出的两个焦元都允许下雨，地面站只有全集允许下雨。合取后允许下雨的质量就是 $1\times0.7=0.7$。其中还包括允许两种天气的 0.28。

| 要包含的集合 | 雷达 $q_1$ | 地面站 $q_2$ | 两边都包含 $q_{\cap}$ |
| --- | ---: | ---: | ---: |
| 空集 | 1 | 1 | 1 |
| 雨 | 1 | 0.7 | 0.7 |
| 晴 | 0.4 | 1 | 0.4 |
| 全集 | 0.4 | 0.7 | 0.28 |

## 把这张表写成矩阵

把质量 $m$ 看作列向量。矩阵 $M_q$ 的行表示要问的集合，列表示提供质量的焦元。列集合包含行集合时写 1，其他位置写 0。第二行选中雨和全集，正好算出刚才的“允许下雨”。

$$
q=M_qm,\qquad
M_q=
\begin{pmatrix}
1&1&1&1\\
0&1&0&1\\
0&0&1&1\\
0&0&0&1
\end{pmatrix}.
$$

```pycon
>>> from dstz.math.matrix.const import get_qfrm, get_bfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> Mq = get_qfrm(len(frame))
>>> q1, q2 = Mq @ left, Mq @ right
>>> q1.tolist(), q2.tolist()
([1.0, 1.0, 0.4, 0.4], [1.0, 0.7, 1.0, 0.7])
>>> product = q1 * q2
>>> product.round(4).tolist()
[1.0, 0.7, 0.4, 0.28]
>>> round(float(q1 @ q2), 4)
2.38

```

`Mq @ left` 用矩阵的每一行和质量向量做点积。组合时用 `q1 * q2` 做**逐元素乘法**（Hadamard 积，记作 $\odot$），每个集合保留一个答案。两个一维向量做点积 `q1 @ q2` 会把四项相加，得到的 2.38 已经无法区分雨和晴。

### 从公共函数还原质量

从表底往上算。全集没有更大的超集，质量就是 0.28。只支持雨的质量是 $0.7-0.28=0.42$，只支持晴的是 $0.4-0.28=0.12$。从总量 1 扣掉这三项，空集就剩 0.18。这一步叫 Möbius 反演。

$$
m_{\cap}=M_q^{-1}\big((M_qm_1)\odot(M_qm_2)\big).
$$

代码里直接解方程 $M_qm_{\cap}=q_{\cap}$。`matrix_rule` 把变换、相乘和求解放在一次调用里。

```pycon
>>> raw = np.linalg.solve(Mq, product)
>>> raw.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> via_matrix = matrix_rule(radar, station, Mq, frame)
>>> np.testing.assert_allclose(raw, reference, atol=1e-12)
>>> np.testing.assert_allclose(mass_vector(via_matrix, frame), reference, atol=1e-12)
>>> normalized = raw[1:] / raw[1:].sum()
>>> normalized.round(4).tolist()
[0.5122, 0.1463, 0.3415]
>>> np.testing.assert_allclose(normalized, mass_vector(ds_rule(radar, station), frame)[1:])

```

合取先保留冲突。要按 Dempster 规则归一化，再把非空质量除以非空总量 0.82，并将空集置零。完全冲突时非空总量为零，`ds_rule` 会抛出 `ValueError`。

注意表的第一行。所有集合都包含空集，向量变换的 $q(\varnothing)$ 是**总质量**，即使合取后也等于 1。冲突要读 `raw[0]`。DSTZ 的标量查询 [`q`](../api/math/func.md#dstz.math.func.q) 只累加非空焦元，这个例子里查询空集会得到 0.82。

### Smets 的组合矩阵怎样变成对角矩阵

固定雷达报告，把“与雷达合取”记为矩阵 $S_1$。Smets 把它称作 Dempster 特化矩阵（specialization matrix）。假如地面站把全部质量给第 $j$ 个集合，合取后这份质量去了哪里？第 $j$ 列就给出了答案。式中的 $\operatorname{diag}(q_1)$ 把 $q_1$ 各项放到对角线上，其余位置填零。

$$
S_1=M_q^{-1}\operatorname{diag}(q_1)M_q.
$$

```pycon
>>> S1 = np.linalg.solve(Mq, np.diag(q1) @ Mq)
>>> S1[:, 2].round(4).tolist()
[0.6, 0.0, 0.4, 0.0]
>>> np.testing.assert_allclose(S1 @ right, reference, atol=1e-12)
>>> np.testing.assert_allclose(Mq @ S1, np.diag(q1) @ Mq, atol=1e-12)

```

下标 2 对应晴。雷达只支持雨的 0.6 与晴相交后落到空集，余下 0.4 留在晴。地面站实际给晴 0.3，所以这一列贡献了 $0.3\times0.6=0.18$ 的冲突。

在质量坐标中，一列可以把质量分到多个位置。换到公共函数坐标，$M_q S_1 M_q^{-1}$ 只在对角线上有值。第 $j$ 个分量只乘自己的系数 $q_1[j]$。这就是逐项相乘的矩阵解释。

## 取并集时换哪一个矩阵

析取规则把每对焦元的质量交给并集。要让并集落在 $A$ 内，两边都必须落在 $A$ 内。于是改用子集和 $b$（implicability），把空集质量也算进去。在相同的子集顺序下，子集和矩阵 $M_b$ 恰好是 $M_q$ 的转置。

$$
b(A)=\sum_{B\subseteq A}m(B),\qquad b_{\cup}=b_1\odot b_2.
$$

```pycon
>>> Mb = get_bfrm(len(frame))
>>> np.testing.assert_array_equal(Mb, Mq.T)
>>> b1, b2 = Mb @ left, Mb @ right
>>> b1.tolist(), b2.tolist()
([0.0, 0.6, 0.0, 1.0], [0.0, 0.0, 0.3, 1.0])
>>> union = np.linalg.solve(Mb, b1 * b2)
>>> union.round(4).tolist()
[0.0, 0.0, 0.0, 1.0]
>>> np.testing.assert_allclose(union, mass_vector(disjunctive_rule(radar, station), frame))
>>> np.testing.assert_allclose(union, combine_vectors(left, right, rule="disjunctive"))

```

这次四种配对的并集都是全集。换一份带冲突的输入时，要分清 $b(A)$ 和信任度 $\operatorname{Bel}(A)$，两者相差 $m(\varnothing)$。用 `powerset_transform(..., domain="implicability")` 可以保留这一项。

## 加速省在哪一步

显式矩阵便于核对每一个系数。真正批量计算时，`powerset_transform` 利用矩阵里重复出现的结构，按二进制位做加减。以雷达向量为例，先处理雨这一位，再处理晴这一位。每一轮只把相差这一位的两个位置配成一对。

| 步骤 | 空集 | 雨 | 晴 | 全集 |
| --- | ---: | ---: | ---: | ---: |
| 初始质量 | 0 | 0.6 | 0 | 0.4 |
| 把含雨的分量加给对应的不含雨分量 | 0.6 | 0.6 | 0.4 | 0.4 |
| 把含晴的分量加给对应的不含晴分量 | 1 | 1 | 0.4 | 0.4 |

第二轮结束，四个位置正是 `Mq @ left` 的结果。反演把每对的加法换成减法。要同时处理多份报告，把子集放在最后一维。下面每份报告占一行，所以核对矩阵乘法时要在右侧乘转置 `Mq.T`。

```pycon
>>> reports = np.stack([left, right])
>>> common = powerset_transform(reports, domain="commonality")
>>> np.testing.assert_allclose(common, reports @ Mq.T)
>>> fast = powerset_transform(common[0] * common[1], inverse=True)
>>> np.testing.assert_allclose(fast, reference, atol=1e-12)
>>> combine_vectors(left, right).round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

有 $n$ 个原子时，一次快速变换做 $n$ 轮，每轮更新 $2^{n-1}$ 个位置。两次正变换、一次反变换，外加中间的 $2^n$ 次乘法，合计时间为 $O(n2^n)$，每条向量占 $O(2^n)$ 空间。

以 10 个原子为例，两张完整质量表逐对枚举要检查 $4^{10}=1\,048\,576$ 对。按数学步骤计，三次变换共做 15,360 次加减，两个公共函数之间只需做 1,024 次对应分量的乘法。实际耗时还受后端、数组读写和批量大小影响。例如 NumPy 实现每轮还要乘以符号因子。开头的两份预报各有两个焦元，直接求四次交集就很方便。

### 练习　第三份独立报告到来时

第三个来源把 0.5 给雨、0.5 给全集。先预测冲突。原来的 0.18 仍在空集，原来只支持晴的 0.12 又有一半遇到雨，冲突应当升到 0.24。若只关心最后的结果，可以一直在公共函数空间相乘，最后反演一次。

```pycon
>>> third = np.array([0.0, 0.5, 0.0, 0.5])
>>> all_reports = np.stack([left, right, third])
>>> joint = powerset_transform(all_reports).prod(axis=0)
>>> final = powerset_transform(joint, inverse=True)
>>> final.round(4).tolist()
[0.24, 0.56, 0.06, 0.14]
>>> np.testing.assert_allclose(final, combine_vectors(reference, third), atol=1e-12)

```

这里 `axis=0` 沿来源相乘，保留全部子集。转发同一份预报会重复计算同一来源的支持，使用这种做法前要核对消息的来源。

## 频率取零和 π 时，能读出什么

沿用子集顺序 `∅, A, B, AB`。在原点，所有质量都同号，所以谱值是 1。
把 A 的频率调到 π，包含 A 的两项变号。下面的例子中，包含 A 的质量是
`0.3 + 0.5 = 0.8`，该频点的值就是 `0.2 - 0.8 = -0.6`。

```pycon
>>> import numpy as np
>>> from dstz import fourier_transform, inverse_fourier_transform, walsh_hadamard_transform
>>> m = [0, .3, .2, .5]
>>> corners = np.pi * np.array([[0, 0], [1, 0], [0, 1], [1, 1]])
>>> spectrum = walsh_hadamard_transform(m)
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> np.testing.assert_allclose(fourier_transform(m, corners), spectrum, atol=1e-12)
>>> np.testing.assert_allclose(walsh_hadamard_transform(spectrum, inverse=True), m, atol=1e-12)

```

只要这些顶点就能恢复所有质量。若还想看中间频率的相位，可按原子顺序铺开网格，每轴从 0 开始，等距取满一个周期，省去重复的 2π。`indexing="ij"` 保证第一轴对应 A，第二轴对应 B。

```pycon
>>> axis = np.arange(4) * np.pi / 2
>>> grid = np.stack(np.meshgrid(axis, axis, indexing="ij"), axis=-1)
>>> sampled = fourier_transform(m, grid)
>>> np.testing.assert_allclose(inverse_fourier_transform(sampled, 2), m, atol=1e-12)

```

傅里叶变换在原点的混合偏导乘以 $i^{|S|}$，正好得到包含 $S$ 的焦元质量和 $q(S)$。
因此可用 `powerset_transform(m)` 一次算出所有混合原点矩。两份证据的 Walsh–Hadamard 谱相乘再反演，得到对称差。若两边都只支持 A，异或把质量放在空集，同或放在全集。

```pycon
>>> from dstz import combine_vectors
>>> certain_a = [0, 1, 0, 0]
>>> combine_vectors(certain_a, certain_a, rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors(certain_a, certain_a, rule="xnor").tolist()
[0.0, 0.0, 0.0, 1.0]

```

参见 [Fourier transform of basic probability assignment，式 (22)–(24)、(28)–(37)](https://doi.org/10.1016/j.ins.2025.122818) 和 [Walsh-Hadamard Transform of Basic Probability Assignment，例 2、命题 8](https://doi.org/10.1007/978-3-032-41960-6_30)。

## 选接口与读原文

| 手头的数据 | 从哪里开始 |
| --- | --- |
| 两个焦元很少的字典 | 用[逐对求交](functions/evpiece/dual.md#usage-dstz.evpiece.dual.conjunctive_rule)保留冲突 |
| 想逐行核对矩阵 | 用[构造变换矩阵](functions/math/matrix/const.md)和 [`matrix_rule`](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.matrix_rule) |
| 两批已编码的向量 | 用 [`combine_vectors`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.combine_vectors) 做合取或析取 |
| 多份独立报告，只需最终质量 | 用 [`powerset_transform`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.powerset_transform) 变换后沿来源相乘，再反演一次 |

- P. Smets（2002），[The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X)。[作者公开稿](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18)第 3 节讲快速变换，第 10.1 节的表 11、12 分别给出合取和析取矩阵的对角化。文中的 `QfrM` 和 `BfrM` 对应这里的 $M_q$ 和 $M_b$。
- R. Kennes 与 P. Smets（UAI 1990），[Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122)。对照快速变换与 [`powerset_transform` 的实现](../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform)，观察每轮怎样让子集配对。
