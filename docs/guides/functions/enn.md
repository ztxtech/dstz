# 从原型距离得到质量

[`dstz.enn` 的 API](../../api/enn.md)

## 查看原型意见相反时的全集质量 {#usage-dstz.enn.prototype_masses}

[`prototype_masses` · 查看原理和参数](../../api/enn.md#dstz.enn.prototype_masses)

先对齐样本与原型的特征尺度，再按原型的行顺序填写隶属度、可靠度和精度。
例中样本与第一个原型重合，可靠度只有 0.5，因此还有一半质量留给全集。
加入一个同样可靠但支持另一类的原型后，两类和全集各占约三分之一，最后一项表示仍无法区分两类的质量。

```pycon
>>> from dstz.enn import prototype_masses
>>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
[0.5, 0.0, 0.5]
>>> masses = prototype_masses([0], [[0], [0]], [[1, 0], [0, 1]], [0.5, 0.5], [1, 1])
>>> [round(float(value), 4) for value in masses]
[0.3333, 0.3333, 0.3333]

```
