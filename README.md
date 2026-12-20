<p align="center">
  <img src="https://raw.githubusercontent.com/ztxtech/dstz/main/docs/assets/logo.png" width="112" alt="DSTZ logo">
</p>

<h1 align="center">DSTZ</h1>

<p align="center">
  <strong>Evidence theory and uncertainty-aware reasoning in Python</strong>
</p>

<p align="center">
  A research-oriented toolkit for representing, combining, learning from, and auditing evidence.
</p>

<p align="center">
  <a href="https://ztxtech.github.io/dstz/">Method library</a> ·
  <a href="https://dstz.readthedocs.io/">Documentation</a> ·
  <a href="https://ztxtech.github.io/dstz/#papers">Paper library</a> ·
  <a href="https://github.com/ztxtech/dstz/discussions">Discussions</a>
</p>

<p align="center">
  <a href="https://pypi.org/project/dstz/"><img src="https://img.shields.io/pypi/v/dstz?logo=pypi&logoColor=white&label=PyPI" alt="PyPI version"></a>
  <a href="https://pypi.org/project/dstz/"><img src="https://img.shields.io/pypi/pyversions/dstz?logo=python&logoColor=white" alt="Python versions"></a>
  <a href="https://github.com/ztxtech/dstz/actions/workflows/ci.yml"><img src="https://github.com/ztxtech/dstz/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI status"></a>
  <a href="https://dstz.readthedocs.io/"><img src="https://readthedocs.org/projects/dstz/badge/?version=latest" alt="Documentation status"></a>
  <a href="https://github.com/ztxtech/dstz/blob/main/LICENSE"><img src="https://img.shields.io/github/license/ztxtech/dstz" alt="MIT license"></a>
  <a href="https://github.com/ztxtech/dstz/stargazers"><img src="https://img.shields.io/github/stars/ztxtech/dstz?style=flat&logo=github" alt="GitHub stars"></a>
  <a href="https://github.com/ztxtech/dstz/network/members"><img src="https://img.shields.io/github/forks/ztxtech/dstz?style=flat&logo=github" alt="GitHub forks"></a>
</p>

<p align="center">
  <a href="https://github.com/ztxtech/dstz/blob/main/README_zh-CN.md">中文</a> ·
  <a href="#research-workflow">Research workflow</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#documentation">Documentation</a>
</p>

## Research workflow

DSTZ is organized around a traceable research workflow.

1. **Frame the question.** Start from the tutorial and state which propositions the evidence is meant to distinguish.
2. **Choose a representation.** Use sets, permutations, graphs, or intervals according to the structure of the observation.
3. **Combine evidence.** Make the fusion rule, conflict handling, normalization, and independence assumptions explicit.
4. **Inspect the result.** Read belief, plausibility, mass, and uncertainty together instead of reducing evidence to a single probability too early.
5. **Reproduce the method.** Follow the paper link, formula annotation, runnable example, and regression test in the method library.

## Quick start

### Installation

~~~bash
python -m pip install dstz
~~~

The base package supports Python 3.9 or later and uses NumPy. The `plot`, `edl`, and `torch` extras also support Python 3.9 or later. The `jax` extra installs JAX 0.8.1 or later, which requires Python 3.11 or later.

~~~bash
python -m pip install 'dstz[plot]'       # Matplotlib, Python 3.9+
python -m pip install 'dstz[edl,torch]'  # SciPy and PyTorch, Python 3.9+
python -m pip install 'dstz[jax]'        # JAX backend, Python 3.11+
~~~

### A first fusion

Two sensors provide opposite evidence about rain. The unresolved mass remains on the full frame instead of being forced into either class.

~~~python
from dstz import Element, ds_rule, edl, use_backend

classes = ["rain", "dry"]
radar = edl.to_evidence([2, 0], classes)
station = edl.to_evidence([0, 2], classes)
combined = ds_rule(radar, station)

print(combined[Element(set(classes))])

with use_backend("numpy"):
    fused = edl.fuse_views([[2, 0], [0, 2]])
    print(edl.dirichlet(fused).probability.tolist())
~~~

For this deliberately conflicting example, one third of the mass stays on the full frame and the two class probabilities are both 0.5. The classic conjunctive_rule keeps empty-set mass, while ds_rule normalizes by non-empty mass and raises ValueError for total conflict.

## Documentation

