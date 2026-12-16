---
title: Deng 熵的公式与 Python 计算 · 证据理论中的不确定性
description: 用同一组焦元计算 Shannon 熵、加权 Hartley 非特异性和 Deng 熵，比较三种度量怎样看待候选集合的大小，推导最大熵分布。
image: assets/entropy.png
---

# 12　不确定性与信息量

!!! abstract "本章要点"
    - **问题**：一份质量函数有多不确定，要一个数同时覆盖焦元标签的分散与焦元内部的候选数。
    - **引导**：焦元标签的分散、焦元内部的候选数，各能写成哪个量？要让一项只数标签分散、一项只数内部规模，对数里面该放什么？内部状态数什么时候按子集数算，什么时候按排列数算？
    - **做法**：$H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$，把两项加在同一式子，$g(A)$ 由使用者指定。
    - **边界**：焦元非空、质量归一化、按正质量焦元求和、对数以 2 为底；上限还依赖焦元族。

**本章结构**

```mermaid
mindmap
  root((不确定性与信息量))
    12.1 两个随机问题
      标签分散 H
      内部规模 N
    12.2 内部状态数
      非空子集计数
      有序事件用排列
    12.3-12.4 最大熵与上限
      质量正比状态数
      上限随焦元族变
    12.5 方差与温度
      信息量方差
      温度变换
    边界与代价
      计数口径须统一
```

### 前文回顾

前十一单元把一份证据写成质量函数 $m$：质量分给若干候选集合（焦元），各焦元的质量之和为 1。查询事件 $A$ 时，把完全落在 $A$ 内的焦元质量相加得到下界 $\operatorname{Bel}(A)$，把与 $A$ 相交的焦元质量相加得到上界 $\operatorname{Pl}(A)$（第 1 单元）；雷达给雨 0.6、全集 0.4，读出下雨的下界 0.6、上界 1，地面站给晴 0.3、全集 0.7。第 4 单元把两份报告的焦元逐对相乘、按交集汇总，交集为空的质量记 $K=0.6\times0.3=0.18$，非空项各除以 $1-K=0.82$；第 7 至第 11 单元再由似然、规则、关系表、近邻与网络输出造出这样的表。

这些读数都只对一个事件或一对输入结算：界按事件扫描子集表，冲突质量只量配对后交集为空的部分，都不是整份证据有多不确定的一个数。质量散在多个焦元时更难猜中哪个焦元，质量集中在一个大焦元时更难猜中其中的哪个候选；这两种不确定此前没有各自的定义，也没有写进同一个式子的办法，焦元内部该按几个状态计数同样没有定义。

### 此前的局限

- **逐事件读数**：雷达把 0.6 给雨、0.4 给全集，按第 1 单元的 Bel/Pl 只读出下雨的下界 0.6、上界 1，每读一个事件都要扫一遍子集表；第 4 单元与地面站合并后空集质量 0.18。这些都不是整份证据的不确定性的读数。
- **两项反向**：全部质量给 $\{甲,乙\}$ 时标签分散为 0、内部规模为 1，拆成 $\{甲\}$、$\{乙\}$ 各 0.5 时两项是 1 与 0（12.1）；两项名次相反，并排读也给不出一个数。
- **抽样不同**：标签分散抽焦元标签，内部规模抽到焦元后再看其中还有几个候选；两个实验的抽样对象不同，靠其中一个的更细估计补不出另一个，12.1 的算例中两个度量名次相反。
- **内部无计数**：前文只把焦元当作成员的集合，大小为 $k$ 的焦元内部有多少个可区分状态没有定义；12.2 把按子集计数（$2^k-1$）或按排列计数写进 $g(A)$，两种口径给出不同的数。

### 本单元的洞察

