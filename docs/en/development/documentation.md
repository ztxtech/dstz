# Maintaining documentation and publishing

## Where changes belong

| Content | Editing location | Synchronization |
| --- | --- | --- |
| Tutorials | `docs/guides/tutorial/` | Organize chapters in `tutorial_navigation` as a course, with the course entry first |
| User documentation | How-to guides under `docs/guides/` | Start from a concrete problem and provide complete steps. Add new pages to `guide_navigation` |
| Function guides | `Usage:` and `Examples:` in `dstz/` | Generate `docs/guides/functions/` automatically. Configure Chinese module titles in `usage_titles` |
| API | Module and function docstrings under `dstz/` | Use Google style, keeping types, options, return values, exceptions, and `Examples` consistent with signatures. The generator maintains `docs/api/` |
| Development documentation | `docs/development/` | Document module boundaries, algorithm sources, validation methods, and engineering workflows. Add new pages to `development_navigation` |

`docs/index.md` is only a guide. The repository and distribution package use `README.md`. The source for the site theme, navigation, and documentation dependencies is `mkgenerate/mkinfo.json`; its generated outputs are `mkdocs.yml`, `docs/requirements.txt`, the function guides, and the API pages.

## Function documentation

Each class, function, and method has one usage entry, including private and local functions. Re-exported aliases of the same object share the entry at the definition site. Compare the [usage](../guides/functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.conjunctive_rule) and [API](../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule) for the same function.

Add `Usage:` after the purpose and principles in a Google-style docstring and before the parameter table. Its first line is a self-contained task title; after a blank line, explain when to use the function, how to prepare inputs, and how to read the actual output of the example. Write example code only in `Examples:`; both sections share it.

```text
Usage:
    保留两台设备的分歧

    先查看合取结果中的空集质量。示例中第一台只支持 A，第二台有 0.75 的质量
    只支持 B，所以空集上的 0.75 就是两者发生冲突的份额。
```

The usage page extracts the task description from `Usage:` and appends the interactive transcript from `Examples:`. The API page uses templates under `docs/templates/` to turn `Usage:` into a link to that entry. Both locate entries by the defining module and object name, so changing a Chinese title does not change the link.

1. The first sentence states the purpose. Define symbols before the algorithm and then give the formula consistent with the implementation. Docstrings containing LaTeX begin with `r"""`. Use `$...$` for inline formulas and start and end display formulas with `$$` on separate lines, leaving blank lines before and after and aligning to the left edge of the prose. Indenting by four additional spaces turns text into a code block.
2. `Args:` explains each parameter’s meaning, range, default behavior, and all finite options. Types may be written in the signature or after parameter names in parentheses. If the only parameter is `self` or there are no parameters, write `**Args:** 无需传参。` in the body and describe the object or context used.
3. `Returns:` states the return type and the meaning of each part. Even for in-place operations, state that `None` is returned. Describe shapes, axis order, empty-set mass, normalization, units, devices, and side effects when relevant. The generator supplies `Yields:`, while exceptions belong under `Raises:`.
4. `References:` gives locatable papers, equation numbers, documentation links, or versioned source locations. Explain any adjustments this package makes to the original method. For general utility functions, describe the interfaces and package conventions they rely on.
5. `Examples:` uses `>>>` to show complete imports, concrete inputs, calls, and verifiable outputs. Floating-point results may be rounded appropriately. Demonstrate local functions through their enclosing entry point; the generator appends their descriptions to the end of the module page.

The site uses Arithmatex to parse math markup. MathJax loads from `unpkg.com` and renders formulas as SVG. When viewed offline without a script cache, the page retains the raw TeX. `tests/test_documentation.py` checks parameters against signatures, return values, references, examples, and exported pages. Doctest separately verifies the computed results of examples.

## Multilingual documentation

The site provides Simplified Chinese, English, French, Spanish, German, Portuguese, Russian, Italian, Japanese, and Korean. Simplified Chinese is the default language, and source pages are located directly under `docs/`; the other languages use the same relative paths under `docs/<locale>/`. Language names, site information, and interface text are defined together under `localization` in `mkgenerate/mkinfo.json`.

