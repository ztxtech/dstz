"""检查项目站可复制示例、题录更新和公开页面的内容。"""

import ast
import html
import json
import re
import shutil
import sqlite3
import subprocess
import sys
import urllib.error
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path
from unittest.mock import Mock

import pytest

pytest.importorskip("yaml")
pytest.importorskip("jinja2")
pytest.importorskip("pygments")

from scripts import build_gallery as gallery
from scripts import gallery_i18n as site_i18n


def test_examples(tmp_path: Path) -> None:
    """在独立解释器中执行从页面实际提取的每个示例，核对输出和原始代码。

    Args:
        tmp_path (Path): pytest 提供的临时站点，API 锚点由夹具提供，正式构建检查真实文档。

    Returns:
        None: 页面示例均可独立运行，论文题名按文本显示。

    Examples:
        ```python
        test_examples(tmp_path)
        ```
    """
    methods = gallery.load_methods()
    assert {m["topic"] for m in methods} == set(gallery.TOPICS)
    for method in methods:
        page, anchor = method["api_path"].split("#")
        path = tmp_path / page / "index.html"
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as stream:
            stream.write(f'<h2 id="{anchor}"></h2>')
    papers = gallery.parse_feed(b"""
        <feed xmlns="http://www.w3.org/2005/Atom">
          <entry><id>http://arxiv.org/abs/2402.13058v2</id>
            <title>&lt;b&gt;Graph&lt;/b&gt;</title><author><name>A &amp; B</name></author>
            <published>2024-02-20T16:00:00Z</published></entry>
        </feed>""")
    gallery.build(tmp_path, papers, "main")
    page = (tmp_path / "index.html").read_text(encoding="utf-8")
    homepage = "https://ztxtech.github.io/dstz/"
    assert f'<link rel="canonical" href="{homepage}">' in page
    metadata = json.loads(page.split('<script type="application/ld+json">')[1].split("</script>")[0])
    assert metadata["url"] == homepage and metadata["programmingLanguage"] == "Python"
    assert f'<meta name="description" content="{html.escape(metadata["description"])}">' in page
    sitemap = ET.parse(tmp_path / "sitemap.xml")
    urls = [item.text for item in sitemap.findall(".//{*}loc")]
    api_urls = {homepage + method["api_path"].split("#")[0] for method in methods}
    homepages = {homepage + config["path"] for config in site_i18n.LOCALES.values()}
    assert sorted(urls) == sorted(api_urls | homepages)
    assert "&lt;b&gt;Graph&lt;/b&gt;" in page and "A &amp; B" in page
    assert "https://arxiv.org/abs/2402.13058v2" in page
    assert "10.48550/arXiv.2402.13058" in page
    assert page.count('class="equation"') == len(methods)
    assert page.count('class="paper-card"') == 1
    assert 'id="paper-dialog"' in page and 'id="wall-data"' in page
    scholars, scholar_meta = gallery.load_scholars()
    assert 'href="#scholars">学者</a>' in page
    assert page.count('data-scholar-card') == len(scholars)
    assert f'更新于 {scholar_meta["date"]}。' in page
    scholar_block = page.split('<section class="scholars"', 1)[1].split(
        '<section class="methods"', 1,
    )[0]
    assert 'Top 50' not in scholar_block and '前 50' not in scholar_block
    assert '按姓名字典序排列，顺序不分先后。' in scholar_block
    for tier in ("10", "20", "50", "200"):
        assert f'data-wall="top-{tier}">Top {tier}</button>' in page
    assert 'data-wall="rule">规则论文</button>' not in page
    assert 'data-wall="docs">MK Docs</button>' not in page
    assert 'data-wall="method">方法示例</button>' not in page
    assert 'id="example-edl"' in page and 'id="example-rgs"' in page
    assert '<link rel="stylesheet" href="graph.css' in page
    assert '<script src="safe-url.js' in page and page.index('safe-url.js') < page.index('graph.js')
    assert page.index('safe-url.js') < page.index('i18n.js') < page.index('graph.js')
    assert '<script src="graph.js' in page and '<div id="knowledge-graph"></div>' in page
    graph_script = (tmp_path / "graph.js").read_text(encoding="utf-8")
    assert '<option value="top-10">Top 10</option>' in graph_script
    assert '<option value="rule">规则论文</option>' not in graph_script
    assert (tmp_path / "safe-url.js").read_text(encoding="utf-8") == (gallery.ASSETS / "safe-url.js").read_text(encoding="utf-8")
    graph_embedded = html.unescape(page.split('<template id="graph-index">')[1].split("</template>")[0])
    graph_data = json.loads(graph_embedded)
    assert set(graph_data["labels"]) == set(gallery.load_labels(methods))
    assert [paper["title"] for paper in graph_data["papers"]] == ["<b>Graph</b>"]
    assert (tmp_path / "graph.js").stat().st_size > 10000 and (tmp_path / "graph.css").exists()
    labels = gallery.load_labels(methods)
    for tag, label in labels.items():
        trail = page.split(f'<template id="trail-{tag}">', 1)[1].split('</template>', 1)[0]
        assert re.findall(r'class="node" data-inspect="([a-z0-9-]+)"', trail) == [
            *label["previous"], tag, *label["next"],
        ]
        assert f'id="reading-{tag}"' in page and f'href="#papers/{tag}"' in page
        assert label["classic"]["url"] in page
    assert page.count('class="branch current"') == len(labels)
    assert 'href="#map/edl"' in page and 'data-from="edl" data-to="tmc"' in page
    assert 'href="https://arxiv.org/pdf/2102.02051v1#page=3"' in page
    assert (tmp_path / "figures/deng-entropy.png").read_bytes().startswith(b"\x89PNG")
    for method in methods:
        key = method["id"]
        assert f'href="#map/{key}"' in page
        assert f'id="implementation-{key}"' in page
        for field, output in (("code", "output"), ("test", "test_output")):
            block = re.search(f'<code id="{field}-{key}">(.*?)</code>', page, re.DOTALL)
            assert block and f'data-copy="{field}-{key}"' in page
            source = html.unescape(re.sub(r"<[^>]+>", "", block[1]))
            assert source == method[field].strip()
            if field == "test":
                assert "assert " in source
            result = subprocess.run(
                [sys.executable, "-B", "-c", source], cwd=gallery.ROOT,
                capture_output=True, text=True, timeout=20, check=False,
            )
            assert result.returncode == 0, (key, result.stderr)
            assert result.stdout.strip() == method[output].strip(), key


def test_language_menu_not_offset_by_content_details_styles() -> None:
    """确认页头语言菜单不受正文折叠块样式的下移影响。

    Args:
        无。读取项目站 CSS 源码。

    Returns:
        None: 正文 details 规则限制在 main 内，页头语言菜单保持与导航同一行垂直居中。

    Examples:
        >>> callable(test_language_menu_not_offset_by_content_details_styles)
        True
    """
    css = (gallery.ROOT / "assets/gallery/gallery.css").read_text(encoding="utf-8")
    assert re.search(r"(?m)^main details\s*\{", css)
    assert not re.search(r"(?m)^details\s*\{", css)


