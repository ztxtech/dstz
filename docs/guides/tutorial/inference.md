# 15　从样本推断参数

!!! abstract "本章要点"
    - **问题**：参数未知、只有一条观测时，如何在不另设先验的条件下给出支持度。
    - **引导**：一台机器在什么随机数下会产出看到的观测？同一观测可能与哪些机器相容？没有先验时，相容的这些可能怎样分配权重？
    - **做法**：把机制写成潜在随机数 $U$ 到观测的映射，只留与观测相容的 $U$ 并等可能归一，再汇总到参数集合。
    - **边界**：等可能性仍是建模输入；输出是一段区间；读数与状态之间还隔着一层。

**本章结构**

```mermaid
mindmap
  root((从样本推断参数))
    15.1 相容参数集
      逐行筛选相容行
      Bel 与 Pl 之差
    15.2 换生成机制
      独立随机数
      三组不同质量
    15.3 加入先验
      先验决定后验
    边界与代价
      均匀是假设
      机制也是输入
      读数理想化
```

### 此前的局限

- **只处理表内**：第 1 到 14 单元的数都先写好；表由报告、规则或样本生成（第 7 单元从似然与计数，第 10 单元从距离造表），运算只在表内进行。
- **机制参数也未知**：到参数推断，连生成表的机制参数也未知；旧机把包裹送到 A 的概率是 0.25，新机是 0.75，今天只开一台，观测是第一件去了 A。
- **先验决定答案**：旧机先验取 0.8、新机 0.2 时新机的后验是 $3/7$，两台各取一半时同一条观测给出 $3/4$；多出的信息不在观测里。
- **映射缺失**：只给似然写不出质量表，15.2 让同一个似然经过三种生成机制得三组互不相同的质量，机制的选择不在似然里。

### 本单元的洞察

- **记下机制**：设潜在随机数 $U$ 取四个等可能值，机制规定每个 $U$ 下两台机器各送往哪个站点；观测 A 出现后逐个列出能产出 A 的参数，其全体即相容集。
- **按相容集分质量**：$U=4$ 时两台都送往 B，该行被排除；其余三个数本等概率，以相容集非空为条件，每个数的权重为 $(1/4)/(3/4)=1/3$。
- **两样输入**：机制自带的等可能性，以及观测提供的筛选；筛选只删去不相容的行，剩下的权重由等可能性重新归一。
- **读数**：2 和 3 只允许新机，故 $\operatorname{Bel}(\{新\})=2/3$；三个数都允许新机，故 $\operatorname{Pl}(\{新\})=1$，两者之差就是尚未确定的参数质量。
- **换机制**：15.2 让两台机器各用独立随机数，16 个等可能数对中排除两台都送往 B 的 3 对，三种非空集合的质量成为 $1/13$、$9/13$、$3/13$。

!!! important "关键结论"
    只保留与观测相容的潜在随机数并等可能归一，再汇总到参数集合：$\operatorname{Bel}(\{新\})=2/3$、$\operatorname{Pl}(\{新\})=1$；换机制后同一似然给出三组不同的质量。

### 边界与代价

- **均匀是假设**：$U$ 取四个等可能值，与先验一样是观测之外的输入；把某一行的权重改掉，相容集不变而 Bel、Pl 跟着变。
- **机制也是输入**：15.2 的三种机制都取等可能原子而只改联合结构，也给出三组质量；省掉的是先验那一步，机制这一步没有省。
- **区间内外**：15.3 补上先验的新机后验 $3/7$ 落在区间之外，两台各取一半的 $3/4$ 落在区间之内；先验与观测的相乘只作对照，本章的构造本身不含先验。
- **理想化读数**：本章默认读到的就是真实去向；实际读数要经过仪器，屏幕可能停滞、可能只重复上一次的值，是第 16 单元的入口。

!!! warning "容易走偏"
    同一似然在 15.2 的三种机制下给出三组质量，机制写不出来就没有唯一答案；等可能原子同样是一条没有省掉的输入。
## 15.1　从观测反推相容的机器 {#_1}

回答这个问题，要把“多少支持”换成可以逐项核对的形式：哪些参数值能在同一次抽数下产出已经看到的观测。用同一个均匀随机数 $U\in\{1,2,3,4\}$ 描述两台机器可能的输出。旧机只在 $U=1$ 时送往 A，新机在 $U=1,2,3$ 时都送往 A。观察到 A 后，逐个列出哪些机器能在给定的 $U$ 下产生这次观测。

| 抽到的数 | 旧机 | 新机 | 与观测相容的参数 |
| --- | --- | --- | --- |
| 1 | A | A | 旧、新 |
| 2、3 | B | A | 新 |
| 4 | B | B | 空集 |

[![Draw 1 allows both machines, draws 2 and 3 allow only the new machine, and draw 4 is incompatible with A.](../../assets/machines.png){ .lesson-figure }](../../assets/machines.png)

