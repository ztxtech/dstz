# 切换数组后端

[`dstz.math.backend` 的 API](../../../api/math/backend.md)

## 确认接下来的计算会用哪个库 {#usage-dstz.math.backend.get_backend}

[`get_backend` · 查看原理和参数](../../../api/math/backend.md#dstz.math.backend.get_backend)

如果数组类型和预期不同，可以先在计算所在的代码块里查询后端。
示例返回 `'numpy'`，说明当前采用 NumPy。若训练需要保留 PyTorch 的梯度，
在调用数值函数前用 `use_backend('torch')` 切换。

```pycon
>>> from dstz import get_backend
>>> get_backend()
'numpy'

```

## 只为一段计算切换后端 {#usage-dstz.math.backend.use_backend}

[`use_backend` · 查看原理和参数](../../../api/math/backend.md#dstz.math.backend.use_backend)

把数组转换、模型计算和损失计算放在同一个 `with` 块里。示例打印 `numpy`，
表示块内使用 NumPy。处理 PyTorch 张量时改传 `'torch'`，处理 JAX 数组时传 `'jax'`。
退出代码块会恢复原来的设置，已经生成的数组保留原类型。

```pycon
>>> from dstz import get_backend, use_backend
>>> with use_backend("numpy"):
...     print(get_backend())
numpy

```

## 给多种后端写同一段数组运算 {#usage-dstz.math.backend.array_namespace}

[`array_namespace` · 查看原理和参数](../../../api/math/backend.md#dstz.math.backend.array_namespace)

扩展数值算法时，在 `with` 块里通过 `arrays` 调用当前后端的函数。
示例的 `(1,)` 创建一个只有一项的向量，转成列表后是 `[1.0]`。
如果使用 JAX，把需要双精度的后续运算也放在块内。

```pycon
>>> from dstz.math.backend import array_namespace
>>> with array_namespace() as arrays:
...     print(arrays.ones((1,)).tolist())
[1.0]

```

## 把输入数据放到模型所在的设备上 {#usage-dstz.math.backend.as_array}

[`as_array` · 查看原理和参数](../../../api/math/backend.md#dstz.math.backend.as_array)

从列表读到的整数可以直接传入，示例里的 `[0, 1]` 变成双精度的 `[0.0, 1.0]`。
如果模型在 PyTorch 的非默认设备上，切到 `'torch'` 后传 `like=features`，
让新数组与特征张量放在同一设备上。

```pycon
>>> from dstz.math.backend import as_array
>>> as_array([0, 1]).tolist()
[0.0, 1.0]
>>> as_array([1j], complex_values=True).tolist()
[1j]

```

## 为变换规则准备固定的基矩阵 {#usage-dstz.math.backend.constant}

[`constant` · 查看原理和参数](../../../api/math/backend.md#dstz.math.backend.constant)

按行传入等长的数字列表。示例外层只有一行，行内有两项，所以形状是 `(1, 2)`。
这里得到的始终是 NumPy 数组。要和模型张量一起计算时，再用 `as_array` 转到当前后端。

```pycon
>>> from dstz.math.backend import constant
>>> constant([[1, 0]]).shape
(1, 2)
>>> constant([[1, 0]]).tolist()
[[1, 0]]

```

## 在证据损失里计算对数伽马函数 {#usage-dstz.math.backend.special_functions}

[`special_functions` · 查看原理和参数](../../../api/math/backend.md#dstz.math.backend.special_functions)

写分类或回归损失时，先选择与模型一致的后端，再从该模块取 `gammaln` 或 `digamma`。
示例用 `1.0` 自检，伽马函数值为 1，所以对数为 `0.0`。
默认后端若提示缺少 SciPy，请安装 `dstz[edl]`。

```pycon
>>> from dstz.math.backend import as_array, special_functions
>>> special_functions().gammaln(as_array([1.0])).tolist()
[0.0]

```

## 在取对数前排查非正数 {#usage-dstz.math.backend.checked}

[`checked` · 查看原理和参数](../../../api/math/backend.md#dstz.math.backend.checked)

用输入本身生成条件数组，再把返回值交给后续计算。示例中唯一的值 `1.0` 大于零，
所以原值保留。即时计算遇到零会抛出给定的错误消息，JAX 跟踪时则应检查结果中的 `NaN`。

```pycon
>>> from dstz.math.backend import as_array, checked
>>> data = as_array([1])
>>> checked(data, data > 0, '需要正数').tolist()
[1.0]

```
