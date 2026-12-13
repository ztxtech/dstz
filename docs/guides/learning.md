---
title: 用 PyTorch 训练证据分类与回归模型
description: 用 DSTZ 和 PyTorch 预测是否下雨及降雨量，训练证据分类头、融合两个视图，并从回归模型的输出估计预测不确定性。
image: assets/forecast-density.png
---

# 训练证据分类与回归模型

延续[天气预报](evidence.md)的例子。现在气象站给的是一组传感器读数，我们训练网络预测是否下雨。模型要给出每一类的支持量，还要留下它分不清的部分。

从仓库根目录执行 `python -m pip install -e '.[edl,torch,jax]'` 可以运行本页全部例子，建议用 Python 3.12。PyTorch 张量计算只需 `.[torch]`。NumPy 示例中的特殊函数和读取 MAT 数据都需要 SciPy，单独复现六视图实验请安装 `.[edl,torch]`。

## 同一个预测概率可以对应不同的证据

网络为每一类输出非负数 `e`。在均匀基率下，给 K 类各加一个单位先验，得到浓度 `α = e + 1`。总强度 `S = sum(α)` 决定了还留给全集多少质量。

```pycon
>>> from dstz import Element, ds_rule, edl, use_backend
>>> from dstz.evpiece import pignistic_probability_transformation
>>> opinion = edl.dirichlet([2, 0])
>>> opinion.alpha.tolist(), opinion.probability.tolist()
([3.0, 1.0], [0.75, 0.25])
>>> opinion.belief.tolist(), opinion.uncertainty.tolist()
([0.5, 0.0], [0.5])
>>> stronger = edl.dirichlet([8, 2])
>>> stronger.probability.tolist(), round(stronger.uncertainty.item(), 3)
([0.75, 0.25], 0.167)

```

两次预测都给下雨 75% 的概率。第一份证据有一半质量留给全集，第二份只留下六分之一。只保存概率就丢失了这个区别。

[![Beta(3, 1) and Beta(9, 3) have the same mean of 0.75. The second distribution is more concentrated.](../assets/forecast-density.png){ .lesson-figure }](../assets/forecast-density.png)

二分类时，取出雨天概率这一个分量，就能用 Beta 分布画出它的密度。虚线标出两次预测共同的均值。

| 量 | 公式 | 用在哪里 |
| --- | --- | --- |
| 单类质量 `belief` | `e / S` | 支持某一类的部分 |
| 全集质量 `uncertainty` | `K / S` | 尚未分给任何一类的部分 |
| 预测概率 `probability` | `α / S` | 均匀分摊全集质量后的决策 |

## 接到经典 DST

另一台独立设备输出 `[0, 2]`，倾向不下雨。把两台设备的证据转为质量分配，再做 Dempster 组合。

```pycon
>>> classes = ["rain", "dry"]
>>> first = edl.to_evidence([2, 0], classes)
>>> first[Element({"rain"})], first[Element(set(classes))]
(0.5, 0.5)
>>> second = edl.to_evidence([0, 2], classes)
>>> result = ds_rule(first, second)
>>> round(result[Element(set(classes))], 4)
0.3333
>>> pignistic_probability_transformation(result)[Element("rain")]
0.5

```

两路意见相反，冲突质量是 `0.5 × 0.5 = 0.25`。其余三个焦元各得三分之一。可以用 `plot_evidence(result)` 查看区间。若希望图焦元表达因果边或路径，需要另行提供边和图运算，分类分数本身没有这些信息。

## 用 PyTorch 训练一个分类头

`classification_loss` 需要**非负证据**和同形的独热标签。用 Softplus 处理网络的原始输出。返回值保留批次维，调用者决定如何汇总。

```pycon
>>> import torch
>>> from torch.nn.functional import softplus
>>> readings = torch.tensor([[1.0], [-1.0]], dtype=torch.float64)
>>> labels = torch.tensor([[1, 0], [0, 1]])
>>> head = torch.nn.Linear(1, 2, bias=False, dtype=torch.float64)
>>> _ = torch.nn.init.zeros_(head.weight)
>>> optimizer = torch.optim.SGD(head.parameters(), lr=0.1)
>>> with use_backend("torch"):
...     optimizer.zero_grad()
...     loss = edl.classification_loss(softplus(head(readings)), labels, kl_weight=0.1).mean()
...     loss.backward()
...     optimizer.step()
...     updated = edl.classification_loss(softplus(head(readings)), labels, kl_weight=0.1).mean()
...     print(updated.item() < loss.item())
True

```

`kind="mse"` 是含预测方差的期望平方误差，`"log"` 是负对数边际似然，`"digamma"` 是交叉熵的期望。三者任选其一。`kl_weight` 默认是 0。传入 `min(1.0, epoch / 10)` 可在前十轮逐步增加对错误类别证据的惩罚。检查一步损失下降可以验证梯度连接，泛化表现需要另用留出数据衡量。

## 两个视图一起训练

把不同传感器的证据按 `(..., 视图数, 类别数)` 堆叠，所有视图的类别顺序必须一致。`fuse_views` 只用单类与全集，省去幂集枚举。两视图情况下，它对每一类计算 `e₁ + e₂ + e₁ e₂ / K`，可由 Dempster 组合后的单类质量与全集质量之比推出。