def test_gallery_localization(tmp_path: Path) -> None:
    """核对各语言首页的元数据、链接、正文、数据导出与脚本资源。

    Args:
        tmp_path: pytest 提供的独立站点目录，含文档 API 锚点替身。

    Returns:
        None: 任一语言的路径、语言菜单、译文数据或本地导出不一致时断言失败。

    Examples:
        ```python
        test_gallery_localization(tmp_path)
        ```
    """
    methods = gallery.load_methods()
    for method in methods:
        page, anchor = method["api_path"].split("#")
        path = tmp_path / page / "index.html"
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as stream:
            stream.write(f'<h2 id="{anchor}"></h2>')
    papers = gallery.parse_feed(b"""
        <feed xmlns="http://www.w3.org/2005/Atom">
          <entry><id>http://arxiv.org/abs/2402.13058v2</id>
            <title>Graph evidence</title><author><name>A &amp; B</name></author>
            <published>2024-02-20T16:00:00Z</published></entry>
        </feed>""")
    gallery.build(tmp_path, papers, "main")

    homepage = gallery.SITE_URL
    source_labels = gallery.load_labels(methods)
    first_method = methods[0]
    scholars, _ = gallery.load_scholars()

    def embedded(page: str, identifier: str):
        """读取页面中一个模板节点的 JSON 数据。

        Args:
            page: 完整 HTML 页面。
            identifier: 模板节点的 ``id``。

        Returns:
            Any: 解码后的 JSON 数据。

        Raises:
            AssertionError: 页面中没有该模板节点。
            json.JSONDecodeError: 节点内容不是合法 JSON。

        Examples:
            >>> embedded('<template id="x">{"a": 1}</template>', "x")["a"]
            1
        """
        match = re.search(
            rf'<template id="{re.escape(identifier)}">(.*?)</template>', page, re.DOTALL,
        )
        assert match, identifier
        return json.loads(html.unescape(match.group(1)))

    for locale, config in site_i18n.LOCALES.items():
        resources = site_i18n.load_gallery_resources(locale)
        page_dir = tmp_path / config["path"]
        page = (page_dir / "index.html").read_text(encoding="utf-8")
        head, body = page.split("</head>", 1)
        prefix = "../" if config["path"] else ""
        docs_url = prefix + "docs/" + config["docs"]
        canonical = homepage + config["path"]
        assert f'<html lang="{config["hreflang"]}">' in page
        assert f'<link rel="canonical" href="{canonical}">' in head
        alternates = dict(re.findall(
            r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">', head,
        ))
        expected_alternates = {
            item["hreflang"]: homepage + item["path"]
            for item in site_i18n.LOCALES.values()
        }
        expected_alternates["x-default"] = homepage
        assert alternates == expected_alternates
        assert f'<meta property="og:locale" content="{config["og_locale"]}">' in head
        assert f'<meta property="og:url" content="{canonical}">' in head

        for fragment in (
            f'href="{prefix}docs/assets/favicon.png?v=main"',
            f'href="{prefix}gallery.css?v=main"',
            f'href="{prefix}graph.css?v=main"',
            f'src="{prefix}docs/assets/logo.png?v=main"',
            f'src="{prefix}density.png"',
            f'<script src="{prefix}safe-url.js?v=main" defer></script>',
            f'<script src="{prefix}i18n.js?v=main" defer></script>',
            f'<script src="{prefix}graph.js?v=main" defer></script>',
            f'<script src="{prefix}gallery.js?v=main" defer></script>',
        ):
            assert fragment in page, (locale, fragment)
        assert head.index('safe-url.js') < head.index('i18n.js') < head.index('graph.js')
        assert head.index('graph.js') < head.index('gallery.js')

        menu = body.split('<details class="language-menu">', 1)[1].split("</details>", 1)[0]
        language_label = resources["template"].get("语言", "语言")
        assert (
            f'<summary aria-label="{language_label}: {config["name"]}">'
            f'{config["name"]}</summary>'
        ) in menu
        expected_links = [
            (
                "./" if other_locale == locale else prefix + other["path"],
                other_locale,
                ' aria-current="page"' if other_locale == locale else "",
                other["name"],
            )
            for other_locale, other in site_i18n.LOCALES.items()
        ]
        assert re.findall(
            r'<a href="([^"]+)" lang="([^"]+)"( aria-current="page")?>([^<]+)</a>', menu,
        ) == expected_links
        assert f'<a class="docs" href="{docs_url}">' in body
        scholar_label = resources["template"].get("学者", "学者")
        assert f'href="#scholars">{html.escape(scholar_label)}</a>' in body
        assert page.count('data-scholar-card') == len(scholars)
        for destination in (
            "guides/tutorial/", "guides/tutorial/classics/", "guides/paper/", "api/",
        ):
            assert f'href="{docs_url}{destination}"' in body
        api_path = first_method["api_path"].removeprefix("docs/")
        assert f'href="{docs_url}{api_path}"' in body

        messages = {} if locale == site_i18n.DEFAULT_LOCALE else site_i18n.merge_ui_catalogs(
            [resources["gallery"], resources["graph"]], locale,
        )
        assert embedded(page, "gallery-i18n") == messages
        expected_label = (
            source_labels["edl"]["name"] if locale == site_i18n.DEFAULT_LOCALE
            else resources["labels"]["edl"]
        )
        graph_index = embedded(page, "graph-index")
        assert graph_index["labels"]["edl"]["name"] == expected_label
        assert embedded(page, "tag-index")["edl"]["name"] == expected_label
        graph_catalog = graph_index["catalog"]
        if locale == site_i18n.DEFAULT_LOCALE:
            assert "displayAliases" not in graph_catalog["belief-entropy"]
        else:
            aliases = graph_catalog["belief-entropy"]
            assert "信念熵" in aliases["aliases"]
            assert aliases["displayAliases"] == ["belief entropy", "Deng entropy"]
        method_name = (
            first_method["name"] if locale == site_i18n.DEFAULT_LOCALE
            else resources["methods"][first_method["id"]]["name"]
        )
        assert f'<h2 id="title-{first_method["id"]}">{html.escape(method_name)}</h2>' in page

        snapshot = json.loads((page_dir / "papers.json").read_text(encoding="utf-8"))
        assert snapshot["tags"]["edl"]["name"] == expected_label
        with sqlite3.connect(page_dir / "papers.sqlite") as database:
            assert database.execute(
                "SELECT name FROM tags WHERE tag_id = 'edl'",
            ).fetchone() == (expected_label,)


def test_scholar_snapshot_and_grouping(tmp_path: Path) -> None:
    """验证学者快照校验、姓名排序、展示字段与字母分组。

    Args:
        tmp_path: pytest 提供的临时目录，用于写入最小学者快照。

    Returns:
        None: 排序、格式化字段、ORCID 地址或分组结果不符时断言失败。

    Examples:
        ```python
        test_scholar_snapshot_and_grouping(tmp_path)
        ```
    """
    path = tmp_path / "scholars.json"
    path.write_text(json.dumps({
        "metadata": {
            "concept_id": "C178011137",
            "retrieved_at": "2026-12-19T08:00:00Z",
            "concept_url": "https://openalex.org/C178011137",
        },
        "authors": [
            {
                "id": "A2", "name": "Émile Example", "works": 4, "citations": 1200,
                "profile_url": "https://openalex.org/A2",
            },
            {
                "id": "A1", "name": "Ada Example", "works": 9, "citations": 8,
                "profile_url": "https://openalex.org/A1", "affiliation": "Example Lab",
                "orcid": "https://orcid.org/0000-0002-1825-0097",
            },
            {
                "id": "A3", "name": "Bruno Example", "works": 1, "citations": 40,
                "profile_url": "https://openalex.org/A3",
            },
        ],
    }), encoding="utf-8")
    authors, metadata = gallery.load_scholars(path)
    assert [author["name"] for author in authors] == [
        "Ada Example", "Bruno Example", "Émile Example",
    ]
    assert authors[0]["initials"] == "AE"
    assert authors[0]["citations_text"] == "8"
    assert authors[0]["orcid_url"] == "https://orcid.org/0000-0002-1825-0097"
    assert authors[2]["letter"] == "E"
    assert metadata == {"date": "2026-12-19", "source_url": "https://openalex.org/C178011137"}
    groups = gallery.group_scholars(authors)
    assert [
        (group["letter"], [item["name"] for item in group["authors"]])
        for group in groups
    ] == [
        ("A", ["Ada Example"]),
        ("B", ["Bruno Example"]),
        ("E", ["Émile Example"]),
    ]


def test_gallery_script_translations_match_resources() -> None:
    """验证画廊和图谱脚本调用的每条界面文案均有三种目标语言译文。

    Args:
        无。

    Returns:
        None: 脚本新增未翻译文案或译文缺失时断言失败。

    Examples:
        >>> callable(test_gallery_script_translations_match_resources)
        True
    """
    required = {"会议", "期刊"}
    for name in ("gallery.js", "graph.js"):
        source = (gallery.ASSETS / name).read_text(encoding="utf-8")
        for match in re.finditer(
            r"\bT\(\s*(\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')", source,
        ):
            required.add(ast.literal_eval(match.group(1)))
        for match in re.finditer(
            r'\bT\([^()\n]*\|\|\s*("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\')', source,
        ):
            required.add(ast.literal_eval(match.group(1)))
    for locale in (
        code for code in site_i18n.LOCALES if code != site_i18n.DEFAULT_LOCALE
    ):
        messages = site_i18n.merge_ui_catalogs(
            [
                site_i18n.load_ui_catalog(locale, "gallery"),
                site_i18n.load_ui_catalog(locale, "graph"),
            ],
            locale,
        )
        assert set(messages) == required


def test_gallery_translator_allows_source_placeholder() -> None:
    """确认模板占位符可以与翻译函数的位置参数同名。

    Args:
        无。

    Returns:
        None: ``source`` 占位符按传入值替换，而不与翻译函数参数冲突。

    Examples:
        >>> callable(test_gallery_translator_allows_source_placeholder)
        True
    """
    translate = site_i18n.make_translator(
        {"{source} 检索于 {stamp}": "{source}, searched on {stamp}"},
        "en",
    )
    assert translate(
        "{source} 检索于 {stamp}", source="Semantic Scholar", stamp="2026-12-18",
    ) == "Semantic Scholar, searched on 2026-12-18"


