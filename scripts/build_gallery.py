"""把公开方法示例与 arXiv 题录构建成可直接托管的 DSTZ 站点。"""

import argparse
import re
import shutil
import time
import xml.etree.ElementTree as ET
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import urlencode

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer

from scripts.paper_source import _fetch

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets/gallery"
TOPICS = ("证据融合", "推理与决策", "结构化证据", "不确定性", "证据学习")
QUERIES = (
    "evidential deep learning", "evidential regression", "belief functions",
    "dempster-shafer", "evidence theory", "evidential classification",
    "evidential clustering", "deng entropy", "random graph set", "random permutation set",
)


def load_methods() -> list[dict]:
    """读取仓库内的示例，检查站内定位、论文来源与接口路径。

    **Args:** 无需传参。读取 `example/gallery.yml`。

    Returns:
        list[dict]: 按展示顺序排列的方法，含相对 API 链接。

    Raises:
        ValueError: 标识重复、分类未知、链接或示例字段无效。

    Examples:
        >>> all(m["api_path"].startswith("docs/api/") for m in load_methods())
        True
    """
    methods = yaml.safe_load((ROOT / "example/gallery.yml").read_text(encoding="utf-8"))
    seen = set()
    for method in methods:
        key = method["id"]
        if key in seen or not re.fullmatch(r"[a-z][a-z0-9-]*", key):
            raise ValueError(f"无效或重复的方法标识 {key}")
        seen.add(key)
        if method["topic"] not in TOPICS or not isinstance(method["year"], int):
            raise ValueError(f"{key} 的分类或年份无效")
        if not re.fullmatch(r"https://(?:doi\.org/10\.\d+|arxiv\.org/abs)/\S+", method["url"]):
            raise ValueError(f"{key} 缺少原文链接")
        for field in ("name", "title", "authors", "venue", "summary", "code", "output"):
            if not isinstance(method[field], str) or not method[field].strip():
                raise ValueError(f"{key} 的 {field} 必须是非空字符串")
        api = method["api"]
        if not re.fullmatch(r"dstz(?:\.[a-zA-Z_]\w*){2,}", api):
            raise ValueError(f"{key} 的接口名无效")
        module = api.rsplit(".", 1)[0].replace(".", "/").removeprefix("dstz/")
        method["api_path"] = f"docs/api/{module}/#{api}"
    return methods


def parse_feed(data: bytes) -> list[dict]:
    """从 Atom 数据提取题名、作者、首次提交日期及 arXiv 编号。

    响应不是完整的 XML 时，解析器抛出 `ET.ParseError`。

    Args:
        data (bytes): arXiv 返回的 XML 字节。只接受现代编号，版本号用于原文链接。

    Returns:
        list[dict]: 按首次提交日期倒序排列的题录，每篇保留返回的最高版本。

    Raises:
        ValueError: 未得到有效题录或日期无效。

    References:
        [arXiv API User's Manual](https://info.arxiv.org/help/api/user-manual.html)。

    Examples:
        >>> parse_feed(b"<feed/>")
        Traceback (most recent call last):
        ...
        ValueError: arXiv 未返回有效论文
    """
    records = {}
    for entry in ET.fromstring(data).findall("{*}entry"):
        match = re.fullmatch(
            r"https?://arxiv\.org/abs/(\d{4}\.\d{4,5})v(\d+)", entry.findtext("{*}id", ""),
        )
        title = " ".join(entry.findtext("{*}title", "").split())
        authors = [node.text.strip() for node in entry.findall("{*}author/{*}name") if node.text]
        if not match or not title or not authors:
            continue
        identifier, version = match.groups()
        if identifier in records and records[identifier]["version"] >= int(version):
            continue
        published = date.fromisoformat(entry.findtext("{*}published", "")[:10])
        records[identifier] = {
            "id": identifier, "version": int(version), "published": published,
            "title": title, "authors": authors,
        }
    if not records:
        raise ValueError("arXiv 未返回有效论文")
    return sorted(records.values(), key=lambda paper: paper["published"], reverse=True)


def fetch_papers() -> list[dict]:
    """按题名查询 arXiv，短暂故障时最多重试两次。

    **Args:** 无需传参。请求 arXiv 固定端点，使用论文下载器的域名和响应大小检查。

    Returns:
        list[dict]: 最近提交的至多 48 篇相关预印本。

    Raises:
        ValueError: 请求失败、响应超过 2 MiB 或没有有效题录。
        ET.ParseError: 最后一次响应仍无法解析。

    Examples:
        ```python
        papers = fetch_papers()
        ```
    """
    query = urlencode({
        "search_query": " OR ".join(f'ti:"{term}"' for term in QUERIES),
        "max_results": 48, "sortBy": "submittedDate", "sortOrder": "descending",
    })
    url = "https://export.arxiv.org/api/query?" + query
    for delay in (4, 12, 0):
        try:
            data, _ = _fetch(url, 2 * 1024 * 1024, frozenset({"export.arxiv.org"}))
            return parse_feed(data)
        except (ET.ParseError, ValueError):
            if not delay:
                raise
            time.sleep(delay)


def build(output: Path, papers: list[dict], revision: str) -> None:
    """生成静态首页与样式脚本，核对指向同一版本 MkDocs 的函数链接。

    缺少文档或静态资源时，文件读取会抛出 `FileNotFoundError`。

    Args:
        output (Path): 站点根目录。须先将 MkDocs 构建到其 `docs` 子目录。
        papers (list[dict]): 从 arXiv 获取的题录，离线预览传空列表。
        revision (str): 安装命令对应的 Git 提交号，或本地预览用的 `main`。

    Returns:
        None: 写入首页与静态资源。

    Raises:
        ValueError: 版本号无效或方法对应的 API 锚点缺失。

    Examples:
        ```python
        build(Path("site"), [], "main")
        ```
    """
    if revision != "main" and not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("请使用完整 Git 提交号或 main")
    methods = load_methods()
    for method in methods:
        path, anchor = method["api_path"].split("#")
        html = (output / path / "index.html").read_text(encoding="utf-8")
        if f'id="{anchor}"' not in html:
            raise ValueError(f"API 页面缺少 {anchor}")
        method["highlighted"] = highlight(
            method["code"].strip(), PythonLexer(), HtmlFormatter(nowrap=True),
        ).rstrip()

    environment = Environment(
        loader=FileSystemLoader(ASSETS), autoescape=True, undefined=StrictUndefined,
        trim_blocks=True, lstrip_blocks=True,
    )
    html = environment.get_template("index.html.jinja").render(
        methods=methods, papers=papers, topics=TOPICS, revision=revision,
        years=sorted({method["year"] for method in methods}, reverse=True),
        updated=datetime.now(timezone.utc).date(),
    )
    for asset in ("gallery.css", "gallery.js", "density.png"):
        shutil.copyfile(ASSETS / asset, output / asset)
    (output / "index.html").write_text(html, encoding="utf-8")
    print(f"{len(methods)} 个方法示例，{len(papers)} 篇 arXiv 预印本")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="已含 docs/ 的站点目录")
    parser.add_argument("--refresh", action="store_true", help="联网获取 arXiv 题录")
    parser.add_argument("--revision", default="main", help="示例对应的 Git 提交号")
    args = parser.parse_args()
    build(args.output, fetch_papers() if args.refresh else [], args.revision)
