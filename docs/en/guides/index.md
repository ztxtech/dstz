---
title: Install DSTZ and fuse two pieces of evidence in Python
description: Install DSTZ with pip and run your first evidence fusion example. Install optional extras for plotting, PyTorch training, and JAX automatic differentiation as needed.
---

# Installation and quick start

If you already know which problem you need to solve, you can go straight to [the task-oriented guides](functions/index.md).
For example, to see how far two devices disagree, start with [how to compute conflict](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.conjunctive_rule), then jump from the example to the corresponding API entry for the formulas, parameters, and return values.

## Installation

Install a released version with `python -m pip install dstz`. This guide tracks the repository source; to run all the new features, install the current version from the repository root.

```bash
git clone https://github.com/ztxtech/dstz.git
cd dstz
python -m pip install -e .
```

The base package requires Python 3.9 or later and NumPy. The `plot`, `edl`, and `torch` extras also support Python 3.9 or later; the `jax` extra installs JAX 0.8.1 or later, which requires Python 3.11 or later. To run all tutorials, we recommend Python 3.12, and install the extras as needed.

| Purpose | Minimum Python | Install command |
| --- | --- | --- |
| Draw and export evidence plots | 3.9 | `python -m pip install -e '.[plot]'` |
| Compute losses with special functions using NumPy | 3.9 | `python -m pip install -e '.[edl]'` |
| PyTorch training and reading six-view MAT data | 3.9 | `python -m pip install -e '.[torch,edl]'` |
| JAX arrays and automatic differentiation | 3.11 | `python -m pip install -e '.[jax]'` |
| Run all examples in this section | 3.11 | `python -m pip install -e '.[plot,edl,torch,jax]'` |

## First fusion

The radar assigns mass 0.6 to rain and leaves the remaining 0.4 to the two weather outcomes. The ground station has mass 0.3 supporting no rain. First check how much conflict there is between the two forecasts.

[![Radar and station reports overlap in four ways. Rain and no rain conflict with mass 0.18.](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

```pycon
>>> from dstz import Element, Evidence, bel, ds_rule, pl
>>> from dstz.evpiece import conflict_mass
>>> rain, dry = Element({"雨"}), Element({"晴"})
>>> sky = Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conflict_mass(radar, station), 2)
0.18
>>> forecast = ds_rule(radar, station)
>>> round(bel(rain, forecast), 4), round(pl(rain, forecast), 4)
(0.5122, 0.8537)

```

When the two sources are independent, Dempster's rule divides the non-empty masses by `1 − 0.18`. After fusion, the mass that explicitly supports rain is 0.5122. Counting the cases where rain has not been ruled out as well, the upper bound reaches 0.8537.

## Read the API alongside the example

From [the usage of two independent reports](functions/evpiece/dual.md#usage-dstz.evpiece.dual.ds_rule), follow the link to [the API of `ds_rule`](../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule) and check `forecast = ds_rule(radar, station)` item by item.

| What you want to confirm | Which section to read | How to read this call |
| --- | --- | --- |
| Why only two arguments? | `Parameters` | `ev1` and `ev2` receive `radar` and `station`, respectively. `curItem` constructs focal elements with `Element` by default, so it can be omitted. |
| Can the result be used directly as the probability of rain? | `Returns` | `forecast` is a new `Evidence`. Read the mass of a single focal element with `forecast[rain]`, and inspect the range of support for an event with `bel` and `pl`. |
| Why is the denominator 0.82? | Formula and `References` | Substitute the conflict mass `K = 0.18` into `1 − K`. Here both inputs have total mass 1. |
| What if the two devices are completely opposed? | `Raises` | Under total conflict the denominator is zero, and `ds_rule` raises `ValueError`. You can check the conflict with `conflict_mass` first. |

When switching to your own data, first run `Examples` on its own, verify the expected output below the prompt, and then replace the input. Click “View usage” to return to the usage notes for the same function.

## Continue by task

To understand why the formulas are defined this way, read [Evidence theory by hand](tutorial/index.md). [How two messages combine](tutorial/combination.md) explains where the four mass products above come from; then try the case where the same forecast is forwarded twice in [Conflict and source dependence](tutorial/conflict.md).

| What you want to do | Example |
| --- | --- |
| Understand Bel, Pl, and BetP, compare conflict handling, and draw intervals | [Read evidence from a single forecast](evidence.md) |
| Go from the intersection table to element-wise multiplication and combine many reports in batches | [Smets's matrix method and fast combination](matrix.md) |
| Represent order and connectivity, switch array libraries, and compute information quantities | [Sets, permutations, graphs, and numerical backends](structure.md) |
| Infer road conditions from weather, or predict the next time step | [Multivariate inference and state prediction](network.md) |
| Build evidence from network outputs and train classification, regression, and multi-view models | [Training evidential classification and regression models](learning.md) |
| Save sets, permutations, graphs, and explicit zero masses | [Saving and restoring evidence with JSON](serialization.md) |
| Align conflict, discounting, and transform conventions with other libraries | [Migrating from other evidence libraries](coverage.md) |
| Submit a paper DOI and see candidate functions and numerical examples | [Request reproduction of a paper's algorithm](paper.md) |