def test_frontend_url_safety() -> None:
    """验证前端只把 HTTP(S) 与站内锚点写入链接，拒绝脚本协议和 HTML 元字符。

    Args:
        无。

    Returns:
        None: 非法协议被过滤，合法原文链接和站内锚点保持可读。

    Examples:
        >>> test_frontend_url_safety()
    """
    node = shutil.which("node")
    if node is None:
        pytest.skip("需要 Node.js 运行前端链接过滤检查")
    script = """
const assert = require("node:assert/strict");
const {safeHref, safeExternalUrl, safeVisualNodes, setHref} = require(process.argv[1]);
assert.equal(safeExternalUrl("javascript:alert(1)"), "");
assert.equal(safeExternalUrl("data:text/html,<script>"), "");
assert.equal(safeHref("https://arxiv.org/abs/2402.13058"), "https://arxiv.org/abs/2402.13058");
assert.equal(safeHref("#papers/edl/10.1000%2Fdemo"), "#papers/edl/10.1000%2Fdemo");
assert.equal(safeHref('#papers/"><script>'), '#papers/%22%3E%3Cscript%3E');
assert.equal(typeof safeVisualNodes, "function");
const link = {};
assert.equal(setHref(link, "javascript:alert(1)"), link);
assert.equal(link.href, undefined);
setHref(link, "https://example.org/paper");
assert.equal(link.href, "https://example.org/paper");
"""
    result = subprocess.run(
        [node, "-e", script, str(gallery.ASSETS / "safe-url.js")],
        capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, result.stderr


def test_frontend_translation_fallback_and_language_location() -> None:
    """确认非中文缺译会报错，且切换语言时保留查询参数和站内位置。

    Args:
        无。

    Returns:
        None: 前端翻译与语言链接状态检查通过。

    Examples:
        >>> callable(test_frontend_translation_fallback_and_language_location)
        True
    """
    node = shutil.which("node")
    if node is None:
        pytest.skip("需要 Node.js 运行前端翻译检查")
    script = r"""
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const code = fs.readFileSync(process.argv[1], "utf8");
function load(locale, messages) {
  const link = {
    value: "./",
    getAttribute() { return this.value; },
    setAttribute(_name, value) { this.value = value; },
  };
  const listeners = {};
  const location = new URL("https://example.test/en/?view=full#papers/edl");
  const history = {
    replaceState(_state, _title, url) {
      location.href = new URL(url, location.href).href;
    },
  };
  const window = {
    location,
    history,
    addEventListener(name, listener) { listeners[name] = listener; },
  };
  const document = {
    documentElement: {lang: locale},
    getElementById() { return {content: {textContent: JSON.stringify(messages)}}; },
    querySelectorAll() { return [link]; },
  };
  vm.runInNewContext(code, {window, document, URL, URLSearchParams, console});
  return {window, link, listeners};
}
const zh = load("zh-CN", {});
assert.equal(zh.window.DSTZGalleryText("甲"), "甲");
const en = load("en", {"甲": "A"});
assert.equal(en.window.DSTZGalleryText("甲"), "A");
assert.throws(() => en.window.DSTZGalleryText("乙"), /Missing en gallery translation/);
assert.equal(en.link.value, "./?view=full#papers/edl");
en.window.location.hash = "#map";
en.listeners.hashchange();
assert.equal(en.link.value, "./?view=full#map");
en.window.DSTZGalleryDialogState.write({method: "edl", part: "code", tag: "topic-a"});
assert.deepEqual(
  {...en.window.DSTZGalleryDialogState.read()},
  {method: "edl", part: "code", tag: "topic-a", paper: ""}
);
assert.equal(en.link.value, "./?view=full&method=edl&part=code&tag=topic-a#map");
en.window.DSTZGalleryDialogState.clear("method", "edl");
assert.equal(en.link.value, "./?view=full#map");
en.window.location.href = "https://example.test/en/?view=full&paper=10.1000%2Fdemo#papers";
en.window.DSTZGalleryDialogState.clear("paper", "wall-paper-7");
assert.equal(en.link.value, "./?view=full#papers");
"""
    result = subprocess.run(
        [node, "-e", script, str(gallery.ASSETS / "i18n.js")],
        capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, result.stderr


def test_scholar_search_normalizes_non_decomposing_latin_letters() -> None:
    """验证画廊浏览器脚本能折叠不可分解拉丁字符并完整维护筛选状态。

    Args:
        无。

    Returns:
        None: 实际执行 ``gallery.js`` 后，ASCII 查询、机构字段、字母分组、
            数量、空结果与清空搜索均符合页面契约。

    Examples:
        >>> callable(test_scholar_search_normalizes_non_decomposing_latin_letters)
        True
    """
    node = shutil.which("node")
    if node is None:
        pytest.skip("需要 Node.js 运行画廊搜索行为检查")
    authors, _ = gallery.load_scholars()
    josang = next(author for author in authors if "Jøsang" in author["name"])
    klopotek = next(author for author in authors if "Kłopotek" in author["name"])
    denoeux = next(author for author in authors if "Denœux" in author["name"])
    spoleczna = [author for author in authors if "Społeczna" in author["affiliation"]]
    other = next(
        author for author in authors
        if author["name"].isascii() and author["affiliation"].isascii()
    )
    assert any("ø" in author["name"] for author in authors)
    assert any("ł" in author["name"] for author in authors)
    assert spoleczna
    records = [
        {
            "name": author["name"],
            "affiliation": author["affiliation"],
            "letter": author["letter"],
        }
        for author in authors
    ]
    records.append({
        "name": "Sébastien Exemple",
        "affiliation": "Laboratoire d'Essai",
        "letter": "S",
    })
    other_affiliation_matches = [
        author for author in records
        if other["affiliation"].lower()
        in f'{author["name"]} {author["affiliation"]}'.lower()
    ]
    payload = {
        "records": records,
        "queries": [
            {
                "query": "Josang",
                "names": [josang["name"]],
                "letters": [josang["letter"]],
            },
            {
                "query": "Klopotek",
                "names": [klopotek["name"]],
                "letters": [klopotek["letter"]],
            },
            {
                "query": "Denoeux",
                "names": [denoeux["name"]],
                "letters": [denoeux["letter"]],
            },
            {
                "query": "Sebastien",
                "names": ["Sébastien Exemple"],
                "letters": ["S"],
            },
            {
                "query": "Spoleczna",
                "names": [author["name"] for author in spoleczna],
                "letters": sorted({author["letter"] for author in spoleczna}),
            },
            {
                "query": other["name"],
                "names": [other["name"]],
                "letters": [other["letter"]],
            },
            {
                "query": other["affiliation"],
                "names": [author["name"] for author in other_affiliation_matches],
                "letters": sorted({
                    author["letter"] for author in other_affiliation_matches
                }),
            },
        ],
    }
    script = r"""
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const payload = JSON.parse(fs.readFileSync(0, "utf8"));
const code = fs.readFileSync(process.argv[1], "utf8");

class Element {
  constructor() {
    this.children = [];
    this.dataset = {};
    this.hidden = false;
    this.disabled = false;
    this.value = "";
    this.textContent = "";
    this.placeholder = "";
    this.attributes = new Map();
    this.listeners = new Map();
    this.classList = {toggle() {}, contains() { return false; }};
    this.content = {textContent: "[]", cloneNode() { return new Element(); }};
  }
  append(...nodes) { this.children.push(...nodes); }
  replaceChildren(...nodes) { this.children = [...nodes]; }
  addEventListener(type, listener) {
    const listeners = this.listeners.get(type) || [];
    listeners.push(listener);
    this.listeners.set(type, listeners);
  }
  dispatch(type) {
    for (const listener of this.listeners.get(type) || []) {
      listener({target: this, preventDefault() {}});
    }
  }
  setAttribute(name, value) { this.attributes.set(name, String(value)); }
  getAttribute(name) { return this.attributes.get(name); }
  hasAttribute(name) { return this.attributes.has(name); }
  querySelector() { return null; }
  querySelectorAll() { return []; }
  focus() {}
  scrollIntoView() {}
}

class Card extends Element {
  constructor(record) {
    super();
    this.dataset = {
      scholarCard: "",
      search: `${record.name} ${record.affiliation}`.toLowerCase(),
    };
    this.name = record.name;
  }
}

class Group extends Element {
  constructor(letter, cards) {
    super();
    this.dataset = {scholarGroup: letter};
    this.cards = cards;
  }
  querySelectorAll(selector) {
    return selector === "[data-scholar-card]" ? this.cards : [];
  }
}

class ScholarSection extends Element {
  constructor(groups, letters, cards, search, count, empty, clear) {
    super();
    this.groups = groups;
    this.letters = letters;
    this.cards = cards;
    this.search = search;
    this.count = count;
    this.empty = empty;
    this.clear = clear;
  }
  querySelector(selector) {
    if (selector === "#scholar-search") return this.search;
    if (selector === "#scholar-count") return this.count;
    if (selector === ".scholar-empty") return this.empty;
    if (selector === ".scholar-empty button") return this.clear;
    return null;
  }
  querySelectorAll(selector) {
    if (selector === "[data-scholar-group]") return this.groups;
    if (selector === "[data-scholar-letter]") return this.letters;
    if (selector === "[data-scholar-card]") return this.cards;
    return [];
  }
}

const cards = payload.records.map(record => new Card(record));
const grouped = new Map();
for (const [index, record] of payload.records.entries()) {
  if (!grouped.has(record.letter)) grouped.set(record.letter, []);
  grouped.get(record.letter).push(cards[index]);
}
const groups = [...grouped].map(([letter, members]) => new Group(letter, members));
const letters = [...grouped.keys()].map(letter => {
  const button = new Element();
  button.dataset = {scholarLetter: letter};
  return button;
});
const scholarSearch = new Element();
const scholarCount = new Element();
const scholarEmpty = new Element();
const clearButton = new Element();
const scholarSection = new ScholarSection(
  groups, letters, cards, scholarSearch, scholarCount, scholarEmpty, clearButton,
);

const search = new Element();
const year = new Element();
const paperSort = new Element();
const paperLabel = new Element();
const paperProblem = new Element();
const methods = new Element();
const wallGrid = new Element();
const wallGroups = new Element();
const papers = new Element();
const paperList = new Element();
const more = new Element();
const empty = new Element();
const emptyButton = new Element();
empty.querySelector = selector => selector === "button" ? emptyButton : null;
methods.querySelector = selector => {
  if (selector === ".paper-wall") return wallGrid;
  if (selector === ".wall-groups") return wallGroups;
  return null;
};
papers.querySelector = selector => {
  if (selector === ".results") return paperList;
  if (selector === ".more") return more;
  return null;
};
const wallData = new Element();
const subtitle = new Element();
const hero = new Element();
const toolbar = new Element();
const updated = new Element();
const heading = new Element();
const paperDialog = new Element();
const searchWrapper = new Element();
const lightbox = new Element();
const graph = new Element();
const elements = new Map([
  [".search input[type=search]", search],
  [".search", searchWrapper],
  ["#year", year],
  ["#paper-sort", paperSort],
  ["#paper-label", paperLabel],
  ["#paper-problem", paperProblem],
  [".methods", methods],
  [".wall-groups", wallGroups],
  [".papers", papers],
  [".map", graph],
  [".scholars", scholarSection],
  ["#lightbox", lightbox],
  ["#paper-dialog", paperDialog],
  ["#wall-data", wallData],
  [".empty", empty],
  ["#subtitle", subtitle],
  [".hero", hero],
  [".toolbar", toolbar],
  [".updated", updated],
  ["h1", heading],
]);
const document = {
  documentElement: {scrollTop: 0},
  querySelector(selector) { return elements.get(selector) || null; },
  querySelectorAll() { return []; },
  createElement() { return new Element(); },
  addEventListener() {},
};
const location = {hash: "#scholars"};
const history = {replaceState() {}};
const window = {
  location,
  history,
  addEventListener() {},
  DSTZGalleryText(source, values = {}) {
    return source.replace(/\{(\w+)\}/g, (placeholder, key) =>
      key in values ? String(values[key]) : placeholder);
  },
  DSTZUrl: {
    safeExternalUrl() { return ""; },
    safeVisualNodes() { return []; },
    setHref() {},
  },
};
vm.runInNewContext(code, {window, document, location, history, console});

const visibleNames = () =>
  cards.filter(card => !card.hidden).map(card => card.name).sort();
const visibleGroups = () =>
  groups.filter(group => !group.hidden)
    .map(group => group.dataset.scholarGroup).sort();
const enabledLetters = () =>
  letters.filter(letter => !letter.disabled)
    .map(letter => letter.dataset.scholarLetter).sort();
const searchFor = query => {
  scholarSearch.value = query;
  scholarSearch.dispatch("input");
};
const assertFullList = () => {
  assert.equal(visibleNames().length, payload.records.length);
  assert.equal(groups.some(group => group.hidden), false);
  assert.equal(letters.some(letter => letter.disabled), false);
  assert.equal(scholarCount.textContent, `${payload.records.length} 位学者`);
  assert.equal(scholarEmpty.hidden, true);
};

assertFullList();
for (const query of payload.queries) {
  searchFor(query.query);
  assert.deepEqual(visibleNames(), [...query.names].sort());
  assert.deepEqual(visibleGroups(), [...query.letters].sort());
  assert.deepEqual(enabledLetters(), [...query.letters].sort());
  assert.equal(
    scholarCount.textContent,
    `显示 ${query.names.length} / ${payload.records.length} 位`,
  );
  assert.equal(scholarEmpty.hidden, query.names.length !== 0);
}

searchFor("no-such-scholar");
assert.deepEqual(visibleNames(), []);
assert.deepEqual(visibleGroups(), []);
assert.deepEqual(enabledLetters(), []);
assert.equal(scholarCount.textContent, `显示 0 / ${payload.records.length} 位`);
assert.equal(scholarEmpty.hidden, false);
clearButton.dispatch("click");
assert.equal(scholarSearch.value, "");
assertFullList();
"""
    result = subprocess.run(
        [node, "-e", script, str(gallery.ASSETS / "gallery.js")],
        input=json.dumps(payload, ensure_ascii=False),
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr


def test_research_labels(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """核对研究标签的时间顺序、多标签命中、最新论文与错误配置。

    Args:
        tmp_path: 临时存放倒置前后序关系的词表副本。
        monkeypatch: 在测试范围内临时替换词表路径。

    Returns:
        None: 检查新增题录只更新对应方向的最新论文，并保留人工指定的经典。

    Examples:
        ```python
        test_research_labels(tmp_path, monkeypatch)
        ```
    """
    methods = gallery.load_methods()
    labels = gallery.load_labels(methods)
    papers = [
        {"title": "Evidence, Theory and Practice", "url": "https://doi.org/10.1234/none", "module": None},
        {"title": "Deep Evidential Regression for Evidential Deep Learning",
         "url": "https://doi.org/10.1234/new", "module": None},
        {"title": "Evidential Deep Learning", "url": "https://arxiv.org/abs/1806.01768v3",
         "module": "edl"},
        {"title": "Dempster, shafer, and aggregate uncertainty", "doi": "10.1109/NORBERT.2014.6893894",
         "url": "https://doi.org/10.1109/NORBERT.2014.6893894", "module": None},
    ]
    gallery.link_labels(methods, papers, labels)
    assert papers[0]["labels"] == []
    assert {"edl", "regression"} <= set(papers[1]["labels"])
    assert papers[2]["labels"][0] == "edl" and "dirichlet" in papers[2]["labels"]
    assert papers[3]["labels"] == ["dst"]
    gallery.annotate_papers(papers, labels)
    assert "regress" not in papers[1]["tags"]
    edl = labels["edl"]
    assert edl["previous"] == ["dirichlet", "prototype"]
    assert edl["next"] == ["regression", "multiview"]
    assert edl["count"] == 2 and edl["classic"]["module"] == "edl"
    assert edl["latest"] == labels["regression"]["latest"] == papers[1]
    for tag, label in labels.items():
        assert label["previous"] or label["next"]
        for other in label["similar"]:
            assert tag in labels[other]["similar"]
        for earlier in label["previous"]:
            assert tag in labels[earlier]["next"]
            assert labels[earlier]["classic"]["year"] < label["classic"]["year"]
    invalid = tmp_path / "labels.yml"
    definitions = gallery.yaml.safe_load(gallery.LABELS.read_text(encoding="utf-8"))
    definitions["edl"]["previous"] = ["regression"]
    invalid.write_text(gallery.yaml.safe_dump(definitions), encoding="utf-8")
    monkeypatch.setattr(gallery, "LABELS", invalid)
    with pytest.raises(ValueError, match="前序标签年份"):
        gallery.load_labels(methods)


def test_feed_versions() -> None:
    """核对同一篇论文的不同版本、顺序和异常响应。

    **Args:** 无需传参。使用固定的离线 Atom 片段。

    Returns:
        None: 不重复收录，拒绝空响应与外站返回的编号。

    Examples:
        >>> test_feed_versions()
    """
    entry = """<entry><id>https://arxiv.org/abs/2402.13058v1</id>
        <title>Example</title><author><name>Author</name></author>
        <published>2024-02-20T16:00:00Z</published></entry>"""
    newer = entry.replace("2402.13058", "2403.12345").replace("02-20", "03-01")
    foreign = entry.replace("arxiv.org", "example.org")
    feed = "<feed>" + entry.replace("v1", "v2") + entry + foreign + newer + "</feed>"
    records = gallery.parse_feed(feed.encode())
    assert [(item["id"], item["version"]) for item in records] == [
        ("2403.12345", 1), ("2402.13058", 2),
    ]
    for invalid in ("<feed/>", f"<feed>{foreign}</feed>"):
        with pytest.raises(ValueError, match="有效论文"):
            gallery.parse_feed(invalid.encode())


def test_paper_tags(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """检查新旧题录的标签归一、误命中、跨源补全和三种输出的一致性。

    Args:
        tmp_path: 存放测试站点、论文库和冲突词表的临时目录。
        monkeypatch: 在本次测试内切换标签词表路径。

    Returns:
        None: 同义标签只入库一次，重复归属会阻止构建。

    Examples:
        ```python
        test_paper_tags(tmp_path, monkeypatch)
        ```
    """
    library = gallery.library
    first = {"title": "EDL and Deep Evidential Learning for Fault Diagnosis of Power Transformers",
             "doi": "10.1234/first", "source": "Crossref", "authors": ["A"], "published": "2025"}
    second = dict(first, doi="10.1234/second", title="Decision trees for out-of-distribution detection")
    third = dict(first, doi="10.1234/third", title="CNNs for image enhancement using evidential fusion")
    enriched = dict(first, publisher="Press", keywords=["EDL", "CNN"], issn=["1234-5678"])
    fourth = dict(first, doi="10.1234/fourth", title="Reliability-based driver drowsiness detection")
    fifth = dict(first, doi="10.1234/fifth", title="Conflict-aware evidential fusion for image enhancement")
    sixth = dict(first, doi="10.1234/sixth", title="Credal and Interval Deep Evidential Classifications")
    records = library.merge([enriched], [first, second, third, fourth, fifth, sixth])
    assert library.merge(records, records) == records
    for method in gallery.load_methods():
        page, anchor = method["api_path"].split("#")
        path = tmp_path / page / "index.html"
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as stream:
            stream.write(f'<h2 id="{anchor}"></h2>')
    gallery.build(tmp_path, records, "main")
    page = (tmp_path / "index.html").read_text(encoding="utf-8")
    snapshot = library.history(tmp_path, False)
    embedded = page.split('<template id="paper-index">')[1].split("</template>")[0]
    assert json.loads(html.unescape(embedded)) == snapshot["papers"]
    tags = {row["doi"]: set(row["tags"]) for row in snapshot["papers"]}
    assert tags[first["doi"]] == {"edl", "faults", "cnn"}
    assert tags[second["doi"]] == {"tree", "ood"}
    assert tags[third["doi"]] == {"cnn", "enhancement", "fusion"}
    assert tags[fourth["doi"]] == {"drowsiness"}
    assert tags[fifth["doi"]] == {"conflict", "enhancement"}
    assert tags[sixth["doi"]] == {"classification"}
    with sqlite3.connect(tmp_path / "papers.sqlite") as db:
        assert db.execute("PRAGMA foreign_key_check").fetchall() == []
        assert db.execute("SELECT DISTINCT tag_id FROM tag_aliases WHERE alias IN "
                          "('EDL', '证据深度学习', 'deep evidential learning')").fetchall() == [("edl",)]
        assert db.execute("SELECT publisher, issn FROM papers WHERE doi = ?", (first["doi"],)).fetchone() == (
            "Press", '["1234-5678"]',
        )
        assert set(db.execute("SELECT citation, tag_id, evidence FROM paper_tags")) == {
            (paper["doi"], key, evidence) for paper in snapshot["papers"]
            for key, evidence in paper["tags"].items()
        }
    invalid = tmp_path / "tags.yml"
    invalid.write_text("- [duplicate, technique, 新名称, Evidential-Deep_Learning]\n", encoding="utf-8")
    monkeypatch.setattr(gallery, "TAGS", invalid)
    with pytest.raises(ValueError, match="别名冲突"):
        gallery.annotate_papers([], gallery.load_labels(gallery.load_methods()))


def test_library_roundtrip(tmp_path: Path) -> None:
    """验证跨源去重、旧版编号、二次入库及损坏快照。

    Args:
        tmp_path: pytest 分配的独立站点目录。

    Returns:
        None: 同一论文只出现一次，历史版本和正式 DOI 可从两份文件读回。

    Examples:
        ```python
        test_library_roundtrip(tmp_path)
        ```
    """
    library = gallery.library
    first = {"title": "Evidence", "authors": ["A"], "published": "2004", "arxiv": "cs/0408064", "version": 2}
    journal = {
        "title": "Evidence", "authors": ["A"], "published": "2005-07", "source": "Crossref",
        "doi": "10.1234/Journal-#", "venue": "Journal",
    }
    other = dict(journal, authors=["B"], doi="10.1234/Other")
    latest = dict(first, title="Revised", version=3, doi=journal["doi"])
    assert library.merge([latest, dict(first, doi=journal["doi"])])[0]["title"] == "Revised"
    disputed = library.merge([latest, dict(first, doi="10.9999/disputed")])[0]
    assert disputed["doi"] == journal["doi"]
    assert [version.get("doi") for version in disputed["versions"]] == ["10.9999/disputed"]
    papers = library.merge([first, journal, other], [dict(first, version=1), journal])
    assert len(papers) == 2
    assert library.merge(papers, papers) == papers
    library.export(tmp_path, papers, {"arXiv": "2024-03-01"})
    assert library.history(tmp_path, False)["papers"] == papers
    with sqlite3.connect(tmp_path / "papers.sqlite") as db:
        assert db.execute("SELECT doi, version FROM papers WHERE arxiv = 'cs/0408064'").fetchall() == [
            ("10.1234/Journal-#", 2),
        ]
    (tmp_path / "papers.json").write_text('{"count": 2, "papers": []}', encoding="utf-8")
    with pytest.raises(ValueError, match="快照"):
        library.history(tmp_path, False)


def test_paged_queries(monkeypatch: pytest.MonkeyPatch) -> None:
    """检查两个来源完整翻页，模拟第二页截断以及异常题录。

    Args:
        monkeypatch: pytest 提供的临时替换工具。

    Returns:
        None: 题录跨页保留，异常响应不会标为完整扫描。

    Examples:
        ```python
        test_paged_queries(monkeypatch)
        ```
    """
    library = gallery.library
    monkeypatch.setattr(library.time, "sleep", Mock())
    first = {"message": {"total-results": 101, "items": [{"title": ["first"]}] * 100}}
    last = {"message": {"total-results": 101, "items": [{"title": ["last"]}]}}
    truncated = {"message": {"total-results": 101, "items": []}}
    broken = {"message": {"total-results": 1, "items": [None]}}
    fetch = Mock(side_effect=[(json.dumps(value).encode(), "") for value in
                              (first, last, first, truncated, broken)])
    monkeypatch.setattr(library, "_fetch", fetch)
    since = date(2024, 2, 1)
    works = list(library.crossref_works(since))
    assert len(works) == 101 and works[-1]["title"] == ["last"]
    assert "offset=100" in fetch.call_args.args[0]
    for _ in range(2):
        with pytest.raises(ValueError):
            list(library.crossref_works(since))
    atom = b"""<feed><totalResults>2</totalResults>
      <entry><id>https://arxiv.org/abs/2402.13058v2</id>
      <title>Paper</title><author><name>A</name></author>
      <published>2024-02-20</published><updated>2024-02-22</updated></entry></feed>"""
    fetch = Mock(side_effect=[(atom, ""), (atom.replace(b"13058", b"12345"), "")])
    monkeypatch.setattr(gallery, "_fetch", fetch)
    assert len(gallery.fetch_papers(since)) == 2
    assert "start=1" in fetch.call_args.args[0]
    unrelated = atom.replace(b"Paper", b"Market Impact: Evidence, Theory and Practice")
    fetch = Mock(side_effect=[(unrelated, ""), (atom.replace(b"13058", b"12345"), "")])
    monkeypatch.setattr(gallery, "_fetch", fetch)
    assert [paper["id"] for paper in gallery.fetch_papers(since)] == ["2402.12345"]


def test_brb_papers(monkeypatch: pytest.MonkeyPatch) -> None:
    """核对只有置信规则库关键词的论文能进入题录并找到推理实现。

    Args:
        monkeypatch: pytest 提供的替换工具，用本地题录模拟 Crossref 返回值。

    Returns:
        None: 连字符、空格两种写法都能保留，无关标题被排除。

    Examples:
        ```python
        test_brb_papers(monkeypatch)
        ```
    """
    library = gallery.library
    works = [
        {"title": [title], "DOI": f"10.1234/{i}", "author": [{"name": "A"}],
         "issued": {"date-parts": [[2024]]}}
        for i, title in enumerate(("Training Belief-Rule-Based Systems", "A Belief Rule Base",
                                   "Rule-Based Systems"))
    ]
    monkeypatch.setattr(library, "crossref_works", Mock(return_value=works))
    papers = library.crossref(date(2024, 1, 1))
    assert [paper["doi"] for paper in papers] == ["10.1234/0", "10.1234/1"]
    methods = gallery.load_methods()
    labels = gallery.load_labels(methods)
    for paper in papers:
        paper.update(module=None, url="https://doi.org/" + paper["doi"])
    gallery.link_labels(methods, papers, labels)
    assert all("rule-base" in paper["labels"] for paper in papers)
    assert labels["rule-base"]["classic"]["module"] == "brb"


def test_incremental_refresh(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """单一来源失败不丢失旧记录，全失败中止发布。

    Args:
        tmp_path: 保存模拟上一期题录的临时目录。
        monkeypatch: pytest 提供的临时替换工具。

    Returns:
        None: 旧记录和旧日期均保留，另一来源成功补录。

    Examples:
        ```python
        test_incremental_refresh(tmp_path, monkeypatch)
        ```
    """
    library = gallery.library
    original = {"title": "Old", "authors": ["A"], "published": "2023", "arxiv": "2301.12345"}
    new = {"title": "New", "authors": ["B"], "published": "2024", "doi": "10.1234/new", "source": "Crossref"}
    seed = tmp_path / "seed.jsonl"
    seed.write_text(json.dumps(original), encoding="utf-8")
    monkeypatch.setattr(library, "SEED", seed)
    library.export(tmp_path, library.merge([original]), {"arXiv": "2023-01-15"})
    monkeypatch.setattr(gallery, "fetch_papers", lambda since: gallery.parse_feed(b"<feed/>"))
    monkeypatch.setattr(library, "openalex", lambda since: gallery.parse_feed(b"<feed/>"))
    monkeypatch.setattr(library, "crossref", lambda since: [new])
    monkeypatch.setattr(library, "enrich_citations", lambda papers, **options: 0)
    monkeypatch.setattr(gallery, "conference_papers", lambda since, venues=None: [])
    papers, dates = gallery.collect(tmp_path, True, False)
    assert [paper["title"] for paper in papers] == ["New", "Old"]
    assert dates["arXiv"] == "2023-01-15" and "Crossref" in dates
    library.export(tmp_path, papers, dates)
    assert gallery.collect(tmp_path, False, False) == (papers, dates)
    monkeypatch.setattr(library, "crossref", lambda since: gallery.parse_feed(b"<feed/>"))
    monkeypatch.setattr(gallery, "conference_papers",
                        Mock(side_effect=urllib.error.URLError("down")))
    with pytest.raises(ValueError, match="所有检索源"):
        gallery.collect(tmp_path, True, False)
    assert library.history(tmp_path, False)["papers"] == papers


def test_paper_methods(tmp_path: Path) -> None:
    """验证原文标签经合并与导出后仍能逐方法查漏。

    Args:
        tmp_path: pytest 提供的临时论文库目录。

    Returns:
        None: 多篇共用方法、同篇不同方法、缺失来源或版本处理错误时断言失败。

    Examples:
        ```python
        test_paper_methods(tmp_path)
        ```
    """
    from scripts import paper_coverage as review
    from scripts import paper_library as library

    annotations = gallery.load_paper_methods()
    records, _ = gallery.collect(tmp_path, False, False)
    papers, _, catalog = gallery.index_papers(gallery.load_methods(), records, annotations)
    pages = {path.name: path.read_text(encoding="utf-8") for path in review.COURSE.glob("*.md")}
    report = review.coverage(papers, annotations, pages)
    assert not report["missing_papers"]
    assert not report["changed_versions"]
    doi = "10.1109/tsmca.2007.897606"
    assert {"brb-activation", "brb-numerical-training"} <= set(report["by_paper"][doi])
    assert catalog["brb-activation"]["count"] >= 2
    assert report["counts"]["annotated"] + len(report["reading_queue"]) == len(papers)
    library.export(tmp_path, papers, {}, catalog)
    with sqlite3.connect(tmp_path / "papers.sqlite") as db:
        rows = dict(db.execute("SELECT tag_id, evidence FROM paper_tags WHERE citation = ?", (doi,)))
        assert rows["brb-activation"].startswith("paper:")
        assert "III-B" in rows["brb-numerical-training"]
    restored = library.history(tmp_path, False)["papers"]
    rebuilt, _, _ = gallery.index_papers(gallery.load_methods(), restored, annotations)
    assert rebuilt == papers

    revised = {"arxiv": "1806.01768", "version": 4, "authors": ["A"], "published": "2026", "title": "New"}
    newer, _, _ = gallery.index_papers(gallery.load_methods(), [revised], annotations)
    assert newer[0]["module"] is None and "edl-mse" not in newer[0]["tags"]
    report = review.coverage(newer, annotations, pages)
    assert any(row.get("method") == "edl-mse" for row in report["changed_versions"])
    assert any(row.get("page") == "deep.md" and row["source"] == "1806.01768v3"
               for row in report["changed_versions"])
    assert not report["by_paper"] and len(report["reading_queue"]) == 1


def test_independent_method_gaps() -> None:
    """用同方向的两个方法验证局部覆盖和错误入口。

    **Args:** 无需传参，使用题录和小节样本。

    Returns:
        None: 错把某项实现传播给整个分支或漏报失效入口时断言失败。

    Examples:
        >>> test_independent_method_gaps()
    """
    from scripts import paper_coverage as review

    record = {"arxiv": "1234.5678", "version": 1, "doi": "10.1234/EX", "title": "A",
              "authors": ["B"], "published": "2024"}
    known = {"id": "existing", "name": "已有算法", "branch": "rule-base",
             "sources": [["10.1234/ex", "式 (1)"]], "api": "dstz.evpiece.brb.rule_activation",
             "tutorial": "a.md#one"}
    other = {"id": "other", "name": "另一算法", "branch": "rule-base",
             "sources": [["1234.5678v1", "式 (2)"]]}
    pages = {"a.md": "## 练习 {#one}\n>>> rule_activation([[1]])\n\n## 后记 {#two}\n"
             "[甲](https://doi.org/10.48550/arXiv.1234.5678)与[乙](https://doi.org/10.1234/a(90)b)"}
    papers, labels, _ = gallery.index_papers(gallery.load_methods(), [record, record], [known, other])
    assert labels["rule-base"]["count"] == 1
    report = review.coverage(papers, [known, other], pages)
    assert report["without_api"] == report["without_lesson"] == ["other"]
    assert report["missing_papers"] == {"10.1234/a(90)b": ["a.md"]}
    assert report["by_paper"] == {"10.1234/EX": ["existing", "other"]}
    for invalid in (dict(known, tutorial="a.md#missing"), dict(known, tutorial="a.md#two"),
                    dict(known, api="dstz.edl.rule_activation"), dict(known, api="dstz.edl.regression_loss")):
        with pytest.raises(ValueError):
            review.check_links(invalid, pages)
    with pytest.raises(ValueError):
        gallery.index_papers(gallery.load_methods(), [record], [known, known])


def test_abstract_and_repository(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """检查摘要标注、同名词消歧、仓库地址以及预印本改版后的旧标签。

    Args:
        tmp_path: pytest 提供的独立论文导出目录。
        monkeypatch: 将种子库切换到模拟人工修订的临时题录。

    Returns:
        None: 核对实际导出的题录、标签来源和版本变化。

    Examples:
        ```python
        test_abstract_and_repository(tmp_path, monkeypatch)
        ```
    """
    library = gallery.library
    record = {"arxiv": "2401.12345", "version": 1, "authors": ["A"], "published": "2024",
              "title": "Logistic regression with rough approximation spaces",
              "abstract": "We study fault diagnosis and confidence calibration with CNNs.",
              "repository": "https://github.com/example/model"}
    gallery.extract_abstract_terms([record])
    papers, _, catalog = gallery.index_papers(gallery.load_methods(), [record], [])
    tags = papers[0]["tags"]
    assert tags["faults"] == "abstract:fault diagnosis"
    assert {"rough-sets", "logistic", "calibration"} <= tags.keys()
    assert not {"regress", "approximation", "cnn"}.intersection(tags)
    library.export(tmp_path, papers, {}, catalog)
    restored = library.history(tmp_path, False)["papers"]
    assert "abstract" not in restored[0]
    with sqlite3.connect(tmp_path / "papers.sqlite") as db:
        assert db.execute("SELECT repository FROM papers").fetchone() == (record["repository"],)
    newer = dict(record, version=2, abstract_terms=["image enhancement"])
    for batches in ((restored, [newer]), ([newer], restored)):
        assert library.merge(*batches)[0]["abstract_terms"] == ["image enhancement"]
    seed = tmp_path / "papers.jsonl"
    monkeypatch.setattr(library, "SEED", seed)
    corrected = dict(record, repository="https://github.com/example/revised",
                     abstract_terms=["confidence calibration"])
    seed.write_text(json.dumps(corrected), encoding="utf-8")
    assert gallery.collect(tmp_path, False, False)[0] == [library.record(corrected)]
    del corrected["repository"], corrected["abstract_terms"]
    seed.write_text(json.dumps(corrected), encoding="utf-8")
    assert gallery.collect(tmp_path, False, False)[0] == [library.record(corrected)]
    library.export(tmp_path, [library.record(newer)], {})
    updated = gallery.collect(tmp_path, False, False)[0][0]
    assert updated["abstract_terms"] == ["image enhancement"] and "repository" not in updated
    with pytest.raises(ValueError, match="仓库"):
        library.record(dict(record, repository="https://github.com.example.org/owner/project"))
    assert not library.relevant_title("A scholar of evidential learning")
    assert not library.relevant_title("Evidential reasoning in argument writing")
    assert not library.relevant_title("Markets: Evidence, Theory, and Practice")
    assert library.relevant_title("Estimating basic probability assignments")

def test_merge_versions_and_citations() -> None:
    """检查同一工作在不同来源中的编号合并为一条主记录。

    Returns:
        None: 书章版并入期刊版，引用次数取较大值，另一编号保留在 `versions`。

    Examples:
        ```python
        test_merge_versions_and_citations()
        ```
    """
    library = gallery.library
    journal = library.record({
        "title": "Upper and Lower Probabilities Induced by a Multivalued Mapping",
        "authors": ["A. P. Dempster"], "published": "1967",
        "doi": "10.1214/aoms/1177698950", "venue": "The Annals of Mathematical Statistics",
        "type": "journal-article", "source": "Crossref", "cited_by": 900,
    })
    chapter = library.record({
        "title": "Upper and Lower Probabilities Induced by a Multivalued Mapping",
        "authors": ["Arthur P. Dempster"], "published": "2008",
        "doi": "10.1007/978-3-540-44792-4_3", "venue": "Classic Works of the Dempster-Shafer Theory",
        "type": "book-chapter", "source": "Crossref", "cited_by": 5,
    })
    papers = library.merge([journal, chapter])
    assert len(papers) == 1
    assert papers[0]["doi"] == "10.1214/aoms/1177698950"
    assert papers[0]["cited_by"] == 900
    assert [version["doi"] for version in papers[0]["versions"]] == ["10.1007/978-3-540-44792-4_3"]

def test_consolidate_preprint() -> None:
    """检查题名被改写的预印本并入正式发表版本。

    Returns:
        None: 两条记录合成一条，arXiv 编号保留在主记录上。

    Examples:
        ```python
        test_consolidate_preprint()
        ```
    """
    library = gallery.library
    published = library.record({
        "title": "Evidential fusion with information volume for medical image segmentation",
        "authors": ["A. Example", "B. Sample"], "published": "2025-10",
        "doi": "10.0000/example.2025.0001", "venue": "Journal of Examples",
        "type": "journal-article", "source": "Crossref",
    })
    preprint = library.record({
        "title": "Evidential fusion with information volume for image segmentation",
        "authors": ["A. Example", "B. Sample"], "published": "2025-06-03",
        "arxiv": "2506.00001", "source": "arXiv",
    })
    papers = library.consolidate(library.merge([published, preprint]))
    assert len(papers) == 1
    assert papers[0]["doi"] == published["doi"]
    assert papers[0]["arxiv"] == "2506.00001"

def test_record_validates_metadata() -> None:
    """检查引用次数、CCF 等级和版本列表的取值校验。

    Returns:
        None: 越界或未知编号抛出 `ValueError`。

    Examples:
        ```python
        test_record_validates_metadata()
        ```
    """
    library = gallery.library
    base = {"title": "Evidence", "authors": ["A"], "published": "2024", "doi": "10.1234/evidence"}
    for extra in ({"cited_by": -1}, {"ccf": "D"},
                  {"citation_source": "Google Scholar"}, {"versions": "10.1/x"}):
        with pytest.raises(ValueError):
            library.record(dict(base, **extra))
    paper = library.record(dict(base, cited_by=3, citation_source="Crossref",
                                cited_at="2024-03-01", ccf="A", ccf_type="会议"))
    assert paper["cited_by"] == 3 and paper["ccf"] == "A"

def test_venue_rank() -> None:
    """检查 CCF 目录对会议全称、简称和期刊名的匹配。

    Returns:
        None: AAAI 与 NeurIPS 标为 A，Pattern Recognition 标为 B。

    Examples:
        ```python
        test_venue_rank()
        ```
    """
    from scripts import paper_venues as venues
    index = venues.venue_index(venues.load_venues())
    aaai = venues.venue_rank("Proceedings of the AAAI Conference on Artificial Intelligence", index)
    assert aaai["ccf"] == "A" and aaai["type"] == "会议"
    assert venues.venue_rank("Advances in Neural Information Processing Systems", index)["ccf"] == "A"
    pr = venues.venue_rank("Pattern Recognition", index)
    assert pr["ccf"] == "B" and pr["type"] == "期刊"

def test_export_metadata_columns(tmp_path: Path) -> None:
    """检查引用、CCF 等级和版本列表写入 SQLite。

    Args:
        tmp_path: pytest 分配的独立站点目录。

    Returns:
        None: 表结构与写入值一致。

    Examples:
        ```python
        test_export_metadata_columns(tmp_path)
        ```
    """
    library = gallery.library
    paper = library.record({
        "title": "Evidence", "authors": ["A"], "published": "2024",
        "doi": "10.1234/evidence", "cited_by": 7, "citation_source": "Crossref",
        "cited_at": "2024-03-01", "ccf": "B", "ccf_type": "期刊",
        "versions": [{"doi": "10.1234/chapter", "published": "2023", "version": 0}],
    })
    library.export(tmp_path, [paper], {})
    with sqlite3.connect(tmp_path / "papers.sqlite") as db:
        row = db.execute("SELECT cited_by, ccf, ccf_type, versions FROM papers").fetchone()
    assert row[:3] == (7, "B", "期刊")
    assert json.loads(row[3]) == [{"doi": "10.1234/chapter", "version": 0, "published": "2023"}]

def test_link_only_proceedings(tmp_path: Path) -> None:
    """检查没有 DOI 和 arXiv 编号的会议录按原文链接存档。

    Args:
        tmp_path: pytest 分配的独立站点目录。

    Returns:
        None: 链接写入 SQLite，同一链接合并为一条。

    Examples:
        ```python
        test_link_only_proceedings(tmp_path)
        ```
    """
    library = gallery.library
    link = "https://proceedings.mlr.press/v180/example22a.html"
    paper = library.record({
        "title": "Combining Evidence with Hierarchies", "authors": ["A. Example"],
        "published": "2022", "venue": "Conference on Uncertainty in Artificial Intelligence",
        "link": link, "source": "PMLR",
    })
    assert paper["doi"] == "" and paper["link"] == link
    assert len(library.merge([paper, dict(paper, venue="UAI")])) == 1
    library.export(tmp_path, [paper], {})
    with sqlite3.connect(tmp_path / "papers.sqlite") as db:
        assert db.execute("SELECT link, citation FROM papers").fetchone() == (link, link)


def test_home_wall_selection_normalizes_references(tmp_path: Path) -> None:
    """验证 Top 200 与文档用过的论文取并集，并排除其余题录。

    Args:
        tmp_path: pytest 提供的临时项目目录。

    Returns:
        None: 选择数量、顺序或规范化规则不符时断言失败。

    Examples:
        ```python
        test_home_wall_selection_normalizes_references(tmp_path)
        ```
    """
    (tmp_path / "docs").mkdir()
    (tmp_path / "data").mkdir()
    (tmp_path / "example").mkdir()
    (tmp_path / "data/paper_methods.yml").write_text("[]", encoding="utf-8")
    (tmp_path / "example/gallery.yml").write_text("[]", encoding="utf-8")
    (tmp_path / "docs/references.md").write_text(
        "[编码 DOI](https://doi.org/10.1000%2Fencoded%28one%29)，"
        "[预印本](https://arxiv.org/abs/2402.00001v3)，"
        "[A reprinted paper with an exact title](https://doi.org/10.1000/reprint)。", encoding="utf-8",
    )
    used = gallery.used_paper_identifiers(tmp_path)
    titles = gallery.used_paper_titles(tmp_path)
    assert used == {"doi:10.1000/encoded(one)", "arxiv:2402.00001", "doi:10.1000/reprint"}
    assert titles == {"areprintedpaperwithanexacttitle"}
    papers = [
        {"citation": f"10.1000/top-{index}", "doi": f"10.1000/top-{index}", "title": f"Top {index}",
         "authors": ["A"], "published": "2024", "cited_by": 1000 - index}
        for index in range(200)
    ]
    encoded = {"citation": "10.1000/encoded(one)", "doi": "10.1000/ENCODED(ONE)", "title": "Encoded",
               "authors": ["B"], "published": "2020", "cited_by": 2}
    preprint = {"citation": "2402.00001", "arxiv": "2402.00001", "doi": "", "title": "Preprint",
                "authors": ["C"], "published": "2024", "cited_by": 1}
    original = {"citation": "10.1000/original", "doi": "10.1000/original",
                "title": "A reprinted paper with an exact title", "authors": ["E"],
                "published": "2023", "cited_by": 0}
    unrelated = {"citation": "10.1000/unrelated", "doi": "10.1000/unrelated", "title": "Unrelated",
                 "authors": ["D"], "published": "2024", "cited_by": 0}
    selected, ranks = gallery.select_home_papers(
        papers + [encoded, preprint, original, unrelated], used, used_titles=titles,
    )
    assert len(ranks) == 200
    assert [paper["citation"] for paper in selected] == [
        *(paper["citation"] for paper in papers), encoded["citation"], preprint["citation"],
        original["citation"],
    ]
    assert unrelated["citation"] not in {paper["citation"] for paper in selected}


def test_home_wall_top_tiers_are_cumulative(tmp_path: Path) -> None:
    """验证 Top 10、Top 20、Top 50 和 Top 200 逐级包含。

    Args:
        tmp_path: pytest 提供的临时站点目录，用于生成自动封面。

    Returns:
        None: 等级标签或筛选分组未逐级包含时断言失败。

    Examples:
        ```python
        test_home_wall_top_tiers_are_cumulative(tmp_path)
        ```
    """
    ranks = {4: 4, 11: 11, 50: 50, 200: 200}
    papers = [
        {
            "citation": f"10.1000/rank-{rank}", "doi": f"10.1000/rank-{rank}",
            "title": f"Rank {rank}", "authors": ["A"], "published": "2024",
            "venue": "Journal", "cited_by": 300 - rank,
            "url": f"https://doi.org/10.1000/rank-{rank}",
        }
        for rank in ranks
    ]
    top_rank = {paper["citation"]: rank for paper, rank in zip(papers, ranks)}
    wall = gallery.prepare_home_papers(papers, top_rank, set(), [], {}, {}, set(), tmp_path)

    expected = {
        4: ["Top 10", "Top 20", "Top 50", "Top 200"],
        11: ["Top 20", "Top 50", "Top 200"],
        50: ["Top 50", "Top 200"],
        200: ["Top 200"],
    }
    for rank, item in zip(ranks, wall):
        assert [badge["label"] for badge in item["badges"]] == expected[rank]
        assert all(badge["kind"] == "rank" for badge in item["badges"])
        assert all(f"top-{label.split()[1]}" in item["groups"] for label in expected[rank])


def test_home_wall_includes_all_rule_papers(tmp_path: Path) -> None:
    """验证规则标签、规则技术与题名规则均进入首页并带有筛选标记。

    Args:
        tmp_path: pytest 提供的临时站点目录，用于生成没有原图时的自动封面。

    Returns:
        None: 任一规则来源遗漏、普通论文误入或筛选标记缺失时断言失败。

    Examples:
        ```python
        test_home_wall_includes_all_rule_papers(tmp_path)
        ```
    """
    def paper(key: str, title: str, citations: int, **extra: object) -> dict:
        """创建规则论文选择测试所需的最小题录。

        Args:
            key: DOI 与规范 citation。
            title: 论文题名。
            citations: 用于排序的引用量。
            extra: 追加的研究标签、技术标签等题录字段。

        Returns:
            dict: 可直接交给首页选择与卡片准备函数的题录。

        Examples:
            >>> paper("10.1000/a", "A Rule", 1)["title"]
            'A Rule'
        """
        return {
            "citation": key, "doi": key, "title": title, "authors": ["A"],
            "published": "2024", "venue": "Journal", "cited_by": citations,
            "url": f"https://doi.org/{key}", **extra,
        }

    top = paper("10.1000/top", "Unrelated Top Paper", 100)
    rule_base = paper(
        "10.1000/rule-base", "Belief Rule Base", 50, labels=["rule-base"], tags={},
    )
    rule_extraction = paper(
        "10.1000/extraction", "Learning from Data", 40, labels=[], tags={"rule-extraction": "title:data"},
    )
    combination_rule = paper("10.1000/combination", "A New Combination Rule", 30)
    ruled = paper("10.1000/ruled", "A Ruled Surface", 20)
    unrelated = paper("10.1000/unrelated", "Evidence Updates", 10)

    selected, ranks = gallery.select_home_papers(
        [top, ruled, unrelated, combination_rule, rule_extraction, rule_base], set(), limit=1,
    )
    selected_keys = [item["citation"] for item in selected]
    assert selected_keys == [
        "10.1000/top", "10.1000/rule-base", "10.1000/extraction", "10.1000/combination",
    ]
    assert gallery.is_rule_paper(top) is False
    assert gallery.is_rule_paper(ruled) is False
    assert gallery.is_rule_paper(unrelated) is False
    assert all(gallery.is_rule_paper({"title": "", "labels": [key], "tags": {}})
               for key in gallery.RULE_PAPER_KEYS)
    assert all(gallery.is_rule_paper({"title": "", "labels": [], "tags": {key: "test"}})
               for key in gallery.RULE_PAPER_KEYS)
    assert set(ranks) == {"10.1000/top"}

    wall = gallery.prepare_home_papers(selected, ranks, set(), [], {}, {}, set(), tmp_path)
    rule_items = [item for item in wall if item["is_rule"]]
    assert [item["citation"] for item in rule_items] == selected_keys[1:]
    assert all("rule" in item["groups"] for item in rule_items)
    assert all(item["badges"] == [] for item in rule_items)


def test_paper_visuals_validation_and_formula_conversion(tmp_path: Path) -> None:
    """验证论文视觉键、LaTeX、HTTPS 与本地图片路径的严格检查。

    Args:
        tmp_path: pytest 提供的临时目录。

    Returns:
        None: 接受合法记录后，每个无效样例都应抛出 ValueError。

    Examples:
        ```python
        test_paper_visuals_validation_and_formula_conversion(tmp_path)
        ```
    """
    assets = tmp_path / "assets"
    (assets / "figures").mkdir(parents=True)
    (assets / "figures" / "plot.png").write_bytes(b"png")
    (tmp_path / "outside.png").write_bytes(b"png")
    paper = {"citation": "10.1000/demo", "doi": "10.1000/demo", "arxiv": "2402.00001"}
    path = tmp_path / "visuals.yml"
    path.write_text(
        "10.1000/DEMO:\n  formula: 'x^2 + y^2'\n  preview_formula: 'x^2'\n"
        "  note: '式 (1)'\n  source: 'https://example.org/paper'\n"
        "  image: 'figures/plot.png'\n  label: '图 2'\n  source_url: 'https://example.org/figure'\n",
        encoding="utf-8",
    )
    loaded = gallery.load_paper_visuals([paper], path, assets)
    record = loaded["10.1000/demo"]
    assert "display=\"block\"" in record["math"] and record["preview_math"].startswith("<math")

    invalid = [
        "10.1000/demo: {}\n10.1000/DEMO: {}\n",
        "10.9999/missing: {}\n",
        "10.1000/demo:\n  formula: '\\sum_'\n",
        "10.1000/demo:\n  image: '../outside.png'\n  source_url: 'https://example.org/f'\n",
        "10.1000/demo:\n  image: 'http://example.org/f.png'\n  source_url: 'https://example.org/f'\n",
        "10.1000/demo:\n  image: 'figures/plot.png'\n",
    ]
    for text in invalid:
        path.write_text(text, encoding="utf-8")
        with pytest.raises(ValueError):
            gallery.load_paper_visuals([paper], path, assets)


def test_paper_visual_priority_and_deterministic_cover(tmp_path: Path) -> None:
    """验证图先于公式、公式先于封面，以及封面可重复生成。

    Args:
        tmp_path: pytest 提供的临时站点目录。

    Returns:
        None: 视觉类型、封面路径或重复生成内容不符时断言失败。

    Examples:
        ```python
        test_paper_visual_priority_and_deterministic_cover(tmp_path)
        ```
    """
    paper = {"citation": "10.1000/demo", "title": "A cover paper", "authors": ["Ada"],
             "published": "2024-05", "venue": "Journal", "cited_by": 12}
    method = {"formula": "x", "preview": "<math><mi>x</mi></math>",
              "figure": {"image": "https://example.org/method.png", "label": "图 1", "caption": "方法图", "source": "https://example.org/p"}}
    visual = {"image": "https://example.org/paper.png", "source_url": "https://example.org/figure",
              "formula": "y", "preview_math": "<math><mi>y</mi></math>", "note": "式 (2)"}
    chosen, has_image, has_formula = gallery.paper_visual(paper, method, visual, tmp_path)
    assert chosen["kind"] == "image" and "method.png" in chosen["html"]
    assert has_image and has_formula
    assert chosen["fallback_label"] == "核心公式" and "math" in chosen["fallback_html"]
    method["figure"]["image"] = ""
    chosen, _, _ = gallery.paper_visual(paper, method, visual, tmp_path)
    assert "paper.png" in chosen["html"]
    chosen, _, _ = gallery.paper_visual(paper, method, None, tmp_path)
    assert chosen["kind"] == "formula" and chosen["html"] == "<math><mi>x</mi></math>"
    chosen, _, _ = gallery.paper_visual(paper, None, visual, tmp_path / "other")
    assert chosen["kind"] == "image" and "paper.png" in chosen["html"]
    assert chosen["fallback_label"] == "核心公式" and "<math" in chosen["fallback_html"]
    formula_only = {key: value for key, value in visual.items() if key not in {"image", "source_url"}}
    chosen, _, _ = gallery.paper_visual(paper, None, formula_only, tmp_path)
    assert chosen["kind"] == "formula" and chosen["html"] == "<math><mi>y</mi></math>"
    chosen, has_image, has_formula = gallery.paper_visual(paper, None, None, tmp_path)
    assert chosen["kind"] == "cover" and not has_image and not has_formula
    first = (tmp_path / chosen["html"].split('"')[1]).read_bytes()
    cover_path = chosen["html"].split('"')[1]
    chosen, _, _ = gallery.paper_visual(paper, None, None, tmp_path)
    assert chosen["html"].split('"')[1] == cover_path
    assert (tmp_path / cover_path).read_bytes() == first
    assert b"A cover paper" in first and b"Ada" in first and b"2024" in first


def test_graph_index_builds_labels_and_papers() -> None:
    """检查知识图谱数据保留标签年代、论文节点与引用关系。

    Args:
        无。

    Returns:
        None: 标签、论文和关系字段缺失或错配时断言失败。

    Examples:
        ```python
        test_graph_index_builds_labels_and_papers()
        ```
    """
    labels = {
        "a": {
            "name": "方向 A", "count": 1, "previous": [], "next": ["b"], "similar": [],
            "methods": [], "classic": {"title": "经典", "authors": "A", "year": 2000,
                                       "url": "https://doi.org/10.1/x", "module": None},
            "latest": {"title": "最新", "authors": ["B"], "published": "2024-05",
                       "venue": "V", "url": "https://doi.org/10.1/y", "module": None,
                       "citation": "10.1/y"},
        },
    }
    wall = [{
        "citation": "10.1/x", "title": "经典", "authors": ["A"], "year": "2000",
        "published": "2000", "venue": "V", "original_url": "https://doi.org/10.1/x",
        "stats": {"count": 12}, "method": None, "labels": ["a"],
        "tag_evidence": {"a": "title:经典"}, "is_top": True, "top_rank": 1,
        "top_tiers": ["top-10", "top-20", "top-50", "top-200"],
        "is_docs": False, "is_rule": True, "is_method": False, "summary": "",
        "visual": {"kind": "cover", "cover": "covers/a.svg"}, "keywords": ["entropy"],
        "repository": "", "ccf": "A", "ccf_type": "期刊",
    }]
    relations = [{"from": "a", "to": "a", "note": "对照"}]
    graph = gallery.prepare_graph_index(labels, wall, {"a": {"name": "方向 A"}}, relations)
    node = graph["labels"]["a"]
    assert node["year"] == 2000 and node["classic"]["citation"] == "10.1/x"
    assert node["latest"]["published"] == "2024-05"
    paper = graph["papers"][0]
    assert paper["citation"] == "10.1/x" and paper["cited_by"] == 12
    assert paper["is_top"] and paper["top_rank"] == 1 and paper["labels"] == ["a"]
    assert paper["top_tiers"] == ["top-10", "top-20", "top-50", "top-200"]
    assert paper["is_rule"] is True
    assert paper["visual"]["kind"] == "cover" and graph["relations"] == relations


def test_gallery_translation_resources_match_sources() -> None:
    """验证英日韩资源覆盖稳定源键，且没有越界翻译代码、公式或匹配数据。

    Args:
        无。

    Returns:
        None: 任一语言的键、字段、数量、占位符或引用结构不一致时断言失败。

    Examples:
        ```python
        test_gallery_translation_resources_match_sources()
        ```
    """
    source_methods = gallery.yaml.safe_load(
        (gallery.ROOT / "example/gallery.yml").read_text(encoding="utf-8")
    )
    source_paper_methods = {
        item["id"]: item for item in gallery.load_paper_methods()
    }
    source_labels = gallery.yaml.safe_load(gallery.LABELS.read_text(encoding="utf-8"))
    source_tags = gallery.yaml.safe_load(gallery.TAGS.read_text(encoding="utf-8"))
    source_relations = gallery.yaml.safe_load(
        (gallery.ROOT / "data/relations.yml").read_text(encoding="utf-8")
    )
    source_visuals = gallery.yaml.safe_load(
        (gallery.ROOT / "data/paper_visuals.yml").read_text(encoding="utf-8")
    )
    source_figures = gallery.yaml.safe_load(
        (gallery.ASSETS / "figures/index.yml").read_text(encoding="utf-8")
    )
    placeholder = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)\}")

    for locale in (
        code for code in site_i18n.LOCALES if code != site_i18n.DEFAULT_LOCALE
    ):
        resources = site_i18n.load_gallery_resources(locale)

        assert set(resources["methods"]) == {item["id"] for item in source_methods}
        for item in source_methods:
            translated = resources["methods"][item["id"]]
            assert set(translated) == {
                "topic", "name", "summary", "authors",
                "intuition", "derivation", "test_case",
            }
            assert all(isinstance(value, str) and value.strip() for value in translated.values())
            assert all(isinstance(value, str) and value.isprintable() for value in translated.values())

        assert set(resources["paper_methods"]) == set(source_paper_methods)
        for key, source in source_paper_methods.items():
            translated = resources["paper_methods"][key]
            assert set(translated) == {"name", "sources"}
            assert len(translated["sources"]) == len(source["sources"])
            assert all(isinstance(source_text, str) and source_text.strip()
                       for source_text in translated["sources"])

        assert set(resources["labels"]) == set(source_labels)
        assert set(resources["tags"]) == {row[0] for row in source_tags}
        assert all(isinstance(value, str) and "\ufffd" not in value
                   for value in [*resources["labels"].values(), *resources["tags"].values()])

        assert [
            (edge["from"], edge["to"]) for edge in resources["relations"]
        ] == [(edge["from"], edge["to"]) for edge in source_relations]
        for source, translated in zip(source_relations, resources["relations"]):
            assert set(translated) == {
                "from", "to", *(["note"] if "note" in source else []),
                *(["reference"] if "reference" in source else []),
            }
            assert all(isinstance(translated[field], str) and translated[field].strip()
                       for field in set(translated) - {"from", "to"})

        assert set(resources["visuals"]) == set(source_visuals)
        for key in source_visuals:
            translated = resources["visuals"][key]
            assert set(translated) == {"note"}
            assert isinstance(translated["note"], str) and translated["note"].strip()

        assert set(resources["figures"]) == set(source_figures)
        for key in source_figures:
            translated = resources["figures"][key]
            assert set(translated) == {"label", "caption", "credit"}
            assert all(isinstance(value, str) and value.strip() for value in translated.values())

        ui_messages = site_i18n.merge_ui_catalogs(
            [resources["template"], resources["gallery"], resources["graph"]], locale,
        )
        assert ui_messages
        for source, translated in ui_messages.items():
            assert source.strip() and translated.strip() and "\ufffd" not in translated
            assert set(placeholder.findall(source)) == set(placeholder.findall(translated))
