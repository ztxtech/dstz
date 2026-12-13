"""数组库的唯一适配入口。稀疏 Evidence 仍使用 Python 浮点数。"""

from collections.abc import Iterator
from contextlib import contextmanager, nullcontext
from contextvars import ContextVar
from importlib import import_module
from types import ModuleType
from typing import Any

import numpy

_MODULES = {"numpy": "numpy", "torch": "torch", "jax": "jax.numpy"}
_BACKEND = ContextVar("dstz_backend", default="numpy")


def get_backend() -> str:
    """查询当前执行上下文使用的数组库。

    Usage:
        确认接下来的计算会用哪个库

        如果数组类型和预期不同，可以先在计算所在的代码块里查询后端。
        示例返回 `'numpy'`，说明当前采用 NumPy。若训练需要保留 PyTorch 的梯度，
        在调用数值函数前用 `use_backend('torch')` 切换。

    **Args:** 无需传参。读取最近一层 `use_backend` 设置的名称。

    Returns:
        str: `numpy`（默认）、`torch` 或 `jax`。

    References:
        本包用 Python [ContextVar](https://docs.python.org/3/library/contextvars.html#contextvars.ContextVar)
        隔离各执行上下文中的后端选择。

    Examples:
        >>> from dstz import get_backend
        >>> get_backend()
        'numpy'
    """
    return _BACKEND.get()


@contextmanager
def use_backend(name: str) -> Iterator[None]:
    """在一个代码块中切换数组库，退出或抛出异常后恢复原选择。

    Usage:
        只为一段计算切换后端

        把数组转换、模型计算和损失计算放在同一个 `with` 块里。示例打印 `numpy`，
        表示块内使用 NumPy。处理 PyTorch 张量时改传 `'torch'`，处理 JAX 数组时传 `'jax'`。
        退出代码块会恢复原来的设置，已经生成的数组保留原类型。

    Args:
        name: `numpy`、`torch` 或 `jax`。后两者按需导入。

    Returns:
        ContextManager[None]: 供 `with` 使用的上下文管理器。退出时恢复进入前的后端。

    Yields:
        None: 进入作用域后即可使用数组运算。

    Raises:
        ValueError: 名称不在支持列表中。
        ImportError: 所选数组库未安装。

    References:
        Python [contextmanager](https://docs.python.org/3/library/contextlib.html#contextlib.contextmanager)
        和 `ContextVar.reset`。支持的后端由 `dstz/math/backend.py @ v0.0.8` 定义。

    Examples:
        >>> from dstz import get_backend, use_backend
        >>> with use_backend("numpy"):
        ...     print(get_backend())
        numpy
    """
    if name not in _MODULES:
        raise ValueError(f"未知后端 {name!r}，可选 {tuple(_MODULES)}")
    try:
        import_module(_MODULES[name])
    except ModuleNotFoundError as error:
        if error.name != name:
            raise
        raise ImportError(f"请先安装 dstz[{name}]") from error
    token = _BACKEND.set(name)
    try:
        yield
    finally:
        _BACKEND.reset(token)


@contextmanager
def array_namespace() -> Iterator[ModuleType]:
    """取得当前数组运算接口，仅在同步计算期间启用 JAX 双精度。

    Usage:
        给多种后端写同一段数组运算

        扩展数值算法时，在 `with` 块里通过 `arrays` 调用当前后端的函数。
        示例的 `(1,)` 创建一个只有一项的向量，转成列表后是 `[1.0]`。
        如果使用 JAX，把需要双精度的后续运算也放在块内。

    **Args:** 无需传参。由 `get_backend()` 决定使用哪个模块。

    Returns:
        ContextManager[ModuleType]: 供 `with` 使用的上下文管理器。

    Yields:
        ModuleType: `numpy`、`torch` 或 `jax.numpy`，默认使用 `numpy`。

    References:
        [JAX 双精度上下文](https://docs.jax.dev/en/latest/_autosummary/jax.enable_x64.html)。
        后端映射见 `dstz/math/backend.py @ v0.0.8`。

    Examples:
        >>> from dstz.math.backend import array_namespace
        >>> with array_namespace() as arrays:
        ...     print(arrays.ones((1,)).tolist())
        [1.0]
    """
    name = get_backend()
    precision = import_module("jax").enable_x64() if name == "jax" else nullcontext()
    with precision:
        yield import_module(_MODULES[name])


