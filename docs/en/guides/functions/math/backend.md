# Switch array backends

[`dstz.math.backend` API](../../../api/math/backend.md)

## Confirm which library upcoming computations will use {#usage-dstz.math.backend.get_backend}

[`get_backend` · View principle and parameters](../../../api/math/backend.md#dstz.math.backend.get_backend)

If the array type differs from what you expect, query the backend from within the code block where the computation runs.
The example returns `'numpy'`, showing that NumPy is currently in use. If training must preserve PyTorch gradients,
switch with `use_backend('torch')` before calling numerical functions.

```pycon
>>> from dstz import get_backend
>>> get_backend()
'numpy'

```

## Switch backends only for one computation {#usage-dstz.math.backend.use_backend}

[`use_backend` · View principle and parameters](../../../api/math/backend.md#dstz.math.backend.use_backend)

Put array conversion, model computation, and loss computation in the same `with` block. The example prints `numpy`,
showing that NumPy is used inside the block. Pass `'torch'` when processing PyTorch tensors, or `'jax'` for JAX arrays.
Leaving the block restores the previous setting; arrays already created keep their original type.

```pycon
>>> from dstz import get_backend, use_backend
>>> with use_backend("numpy"):
...     print(get_backend())
numpy

```

## Write the same array operations for multiple backends {#usage-dstz.math.backend.array_namespace}

[`array_namespace` · View principle and parameters](../../../api/math/backend.md#dstz.math.backend.array_namespace)

When extending numerical algorithms, call the current backend's functions through `arrays` inside a `with` block.
In the example, `(1,)` creates a one-element vector, which becomes `[1.0]` when converted to a list.
When using JAX, also place subsequent operations that require double precision inside the block.

```pycon
>>> from dstz.math.backend import array_namespace
>>> with array_namespace() as arrays:
...     print(arrays.ones((1,)).tolist())
[1.0]

```

## Put input data on the device where the model resides {#usage-dstz.math.backend.as_array}

[`as_array` · View principle and parameters](../../../api/math/backend.md#dstz.math.backend.as_array)

Integers read from a list can be passed directly; `[0, 1]` in the example becomes the double-precision `[0.0, 1.0]`.
If the model is on a non-default PyTorch device, switch to `'torch'` and pass `like=features`
so that the new array is placed on the same device as the feature tensor.

```pycon
>>> from dstz.math.backend import as_array
>>> as_array([0, 1]).tolist()
[0.0, 1.0]
>>> as_array([1j], complex_values=True).tolist()
[1j]

```

## Prepare a fixed basis matrix for transformation rules {#usage-dstz.math.backend.constant}

[`constant` · View principle and parameters](../../../api/math/backend.md#dstz.math.backend.constant)

Pass equal-length number lists by row. The example has one outer row with two entries, so its shape is `(1, 2)`.
The result is always a NumPy array. To compute together with model tensors, convert it to the current backend with `as_array`.

```pycon
>>> from dstz.math.backend import constant
>>> constant([[1, 0]]).shape
(1, 2)
>>> constant([[1, 0]]).tolist()
[[1, 0]]

```

## Compute the log-gamma function in evidential losses {#usage-dstz.math.backend.special_functions}

[`special_functions` · View principle and parameters](../../../api/math/backend.md#dstz.math.backend.special_functions)

When writing classification or regression losses, first select the backend matching the model, then obtain `gammaln` or `digamma` from that module.
The example performs a self-check with `1.0`: the gamma function is 1, so its logarithm is `0.0`.
If the default backend reports that SciPy is missing, install `dstz[edl]`.

```pycon
>>> from dstz.math.backend import as_array, special_functions
>>> special_functions().gammaln(as_array([1.0])).tolist()
[0.0]

```

## Check for non-positive numbers before taking a logarithm {#usage-dstz.math.backend.checked}

[`checked` · View principle and parameters](../../../api/math/backend.md#dstz.math.backend.checked)

Generate a condition array from the input itself, then pass the returned value to subsequent computations. In the example, the only value `1.0`
is greater than zero, so the original value is retained. Eager execution raises the given error message on zero, while under JAX tracing you should check for `NaN` in the result.

```pycon
>>> from dstz.math.backend import as_array, checked
>>> data = as_array([1])
>>> checked(data, data > 0, '需要正数').tolist()
[1.0]

```
