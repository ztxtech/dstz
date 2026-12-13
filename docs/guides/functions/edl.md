# 训练分类和回归模型

[`dstz.edl` 的 API](../../api/edl.md)

## 区分分类概率和直接支持各类的证据 {#usage-dstz.edl.Opinion}

[`Opinion` · 查看原理和参数](../../api/edl.md#dstz.edl.Opinion)

做分类报告时，可以把预测概率和未分给具体类别的质量一起展示。
例中第一类直接获得的质量是 0.5，另有 0.5 留给全集。
两类均分这部分质量后，第一类的预测概率就变成了 0.75。

```pycon
>>> from dstz.edl import Opinion, dirichlet
>>> opinion: Opinion = dirichlet([2, 0])
>>> opinion.belief.tolist(), opinion.uncertainty.tolist()
([0.5, 0.0], [0.5])
>>> opinion.probability.tolist()
[0.75, 0.25]

```

## 为单次观测计算预测标准差 {#usage-dstz.edl.Prediction}

[`Prediction` · 查看原理和参数](../../api/edl.md#dstz.edl.Prediction)

报告下一次观测的波动范围时，先把两项方差相加，再开平方。
下例的预测均值为 5，噪声方差为 2，均值的后验方差为 1，因此预测标准差约为 1.732。
若只关心均值本身的标准差，就只对后一项开平方。

```pycon
>>> from math import sqrt
>>> from dstz.edl import Prediction, regression_prediction
>>> prediction: Prediction = regression_prediction([5, 2, 3, 4])
>>> float(prediction.mean), float(prediction.aleatoric), float(prediction.epistemic)
(5.0, 2.0, 1.0)
>>> round(sqrt(float(prediction.aleatoric + prediction.epistemic)), 3)
1.732

```

## 将分类头的证据换算成预测概率 {#usage-dstz.edl.dirichlet}

[`dirichlet` · 查看原理和参数](../../api/edl.md#dstz.edl.dirichlet)

按训练时的类别顺序放入非负证据，保留数值大小，别先把总和缩放到 1。
例中只有第一类获得了 2 份证据，第二类仍然有 0.25 的预测概率，因为两类共享均匀先验。
需要选一个类别时，取概率最大的列，再按同一顺序查回标签。

```pycon
>>> from dstz.edl import dirichlet
>>> dirichlet([2, 0]).probability.tolist()
[0.75, 0.25]

```

## 把天气分类结果交给证据融合规则 {#usage-dstz.edl.to_evidence}

[`to_evidence` · 查看原理和参数](../../api/edl.md#dstz.edl.to_evidence)

从批次里取出一条预测，按输出列依次填入降雨和无雨两个标签。
下例查到的 0.5 属于两个标签组成的全集，表示还有一半质量无法区分两种天气。
与另一处气象站的结果融合时，先确认双方用同一套标签。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.edl import to_evidence
>>> to_evidence([2, 0], ['rain', 'dry'])[Element({'rain', 'dry'})]
0.5

```

## 合并同一样本在不同视图下的证据 {#usage-dstz.edl.fuse_views}

[`fuse_views` · 查看原理和参数](../../api/edl.md#dstz.edl.fuse_views)

把同一样本的各个视图排成行，确保同一列始终对应同一类。
两个视图都给第一类 2 份证据，融合后得到 6，只有第二个视图支持的另一类得到 1。
这两个数可以超过 1，要报告概率时再把融合结果交给 dirichlet。

```pycon
>>> from dstz.edl import fuse_views
>>> fuse_views([[2, 0], [2, 1]]).tolist()
[6.0, 1.0]

```

## 用零证据样本检查分类损失 {#usage-dstz.edl.classification_loss}

[`classification_loss` · 查看原理和参数](../../api/edl.md#dstz.edl.classification_loss)

调试二分类训练时，先用零证据和第一类的独热标签，保持正则权重为零。
默认平方误差包含概率的方差，得到 0.6667。改用对数损失后，真类概率为一半，对应 0.6931。
比较不同训练轮次的损失时要固定计算方式。用 NumPy 试 `kind="digamma"` 或非零 `kl_weight`
前，先在仓库根目录运行 `python -m pip install -e '.[edl]'` 安装 SciPy。

```pycon
>>> from dstz.edl import classification_loss
>>> round(float(classification_loss([0, 0], [1, 0])), 4)
0.6667
>>> round(float(classification_loss([0, 0], [1, 0], kind="log")), 4)
0.6931

```

## 核对多视图训练中各项损失的总和 {#usage-dstz.edl.multiview_loss}

[`multiview_loss` · 查看原理和参数](../../api/edl.md#dstz.edl.multiview_loss)

下例用 NumPy 计算 digamma 函数，先在仓库根目录运行 `python -m pip install -e '.[edl]'` 安装 SciPy。
同一个样本的多个视图共用一份独热标签，标签里不需要再加视图维度。
例中两个视图都没有证据，各自产生 1 份损失，融合结果再贡献 1，合计 3。
若训练需要批次平均值，在返回结果上按样本取平均即可。

```pycon
>>> from dstz.edl import multiview_loss
>>> round(float(multiview_loss([[0, 0], [0, 0]], [1, 0])), 5)
3.0

```

## 将回归头的原始分数变成有效参数 {#usage-dstz.edl.nig_parameters}

[`nig_parameters` · 查看原理和参数](../../api/edl.md#dstz.edl.nig_parameters)

网络最后一层为每个目标输出四个实数，把这四列一起送入转换。
下例保留了第一列的均值 2。后三列都输入零，转换后形状参数约为 1.6931，精度权重和尺度约为 0.6931。
算预测方差和训练损失时共用这组参数，避免重复转换。

```pycon
>>> from dstz.edl import nig_parameters
>>> bool(nig_parameters([0, 0, 0, 0])[2] > 1)
True
>>> [round(float(value), 4) for value in nig_parameters([2, 0, 0, 0])]
[2.0, 0.6931, 1.6931, 0.6931]

```

## 分开查看观测噪声和均值的不确定性 {#usage-dstz.edl.regression_prediction}

[`regression_prediction` · 查看原理和参数](../../api/edl.md#dstz.edl.regression_prediction)

比较两个回归模型时，用相同单位的目标和已转换的四列参数，分别查看两项方差。
下例的 1.0 只描述均值的后验方差，数据噪声还贡献了 2.0。
若要评估单次观测的预测误差范围，应使用合计为 3.0 的预测方差。

```pycon
>>> from dstz.edl import regression_prediction
>>> float(regression_prediction([0, 2, 3, 4]).epistemic)
1.0

```

## 检查回归预测命中目标时的损失 {#usage-dstz.edl.regression_loss}

[`regression_loss` · 查看原理和参数](../../api/edl.md#dstz.edl.regression_loss)

下例用 NumPy 计算对数伽马函数，先在仓库根目录运行 `python -m pip install -e '.[edl]'` 安装 SciPy。
为每组参数准备一个目标值，先让目标恰好等于预测均值。
下例残差为零，证据惩罚随之消失，预测分布仍有宽度，负对数似然为 0.9808。
要观察正则系数的作用，可把目标改成 1，再比较系数取零和默认值时的结果。

```pycon
>>> from dstz.edl import regression_loss
>>> round(float(regression_loss([0, 1, 2, 1], 0)), 4)
0.9808

```

## 内部实现

这些辅助函数供阅读源码和调试时参考。

### 排查回归参数的列顺序和取值错误 {#usage-dstz.edl._nig_components}

[`_nig_components` · 查看原理和参数](../../api/edl.md#dstz.edl._nig_components)

接入外部模型时，先取一行已转换的参数，检查第三列是否放了形状参数。
示例拆出的第三项为 2，满足计算方差时必须大于 1 的要求。
若这一列还是网络的原始分数，应先用 nig_parameters 转换整行。

```pycon
>>> from dstz.edl import _nig_components
>>> float(_nig_components([0, 1, 2, 1])[2])
2.0

```
