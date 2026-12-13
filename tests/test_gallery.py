"""检查项目站可复制示例、题录更新和公开页面的内容。"""

import html
import re
import subprocess
import sys
from pathlib import Path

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
    assert "&lt;b&gt;Graph&lt;/b&gt;" in page and "A &amp; B" in page
    assert "https://arxiv.org/abs/2402.13058v2" in page
    assert "10.48550/arXiv.2402.13058" in page
    for method in methods:
        key = method["id"]
        block = re.search(f'<code id="code-{key}">(.*?)</code>', page, re.DOTALL)
        assert block and f'data-copy="code-{key}"' in page
        source = html.unescape(re.sub(r"<[^>]+>", "", block[1]))
        assert source == method["code"].strip()
        result = subprocess.run(
            [sys.executable, "-B", "-c", source], cwd=gallery.ROOT,
            capture_output=True, text=True, timeout=20, check=False,
        )
        assert result.returncode == 0, (key, result.stderr)
        assert result.stdout.strip() == method["output"].strip(), key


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
