# 用模式算子融合证据与推断排序

[`dstz.evpiece.eprm` 的 API](../../../api/evpiece/eprm.md)

## 按来源顺序融合一组报告 {#usage-dstz.evpiece.eprm.pattern_fusion}

[`pattern_fusion` · 查看原理和参数](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion)

先把各来源映射到同一个事件空间。用集合交时，示例中的 B 与 A 冲突，
所以余下的质量全部归给 A。算子可以不满足交换律或结合律，第三份报告
会与前两份已经归一化的结果组合。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import pattern_fusion
>>> first = Evidence({Element({'A'}): 0.25, Element({'B'}): 0.75})
>>> second = Evidence({Element({'A'}): 1.0})
>>> pattern_fusion([first, second], set.intersection) == second
True

```

## 为相同的融合结果选择决策规则 {#usage-dstz.evpiece.eprm.eprm}

[`eprm` · 查看原理和参数](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm)

对集合证据，默认按最大下注概率决策，示例用 `criterion` 改为最大可信度。
对排序图证据，分别传入 `ranking_pattern` 和 `ranking_decision`。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import eprm
>>> source = Evidence({Element({'A'}): 0.8, Element({'B'}): 0.2})
>>> eprm([source, source], set.union, preferences={'criterion': 'bel'}) == {Element({'A'})}
True

```

## 查出观测值能区分哪些候选项 {#usage-dstz.evpiece.eprm.score_interval_counts}

[`score_interval_counts` · 查看原理和参数](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts)

每项以自身最小值和最大值为边界。下例中分数 2 出现两次，两次都同时
命中 A、B，所以两者组成的组累计两次。命中所有项的值按算法 2 跳过。

```pycon
>>> from dstz.evpiece.eprm import score_interval_counts
>>> counts = score_interval_counts({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> counts[frozenset('AB')], counts[frozenset('A')]
(2, 3)

```

## 将多组分数转换成带质量的偏序 {#usage-dstz.evpiece.eprm.score_evidence}

[`score_evidence` · 查看原理和参数](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence)

示例的三个单项组生成同一条链，累计 7 次。A 与 B 合并的 2 次则给出
两条同时指向 C 的边。可以用 `score_interval_counts` 先查看各组频数。

```pycon
>>> from dstz import Element, Graph
>>> from dstz.evpiece.eprm import score_evidence
>>> source = score_evidence({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> source[Element(Graph.from_order('ABC'))] == 7 / 9
True

```

## 合并有方向分歧的排序 {#usage-dstz.evpiece.eprm.ranking_pattern}

[`ranking_pattern` · 查看原理和参数](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern)

两张图支持 A 在 B 前，一张图支持反方向，一起计数会留下 A 到 B 的边。
在 `pattern_fusion` 中每次只传入两张图，每轮输出简单图，前轮票数随之清零。

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import ranking_pattern
>>> ab, ba = Graph.from_order('AB'), Graph.from_order('BA')
>>> ranking_pattern(ab, ba) == Graph(())
True
>>> ranking_pattern(ab, ab, ba) == ab
True

```

## 提取有证据支持的局部排序 {#usage-dstz.evpiece.eprm.ranking_decision}

[`ranking_decision` · 查看原理和参数](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision)

若 A、B 都在 C 前，却无法比较 A 与 B，示例保留两条路径。
多张图并列最优时先一起调用 `ranking_pattern`，孤立项不给出排序。
对单张获胜图也按起终点筛选，避免不同路径的共用边拼出捷径。

```pycon
>>> from dstz import Element, Evidence, Graph
>>> from dstz.evpiece.eprm import ranking_decision
>>> graph = Graph('ABC', [('A', 'C'), ('B', 'C')])
>>> sorted(ranking_decision(Evidence({Element(graph): 1.0})))
[('A', 'C'), ('B', 'C')]

```

## 内部实现

这些辅助函数供阅读源码和调试时参考。

### 区分无边图与空图 {#usage-dstz.evpiece.eprm._empty_pattern}

[`_empty_pattern` · 查看原理和参数](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern)

若图中还有顶点，通用融合保留它。标量 0 也是有效的事件。

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import _empty_pattern
>>> _empty_pattern(Graph('A')), _empty_pattern(Graph(())), _empty_pattern(0)
(False, True, False)

```

### 为融合或决策排除零质量事件 {#usage-dstz.evpiece.eprm._pattern_source}

[`_pattern_source` · 查看原理和参数](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source)

先检查整份分布，避免无效输入在后续乘积累加时被抵消。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import _pattern_source
>>> source = Evidence({Element(()): 0.0, Element(('A',)): 1.0})
>>> len(_pattern_source(source, lambda order: not order))
1

```

### 找出并列最长路径的最后一步 {#usage-dstz.evpiece.eprm._longest_predecessors}

[`_longest_predecessors` · 查看原理和参数](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors)

按拓扑次序传播距离。某个顶点若能经多条等长路线到达，就保留所有最优前驱。

```pycon
>>> from dstz.evpiece.eprm import _longest_predecessors
>>> graph = {'A': {'B', 'C'}, 'B': {'C'}, 'C': set()}
>>> _longest_predecessors('A', graph, 'ABC')['C']
{'B'}

```

### 删除跨越中间项的捷径 {#usage-dstz.evpiece.eprm._longest_edges}

[`_longest_edges` · 查看原理和参数](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges)

若已有 A 到 B 再到 C 的路径，直达 C 的边会被移除。先按拓扑序
计算从每个起点出发的最大距离，再从终点逆推，避免枚举全部路径。

```pycon
>>> from dstz.evpiece.eprm import _longest_edges
>>> kept = _longest_edges({('A', 'B'), ('B', 'C'), ('A', 'C')})
>>> sorted(kept)
[('A', 'B'), ('B', 'C')]

```