- **内部状态数**：大小为 $k$ 的集合有 $2^k-1$ 个非空子集，把这个数写作 $g(A)$ 作为内部状态数写进 $H_g$ 的对数项，第二项的量级由各焦元的 $g(A)$ 决定。
- **两项共存**：$H(m)$ 数焦元标签怎样分布，内部对数项 $\sum_A m(A)\log_2 g(A)$ 数每个焦元内部有多少个可区分状态；写进 $H_g$ 后两项在同一式子里相加，不必另挑并合函数。$N(m)$ 只是取 $g(A)=|A|$ 时的内部项，不等同于 Deng 熵的内部项。
- **Deng 熵**：取 $g(A)=2^{|A|}-1$；全部质量给 $\{甲,乙\}$ 时为 $\log_2 3\approx1.585$ bit，分成两个单点时 $H=1$、$N=0$，两项名次相反。
- **有序事件**：改用长度为 $k$ 的有序事件所含的全部非空部分排列数 $\sum_{j=1}^k k!/(k-j)!$；甲、乙、甲乙、乙甲共 4 个内部状态，同一对原子给出 2 bit。
- **最优分布**：记允许焦元族上 $Z=\sum_A g(A)$、$p_g(A)=g(A)/Z$，$H_g$ 等于 $\log_2 Z$ 减去 $m$ 与 $p_g$ 的 KL 散度，故最大值是 $\log_2 Z$。

!!! important "核心公式"
    $$H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$$

    Deng 熵取 $g(A)=2^{|A|}-1$；RPS 熵取非空部分排列数。

### 边界与代价

- **约定**：只对正质量焦元求和；Shannon 熵、非特异性与排列集熵自动跳过零质量项，`deng_entropy` 与 `information_var` 要求输入前先移除零质量占位项，否则抛出 `ValueError`；对数以 2 为底、单位为 bit；$g(A)$ 由使用者给定。
- **口径**：同一个二元焦元在质量全部集中时按集合计数为 1.585 bit，按排列计数为 2 bit；两份证据只有在同一口径下才能比较。
- **上限依赖焦元族**：三个原子的集合侧合计 19 个内部状态、排列侧 117 个，上限 4.2479 bit 与 6.8704 bit；只用单个三元集合取 $\log_2 7$，比集合侧上限 $\log_2 19$ 少 1.4406 bit，实际只出现部分焦元时按允许的焦元重算 $Z$。
- **三种度量各有侧重**：它们不是同一个量的三种近似；12.1 的算例里标签分散与内部规模的名次相反，有序事件改用排列计数后同一个二元焦元的熵从 1.585 bit 变为 2 bit（12.2），排列之间的合并与图焦元留给下一单元。

!!! warning "容易走偏"
    取子集数或排列数会改变熵：同一个二元焦元在质量全部集中时按集合计数为 1.585 bit、按排列计数为 2 bit；比较前先统一计数口径。
## 12.1　两个不同的随机问题 {#_1}

两个度量各对应一个随机实验，这一节先把它们分开：一个抽焦元标签，另一个抽到焦元后看它内部还剩几个候选。假设焦元非空，质量归一化。对数以 2 为底，单位为 bit。只对正质量焦元求和。把焦元标签本身看成一次抽样的结果，Shannon 熵度量标签的分散程度。

$$
H(m)=-\sum_A m(A)\log_2 m(A).
$$

加权 Hartley 非特异性则计算得到一个焦元后，区分其中候选所需的对数规模。

$$
N(m)=\sum_A m(A)\log_2 |A|.
$$

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.stat.moment import shannon_entropy, nonspecificity, deng_entropy, rps_entropy
>>> pair = Evidence({Element({"甲", "乙"}): 1.0})
>>> split = Evidence({Element({"甲"}): 0.5, Element({"乙"}): 0.5})
>>> for item in (pair, split):
...     print([round(float(f(item)), 3) for f in (shannon_entropy, nonspecificity, deng_entropy)])
[0.0, 1.0, 1.585]
[1.0, 0.0, 1.0]

