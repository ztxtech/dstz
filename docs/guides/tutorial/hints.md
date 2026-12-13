# 16　提示模型、认知逻辑与审计

扫描器显示“北区”。北区有 A、B 两站，南区只有 C。已知在读数为“北区”的条件下，设备正常的概率为 0.8，停滞的概率为 0.2。停滞时屏幕保留上一次的读数，假定它对本次站点没有约束。若只知道出厂故障率，还需知道两种状态下显示“北区”的概率，才能求出上述条件概率。

## 16.1　从设备状态推导站点集合的质量 {#_1}

Kohlas 与 Monney 的提示模型用一组带概率的假设和相容关系来描述证据。这里正常时只剩 A、B，停滞时三个站都可能。把同一答案集合对应的状态概率相加，就得到基本信念分配。[选集第 26 章](https://doi.org/10.1007/978-3-540-44792-4_26)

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

记状态 $s$ 允许的答案集合为 $\Gamma(s)$。在这个有限模型中，$K(E)=\{s:\Gamma(s)\subseteq E\}$ 表示能够确定事件 $E$ 成立的所有状态，因而 $\operatorname{Bel}(E)=P(K(E))$。正常时，$\{A,B\}$ 整体落在北区，却既不包含于单点集 $\{A\}$，也不包含于 $\{B\}$。停滞时还允许 C，所以两种状态都无法确定具体站点。[选集第 17 章](https://doi.org/10.1007/978-3-540-44792-4_17)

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

核查“货物确已入库”时，本例用 $\operatorname{Pl}(\text{未入库})$ 衡量审计风险，即仍与未入库相容的总质量。一张签收单给“已入库”0.8，其余 0.2 留给全集。第二份凭证可能是签收单的复印件，也可能是独立取得且给出同样质量分配的现场盘点单。代码用来源名称去重。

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
