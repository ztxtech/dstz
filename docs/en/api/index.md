# API index

::: dstz
    options:
      show_source: false
      extra:
        submodules: |
          | Direct member | Type | Purpose |
          | --- | --- | --- |
          | [`dstz.clustering`](clustering.md) | Module | Full-powerset evidential c-means clustering. |
          | [`dstz.core`](core/index.md) | Subpackage | Use `Element` to represent focal elements and `Evidence` to record the mass assigned to each focal element. |
          | [`dstz.edl`](edl.md) | Module | Classification and regression outputs, per-sample losses, and DST conversion for evidential deep learning. |
          | [`dstz.element`](element/index.md) | Subpackage | Represent focal elements using sets, permutations, or directed graphs, and compare and combine them according to their respective rules. |
          | [`dstz.enn`](enn.md) | Module | Compute support from distances between samples and prototypes, and fuse it into one mass assignment. |
          | [`dstz.evpiece`](evpiece/index.md) | Subpackage | Combination, decomposition, transformation, and sampling operations organized by evidential semantics. |
          | [`dstz.math`](math/index.md) | Subpackage | Query support for events, transform mass vectors in batches, compute entropy and information, and select the numerical backend. |
          | [`dstz.serialization`](serialization.md) | Module | Versioned JSON text for sparse evidence. |
          | [`dstz.visualization`](visualization.md) | Module | Display belief intervals for set evidence and the structure of permutation and graph focal elements. |