```pycon
>>> views = [[2, 0], [0, 2]]
>>> fused = edl.fuse_views(views)
>>> fused.tolist(), edl.dirichlet(fused).probability.tolist()
([2.0, 2.0], [0.5, 0.5])
>>> edl.to_evidence(fused, classes) == result
True
>>> with use_backend("torch"):
...     batch = torch.tensor([views], dtype=torch.float64, requires_grad=True)
...     objective = edl.multiview_loss(batch, [[1, 0]], kl_weight=0.2)
...     objective.mean().backward()
...     print(batch.grad.shape == batch.shape)
True

```

`multiview_loss` 将各视图及融合结果的 `digamma` 风险与 KL 正则加起来。输入应是同一批样本的不同测量。若把同一台设备的输出复制两次，Dempster 组合会重复计入支持量。对可能重叠的来源，可以在推断阶段对照[谨慎合取](evidence.md)。

### 在六视图手写数字上跑一次训练

下载 [TMC 作者仓库的原始 MAT 文件](https://github.com/hanmenghan/TMC/blob/a3272b8746861c76a3461943b5eee51df5b5a8fe/TMC%20ICLR/datasets/handwritten_6views.mat)，在仓库根目录执行下面的命令，把最后一项替换为文件路径。脚本校验数据摘要，数据不随包分发。

```bash
OMP_NUM_THREADS=1 python -m example.multiview /path/to/handwritten_6views.mat
```

六组特征来自同一个数字。每组用一个线性层和 Softplus 生成十类证据。运行结束时，`accuracy` 表示预测正确的比例，`uncertainty` 是平均全集质量，`brier` 衡量预测概率与真实标签的平方误差。数据划分、预处理和一组可对照的结果见[算法验证与复现](../development/validation.md)。

## 回归头预测降雨量

把分类头换成四个输出，经过 `nig_parameters` 得到正态逆伽马分布的 `(γ, ν, α, β)`。`γ` 是预测均值，`ν` 表示该均值的精度权重，`α` 和 `β` 分别是逆伽马的形状和尺度。要求 `ν > 0`、`α > 1`、`β > 0`。

```pycon
>>> params = [0, 1, 2, 1]
>>> estimate = edl.regression_prediction(params)
>>> float(estimate.mean), float(estimate.aleatoric), float(estimate.epistemic)
(0.0, 1.0, 1.0)
>>> round(float(edl.regression_loss(params, 0)), 6)
0.980829
>>> regression = torch.nn.Linear(1, 4, bias=False, dtype=torch.float64)
>>> _ = torch.nn.init.constant_(regression.weight, 0.2)
>>> optimizer = torch.optim.SGD(regression.parameters(), lr=0.01)
>>> with use_backend("torch"):
...     optimizer.zero_grad()
...     parameters = edl.nig_parameters(regression(readings))
...     loss = edl.regression_loss(parameters, [1.0, 0.0], regularization=0.1).mean()
...     loss.backward()
...     optimizer.step()
...     print(bool(torch.isfinite(regression.weight.grad).all()))
True

```

第一个例子中目标恰等于均值，误差正则为零，Student t 负对数似然是 `ln(8/3)`。若单位是毫米，数据噪声方差 `β / (α − 1)` 和均值的后验方差 `β / (ν (α − 1))` 均为 1 平方毫米，预测方差为 2 平方毫米。同一预测密度可能来自不同的参数组合。实际应用还应检验预测区间的覆盖率，不能只凭这两个值判断模型已校准。

## 换成 JAX，或用原型代替分类头

```pycon
>>> import jax
>>> import jax.numpy as jnp
>>> with use_backend("jax"):
...     gradient = jax.jit(jax.grad(lambda values: edl.classification_loss(values, [1, 0])))
...     derivative = gradient(jnp.array([0.3, 0.7]))
...     print(derivative.shape, bool(jnp.isfinite(derivative).all()))
(2,) True
>>> from dstz.enn import prototype_masses
>>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
[0.5, 0.0, 0.5]

```

`prototype_masses` 按样本与各原型的距离衰减支持度，再用 Dempster 规则融合。上述输出已经是质量，前两项给两个类别，最后一项给全集。该数组的末轴长度是 `K + 1`，与分类头的 `K` 个证据值以及完整幂集的 `2**K` 个分量含义不同。

训练阶段保持张量形式。`to_evidence` 会把单个样本转换成 Python 浮点数，适合训练结束后的解释和决策。JAX 编译时无效取值会传出 `NaN`，在数据入口先检查输入。查阅[算法与来源](../development/validation.md)可找到论文、作者代码及本包的实现范围。

## 没有类别标签时

证据 C 均值聚类（ECM）允许把一个样本分给多个簇构成的集合。把两个初始中心放在 0 和 2，中间样本 1 恰好位于两个中心的均值上。

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> fit = evidential_cmeans([[0], [1], [2]], [[0], [2]])
>>> fit.converged, fit.masses[1].tolist()
(True, [0.0, 0.0, 0.0, 1.0])
>>> middle = from_mass_vector(fit.masses[1], ["left", "right"])
>>> middle[Element({"left", "right"})]
1.0

```

这个样本的质量全在复合焦元上。第一列为空集，表示离群部分。`delta` 越大，把质量交给空集的代价越高。全幂集 ECM 为每个样本存储 `2**簇数` 个值，适用于少量簇。实际数据应比较多个初始中心，结合 `objective` 与 `converged` 判断结果。
