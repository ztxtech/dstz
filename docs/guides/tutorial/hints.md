# 16　提示模型、认知逻辑与审计

!!! abstract "本章要点"
    - **问题**：读数与答案集合的对应取决于设备状态，如何把这种带假设的对应登记成质量。
    - **引导**：读数在某种设备假设下对应哪个答案集合？知道在北区能否推出知道具体站点？同源凭证被当作两份独立证据时，审计风险会被高估还是低估？
    - **做法**：用（假设，概率，相容答案集）三元组登记，按同一答案集合把概率相加；认知逻辑写成 $\operatorname{Bel}(E)=P(K(E))$。
    - **边界**：状态概率与相容关系都要另行登记；来源去重按名称，同源改名查不出。

**本章结构**

```mermaid
mindmap
  root((提示模型与审计))
    16.1 提示模型
      假设配相容关系
      按答案集合求和
    16.2 认知逻辑
      知道 A 或 B
      知道是哪一个
    16.3 审计风险
      独立凭证相乘
      复印件只计一次
    边界与代价
      登记是额外假设
      同名才去重
```

### 前文回顾

第 1 单元把每条记录按多值映射 $\Gamma$ 指向候选集，把映到同一集合的记录概率相加得到质量 $m(B)=P\{s:\Gamma(s)=B\}$；把完全落在事件内的质量相加得到下界，与事件相交的质量相加得到上界，降雨记录由此读作 0.42 与 0.82。第 4 单元把两份报告逐对相乘并按交集汇总，非空项除以 $1-K$。第 15 单元把两台机器的观测写成同一个潜在随机数 $U\in\{1,2,3,4\}$ 的四个等可能值，观察到 A 后只保留相容的 1、2、3 并等可能归一，读出 $\operatorname{Bel}(\{新\})=2/3$、$\operatorname{Pl}(\{新\})=1$。

这些计算都把读数直接当作标签：读到哪个集合，质量就记在哪个集合上，读数与答案集合的对应是事先给定的。第 15 单元默认读到的就是真实去向；读数经过设备时，同一个读数可能因设备正常或停滞而对应不同的答案集合，停滞那一份概率在表里没有位置。此前的 Bel 与 Pl 只累加质量，不追问质量来自几份凭证；本章先把设备状态与相容关系登记成提示模型，再处理审计中的来源重复。

### 此前的局限

- **读数当作证据**：第 1 到 15 单元里标签指向哪个集合，质量就记在哪个集合（第 1 单元的多值映射、第 4 单元的逐对求交），读数与状态的对应视为已知。
- **0.2 没有去处**：读到“北区”时正常与停滞的概率为 0.8 与 0.2；把读数直接记成质量 1 给 $\{A,B\}$，$\operatorname{Bel}(\text{北区})$ 从 0.8 抬到 1，停滞的 0.2 没有单独位置。
- **两种知道混同**：0.8 记在 $\{A,B\}$ 时 $\operatorname{Bel}(\{A,B\})=0.8$ 而 $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$；若把 0.8 细分为 A、B 各 0.4，则 $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0.4$，而 $\operatorname{Bel}(\{A,B\})$ 仍是 0.8。仅看 $\operatorname{Bel}(\{A,B\})$ 分不出这两种登记，需用 $K(E)$ 区分“能确定在 $\{A,B\}$ 内”与“能确定是哪一个”。
- **出处不问**：$\operatorname{Bel}$ 与 $\operatorname{Pl}$ 只累加质量；两份凭证若同源，把同一份 0.2 乘两遍会把风险从 0.2 压到 0.04，没有依据。

### 本单元的洞察

- **登记**：提示模型（16.1）把一条证据写成一组带概率的假设，每个假设配一个相容关系 $\Gamma$，映到允许的答案集合。
- **质量由求和得到**：质量不再是登记的原始量，而是同一答案集合对应的假设概率之和；正常 0.8 对应 $\{A,B\}$，停滞 0.2 对应 $\{A,B,C\}$；读数先决定登记哪些状态，登记完成后，质量按相容答案集合汇总，不再直接把读数所对应的集合当成焦元。
- **读法**：$K(E)=\{s:\Gamma(s)\subseteq E\}$ 是能确定 $E$ 的假设集，故 $\operatorname{Bel}(E)=P(K(E))$；$\Gamma(\text{正常})=\{A,B\}$ 含于北区，得 $\operatorname{Bel}(\text{北区})=0.8$，它不含于 $\{A\}$ 或 $\{B\}$，得 $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$。
- **细分登记**：16.2 把北区的 0.8 全部分给 A，`bel(a)` 由 0 升到 0.8，这一增量完全来自登记时的额外假设。
- **审计**：只看质量出处，不走 $\Gamma$；两份独立凭证各留 0.2 给全集，交集后仍相容的部分为 $0.2\times0.2=0.04$，复印件在来源上重合只计一次，指标仍是 0.2（16.3）。

!!! important "核心公式"
    $$\operatorname{Bel}(E)=P(K(E)),\qquad K(E)=\{s:\Gamma(s)\subseteq E\}$$

### 边界与代价

- **登记负担**：要算出 0.8，既要知道各状态占多大比例，也要给出每种状态允许哪些答案；状态概率单独不够用（16.1）。
- **每条都是假设**：换成把北区 0.8 强制细分到单个站点，$\operatorname{Bel}(\text{北区})$ 在两种登记下都是 0.8，$\operatorname{Bel}(A)$ 却从 0 变成 0.8（16.2）。
- **来源**：16.3 的去重按来源名称进行，名称相同即视为同一来源；名称不同而实为同源的凭证，例如照抄签收单的盘点单，仍要人工追溯。
- **规模**：设备逐台增加时，状态与答案集合一起组合，焦元随变量数迅速增多；下一章用层次假设压缩。

!!! warning "容易走偏"
    把读数“北区”直接当成站点证据等于先认定设备正常，$\operatorname{Bel}(\text{北区})$ 会从 0.8 抬到 1；0.2 的停滞质量必须在表里有位置。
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

因此，能够确定“在北区”的状态概率为 0.8，能够确定“在 A”或确定“在 B”的状态概率都为 0。若登记时仅将“北区”这一项强制细分到单个站点，例如将北区的 0.8 全部分给 A，保留全集的 0.2，重新计算得到的 `bel(a, report)` 就会从 0 升至 0.8；也可以把 0.8 拆成 A、B 各 0.4，此时 `bel(a)` 与 `bel(b)` 都会升至 0.4，而变化同样来自登记时新增的细分假设。这一增量完全来自登记时的额外假设。[选集第 6 章](https://doi.org/10.1007/978-3-540-44792-4_6) · [第 13 章](https://doi.org/10.1007/978-3-540-44792-4_13)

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