$U=4$ 时两台机器都送往 B，因此排除这一行。其余三个数原本等概率，以相容集合非空为条件，每个数的权重为 $(1/4)/(3/4)=1/3$。其中 2 和 3 只允许新机，故 $\operatorname{Bel}(\{新\})=2/3$。三个数都允许新机，故 $\operatorname{Pl}(\{新\})=1$。选集的[第 2 章](https://doi.org/10.1007/978-3-540-44792-4_2)、[第 10 章](https://doi.org/10.1007/978-3-540-44792-4_10)和[第 30 章](https://doi.org/10.1007/978-3-540-44792-4_30)讨论了从样本推断参数的问题。

```pycon
>>> from collections import Counter
>>> from dstz import Element, Evidence, bel, pl, ds_rule
>>> hits = {'旧': {1}, '新': {1, 2, 3}}
>>> worlds = [Element({k for k in hits if u in hits[k]}) for u in range(1, 5)]
>>> counts = Counter(w for w in worlds if w.value)
>>> model = Evidence({w: n / sum(counts.values()) for w, n in counts.items()})
>>> new = Element({'新'})
>>> round(bel(new, model), 4), pl(new, model)
(0.6667, 1.0)

```

## 15.2　同一个似然，换一个生成机制 {#coupling}

上面的 Bel 和 Pl 都由“一个随机数同时管两台机器”这条约定给出；约定一换，同一个似然会落成另一组质量。如果旧机改为只在抽到 4 时送往 A，观察到 A 后，每个数都只对应一台机器。再考虑两台机器各用一个独立随机数的模型。16 个等可能数对中，只有旧机送往 A 的有 $1\times1=1$ 对，只有新机送往 A 的有 $3\times3=9$ 对，两台都送往 A 的有 $1\times3=3$ 对。排除两台都送往 B 的 3 对后，三种非空集合的质量依次为 $1/13$、$9/13$、$3/13$。`generalized_bayes` 使用这一独立入选模型。

```pycon
>>> from dstz.evpiece import generalized_bayes
>>> old, both = Element({'旧'}), Element({'旧', '新'})
>>> exclusive = Evidence({old: 0.25, new: 0.75})
>>> independent = generalized_bayes({'旧': 0.25, '新': 0.75})
>>> for source in (model, exclusive, independent):
...     print([round(source.get(k, 0.0), 4) for k in (old, new, both)])
[0.0, 0.6667, 0.3333]
[0.25, 0.75, 0.0]
[0.0769, 0.6923, 0.2308]

```

三种模型中，旧机和新机送往 A 的概率始终是 0.25 和 0.75。两台机器同时满足观测的概率却随潜在输出的联合分布而变，嵌套时为 $1/4$，互斥时为 0，独立时为 $3/16$。上面每行的第三个数是两台都满足观测的概率除以至少一台满足观测的概率。[广义贝叶斯定理](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 15.3　加入先验，再看第二件 {#_2}

上面刻意没有用先验，能读出的只有观测自己允许的范围；要把它与后验放在一起比，得先把先验补上。开机日志给出的先验概率为旧机 0.8、新机 0.2。先验的焦元都是单点，与观测焦元相交时，只有包含该机器的焦元才保留这个单点。因此归一化前，每台机器的质量等于先验概率乘以它的 Pl。第一种模型中，旧机和新机的 Pl 分别为 $1/3$ 和 1，恰好是各自似然除以共同的相容概率 $3/4$。归一化时这个公因子约去，新机的后验概率为

$$
\frac{0.2\times0.75}{0.8\times0.25+0.2\times0.75}=\frac{3}{7}.
$$

先验若两机各半，同一个式子给出 $0.5\times1/(0.5\times1+0.5\times1/3)=3/4$。

若两件包裹由同一台机器处理，且给定机器后两次抽数独立，第二件仍去 A 就使新机与旧机的后验赔率从 $3:4$ 变为 $9:4$。新机的后验概率随之升至 $9/13$。

```pycon
>>> prior = Evidence({old: 0.8, new: 0.2})
>>> once = ds_rule(prior, model)
>>> twice = ds_rule(once, model)
>>> round(once[new], 4), round(twice[new], 4)
(0.4286, 0.6923)

```

**练习。** 若第二件去了 B，第一张表中哪些数与观测相容？2 和 3 只允许旧机，4 允许两台机器，因此第二份证据分别给旧机和全集 $2/3$ 和 $1/3$。两台机器产生先 A 后 B 的概率都是 $3/16$，后验应回到先验。

```pycon
>>> observed_b = Evidence({old: 2 / 3, both: 1 / 3})
>>> round(ds_rule(once, observed_b)[new], 4)
0.2

```

若问题换成“下一件去哪里”，候选答案就变成站点。对照[计数预测](possibility.md)和[样本到质量的实现](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes)，检查输出的键究竟是哪一类对象。

还没回答的是观测这一头：这里默认的读数是真实去向，实际读数要经过仪器，屏幕可能停滞、可能只重复上一次的值，读数与状态之间还要再隔一层，那是下一章的入口。

## 15.4　相关资源 {#resources}

[BFTA 2025 第 5 讲 · 统计推断与信念函数](https://www.bfasociety.org/BFTA2025/index.html#programme)提供公开讲义。用本章两台机器的例子，写出观测给定后还可能出现的参数集合。

## 15.5　参考文献（References） {#references}

1. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
2. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
3. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.
4. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.

[下一单元　提示模型、认知逻辑与审计](hints.md) · [学习路线](index.md)
