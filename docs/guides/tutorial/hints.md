# 16　提示模型、认知逻辑与审计

扫描器读出“北区”。北区有 A、B 两站，南区只有 C。设备有 80% 的机会正常，其余时候显示上一次的读数。这里直接给定**看到这条记录以后**两种状态的概率。若手中只有出厂故障率，还需要对读数本身建模。

## 16.1　概率给状态，答案由状态限制 {#_1}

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

在这个有限模型里，状态 $s$ 下知道事件 $E$，记作 $K(E)$，指所有相容答案都落入 $E$。直接列出满足条件的状态。逻辑中的“或”放在知识算子里面和外面，会产生不同的集合。[选集第 17 章](https://doi.org/10.1007/978-3-540-44792-4_17)

```pycon
>>> known = {s for s, p, choices in states if choices <= set('AB')}
>>> specific = {s for s, p, choices in states if choices <= {'A'} or choices <= {'B'}}
>>> sorted(known), sorted(specific)
(['正常'], [])
>>> sum(p for s, p, choices in states if s in known)
0.8

```

问专家“能否确认北区”会记录到 0.8。若表格只许填 A 或 B，就得额外决定怎样拆分这 0.8。试着把所有留在北区的质量都填给 A，再查 `bel(a, report)`，就能看出问卷设计引入了多少额外判断。[选集第 6 章](https://doi.org/10.1007/978-3-540-44792-4_6) · [第 13 章](https://doi.org/10.1007/978-3-540-44792-4_13)

## 16.3　两份凭证的审计风险 {#audit}

核查“货物确已入库”。把未入库仍有可能的程度 $\operatorname{Pl}(\text{未入库})$ 作为本题的风险指标。一张签收单给“已入库”0.8，其余留给全集。复印件和一张独立取得、同等可靠的现场盘点单恰好给出相同质量。两种情况都收到了两张纸。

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

两次都没有直接指向未入库的证据。独立盘点把未排除的可能性降到 $0.2^2$。若盘点员照抄签收单，即使表单编号不同，也应追溯到同一个来源。本例只考察一项认定，多个账户共享控制程序的情形可继续读[第 16 章的推理系统](https://doi.org/10.1007/978-3-540-44792-4_16)、[第 23 章的审计风险](https://doi.org/10.1007/978-3-540-44792-4_23)和[来源不确定的配送实验](lab.md#uncertain-source)。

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
