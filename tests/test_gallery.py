"""检查项目站可复制示例、题录更新和公开页面的内容。"""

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
    assert sorted(urls) == sorted(api_urls | {homepage})
    assert "&lt;b&gt;Graph&lt;/b&gt;" in page and "A &amp; B" in page
    assert "https://arxiv.org/abs/2402.13058v2" in page
    assert "10.48550/arXiv.2402.13058" in page
    assert page.count('class="equation"') == len(methods)
    assert page.count('class="paper-card"') == 1
    assert 'id="paper-dialog"' in page and 'id="wall-data"' in page
    assert 'data-wall="rule">规则论文</button>' in page
    assert 'id="example-edl"' in page and 'id="example-rgs"' in page
    assert '<link rel="stylesheet" href="graph.css' in page
    assert '<script src="safe-url.js' in page and page.index('safe-url.js') < page.index('graph.js')
    assert '<script src="graph.js' in page and '<div id="knowledge-graph"></div>' in page
    assert '<option value="rule">规则论文</option>' in (tmp_path / "graph.js").read_text(encoding="utf-8")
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
    assert all({"kind": "rule", "label": "规则论文"} in item["badges"] for item in rule_items)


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
    assert paper["is_rule"] is True
    assert paper["visual"]["kind"] == "cover" and graph["relations"] == relations