| Resource | What it provides |
| --- | --- |
| [Hands-On Evidence Theory](https://github.com/ztxtech/dstz/blob/main/docs/guides/tutorial/index.md) | A structured course with derivations, exercises, examples, and research lineages |
| [Usage guides](https://github.com/ztxtech/dstz/blob/main/docs/guides/index.md) | Task-oriented introductions to fusion, networks, learning, visualisation, and JSON I/O |
| [API reference](https://github.com/ztxtech/dstz/blob/main/docs/api/index.md) | Signatures, parameter contracts, return values, exceptions, and runnable examples |
| [Method library](https://ztxtech.github.io/dstz/) | Formula cards, source papers, method relations, figures, tests, and an interactive graph |
| [Paper library](https://ztxtech.github.io/dstz/#papers) | A searchable, regularly updated catalogue with JSON and SQLite snapshots |
| [Developer guide](https://github.com/ztxtech/dstz/blob/main/docs/development/index.md) | Architecture, backend extensions, validation, reproduction, and documentation maintenance |

## Language versions

The documentation site provides Simplified Chinese, English, Japanese, Korean, French, Spanish, German, Portuguese, Russian, and Italian versions. Use the links below to choose a language for the interface, tutorials, and API pages.

| [简体中文](https://github.com/ztxtech/dstz/blob/main/README_zh-CN.md) | English | [日本語](https://github.com/ztxtech/dstz/blob/main/docs/ja/index.md) | [한국어](https://github.com/ztxtech/dstz/blob/main/docs/ko/index.md) | [Français](https://github.com/ztxtech/dstz/blob/main/docs/fr/index.md) |
| --- | --- | --- | --- | --- |
| [Español](https://github.com/ztxtech/dstz/blob/main/docs/es/index.md) | [Deutsch](https://github.com/ztxtech/dstz/blob/main/docs/de/index.md) | [Português](https://github.com/ztxtech/dstz/blob/main/docs/pt/index.md) | [Русский](https://github.com/ztxtech/dstz/blob/main/docs/ru/index.md) | [Italiano](https://github.com/ztxtech/dstz/blob/main/docs/it/index.md) |

## Examples

Run the examples from the repository root so that the local package is importable.

~~~bash
git clone https://github.com/ztxtech/dstz.git
cd dstz
python -m pip install -e .
python -m example.space_example
~~~

| Example | Focus |
| --- | --- |
| [conflict_example.py](https://github.com/ztxtech/dstz/blob/main/example/conflict_example.py) | Fusion under classical evidence conflict |
| [ppt.py](https://github.com/ztxtech/dstz/blob/main/example/ppt.py) | Pignistic probability transformation |
| [moment.py](https://github.com/ztxtech/dstz/blob/main/example/moment.py) | Moments associated with evidence |
| [space_example.py](https://github.com/ztxtech/dstz/blob/main/example/space_example.py) | Power sets, permutation sets, and maximum-entropy distributions |
| [rps_example.py](https://github.com/ztxtech/dstz/blob/main/example/rps_example.py) | Left-intersection fusion for random permutation sets |
| [wang_orthogonal_example.py](https://github.com/ztxtech/dstz/blob/main/example/wang_orthogonal_example.py) | Orthogonal RPS fusion from Wang, Li, and Deng (2024) |

## Research references

The implementation follows the cited papers in the [method library](https://ztxtech.github.io/dstz/). Two representative references are included below.

~~~bibtex
@article{zhan2024generalized,
  title={Generalized information entropy and generalized information dimension},
  author={Zhan, Tianxiang and Zhou, Jiefeng and Li, Zhen and Deng, Yong},
  journal={Chaos, Solitons \& Fractals},
  volume={184},
  pages={114976},
  year={2024},
  publisher={Elsevier}
}
~~~

~~~bibtex
@article{zhan2024random,
  title={Random Graph Set and Evidence Pattern Reasoning Model},
  author={Zhan, Tianxiang and Li, Zhen and Deng, Yong},
  journal={arXiv preprint arXiv:2402.13058},
  year={2024}
}
~~~

For an algorithm-specific implementation, please cite the original paper linked from its method page.

## Contributing

Contributions are welcome. To request an implementation from a paper, open a [paper reproduction request](https://github.com/ztxtech/dstz/issues/new?template=paper.yml) with the title, DOI, and relevant formula numbers. Use [Discussions](https://github.com/ztxtech/dstz/discussions) for questions and ideas, and the issue templates for reproducible bugs or feature requests. Please report security issues through the [private vulnerability form](https://github.com/ztxtech/dstz/security/advisories/new).

## Releases

The latest published package is available on [PyPI](https://pypi.org/project/dstz/). Releases are built from version tags and published through GitHub Actions with PyPI trusted publishing.

For local development:

~~~bash
python -m pip install -e .
~~~

## License

DSTZ is released under the [MIT License](LICENSE).
