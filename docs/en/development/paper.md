# Reviewing patches generated from papers

See [Applying to reproduce a paper’s algorithm](../guides/paper.md) for the submission process. Each run handles one DOI, and candidate code is kept only in Actions artifacts. The workflow has no permission to write to the repository, post comments, merge, or publish.

When reading the original paper, check the [research branch index](../guides/tutorial/index.md#branches). If the paper introduces a research direction not yet covered by the course, add an exercise as described in [Extending research branches from papers](index.md#research-branches). You can take this step from the original paper even if generation of the candidate patch fails or an equivalent implementation already exists.

## Checking numerical values against the original paper

1. In `report.json`, verify `run_id` against the ID at the end of the Actions run URL. `run_attempt` indicates the attempt number for this run. Also check `base`, `doi`, `host`, `pdf_sha256`, and the PDF page numbers. Page numbers count from the first page of the file. When `layout_fractions` is present, open the original PDF and check each numerator and denominator. If a preprint has been revised, compare the file digest first, then check whether any formulas have changed.
2. Read the functions and two worked examples in `candidate.patch`. Confirm conventions such as the empty set, the full set, conflict, normalization, and the base of logarithms. When a numerical vector represents a powerset, indices are subset bitmasks, and index 0 corresponds to the empty set. Recompute the expected values using examples from the original paper or an independent derivation. The function and worked examples come from the same model and may share the same error.
3. In an isolated working directory, check the scope of the patch and confirm that it adds only `dstz/paper_*.py` and `tests/test_paper_*.py`. Do not run the patch on your machine until the review is complete.
4. Compare with the existing API. When an equivalent implementation already exists, prefer adding an independent worked example. When a new function is needed, choose its module according to [Architecture and extension](architecture.md), route batch computations through `dstz.math.backend`, and add tests for boundaries, exceptions, and backend consistency. Add usage examples to the user documentation, generate the API pages as described in [Maintaining documentation and publishing](documentation.md), and verify navigation.

Step 3 can be performed with these two commands to inspect the patch scope and check whether it applies. Neither command writes to the working tree.

```bash
git apply --stat candidate.patch
git apply --check candidate.patch
```

## Workflow stages

| Stage | Processing and restrictions | Troubleshooting |
| --- | --- | --- |
| Request | `scripts/paper_request.py` reads the DOI and target from the event file. The DOI field in the form is authoritative. Edits unrelated to the form are skipped directly | Compare with the form label and check whether there are multiple distinct DOIs |
| `download` | `scripts/paper_source.py` recognizes arXiv DOIs and queries [OpenAlex](https://developers.openalex.org/) for open locations of other DOIs. It accesses only allowed HTTPS sites, checks public addresses at each redirect hop, and limits PDFs to 32 MiB | Verify the open version, service rate limits, and domains. Do not add arbitrary URLs to the downloader |
| `extract` | `pdftotext` extracts the first 100 pages. `scripts/paper_text.py` selects at most 9500 characters based on clues such as the target, method, and examples. When a single equation number identifies a unique location, it uses only an excerpt from the corresponding page and writes the page number and equation number into the generation constraints | Check `pages` and `equation`. If the page number is ambiguous, verify an excerpt spanning multiple pages. If the specified number cannot be identified, the method name from the original paper can be used instead |
| `model` | Uses [llama.cpp b6500](https://github.com/ggml-org/llama.cpp/releases/tag/b6500) and [Qwen3 4B Instruct 2507](https://ollama.com/library/qwen3) for CPU inference. The workflow verifies the SHA-256 of the program and GGUF | Check downloads, checksums, exit codes, and timeouts. Reverify sources and digests when updating dependencies |
| `validate` | `scripts/paper_draft.py` checks page numbers, equation numbers, or phrases from the original text, restricts the syntax of the function body, and constructs two assertions using numerical constants. Scalars and one-dimensional numerical lists are supported; booleans are excluded from tests. The two expected values must be distinguishable within the test tolerance | `validation_errors` records the specific field or truncation position. When the model clearly cannot find supporting evidence, validation stops |
| `pytest`, `failed`, `review` | `scripts/paper_workflow.py` runs the two tests in a temporary copy. Unfinished execution, failure, and pending human review correspond to these three states, respectively | When a test fails, inspect `pytest.txt`. Do not replace manually computed expected values with function outputs |

When converting a PDF to text, fraction bars may disappear. `fraction_hints` requires the equation number to appear only once in the page excerpt, whitespace to the right of the equals sign, and the numerator and denominator to be aligned in the same column. Two simple fractions may appear side by side. If a line also contains other operations or body text, the workflow keeps only the original text to avoid truncating `K / S + 1` to `K / S`. If the excerpt ends in the middle of the denominator line, a trailing ellipsis indicates that the line is incomplete, and the workflow omits the fraction hint. The model and the reviewer see the same fraction hints.

`attempt` indicates the number of model generations within the current run, with at most 660 seconds of inference per attempt. If the first output is truncated, the workflow discards the incomplete content and asks the model to shorten its response. If the first draft has a formatting error, the model corrects it based on the reported field. The two cases share a maximum of one retry, and test output is not passed back to the model.

When checking a worked example, first read `inputs` in parameter order. If the function accepts only one `list[float]`, both `[2, 0]` and `[[2, 0]]` mean passing one vector. Two scalar parameters are passed as `[2, 0]`. If repeated escaping of newline characters makes the function body unparsable, the newlines are restored first and then the same syntax and parameter checks are run. Diagnostics distinguish syntax errors, undefined variables, parameter rewriting, and missing return values.

PDF conversion, inference, and testing each use a network-isolated, unprivileged, read-only container. Only the input directory for that stage is mounted, and memory, process count, and run time are limited. The test container receives only package source and candidate files. Temporary PDFs, excerpts, models, and repository credentials do not enter the review package.

## Verification and rerunning

Offline tests cover events, open sources, excerpts, patches, and container parameters, using hand-written fixtures to simulate external processes. Real inference requires running the workflow on GitHub’s default branch. Maintainers can trigger it manually without opening a public issue.

```bash
python -m pytest tests/test_paper*.py
gh workflow run paper.yml --ref main -f doi=10.48550/arXiv.1806.01768 \
  -f focus="Equation (1) uncertainty mass u. One list[float] evidence vector as input, return just u. Compare a nonzero example [2,0] and the zero-evidence boundary [0,0]."
gh run list --workflow paper.yml --event workflow_dispatch --limit 3
```

Open the corresponding run and verify its status and artifacts. Artifacts from manual runs use the run number in place of the issue number. When rerunning the same task, distinguish artifacts by the run count.
