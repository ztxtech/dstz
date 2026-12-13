"""数组库的唯一适配入口。稀疏 Evidence 仍使用 Python 浮点数。"""

from contextlib import contextmanager, nullcontext
from contextvars import ContextVar
from importlib import import_module
from types import ModuleType
from typing import Any, Iterator

import numpy

_MODULES = {"numpy": "numpy", "torch": "torch", "jax": "jax.numpy"}
_BACKEND = ContextVar("dstz_backend", default="numpy")


def get_backend() -> str:
    """查询当前执行上下文使用的数组库。

    Returns:
        str: `numpy`（默认）、`torch` 或 `jax`。

    Examples:
        >>> get_backend()
        'numpy'
    """
    return _BACKEND.get()


@contextmanager
def use_backend(name: str) -> Iterator[None]:
    """在一个代码块中切换数组库，退出或抛出异常后恢复原选择。

    Args:
        name: `numpy`、`torch` 或 `jax`。后两者按需导入。

    Returns:
        Iterator[None]: 由 `with` 管理的后端作用域。

    Yields:
        None: 进入作用域后即可使用数组运算。

    Raises:
        ValueError: 名称不在支持列表中。
        ImportError: 所选数组库未安装。

    Examples:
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

    Returns:
        Iterator[ModuleType]: 进入和退出数值计算的上下文管理器。

    Yields:
        ModuleType: NumPy、PyTorch 或 JAX NumPy，支持公共数组运算。

    Examples:
        >>> with array_namespace() as arrays:
        ...     print(arrays.ones((1,)).tolist())
        [1.0]
    """
    name = get_backend()
    precision = import_module("jax").enable_x64() if name == "jax" else nullcontext()
    with precision:
        yield import_module(_MODULES[name])


def as_array(values: Any, *, like: Any = None) -> Any:
    """把实数序列或当前后端的张量转换为双精度数组，保留原生求导关系。

    Args:
        values: 形状一致的实数序列或当前后端的数组。
        like: 参考数组，Torch 下让新张量跟随其设备。默认 `None` 时沿用
            原张量设备或后端默认设备。NumPy 和 JAX 使用原生放置策略。

    Returns:
        Any: 形状不变的 float64 数组，可能与输入共享存储。

    Examples:
        >>> as_array([0, 1]).tolist()
        [0.0, 1.0]
    """
    with array_namespace() as arrays:
        if get_backend() == "torch":
            if isinstance(values, numpy.ndarray) and any(stride < 0 for stride in values.strides):
                values = values.copy()
            device = None if like is None else like.device
            return arrays.as_tensor(values, dtype=arrays.float64, device=device)
        return arrays.asarray(values, dtype=arrays.float64)


def constant(values: list) -> numpy.ndarray:
    """构造与后端选择无关的旧版 NumPy 矩阵常量。

    Args:
        values: 行长度一致的二维数字列表。

    Returns:
        numpy.ndarray: 使用输入数据类型的二维数组。

    Examples:
        >>> constant([[1, 0]]).shape
        (1, 2)
    """
    return numpy.array(values)


def special_functions() -> ModuleType:
    """取得当前后端的可微特殊函数，NumPy 路径按需加载 SciPy。

    Returns:
        ModuleType: 提供 `digamma` 和 `gammaln` 的模块。

    Raises:
        ImportError: NumPy 后端缺少可选的 SciPy 依赖。

    Examples:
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

    Args:
        values: 待检查的浮点数组。
        valid: 能广播到输入形状的布尔条件。
        message: 即时执行时的错误说明。

    Returns:
        Any: 合法输入原样返回，跟踪期间无效位置为 NaN。

    Raises:
        ValueError: 即时执行时有任意分量无效。

    Examples:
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
