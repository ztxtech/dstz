# Development Environment and Workflow

Run the following commands from the repository root. Basic tests require only NumPy and pytest. Combined tests for the three backends, plotting, documentation, and independent reference libraries are recommended on Python 3.12.

```bash
python -m pip install -e . pytest
python -m pytest
```

## Full Validation

```bash
python -m pip install -e '.[edl,plot,torch,jax]' pytest -r docs/requirements.txt
python -m pip install pybelief==0.1.0 \
  'py-dempster-shafer @ git+https://github.com/reineking/pyds.git@30d669c5826366031ae820623e18f0546a3fa3d6'
export MPLBACKEND=Agg JAX_PLATFORMS=cpu
python -m pytest -rs
python -m pytest --doctest-modules dstz mkgenerate/generate_docs.py
python -m pytest --doctest-glob='*.md' docs/guides docs/development
python mkgenerate/generate_docs.py dstz --check
python -m mkdocs build --strict
```

`-rs` lists skipped tests and their reasons. With only the base package installed, tests for optional backends and reference libraries are skipped. Before submitting changes that touch these modules, rerun in an environment with the corresponding dependencies installed.

## Extending Research Branches from Papers {#research-branches}

When reading works in the paper library, handling reproduction requests, or consulting another paper, first state the question the paper answers in one sentence, then compare it with the [research branches of Hands-On Learning](../guides/tutorial/index.md#branches). A single source can yield a new branch. Classic collections, method libraries, and existing APIs are only entry points for finding related content.

Whenever you encounter a locatable formula, algorithm, or proposition, record it according to the [source annotation method](documentation.md#paper-methods), and check how far the current implementation and tutorial cover it.

For example, the existing course discusses which elements are in a set. If a paper further asks “how does the order of the same members affect support?”, the original set representation discards information needed to answer the question. The [random permutation set](../guides/tutorial/ranking.md) then needs to be introduced. Under the same representation, changing the ranking fusion rule allows a comparative experiment to be added directly in that section.

After confirming a new branch, complete the following in the same update.

1. Add a subsection to an appropriate unit, or create a new unit for a direction that needs a standalone explanation. State the new question, key assumptions, and source citation, and provide a reproducible [comparison exercise](../guides/tutorial/papers.md#extend). Purely theoretical work can be explained with definitions, propositions, or counterexamples; when existing interfaces are insufficient, first demonstrate with hand calculation or basic Python.
2. Add the direction to the research branch table in `docs/guides/tutorial/index.md`, linking directly to the exercise. List representative papers and corresponding exercises in `papers.md`. When adding a unit, update the self-study order and `tutorial_navigation` in `mkgenerate/mkinfo.json` in sync.
3. Sync navigation according to the [documentation maintenance process](documentation.md), run tutorial examples and a strict build, and confirm readers can find the exercise from both the branch table and paper entries.

## Adding an Algorithm

When receiving a DOI from an Issue, first check the original paper, candidate patch, and isolated test results according to the [paper reproduction process](paper.md).

1. First write a minimal hand-calculable example that explains the frame of discernment, the meaning of the empty set, and whether masses are normalized. Add tests for conflict, boundaries, and invalid inputs.
2. Choose a module according to [Architecture and Extension](architecture.md). Reuse focal-element operations and numerical backends, and preserve existing calling conventions.
3. In function documentation, state inputs, return values, exceptions, examples, and formula sources. When comparing with other libraries, record the version, differing conventions, and [scope actually verified](validation.md).
4. Demonstrate a complete task in usage documentation. Sync new modules or navigation changes according to the [documentation maintenance process](documentation.md), check generated differences, and then run full validation.

The continuous integration configuration is in `.github/workflows/ci.yml`. Basic tests cover Python 3.9, 3.11, and 3.13. Python 3.9 uses Ubuntu 24.04 because `actions/setup-python` has no corresponding x64 installation package on Ubuntu 26.04. Numerical tasks use Python 3.12, and documentation tasks use 3.13. Building distribution packages and publishing to PyPI use different workflows.