```

第一行只有一个焦元，故 $H=0$。这个焦元含两个原子，故 $N=\log_2 2=1$。第二行的两个焦元等概率出现，故 $H=1$。每个焦元都只含一个原子，故 $N=0$。第三列是下一节的 Deng 熵。[Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) · [Dubois 与 Prade 1987](https://doi.org/10.1016/0165-0114%2887%2990088-1)

[![Shannon entropy and nonspecificity rank the pair and the two singletons in opposite orders.](../../assets/entropy.png){ .lesson-figure }](../../assets/entropy.png)

## 12.2　把内部结构放进公式 {#_2}

两项分开时，评价一份证据还得自己挑一个实验；写进同一个式子，就要先交代内部状态数从哪里来。一个大小为 $k$ 的集合有 $2^k-1$ 个非空子集。Deng 熵把这个数放入信息量定义。以 $g(A)$ 表示选定的内部状态数，把下面这个式子展开，就能看到刚才的 Shannon 项和内部状态数的对数按质量加权：此时内部项 $\sum_A m(A)\log_2 g(A)$ 在 $g(A)=|A|$ 时等于 $N(m)$；Deng 熵取 $g(A)=2^{|A|}-1$，其内部项与 $N(m)$ 不同。

$$
H_g(m)=-\sum_A m(A)\log_2\frac{m(A)}{g(A)}
=H(m)+\sum_A m(A)\log_2 g(A).
$$

取 $g(A)=2^{|A|}-1$，二元集合的三个非空子集分别是甲、乙两个单点和集合本身。全部质量集中在该集合时，Deng 熵为 $\log_2 3\approx1.585$ bit。对无重复原子的有序事件，若计入所有非空部分排列，长度为 $k$ 的事件给出 $\sum_{j=1}^k k!/(k-j)!$ 个状态。甲、乙、甲乙、乙甲共四个，因而是 2 bit。这个选择体现度量怎样看待焦元内部的结构。[Deng 2016](https://doi.org/10.1016/j.chaos.2016.07.014) · [Chen 与 Deng 的排列集熵](https://doi.org/10.1080/03610926.2023.2173975)

```pycon
>>> ordered = Evidence({Element(("甲", "乙")): 1.0})
>>> round(rps_entropy(ordered), 3)
2.0
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution, max_rps_entropy_distribution
>>> unordered_max = max_deng_entropy_distribution(2)
>>> ordered_max = max_rps_entropy_distribution(2)
>>> sorted(round(v, 3) for v in unordered_max.values())
[0.2, 0.2, 0.6]
>>> sorted(round(v, 3) for v in ordered_max.values())
[0.1, 0.1, 0.4, 0.4]

```

## 12.3　最大熵时，焦元质量如何随内部状态数变化 {#_3}

比较两份证据之外，本章还欠一个优化问题：焦元族确定后，哪种质量分布最不确定。固定允许出现的有限焦元族和正数 $g(A)$。记 $Z=\sum_A g(A)$，令 $p_g(A)=g(A)/Z$。将 $g(A)=Zp_g(A)$ 代回，得到

$$
H_g(m)=\log_2 Z-D_{\mathrm{KL}}(m\Vert p_g).
$$

其中

$$
D_{\mathrm{KL}}(m\Vert p_g)=\sum_{A:\,m(A)>0}m(A)\log_2\frac{m(A)}{p_g(A)}.
$$

这里的 KL 散度以 2 为底，非负，且仅在两分布相同时为零。因此最大值是 $\log_2 Z$，最优质量正比于状态数。两个原子时，三个非空集合焦元的 $g$ 依次为 $1$、$1$、$3$，$Z=5$；排列的权重为 $1$、$1$、$4$、$4$，$Z=10$。因此集合分布的归一化分母为 5，排列分布的分母为 10。[最大排列集熵](https://arxiv.org/abs/2203.11941) · [Zhan 等关于广义信息熵和信息维数的研究](https://doi.org/10.1016/j.chaos.2024.114976)

## 12.4　一个焦元的熵和整个框架的上限 {#maximum}

上一节的最优分布默认焦元族已定；放开焦元族，上限就成了框架规模的函数。三个原子组成一个焦元，质量为 1。这个焦元有 7 个非空子集，Deng 熵为 $\log_2 7$。如果允许把质量分给框架里的任意非空子集，上限还能提高多少？

| 焦元大小 | 集合个数 × 每个集合的状态数 | 排列个数 × 每个排列的状态数 |
| --- | ---: | ---: |
| 1 | 3 × 1 | 3 × 1 |
| 2 | 3 × 3 | 6 × 4 |
| 3 | 1 × 7 | 6 × 15 |
| 合计 | 19 | 117 |

集合一列还可以换个方法数。选定焦元 $S$，再从里面选一个非空的 $T$。每个原子有三种去处，在 $S$ 外、在 $S$ 内且在 $T$ 外、在 $T$ 内。扣掉 $T$ 为空的情况，得到 $3^n-2^n$。把在 $S$ 外记为 $-1$（假）、在 $S$ 内且在 $T$ 外记为 $1$（真）、在 $T$ 内记为 $0$（半真），就能看出为什么[最大 Deng 熵的三值编码](../structure.md)每行至少有一个 0。这个限制来自此处的计数问题，记录日常观测时仍可保留全真或全假的判断。

比较三种核对方式。先给表里的合计取对数，再只传原子数求上限，最后生成达到上限的分布，逐项算熵。

```pycon
>>> import math
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> [round(math.log2(count), 4) for count in (19, 117)]
[4.2479, 6.8704]
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(deng_entropy(max_deng_entropy_distribution(3)), max_deng_entropy(3))
True
>>> math.isclose(rps_entropy(max_rps_entropy_distribution(3)), max_rps_entropy(3))
True
>>> round(max_deng_entropy(3) - math.log2(7), 4)
1.4406

