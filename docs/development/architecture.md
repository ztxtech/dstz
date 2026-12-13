# 架构与扩展

## 一份证据经过哪些模块

以两份天气预报为例，`Element({"雨"})` 决定一个事件的含义，`Evidence` 记录它得到的质量。`ds_rule` 对焦元求交、累加质量乘积，再用非空质量之和归一化。若改为排列，保留哪一侧的顺序由排列交决定。组合质量的步骤仍可复用。

| 职责 | 模块 | 扩展时要保持的约定 |
| --- | --- | --- |
| 事件和分布 | [atom](../api/core/atom.md)、[distribution](../api/core/distribution.md) | 键的取值决定相等性。插入字典后不要修改键。权重用浮点数，各算法分别检查归一化要求 |
| 焦元结构 | [combination](../api/element/combination.md)、[permutation](../api/element/permutation.md)、[graph](../api/element/graph.md) | 集合、排列、图有不同的空值和交运算。积框架的元组原子放在集合内 |
| 证据运算 | [evpiece](../api/evpiece/index.md) | 单值二元运算复用 `combine_focals`。冲突保留、归一化或重新分配由规则决定 |
| 数值表示 | [transforms](../api/math/matrix/transforms.md)、[backend](../api/math/backend.md) | 数组末轴按同一个原子顺序编码子集，前导维用于批次。数值库差异集中在后端 |
| 学习 | [EDL](../api/edl.md)、[ENN](../api/enn.md)、[ECM](../api/clustering.md) | 区分类别证据、单类加全集的质量、完整幂集质量三种输出 |
| 保存与绘图 | [serialization](../api/serialization.md)、[visualization](../api/visualization.md) | JSON 记录焦元类型及权重。绘图按需加载 Matplotlib |

## 如何增加数值后端

数组算法通过 `dstz.math.backend` 获取数组命名空间、双精度转换和特殊函数。当前后端放在 `ContextVar` 中，`use_backend` 退出时恢复上一个选择。即使代码块内抛出异常，外层设置仍然有效。

```pycon
>>> from dstz import get_backend, use_backend
>>> from dstz.math.matrix.transforms import combine_vectors
>>> with use_backend("numpy"):
...     result = combine_vectors([0.0, 0.6, 0.0, 0.4], [0.0, 0.0, 0.3, 0.7])
...     print([round(value, 2) for value in result.tolist()])
[0.18, 0.42, 0.12, 0.28]
>>> get_backend()
'numpy'

```

增加后端时，在 `dstz/math/backend.py` 注册名称，并在同一模块处理设备、精度、广播和特殊函数的差异。沿用公共算子的上层算法无需改动。`tests/test_backend.py` 检查包内数值库的导入位置、上下文恢复以及稀疏与数组结果的一致性。新后端还要加入相应的梯度和批次测试。

稀疏 `Evidence` 保存 Python 浮点数。`mass_vector` 把它编码成数组，`from_mass_vector` 和 `edl.to_evidence` 把单条结果转回对象。训练损失应直接使用张量，转回对象之后就无法沿该路径反向传播。

## 局部消元如何保留冲突

[网络推理](../api/evpiece/network.md)把多变量焦元表示为一组允许的赋值。消去一个变量时，先连接含该变量的因子，要求同名列全部相等，再删除这一列并合并投影相同的焦元。变量按首次出现顺序处理，返回值按查询顺序排列。

只剩零列的独立分量仍有两种结果。`{()}` 表示存在相容赋值，空集表示没有。丢掉分量会低估冲突。要求原始质量时，连接使用质量乘积。要求归一化时，空集无法重新变成非空集，可以提前丢弃。非空路径在对数域累加，最后减去最大对数质量再求指数，避免把极小的相容质量误判为零。
