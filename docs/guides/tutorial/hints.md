# 16　提示模型、认知逻辑与审计

观测由仪器给出时，读数与答案集合的对应取决于设备状态，如何把这种带假设的对应登记成质量，并读出“知道 A 或 B”与“知道是哪一个”的差别，是本章处理的形式问题。同一串字符在两种设备状态下对应不同的答案集合，把字符直接当成站点证据，就会把后者的质量记到前者上。读到“北区”时正常与停滞的概率为 0.8 和 0.2，只认 $\{A,B\}$ 的话，$\operatorname{Bel}(\text{北区})=1$、$\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$。

本章用（假设，概率，相容答案集）三元组登记证据，把同一答案集合对应的状态概率相加得到质量，于是 $\operatorname{Bel}(\text{北区})=0.8$ 而 $\operatorname{Bel}(A)=0$；认知逻辑把这一步写成 $\operatorname{Bel}(E)=P(K(E))$，$K(E)$ 是能确定 $E$ 的状态集。审计沿用两个函数的语义差别：两份独立凭证把风险指标由 0.2 降到 $0.2\times0.2=0.04$，复印件只计一次，指标仍为 0.2。

### 此前的局限

第 1 到 15 单元都把读数本身当作证据：标签指向哪个集合，质量就记在哪个集合，读数与状态的对应视为已知。第 1 单元的多值映射把每条记录映到一组相容结果，第 4 单元把两张表逐对求交，第 15 单元只筛选与观测相容的参数。

第一处停住在质量的去处。停滞状态下三个站都可能，这 0.2 在只认 $\{A,B\}$ 的读法里没有位置：读到“北区”时正常与停滞的概率为 0.8 与 0.2，若不计这 0.2，$\operatorname{Bel}(\text{北区})$ 就从 0.8 抬到 1。同一串字符对应两套相容关系，当成站点证据等于先认定设备正常，而这个认定不是观测给的。

第二处停住在 $\operatorname{Bel}$ 的读法。$\{A,B\}$ 上有 0.8 的质量，不等于 A、B 各分 0.4，“知道 A 或 B”与“知道是哪一个”是两个命题，在单点上却都读成 0，无从分辨。16.2 把北区的 0.8 全部分给 A，`bel(a)` 由 0 升到 0.8，这一增量完全来自登记时的额外假设。

合并同样缺依据。$\operatorname{Bel}$ 与 $\operatorname{Pl}$ 只累加质量，不追问质量出自几份文件；两份凭证若同源，把同一份 0.2 乘两遍会把风险从 0.2 压到 0.04，而这一压低没有任何依据。

### 本单元的洞察

提示模型（16.1）把一条证据写成一组带概率的假设，每个假设配一个相容关系 $\Gamma$，把假设映到允许的答案集合。质量不再是登记的原始量，而是同一答案集合对应的假设概率之和：正常 0.8 对应 $\{A,B\}$，停滞 0.2 对应 $\{A,B,C\}$，两张表分开记录，读数本身不参与计算。

读法由认知逻辑给出。$K(E)=\{s:\Gamma(s)\subseteq E\}$ 是能确定 $E$ 的假设集，于是 $\operatorname{Bel}(E)=P(K(E))$。$\Gamma(\text{正常})=\{A,B\}$ 含于北区，故 $\operatorname{Bel}(\text{北区})=0.8$；它不包含于 $\{A\}$ 或 $\{B\}$，停滞时还允许 C，故 $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$。同一个 0.8 在两个命题上分别读成确定与不确定，差别来自 $\Gamma$ 的包含关系，与质量的大小无关。

审计只看质量的出处，不走 $\Gamma$。$\operatorname{Pl}(\text{未入库})$ 是仍与“未入库”相容的总质量，两份独立凭证各留 0.2 给全集，交集后仍相容的那部分为 $0.2\times0.2=0.04$；同一份凭证的复印件在来源上重合，只计一次，指标仍是 0.2。

### 边界与代价

负担挪到了登记环节。要算出 0.8，既要知道各状态占多大比例，也要给出每种状态允许哪些答案：状态概率单独不够用，正常与停滞各自对应哪个答案集合必须另行登记（16.1）。登记的每一条都是额外假设，换成把北区 0.8 强制细分到单个站点，$\operatorname{Bel}(\text{北区})$ 在两种登记下都是 0.8，$\operatorname{Bel}(A)$ 却从 0 变成 0.8，差别只在登记时多写的那条假设（16.2）。

另一处是来源。16.3 的去重按来源名称进行，名称相同即视为同一来源；名称不同而实为同源的凭证，例如照抄签收单的盘点单，仍要人工追溯，代码查不出来。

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

留下的是规模：本例两个状态、三个站点只给出两个焦元，设备逐台增加时状态与答案集合一起组合，焦元随变量数迅速增多。下一章用层次假设压缩这个增长。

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
