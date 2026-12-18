---
title: Python Library Documentation and Tutorials
image: assets/weather.png
---

# ![ZTX Tech](assets/dstz.png) DSTZ Evidence Theory {#dstz .dstz-title}

[![Python 3.9+](assets/python.png)](guides/index.md)
[![Package on PyPI](assets/package.png)](https://pypi.org/project/dstz/)
[![MIT License](assets/license.png)](https://github.com/ztxtech/dstz/blob/main/LICENSE)
[![Source on GitHub](assets/source.png)](https://github.com/ztxtech/dstz)
{: .dstz-badges }

A weather station has 0.42 in evidence supporting rain and 0.18 supporting no rain; the remaining 0.40 cannot yet distinguish between the two. How should this information be retained? When another device gives the opposite judgment, how should the conflict be computed?

[![Weather station with 0.42 for rain, 0.40 for either outcome and 0.18 for no rain](assets/weather.png){ .lesson-figure }](assets/weather.png)

Start with [a weather forecast](guides/evidence.md), use DSTZ in Python to compute the belief interval, compare [the Dempster–Shafer evidence combination rule](guides/tutorial/combination.md), and then plot the result. You can also use [random permutation sets and random graph sets](guides/tutorial/graphset.md) to preserve order and connectivity, or [evidential deep learning](guides/tutorial/deep.md) to estimate predictive uncertainty.

For systematic study, begin with [Learning Evidence Theory by Doing](guides/tutorial/index.md). First explain how two records that both report a 50% probability of rain can differ, then follow the examples through to the function implementations. Finally, find a duplicate message that changes the decision in the [delivery experiment](guides/tutorial/lab.md).

Search the [Evidence Theory Method Library](https://ztxtech.github.io/dstz/en/) by paper or function name to examine original figures and tables, mathematical derivations, and function implementations, and to copy Python examples and tests. Try starting with [evidential deep learning classification](https://ztxtech.github.io/dstz/en/#method/edl), select predecessors, successors, and similar tags in the [paper lineage graph](https://ztxtech.github.io/dstz/en/#map/edl), and compare classic and recent papers across directions. You can also browse the [chronology by tag](https://ztxtech.github.io/dstz/en/#map/all) or search the [daily-updated paper library](https://ztxtech.github.io/dstz/en/#papers).

| Entry | What you can find here |
| --- | --- |
| [Tutorial](guides/tutorial/index.md) | Work through the exercises in *Learning Evidence Theory by Doing*, trace the [research lineage](guides/tutorial/traditions.md), and explore the [30 chapters of the classic collection](guides/tutorial/classics.md) and [topic papers](guides/tutorial/papers.md) |
| [User documentation](guides/index.md) | Installation and quick start, or [find functions by task](guides/functions/index.md) to see how to prepare inputs, choose options, and read outputs |
| [API](api/index.md) | Look up function signatures, parameters, return values, exceptions, and usage examples by module |
| [Development documentation](development/index.md) | Code layering, backend extensions, algorithm provenance, reproduction experiments, testing, and documentation maintenance |