Maintain the translations of hand-written text in every language alongside the source. When translating headings, descriptions, and table text, preserve code blocks, formulas, link destinations, image paths, explicit anchors, template directives, and citation identifiers. Python docstring translations are stored by module under `docs/i18n/<locale>/docstrings/<module>.json`, keyed by the complete object path of the module, class, method, or function. Keep Google-style section names in English; `Examples` must match the source verbatim because tests execute the examples in it.

Whole-page fallback is disabled for non-default languages. A strict build and tests fail when a page, module catalog, object translation, or interface resource is missing instead of publishing a translated page that still contains Chinese. The build adds validation aliases for shared images and media in each language, so translations can retain the source relative paths while still passing strict link checks. At the end of the build, Material's search index is split by language: the default language uses `search/search_index.json`, while other languages use `<locale>/search/search_index.json`, and both XHR and fetch requests query only the current language's index. Each language also gets its own 404 page; the root 404 keeps the Chinese page and redirects to the matching page when the failed URL has a language prefix.

The generator writes API pages and function usage guides for each language under `docs/<locale>/api/` and `docs/<locale>/guides/functions/`; do not edit them by hand. After adding or removing an object with a docstring, update the language catalogs and the corresponding module pages, then run:

```bash
python mkgenerate/generate_docs.py dstz --sync
python mkgenerate/generate_docs.py dstz --check
python -m pytest tests/test_documentation.py
python -m mkdocs build --strict
```

The build writes the paper wall, paper library, and knowledge graph in Simplified Chinese at the site root and in matching pages under each language directory. Interface text and the display translations for papers, labels, relations, and figure notes live under `data/i18n/gallery/<locale>/`; stable identifiers, matching aliases, formulas, code, and search terms remain in the Chinese source files. Every language page includes a canonical link, links to the other languages, and an entry point to documentation in that language. Switching languages preserves query parameters and the current in-site location. Open method and paper details are also recorded in the query string, so switching languages reopens the same content. When adding display text, fill in all language translations and run `python -m pytest tests/test_gallery.py`.

## Synchronization and checks

Run these commands from the repository root. After changing a module, `Usage:`, `Examples:`, or a local-function description, synchronize and check both columns.

```bash
python -m pip install -e . pytest -r docs/requirements.txt
python mkgenerate/generate_docs.py dstz --sync
python mkgenerate/generate_docs.py dstz --check
python -m pytest tests/test_documentation.py
python -m mkdocs build --strict
```

`--sync` preserves hand-written pages. If an object lacks usage guidance or expected output, or if a generated page loses its corresponding module, the generator reports the location and stops writing. `--check` performs a read-only check of generated files and verifies that each language has the same hand-written page paths and count as the default language; a missing or extra page fails the check. A strict build also checks for Markdown pages missing from navigation, broken page links, and unresolved Python objects.

When changing function behavior, update the tutorials and examples that use it as well. Run the API and Markdown examples as described in [Full validation](index.md) so the documentation does not build successfully while the examples fail to run.

## Standalone export

`-o` exports configuration, the home page, tutorials, user documentation, API pages, development documentation, and illustrations to a standalone directory. The build uses the currently installed package. The command below generates a preview in a temporary directory without modifying `site/` in the repository.

```bash
preview=$(mktemp -d)
python mkgenerate/generate_docs.py dstz -o "$preview"
python -m mkdocs build --strict -f "$preview/mkdocs.yml"
```

When `--config` specifies another configuration that reuses this repository’s tutorials or user documentation, the generator fills in missing `usage_titles`, `markdown_extensions`, `extra_css`, and `extra_javascript` entries from `mkgenerate/mkinfo.json`. If an older configuration still lists *Hands-On Evidence Theory* in `guide_navigation`, move the entire course entry to `tutorial_navigation` and keep the existing page addresses.

On desktop, the long table of contents scrolls within the left sidebar. `docs/stylesheets/sidebar.css` subtracts the top bar’s `2.4rem` and the sidebar’s `1.2rem` top and bottom padding from the viewport height. After upgrading the theme, use [Combining sets, permutations, and graphs](../guides/functions/evpiece/dual.md) to verify that the bottom of the page can scroll to the last table-of-contents item, while also confirming that the drawer menu still opens on mobile.

## Maintaining the project site

