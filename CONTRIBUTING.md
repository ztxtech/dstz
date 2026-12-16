# Contributing to dstz

`dstz` is a Python library for Dempster-Shafer theory, random permutation sets, random graph sets, and evidential deep learning. Contributions of code, tests, documentation, and reproducible bug reports are welcome.

## Before you start

- Open an issue or discussion before changing public APIs, workflows, or large parts of the architecture. Small fixes and documentation improvements can go straight to a pull request.
- The default branch is `main`. Open pull requests against `main` and keep each change focused.
- Do not include credentials, tokens, or private data in commits, logs, or issue reports.

## Development setup

Run commands from the repository root. The base package requires Python 3.9 or newer and NumPy.

```bash
python -m pip install -e . pytest
python -m pytest
```

Optional features use the extras declared in `pyproject.toml`:

```bash
python -m pip install -e '.[edl,plot,torch,jax]'
```

The full verification environment also installs the documentation requirements and the independent reference libraries. See [Development environment and workflow](docs/development/index.md) for the complete command list.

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

Tests that need optional backends or reference libraries are skipped when those dependencies are not installed. Run the relevant checks before opening a pull request that touches those areas.

## Documentation changes

- Write user-facing API docstrings in Google style with `Usage:`, `Args:`, `Returns:`, `References:`, and `Examples:` sections as required by `tests/test_documentation.py`.
- API and usage pages are generated from the source. After changing a module, run:

  ```bash
  python mkgenerate/generate_docs.py dstz --sync
  python mkgenerate/generate_docs.py dstz --check
  ```

- Hand-written guides and tutorial pages live under `docs/`. Update the relevant navigation in `mkdocs.yml` or `mkgenerate/mkinfo.json` when adding pages.
- Build documentation with `python -m mkdocs build --strict`.

## Paper reproduction requests

To ask for a function based on a published paper, open an issue with the paper reproduction template and provide the DOI and the target formula or algorithm. The `paper.yml` workflow saves its candidate patch and test output as an Actions artifact for maintainer review. Contributors should not add arbitrary download URLs or attach copyrighted PDFs.

## Pull requests

Use the pull request template and include:

- A summary of the change and a link to the related issue or discussion.
- Tests for new or changed behavior, or an explanation when behavior is not changed.
- Documentation updates when public behavior or examples change.
- The verification commands you ran and their results.

The required `CI gate` check runs the test, numerical, package, and documentation jobs. All four jobs must pass before a pull request is merged.

## License

By contributing, you agree that your contributions are licensed under the MIT License in this repository.
