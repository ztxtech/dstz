# `dstz.math` package

::: dstz.math
    options:
      show_source: false
      extra:
        submodules: |
          | Direct member | Type | Purpose |
          | --- | --- | --- |
          | [`dstz.math.backend`](backend.md) | Module | The single adapter entry point for array libraries. Sparse Evidence still uses Python floating-point numbers. |
          | [`dstz.math.func`](func.md) | Module | Belief function Bel, plausibility function Pl, and commonality function Q in evidence theory. |
          | [`dstz.math.matrix`](matrix/index.md) | Subpackage | Write mass assignments as vectors in subset order and compute evidence transformations, combinations, discounting, and spectra in batch. |
          | [`dstz.math.stat`](stat/index.md) | Subpackage | Compute focal-element information content, moments, and Deng entropy, and construct maximum-entropy distributions over sets or permutations. |