```

只用一个三元集合会比集合侧上限少约 1.44 bit。对照 [max_deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy) 和 [max_rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy)，看哪一个用幂的差，哪一个按长度递推。若实际只能出现表中一部分焦元，就要用允许的那些焦元重新计算 $Z$。

## 12.5　信息量方差和温度变换 {#temperature}

Deng 熵是以质量为权的各焦元信息量平均值，同样的均值可以来自很不同的逐项取值。A 与 AB 各有一半质量。按非空子集数平摊，A 的单位质量是 $1/2$，AB 的是 $1/6$。把两者各取负对数，信息量相差 $\log_2 3$ 比特。等权时，信息量方差正好是这个差的平方除以四。

```pycon
>>> from dstz.math.stat.moment import information_var
>>> from dstz.evpiece import temperature_transformation
>>> single, pair = Element({'A'}), Element({'A', 'B'})
>>> source = Evidence({single: 0.5, pair: 0.5})
>>> round(information_var(source), 4)
0.628
>>> for exponent in (0, 1, 2):
...     changed = temperature_transformation(source, exponent)
...     print(exponent, round(changed[single], 3), round(information_var(changed), 4))
0 0.25 0.0
1 0.5 0.628
2 0.75 1.8841

```

`temperature_transformation` 先对每个内部状态的质量取 $t$ 次幂，再乘以状态数并归一化。因此本例中

$$
m_t(\{A\})=\frac{(1/2)^t}{(1/2)^t+3(1/6)^t}=\frac{3^t}{3^t+3}.
$$

当 $t=2$ 时，两个焦元的质量分别为 0.75 和 0.25，单位质量之比为 $0.75/(0.25/3)=9$。信息量方差为 $0.75\times0.25\times(\log_2 9)^2\approx1.8841$。$t=0$ 时，四个内部选择等权，信息量方差降到零。若想恢复前面整个二元框架的最大熵分布，还需加入单点焦元 $\{B\}$。试着把它以正质量加入输入再取零次幂。[温度变换论文](https://doi.org/10.1016/j.physa.2026.131662) · [信息量方差源码](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

## 12.6　练习　先求最大熵再忘掉次序，会得到什么 {#forget-order}

内部状态怎样计数决定 $g(A)$，也决定上面算出的上限；把有序分布投影回集合，正好检查两种计数会不会给出同一个数。回到两个原子。把前面 `ordered_max` 中的每个排列转成集合。两个次序转成同一个集合时，先把它们的质量相加，再计算 Deng 熵。你预计结果会等于 `unordered_max` 的熵吗？

```pycon
>>> projected = Evidence()
>>> for order, weight in ordered_max.items():
...     key = Element(set(order.value))
...     projected[key] = projected.get(key, 0.0) + weight
>>> sorted(round(weight, 3) for weight in projected.values())
[0.1, 0.1, 0.8]
>>> round(deng_entropy(projected), 4), round(deng_entropy(unordered_max), 4)
(2.1899, 2.3219)

