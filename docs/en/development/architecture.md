# Architecture and Extension

## Which Modules One Piece of Evidence Passes Through

Take two weather forecasts as an example. `Element({"雨"})` determines the meaning of an event, and `Evidence` records the mass it receives. `ds_rule` intersects focal elements, accumulates products of masses, and normalizes by the sum of non-empty masses. If permutations are used instead, the intersection of permutations determines whose order is retained. The steps that combine masses can still be reused.

| Responsibility | Module | Convention to preserve when extending |
| --- | --- | --- |
| Events and distributions | [atom](../api/core/atom.md), [distribution](../api/core/distribution.md) | A key's value determines equality. Do not modify a key after inserting it into a dictionary. Weights use floating-point numbers, and each algorithm checks its own normalization requirements |
| Focal-element structures | [combination](../api/element/combination.md), [permutation](../api/element/permutation.md), [graph](../api/element/graph.md) | Sets, permutations, and graphs have different empty values and intersection operations. Tuple atoms of a product frame are placed inside a set |
| Evidence operations | [evpiece](../api/evpiece/index.md) | Unary and binary operations reuse `combine_focals`. The rule determines whether conflict is retained, normalized, or redistributed |
| Numerical representation | [transforms](../api/math/matrix/transforms.md), [backend](../api/math/backend.md) | The last axis of an array encodes subsets in one common atom order, and leading dimensions are used for batches. Differences between numerical libraries are confined to the backend |
| Learning | [EDL](../api/edl.md), [ENN](../api/enn.md), [ECM](../api/clustering.md) | Distinguish three outputs: categorical evidence, mass on a single class plus the full set, and complete powerset mass |
| Serialization and plotting | [serialization](../api/serialization.md), [visualization](../api/visualization.md) | JSON records focal-element types and weights. Plotting loads Matplotlib on demand |

## How to Add a Numerical Backend

Array algorithms obtain the array namespace, double-precision conversion, and special functions through `dstz.math.backend`. The current backend is stored in a `ContextVar`, and `use_backend` restores the previous choice on exit. Even if an exception is raised inside the code block, the outer setting remains in effect.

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

When adding a backend, register its name in `dstz/math/backend.py` and handle differences in devices, precision, broadcasting, and special functions in the same module. Upper-level algorithms that use the common operators need no changes. `tests/test_backend.py` checks where numerical libraries are imported within the package, context restoration, and consistency between sparse and array results. New backends must also add corresponding gradient and batch tests.

Sparse `Evidence` stores Python floats. `mass_vector` encodes it into an array, and `from_mass_vector` and `edl.to_evidence` convert a single result back into an object. Training losses should use tensors directly; after conversion back to objects, gradients cannot propagate along that path.

## How Local Elimination Preserves Conflict

[Network inference](../api/evpiece/network.md) represents a multivariate focal element as a set of allowed assignments. To eliminate a variable, first join the factors that contain that variable, require all columns with the same name to be equal, then delete the column and merge focal elements with the same projection. Variables are processed in order of first appearance, and return values are ordered by the query.

An independent component with no columns left still has two outcomes. `{()}` means that a compatible assignment exists, while the empty set means none exists. Dropping the component would underestimate conflict. When raw masses are required, joining uses mass products. When normalization is required, the empty set cannot become non-empty again, so it can be discarded in advance. Non-empty paths accumulate in the logarithmic domain, and finally the maximum log mass is subtracted before exponentiation, avoiding misclassifying extremely small compatible masses as zero.