The [method library](https://ztxtech.github.io/dstz/en/) and API documentation are built from the same commit. In `example/gallery.yml`, record the citation, interface, variable definitions, LaTeX formulas, and derivations for each method. Examples and tests each import the functions they need and depend only on the base package. Tests use `assert` to verify one independent worked example, and two code blocks print the expected results separately. At build time, the implementation is extracted from the same commit and formulas are converted to MathML.

In `assets/gallery/figures/index.yml`, record verified figure numbers, versions, page numbers, sources, and interpretations. Fill in `image` when the original figure can be displayed; when only a caption or page number is available, keep an entry to the original text. A method card without a figure source displays a formula.

The first face, the paper wall, includes the top 200 most-cited records in the current search corpus, papers actually cited by the MkDocs documentation, `data/paper_methods.yml`, and `example/gallery.yml`, and rule papers. It takes the union of these three groups and sorts by citation count. Cards and filters label only citation tiers: Top 10, Top 20, Top 50, and Top 200. The tiers are cumulative, so a Top 10 paper also belongs to Top 20, Top 50, and Top 200. Card visuals are chosen in order from the original method-library figure, a paper figure, and a paper formula. If none is available, the build generates a reproducible SVG cover; if the original image fails to load, the card falls back to the formula in the browser, and to the cover if there is no formula. Paper formulas are stored in `data/paper_visuals.yml`, keyed by the main record’s `citation` (a DOI or arXiv identifier). Each record contains `formula` (complete LaTeX), optional `preview_formula` (a compact formula for the card), `note` locating it in the original text, and `source` for verification. When a redistributable original image is available, also fill in `image`, `label`, `caption`, `source_url`, `credit`. The build validates keys, LaTeX-to-MathML conversion, HTTPS links, and local image paths.

### Maintaining research tags and paper connections

The [research map](https://ztxtech.github.io/dstz/en/#map) displays the full research knowledge graph by default: all research tags (currently 27) and the paper nodes from the paper wall appear together, while papers not yet assigned to a direction are grouped under “Unclassified papers.” Tags are connected by predecessor, successor, and similarity relations, and paper nodes connect to their directions. Without first selecting a paper or direction, the page supports dragging, zooming, searching, filtering by paper source, switching connection types, and changing layouts. Selecting a tag shows classic papers, the latest papers in the library, and other papers in the same direction; selecting a paper shows visual previews, research directions, related papers, and links to method or paper details. The tag timeline view lets you browse all directions by year. Graph tag data comes from `data/labels.yml`, paper nodes come from the paper wall, and citation descriptions come from `data/relations.yml`; the implementation is in `assets/gallery/graph.js`, and the build embeds the data using `#graph-index`.

Edit `data/labels.yml` to update the graph. Each entry’s English identifier is used for links, while `name` is the display name.

| Field | Maintenance |
| --- | --- |
| `classic` | Choose a representative paper that explains the direction’s core method. Enter a method identifier or a DOI from `data/papers.jsonl`. The graph prefers the publication year stated on the method page; otherwise it uses the citation year. |
| `methods` | Method identifiers that clearly belong to this direction. A method may belong to several directions; include methods used as classic papers here as well. |
| `include` | Optional. For papers whose titles are difficult to classify accurately, enter a list of DOIs from the seed library after verification. |
| `aliases` | Chinese and English names and abbreviations for the same technique, such as `EDL` and `evidential deep learning`. Full aliases are used for search and labeling. |
| `terms` | Phrases for matching titles. Matching ignores case, accents, and hyphens, and considers only phrases separated by commas or semicolons. A match to any phrase adds the paper. Daily new records go through the same rule. |
| `previous` | Direct predecessor tags, representing earlier work to read before studying this direction. The year of a predecessor classic paper must be earlier; the build script fills in successors in reverse. |
| `similar` | Related directions. Enter only one side; the build generates links in both directions. |

The latest papers in the library are selected by descending `published`, using the date precision from the data source. A preprint may precede the formal publication date. For papers with the same tag, records sharing more tags with the selected paper are shown first, then sorted by date. After adding a direction, inspect the matches, especially phrases shared across multiple fields.

Actual citations and method mappings are stored in `data/relations.yml`. A citation points from the cited paper to the citing paper and includes `reference` and `url`. Method mappings contain `note`. Expand “Citations and method mappings” on a method page to inspect the original source. Records not yet matched to tags appear as “Unclassified” and can be searched in the paper library.

### Browsing papers by technique and research problem

The [paper library](https://ztxtech.github.io/dstz/en/#papers) can filter simultaneously by technique, research problem, and year. For example, select [evidential deep learning and fault diagnosis](https://ztxtech.github.io/dstz/en/#papers/edl/faults); click a blue research-direction tag to enter the map, or a green problem tag to view similar tasks. Searching `EDL`, `deep evidential learning`, or “证据深度学习” finds the same identifier, `edl`.

Existing research directions reuse identifiers from `data/labels.yml`. Other techniques and problems go in `data/tags.yml`, with each row containing, in order, an identifier, a category (`technique` or `problem`), a display name, and matching phrases. Before adding one, check existing names and aliases, and append synonyms to the original entry. The build checks for duplicate identifiers and for name conflicts across tags, ignoring case, accents, spaces, and punctuation during comparison. Every build relabels the full library, so vocabulary revisions also update older papers.

Labeling evidence includes verified methods, assigned papers, title phrases, source keywords, and abstract terms. When evidence for a research problem is absent, it may be left empty. In downloaded `papers.json`, the top-level `tags` is the vocabulary, while each paper’s `tags` maps identifiers to labeling evidence. `labels` stores the technique identifiers that can enter the map.

Incremental search extracts multiword phrases from the vocabulary out of abstracts provided by arXiv, OpenAlex, and Crossref. `abstract_terms` stores matched phrases; `abstract:` means that the abstract mentions the concept, possibly in the background or a comparative experiment. To confirm which algorithm a paper proposes or adopts, inspect the original-text location indicated by `paper:`.

After verifying a code link provided by the authors on the paper or project page, write the GitHub repository’s home page into the record’s `repository` field. The paper library supports searching by repository name. Entries not yet associated can be found in SQLite with `WHERE repository IS NULL`.

`papers.sqlite` associates records and tags by `citation`. The composite primary key of `paper_tags` guarantees that a given tag appears at most once for a paper. `tags` records display names and categories, `tag_aliases` stores search aliases, and `sources` stores the most recent successful search date. The query below lists papers using EDL for fault diagnosis and the evidence for each label.

```sql
SELECT p.title, p.published, p.url, tech.evidence, task.evidence
FROM papers AS p
JOIN paper_tags AS tech ON tech.citation = p.citation
JOIN paper_tags AS task ON task.citation = p.citation
WHERE tech.tag_id = 'edl' AND task.tag_id = 'faults'
ORDER BY p.published DESC;
```

Records preserve the bibliographic type, publisher, language, volume and issue, pages, article number, OpenAlex identifier, and method entry supplied by the source. `keywords`, `issn`, `isbn`, and `authors` use JSON arrays. `keywords` retains the classifications or keywords supplied by the source, while normalized tags are queried through `paper_tags`.

### Annotating methods from the original paper {#paper-methods}

Titles and keywords help you choose papers. Once you find a reproducible step in the original paper, record the method in `data/paper_methods.yml`. For example, the 2007 paper by Yang et al. both uses rule activation and discusses several training objectives. Searching `brb-activation` finds the two papers sharing this step, while searching `brb-numerical-training` locates the optimization model for numerical outputs.

1. Check the DOI or arXiv identifier and version in `data/papers.jsonl`. For a new paper, first add the record while retaining both identifiers for the same work. When the chapter and the original publication each have a DOI, cite the version actually read.
2. Reuse an existing method’s `id` in `data/paper_methods.yml` and append `[citation identifier, original-text location and computation]` to `sources`. Write a preprint version as `1806.01768v3`. Start a new method entry otherwise, filling in a unique `id`, `name`, and `branch` from `data/labels.yml`. One paper may support multiple methods. Purely theoretical work may record a definition, proposition, or counterexample. When a new direction appears, also [add a branch and exercise](index.md#research-branches).
3. Fill `api` with the full function name implementing the step. Point `tutorial` to the subsection in Hands-On Evidence Theory that demonstrates the method, such as `reasoning.md#activation`. Use `exercise` when only a special case or partial step is demonstrated. Omit a field when there is no corresponding entry point. Use `python -m pytest tests/test_gallery.py tests/test_documentation.py` to check annotations and examples.

Run `python -m scripts.paper_coverage` locally to check citations and method entry points. `--site` can specify a preview directory containing `papers.json`, and `--resume-pages` can read a published snapshot. Records and annotations are merged by identifier. After a preprint version changes, reread the relevant passage before updating its identifier. When building the project site, `papers.json` and SQLite’s `paper_tags.evidence` retain original-text locations beginning with `paper:`, which can be filtered by method identifier. Each annotation identifies only the source of the listed step.

### Building and daily search

Run the following commands from the repository root. Open `index.html` in the temporary directory to preview the home page. Omit `--refresh` to build the method library offline.

```bash
python -m pytest tests/test_gallery.py
preview=$(mktemp -d)
python -m mkdocs build --strict --site-dir "$preview/docs"
python -m scripts.build_gallery "$preview" --refresh
```

`.github/workflows/pages.yml` publishes when `main` is updated, every day at 02:17 UTC, or when manually run from `main`. The workflow executes every example and test on the page and verifies outputs and API links. `--resume-pages` reads the published `papers.json`, while local runs default to the snapshot in the preview directory. Both are merged with `data/papers.jsonl`, and sources are then searched again for the seven days before their most recent successful date.

arXiv prioritizes revision dates and, when the service is busy, fills in records in batches by first submission date. Crossref searches newly registered DOIs, while OpenAlex searches title phrases by publication date. See `scripts/paper_library.py` for the search terms. Deduplication uses DOI, arXiv identifier, original link, and title plus first-author surname: the formally published version is the main record, while other identifiers for reprints in books or preprints go into `versions`. When titles are rewritten and authors and term sets overlap heavily, `library.consolidate` merges the preprint back. `published` retains the original date precision.

Semantic Scholar fills in citation counts in batches; missing numbers are queried individually through Crossref, and `citation_source` and `cited_at` record the source and statistics date. Conference papers without a DOI or not yet indexed may temporarily have no count, in which case the entry displays only the venue. The paper library sorts by citation count from high to low by default and can be switched to publication time; when an API is rate-limited, the query can be rerun, and `.agents/local/citation-cache.json` records DOIs already queried.

`ccf`, `ccf_type`, and `venue_short` come from `data/venues.yml`, which is generated from the [CCF 2026 recommended list](https://ccf.atom.im/):

```bash
python -m scripts.paper_venues --update
```

Journal matching uses full journal names, meeting names, abbreviations, and aliases. Journals are matched only by exact name or alias to avoid misclassifying “Journal of Advanced Computational Intelligence and Intelligent Informatics” as “Computational Intelligence”; conference names allow a “Proceedings of” prefix and a year prefix. Rankings change with the catalog version; rebuild after updating.

Proceedings without DOIs, such as NeurIPS, ICML, ICLR, and UAI, are added during daily builds through Semantic Scholar’s conference filter. UAI and AISTATS published by PMLR provide only web pages; their records store the original page in `link`, which the site uses as the “Original paper” entry. Other conferences have Crossref DOIs and enter the database as new DOIs appear. For one-time backfilling and cleanup, use:

```bash
python -m scripts.paper_curate --conferences --enrich --merge --rank --write --report
```

The command searches CCF A and B conferences, fills in citations, merges duplicate titles, assigns ranks, and then writes back to `data/papers.jsonl` and updates `.agents/local/paper-duplicates.md`. `--enrich` queries Semantic Scholar in batches, skips a batch when rate-limited, and fills in the remaining entries individually through Crossref.

When a single source fails, keep its old records and search date. Stop publishing if all sources fail or a historical snapshot fails validation. Download the site archive from the most recent successful Pages workflow, extract `papers.json` into the preview directory, and rerun the build command above to recover. New records can request implementation through the [reproduction form](../guides/paper.md).

## Pre-release checks

Read the Docs uses the Python environment specified in `.readthedocs.yaml`, `docs/requirements.txt`, and the committed `mkdocs.yml`. Generated files should be committed with the source. Before publishing a Python package, check the version in `pyproject.toml`, the distribution contents, and installation in a clean environment.

```bash
python -m pip install build twine
python -m build
python -m twine check --strict dist/*
```

The commands above perform only local builds and validation. Tag-based releases and TestPyPI rehearsals are handled by `.github/workflows/publish.yml`; see the repository’s [README publishing instructions](https://github.com/ztxtech/dstz#发布).