```

**解答。** 两个次序各有四种内部状态，合并后双元素集合占了 $8/10$。直接按集合计数时，它只占 $3/5$。相差的 0.1320 bit 正是投影分布相对集合最优分布的 KL 散度。要把这套思路推到图，需要先规定顶点标签是否区分、边是否有方向、同构图是否合并。不同规定会改变 $g(A)$。

从[信息量用法](../functions/math/stat/moment.md)到 [deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy) 与 [rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy)，比较内部状态计数。再读 [max_entropy_distribution](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution)，找出事件生成器怎样决定权重。

Shannon 熵、非特异性、Deng 熵与 RPS 熵在这里能比较，不能互相替代。留下的问题在焦元本身：集合口径的计数仍把焦元当集合，成员没有次序，也没有连接关系；排列计数只用于内部状态与熵，排列之间的合并以及图焦元留到下一单元。

## 12.7　相关资源 {#resources}

- **公开课**　[MIT 6.441 信息论讲义](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/pages/lecture-notes/)第 1 章从熵讲到散度。读完第 2.1 节的不等式，再回看最大熵推导，找出等号成立的条件。
- **免费读本**　MacKay 的 [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html) 第 2 章从概率讲起。把开头的两份证据分别当成两种信源，想一想各要用多少比特才能记录一次抽样得到的焦元标签。
- **教材**　读 [Cover 与 Thomas 的信息论教材](https://doi.org/10.1002/047174882X.ch2)第 2 章《熵、相对熵与互信息》。先按质量抽一个焦元，再从它的内部状态中等概率抽一个。用熵的链式法则推一遍，看看两次抽样分别对应 $H_g$ 中的哪一项。
- **Python 复算**　用 [SciPy 的 `entropy`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.entropy.html) 检查最后一道题。按甲、乙、甲乙的顺序排列两个分布，先传投影分布，再传最大熵分布。指定 `base=2`，结果的单位就是 bit。

```python
from scipy.stats import entropy

print(entropy([0.5, 0.5], base=2))  # 1.0
print(round(entropy([0.1, 0.1, 0.8], [0.2, 0.2, 0.6], base=2), 4))  # 0.132
```

## 12.8　参考文献（References） {#references}

1. C. E. Shannon (1948). [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal*, 27(3), 379–423.
2. Didier Dubois, Henri Prade (1987). [Properties of measures of information in evidence and possibility theories](https://doi.org/10.1016/0165-0114%2887%2990088-1). *Fuzzy Sets and Systems*, 24(2), 161–182.
3. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
4. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
5. Jixiang Deng, Yong Deng (2022). [Maximum entropy of random permutation set](https://doi.org/10.1007/s00500-022-07351-x). *Soft Computing*, 26(21), 11265–11275. [arXiv:2203.11941v1](https://arxiv.org/abs/2203.11941v1).
6. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
7. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
8. Xingyuan Chen, Tianxiang Zhan, Yong Deng (2026). [Temperature-controlled power normalization of belief function](https://doi.org/10.1016/j.physa.2026.131662). *Physica A: Statistical Mechanics and its Applications*, 696, 131662.
9. David J. C. MacKay (2003). [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html). *Cambridge University Press*, 22–40.
10. Thomas M. Cover, Joy A. Thomas (2005). [Entropy, Relative Entropy, and Mutual Information](https://doi.org/10.1002/047174882X.ch2). *Wiley*, 13–55.

[下一单元　从集合到排列与图集](graphset.md) · [学习路线](index.md)
