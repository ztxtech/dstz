# 批量处理质量向量

[`dstz.math.matrix.transforms` 的 API](../../../../api/math/matrix/transforms.md)

## 把焦元字典转成可批量计算的向量 {#usage-dstz.math.matrix.transforms.mass_vector}

[`mass_vector` · 查看原理和参数](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector)

准备合并多条记录时，先给所有记录固定同一份原子列表。示例把蓝色放在红色前面，
所以只支持红色的质量出现在下标 `2`。下一条记录即使只出现蓝色，也要沿用这份列表。

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.transforms import mass_vector
>>> mass_vector(Evidence({Element('red'): 1.0}), ['blue', 'red']).tolist()
[0.0, 0.0, 1.0, 0.0]

```

## 读取批量运算中某个样本的焦元 {#usage-dstz.math.matrix.transforms.from_mass_vector}

[`from_mass_vector` · 查看原理和参数](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector)

从批次中选一行，用编码时的原子顺序还原。示例的第一项 `0.25` 被保留为空集质量。
若已确认 `1e-14` 是舍入误差，可设 `atol=1e-12` 过滤它。训练时应在完成求导后再解码。

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> from_mass_vector([0.25, 0.75], ['red'])[Element(set())]
0.25
>>> len(from_mass_vector([1e-14, 1.0], ['red'], atol=1e-12))
1

```

## 给一个候选项算支持度的上下界 {#usage-dstz.math.matrix.transforms.belief_transform}

[`belief_transform` · 查看原理和参数](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform)

用同一个向量先算默认的 `belief`，再选 `plausibility`。示例中下标 `1` 对应
第一个原子，它得到的明确支持为 `0.5`，把仍有可能支持它的质量算上则为 `0.75`。
若要恢复质量，设 `inverse=True`，并在总质量不为 1 时传入 `total_mass`。

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> belief_transform([0.25, 0.5, 0, 0.25]).tolist()
[0.0, 0.5, 0.0, 0.75]
>>> belief_transform([0.25, 0.5, 0, 0.25], domain="plausibility").tolist()
[0.0, 0.75, 0.25, 0.75]
>>> belief_transform([0, 0.75], inverse=True).tolist()
[0.25, 0.75]

```

## 在不建大矩阵的情况下批量求和 {#usage-dstz.math.matrix.transforms.powerset_transform}

[`powerset_transform` · 查看原理和参数](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform)

把每个样本的质量放在最后一维。想知道哪些焦元包含给定集合时选 `commonality`，
只统计落在该集合内的焦元时选 `implicability`。第二个例子来回变换后恢复出
`[0.25, 0.75]`，反演时要沿用正向计算的 `domain`。

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform([0, 0.25, 0, 0.75]).tolist()
[1.0, 1.0, 0.75, 0.75]
>>> values = powerset_transform([0.25, 0.75], domain="implicability")
>>> powerset_transform(values, domain="implicability", inverse=True).tolist()
[0.25, 0.75]

```

## 一次合并两批模型给出的质量向量 {#usage-dstz.math.matrix.transforms.combine_vectors}

[`combine_vectors` · 查看原理和参数](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors)

两边的最后一维要使用同一套子集顺序。示例中两个模型分别只选第一个和第二个原子。
默认合取把质量放到下标 `0`，表示完全冲突。改用 `disjunctive` 后，质量转到最后一项，
表示两个原子都保留为候选。批量输入时可对每行用同样的方法读结果。

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0]).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0], rule="disjunctive").tolist()
[0.0, 0.0, 0.0, 1.0]
>>> combine_vectors([0, 1, 0, 0], [0, 1, 0, 0], rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]

```
