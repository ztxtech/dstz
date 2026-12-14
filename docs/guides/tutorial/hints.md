# 16　提示模型、认知逻辑与审计

扫描器显示“北区”。北区有 A、B 两站，南区只有 C。把这三个字当成站点证据，整份质量就落在 $\{A,B\}$ 上：$\operatorname{Bel}(\text{北区})=1$，$\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$。前十四章一直这样读观测：标签指向哪个集合，质量就记在哪个集合。

读数由仪器给出，仪器会坏。设备停滞时屏幕保留上一次的读数，假定它对本次站点没有约束，三个站都可能；设备正常时才只剩 A、B。同一串字符对应两套相容关系，当成站点证据就等于先认定设备正常：读到“北区”时正常与停滞的概率为 0.8 和 0.2，抹掉后者，$\operatorname{Bel}(\text{北区})$ 就从 0.8 抬到 1。另一处混同在 $\operatorname{Bel}$：$\{A,B\}$ 上有 0.8 的质量，不等于 A、B 各分 0.4，“知道 A 或 B”与“知道是哪一个”是两个命题。

要保住那 0.2 的去处，新表示得让两套相容关系并存且各带概率，把同一答案集合上的状态概率相加得到质量，还要读出“知道 A 或 B”与“知道其中一个”的差别。

提示模型用（假设，概率，相容答案集）三元组登记证据，于是 $\operatorname{Bel}(\text{北区})=0.8$ 而 $\operatorname{Bel}(A)=0$，负担挪到了登记环节：要有设备状态的先验，还要两种状态下读到“北区”的概率。出厂故障率单独不够用，0.8 是读数出现之后的条件概率。

本章先由状态算出质量，再用认知逻辑读它，最后算出两份凭证合并后的审计风险；焦元随状态与答案集合的组合迅速增多，压缩留给下一章。

## 16.1　从设备状态推导站点集合的质量 {#_1}

两种设备状态各给出一个答案集合，接下来要决定每套相容关系占多少质量、质量最终记在哪个集合上。Kohlas 与 Monney 的提示模型用一组带概率的假设和相容关系来描述证据。这里正常时只剩 A、B，停滞时三个站都可能。把同一答案集合对应的状态概率相加，就得到基本信念分配。[选集第 26 章](https://doi.org/10.1007/978-3-540-44792-4_26)

[![A working scanner permits A or B. A stuck scanner also permits C.](../../assets/scanner.png){ .lesson-figure }](../../assets/scanner.png)

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> states = [('正常', 0.8, set('AB')), ('停滞', 0.2, set('ABC'))]
>>> report = Evidence()
>>> for name, probability, answers in states:
...     key = Element(answers)
...     report[key] = report.get(key, 0.0) + probability
>>> north, a, b = (Element(set(s)) for s in ('AB', 'A', 'B'))
>>> bel(north, report), pl(north, report), bel(a, report), bel(b, report)
(0.8, 1.0, 0, 0)

```

## 16.2　知道 A 或 B，能推出知道其中一个吗 {#knowledge}

$\{A,B\}$ 上那 0.8 的质量还不能说明 A 或 B 是否被确定，得把质量换回状态才看得出来。记状态 $s$ 允许的答案集合为 $\Gamma(s)$。在这个有限模型中，$K(E)=\{s:\Gamma(s)\subseteq E\}$ 表示能够确定事件 $E$ 成立的所有状态，因而 $\operatorname{Bel}(E)=P(K(E))$。正常时，$\{A,B\}$ 整体落在北区，却既不包含于单点集 $\{A\}$，也不包含于 $\{B\}$。停滞时还允许 C，所以两种状态都无法确定具体站点。[选集第 17 章](https://doi.org/10.1007/978-3-540-44792-4_17)

```pycon
>>> known = {s for s, p, choices in states if choices <= set('AB')}
>>> specific = {s for s, p, choices in states if choices <= {'A'} or choices <= {'B'}}
>>> sorted(known), sorted(specific)
(['正常'], [])
>>> sum(p for s, p, choices in states if s in known)
0.8

```

因此，能够确定“在北区”的状态概率为 0.8，能够确定“在 A”或确定“在 B”的状态概率都为 0。若登记时仅将“北区”这一项强制细分到单个站点，例如将北区的 0.8 全部分给 A，保留全集的 0.2，重新计算得到的 `bel(a, report)` 就会从 0 升至 0.8。这一增量完全来自登记时的额外假设。[选集第 6 章](https://doi.org/10.1007/978-3-540-44792-4_6) · [第 13 章](https://doi.org/10.1007/978-3-540-44792-4_13)

## 16.3　两份凭证的审计风险 {#audit}

$\operatorname{Bel}$ 与 $\operatorname{Pl}$ 只累加质量，不追问质量出自几份文件；两份凭证若同源，合并会把同一份 0.2 乘两遍，风险反而被压低。核查“货物确已入库”时，本例用 $\operatorname{Pl}(\text{未入库})$ 衡量审计风险，即仍与未入库相容的总质量。一张签收单给“已入库”0.8，其余 0.2 留给全集。第二份凭证可能是签收单的复印件，也可能是独立取得且给出同样质量分配的现场盘点单。代码用来源名称去重。

```pycon
>>> from dstz import ds_rule
>>> stored, missing, either = (Element(set(s)) for s in ('有', '无', '有无'))
>>> receipt = Evidence({stored: 0.8, either: 0.2})
>>> for origins in [('签收', '签收'), ('签收', '盘点')]:
...     records = dict.fromkeys(origins, receipt)
...     result = Evidence({either: 1.0})
...     for source in records.values():
...         result = ds_rule(result, source)
...     print(len(records), round(pl(missing, result), 2), bel(missing, result))
1 0.2 0
2 0.04 0

```

任何一份凭证的焦元只要是“已入库”，交集就排除了“未入库”。两份独立凭证都取全集的质量为 $0.2\times0.2=0.04$，这就是合并后的风险指标。复印件只计一次，风险指标仍为 0.2。两种情况下都没有焦元单独支持“未入库”，所以其 Bel 均为 0。若盘点员照抄签收单，即使表单编号不同，也应追溯到同一个来源。本例只考察一项认定，多个账户共享控制程序的情形可继续读[第 16 章的推理系统](https://doi.org/10.1007/978-3-540-44792-4_16)、[第 23 章的审计风险](https://doi.org/10.1007/978-3-540-44792-4_23)和[来源不确定的配送实验](lab.md#uncertain-source)。

本章把读数拆成设备状态与相容答案集两层，按状态概率汇总出质量：$\operatorname{Bel}(\text{北区})=0.8$ 而 $\operatorname{Bel}(A)=0$，“知道 A 或 B”与“知道其中一个”读成两个不同的数；本例的审计风险按来源逐条相乘，同源的两份凭证靠去掉重复压回 0.2。留下的是规模：本例两个状态、三个站点只给出两个焦元，设备逐台增加时状态与答案集合一起组合，焦元随变量数迅速增多。下一章用层次假设压缩这个增长。

## 16.4　相关资源 {#resources}

[BFTA 2025 第 1 讲](https://www.bfasociety.org/BFTA2025/index.html#programme)介绍信念函数。把每种设备状态对应的可能答案列成集合，再用讲义中的定义求支持度。

## 16.5　参考文献（References） {#references}

1. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
2. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
3. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
4. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
5. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
6. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.

[下一单元　层次假设与稀疏合并](hierarchy.md) · [学习路线](index.md)