def as_array(values: Any, *, like: Any = None, complex_values: bool = False) -> Any:
    """把数值序列或当前后端的张量转换为双精度数组，保留原生求导关系。

    Usage:
        把输入数据放到模型所在的设备上

        从列表读到的整数可以直接传入，示例里的 `[0, 1]` 变成双精度的 `[0.0, 1.0]`。
        如果模型在 PyTorch 的非默认设备上，切到 `'torch'` 后传 `like=features`，
        让新数组与特征张量放在同一设备上。

    Args:
        values: 形状一致的数值序列或当前后端的数组。
        like: 参考数组，Torch 下让新张量跟随其设备。默认 `None` 时沿用
            原张量设备或后端默认设备。NumPy 和 JAX 使用原生放置策略。
        complex_values: 默认 `False` 使用实数，`True` 保留频谱等输入的虚部。

    Returns:
        Any: 形状不变的 `float64` 或 `complex128` 数组。按后端返回 `numpy.ndarray`、
            `torch.Tensor` 或 `jax.Array`，可能与输入共享存储。

    References:
        [NumPy asarray](https://numpy.org/doc/stable/reference/generated/numpy.asarray.html)、
        [PyTorch as_tensor](https://docs.pytorch.org/docs/stable/generated/torch.as_tensor.html)
        和 [JAX asarray](https://docs.jax.dev/en/latest/_autosummary/jax.numpy.asarray.html)。

    Examples:
        >>> from dstz.math.backend import as_array
        >>> as_array([0, 1]).tolist()
        [0.0, 1.0]
        >>> as_array([1j], complex_values=True).tolist()
        [1j]
    """
    with array_namespace() as arrays:
        dtype = arrays.complex128 if complex_values else arrays.float64
        if get_backend() == "torch":
            if isinstance(values, numpy.ndarray) and any(stride < 0 for stride in values.strides):
                values = values.copy()
            device = None if like is None else like.device
            return arrays.as_tensor(values, dtype=dtype, device=device)
        return arrays.asarray(values, dtype=dtype)


def constant(values: list) -> numpy.ndarray:
    """构造与后端选择无关的旧版 NumPy 矩阵常量。

    Usage:
        为变换规则准备固定的基矩阵

        按行传入等长的数字列表。示例外层只有一行，行内有两项，所以形状是 `(1, 2)`。
        这里得到的始终是 NumPy 数组。要和模型张量一起计算时，再用 `as_array` 转到当前后端。

    Args:
        values: 行长度一致的二维数字列表。

    Returns:
        numpy.ndarray: 二维数组，类型由 NumPy 根据各元素共同推断。

    References:
        [numpy.array](https://numpy.org/doc/stable/reference/generated/numpy.array.html)。
        本包用它定义 `BFRM` 和 `QFRM` 两个基矩阵。

    Examples:
        >>> from dstz.math.backend import constant
        >>> constant([[1, 0]]).shape
        (1, 2)
        >>> constant([[1, 0]]).tolist()
        [[1, 0]]
    """
    return numpy.array(values)


def special_functions() -> ModuleType:
    """取得当前后端的可微特殊函数，NumPy 路径按需加载 SciPy。

    Usage:
        在证据损失里计算对数伽马函数

        写分类或回归损失时，先选择与模型一致的后端，再从该模块取 `gammaln` 或 `digamma`。
        示例用 `1.0` 自检，伽马函数值为 1，所以对数为 `0.0`。
        默认后端若提示缺少 SciPy，请安装 `dstz[edl]`。

    **Args:** 无需传参。使用当前后端。默认的 NumPy 路径需要安装 `dstz[edl]`。

    Returns:
        ModuleType: `scipy.special`、`torch.special` 或 `jax.scipy.special`，
            提供 `digamma` 和 `gammaln`。

    Raises:
        ImportError: NumPy 后端缺少可选的 SciPy 依赖。

    References:
        [SciPy](https://docs.scipy.org/doc/scipy/reference/special.html)、
        [PyTorch](https://docs.pytorch.org/docs/stable/special.html)
        与 [JAX](https://docs.jax.dev/en/latest/jax.scipy.html#module-jax.scipy.special) 的特殊函数接口。

    Examples:
        >>> from dstz.math.backend import as_array, special_functions
        >>> special_functions().gammaln(as_array([1.0])).tolist()
        [0.0]
    """
    modules = {"numpy": "scipy.special", "torch": "torch.special", "jax": "jax.scipy.special"}
    try:
        return import_module(modules[get_backend()])
    except ModuleNotFoundError as error:
        if error.name != "scipy":
            raise
        raise ImportError("NumPy 的特殊函数需要安装 dstz[edl]") from error


def checked(values: Any, valid: Any, message: str) -> Any:
    """校验张量取值，在 JAX 跟踪期间用 NaN 标记无效分量。

    Usage:
        在取对数前排查非正数

        用输入本身生成条件数组，再把返回值交给后续计算。示例中唯一的值 `1.0` 大于零，
        所以原值保留。即时计算遇到零会抛出给定的错误消息，JAX 跟踪时则应检查结果中的 `NaN`。

    Args:
        values: 待检查的浮点数组。
        valid: 支持 `.all()`、能广播到输入形状的后端布尔数组。
        message: 即时执行时的错误说明。

    Returns:
        Any: 与 `values` 同形的浮点数组，即时执行通过时返回原对象。
            JAX 跟踪条件时，无效位置为 `NaN`。

    Raises:
        ValueError: 即时执行时有任意分量无效。

    References:
        [JAX 跟踪机制](https://docs.jax.dev/en/latest/tracing.html)。
        用 `NaN` 标出无效分量是本包的处理约定。

    Examples:
        >>> from dstz.math.backend import as_array, checked
        >>> data = as_array([1])
        >>> checked(data, data > 0, '需要正数').tolist()
        [1.0]
    """
    if get_backend() == "jax" and isinstance(valid, import_module("jax").core.Tracer):
        with array_namespace() as arrays:
            return arrays.where(valid, values, arrays.nan)
    if not valid.all():
        raise ValueError(message)
    return values
