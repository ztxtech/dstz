"""将论文图解、方法实现、测试和累计题录构建成 DSTZ 项目站。"""

from __future__ import annotations

import argparse
import ast
import json
import re
import shutil
import time
import urllib.error
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote, urlencode, urlsplit

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from latex2mathml.converter import convert
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer

from scripts import paper_library as library
from scripts.paper_curate import DAILY_CONFERENCES, conference_papers
from scripts.paper_source import _fetch
from scripts.paper_venues import load_venues, venue_index, venue_rank

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets/gallery"
SITE_URL = "https://ztxtech.github.io/dstz/"
TOPICS = ("证据融合", "推理与决策", "结构化证据", "不确定性", "证据学习")
LABELS = ROOT / "data/labels.yml"
TAGS = ROOT / "data/tags.yml"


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
        for field in ("name", "title", "authors", "venue", "summary", "code", "output",
                      "intuition", "formula", "derivation", "test_case", "test", "test_output"):
            if not isinstance(method[field], str) or not method[field].strip():
                raise ValueError(f"{key} 的 {field} 必须是非空字符串")
        api = method["api"]
        if not re.fullmatch(r"dstz(?:\.[a-zA-Z_]\w*){2,}", api):
            raise ValueError(f"{key} 的接口名无效")
        module = api.rsplit(".", 1)[0].replace(".", "/").removeprefix("dstz/")
        method["api_path"] = f"docs/api/{module}/#{api}"
        method["related"] = []
        method["math"] = convert(method["formula"], display="block")
        compact = re.split(r",\\q+uad", method["formula"])[0]
        method["preview"] = convert(method.get("preview_formula", compact), display="block")
    return methods


def attach_materials(methods: list[dict]) -> list[dict]:
    """关联图源和阅读路线。带 reference 的边指向实际引用前文的论文。

    Args:
        methods: 从方法库读入的记录，原地加入插图与双向跳转信息。

    Returns:
        list[dict]: 每条关系仅出现一次的绘图数据。

    Raises:
        ValueError: 图源不安全、关系重复或有孤立节点。

    Examples:
        >>> bool(attach_materials(load_methods()))
        True
    """
    figures = yaml.safe_load((ASSETS / "figures/index.yml").read_text(encoding="utf-8"))
    relations = yaml.safe_load((ROOT / "data/relations.yml").read_text(encoding="utf-8"))
    by_id = {m["id"]: m for m in methods}
    if figures.keys() - by_id.keys():
        raise ValueError("插图与方法标识不一致")
    for method in methods:
        figure = figures.get(method["id"])
        method["figure"] = figure
        if not figure:
            continue
        if not re.fullmatch(r"https://[^\s]+", figure["source"]):
            raise ValueError("缺少原图出处")
        image = figure["image"]
        if image and not re.fullmatch(r"https://[\w.-]+/[^\s]+|figures/[\w-]+\.(?:png|jpg|webp)", image):
            raise ValueError("无效的插图地址")
    pairs = set()
    for edge in relations:
        start, end = edge["from"], edge["to"]
        pair = frozenset((start, end))
        if start == end or pair in pairs or not pair <= by_id.keys():
            raise ValueError("论文关系重复或无效")
        if edge.get("reference"):
            if not re.fullmatch(r"https://(?:api\.crossref\.org/works|arxiv\.org/pdf)/\S+", edge["url"]):
                raise ValueError("无效的引用证据链接")
        elif not edge.get("note"):
            raise ValueError("方法对照缺少解释")
        pairs.add(pair)
        for key, other in ((start, end), (end, start)):
            by_id[key]["related"].append({
                **edge, "key": other, "name": by_id[other]["name"],
                "source": edge.get("url", by_id[end]["url"]),
            })
    if any(not method["related"] for method in methods):
        raise ValueError("图谱中存在孤立节点")
    return relations


def load_labels(methods: list[dict]) -> dict[str, dict]:
    """定位经典论文，按其年份生成后序标签，并补全双向的相似关系。

    Args:
        methods: 方法库记录。经典论文可由方法标识或种子库中的 DOI 指定。

    Returns:
        dict[str, dict]: 以稳定标识索引的标签、题名匹配词和阅读顺序。

    Raises:
        ValueError: 标签、论文或关系无效，或前序年份未早于当前年份。

    Examples:
        >>> load_labels(load_methods())["edl"]["classic"]["year"]
        2018
    """
    labels = yaml.safe_load(LABELS.read_text(encoding="utf-8"))
    by_id = {m["id"]: m for m in methods}
    records = (json.loads(line) for line in library.SEED.read_text(encoding="utf-8").splitlines())
    by_doi = {}
    for paper in records:
        if paper["doi"]:
            by_doi[paper["doi"].lower()] = paper
        # 书章重印等版本编号仍可指定经典论文，命中后归到主记录。
        for version in paper.get("versions", []):
            if version.get("doi"):
                by_doi.setdefault(version["doi"].lower(), paper)
    for key, label in labels.items():
        if not re.fullmatch(r"[a-z][a-z0-9-]*", key) or not label["name"].strip():
            raise ValueError(f"标签缺少有效标识或名称 {key}")
        if set(label["methods"]) - by_id.keys():
            raise ValueError(f"{key} 引用了未知方法")
        requested = {doi.lower() for doi in label.get("include", [])}
        if requested - by_doi.keys():
            raise ValueError(f"{key} 指定的论文不在种子库中")
        label["include"] = {by_doi[doi]["doi"].lower() for doi in requested}
        ref = label["classic"]
        if ref in by_id and ref in label["methods"]:
            source = by_id[ref]
            label["classic"] = {
                "title": source["title"], "authors": source["authors"], "year": source["year"],
                "url": source["url"], "module": ref,
            }
        elif ref.lower() in by_doi:
            source = by_doi[ref.lower()]
            label["classic"] = {
                "title": source["title"], "authors": " · ".join(source["authors"]),
                "year": int(source["published"][:4]), "url": "https://doi.org/" + quote(source["doi"]),
                "module": None,
            }
        else:
            raise ValueError(f"{key} 经典论文无法定位 {ref}")
        label["terms"] = {library.normalized(term): term for term in label["terms"]}
        if not all(label["terms"]):
            raise ValueError(f"{key} 的题名匹配词为空")
        label.update(next=[], latest=None, count=0)

    years = {key: label["classic"]["year"] for key, label in labels.items()}
    for key, label in labels.items():
        for edge in ("previous", "similar"):
            targets = label[edge]
            if key in targets or set(targets) - labels.keys() or len(set(targets)) != len(targets):
                raise ValueError(f"{key} 的 {edge} 关系无效")
        for earlier in label["previous"]:
            if years[earlier] >= years[key]:
                raise ValueError(f"{key} 的前序标签年份无效 {earlier}")
            labels[earlier]["next"].append(key)
        for peer in label["similar"]:
            if key not in labels[peer]["similar"]:
                labels[peer]["similar"].append(key)
    for key, label in labels.items():
        if set(label["similar"]).intersection(label["previous"] + label["next"]):
            raise ValueError(f"{key} 的时序和相似关系重复")
        for edge in ("previous", "next", "similar"):
            label[edge].sort(key=years.__getitem__)
    return labels


def link_labels(methods: list[dict], papers: list[dict], labels: dict[str, dict]) -> None:
    """给方法和题录添加研究标签，并选出每个方向在库内最近的论文。

    Args:
        methods: 方法库记录，优先使用人工指定的标签，再补充题名命中项。
        papers: 按出版日期倒序排列的页面索引，含原文链接和匹配的方法标识。
        labels: 本次构建读取的标签词表。人工指定的 DOI 独立于题名短语匹配。

    Returns:
        None: 原地写入方法和题录的标签，更新标签收录数和最新论文。

    Raises:
        ValueError: 方法缺少研究标签。

    Examples:
        >>> methods = load_methods()
        >>> link_labels(methods, [], load_labels(methods))
        >>> all(method["labels"] for method in methods)
        True
    """
    by_id = {m["id"]: m for m in methods}
    for key, method in by_id.items():
        keys = [tag for tag, label in labels.items() if key in label["methods"]]
        if not keys:
            raise ValueError(f"{key} 缺少研究标签")
        method["labels"] = sorted(keys, key=lambda tag: (
            labels[tag]["classic"]["module"] != key, len(labels[tag]["methods"]),
        ))
    aliases = {}
    for key, label in labels.items():
        terms = "|".join(map(re.escape, [label["name"], *label["aliases"]]))
        aliases[key] = re.compile(r"(?<!\w)(?:" + terms + r")(?!\w)", re.IGNORECASE)
    for paper in papers:
        # 列举中的 “Evidence, Theory” 不能合成研究术语 “evidence theory”。
        title = " ".join(library.normalized(part) for part in re.split(r"[,;，；]", paper["title"]))
        method = by_id.get(paper["module"])
        keys = list(method["labels"]) if method else []
        evidence = {key: "method:" + paper["module"] for key in keys}
        for tag, label in labels.items():
            if tag in keys:
                continue
            if (paper.get("doi", "").lower() in label["include"]
                    or paper["url"].lower() == label["classic"]["url"].lower()):
                evidence[tag] = "curated:" + paper["url"]
            elif match := aliases[tag].search(paper["title"]):
                evidence[tag] = "title:" + match.group()
            else:
                for token, term in label["terms"].items():
                    if token in title:
                        evidence[tag] = "title:" + term
                        break
                if tag not in evidence:
                    for word in paper.get("keywords", []):
                        if aliases[tag].fullmatch(word) or library.normalized(word) in label["terms"]:
                            evidence[tag] = "keyword:" + word
                            break
            if tag in evidence:
                keys.append(tag)
        # 同一处冲突融合短语只保留具体方向，独立出现的融合方法仍能进入图谱。
        if "conflict" in evidence and evidence.get("fusion", "").startswith("title:"):
            phrase = library.normalized(evidence["fusion"].split(":", 1)[1])
            if phrase in library.normalized(evidence["conflict"]) and title.count(phrase) == 1:
                del evidence["fusion"]
                keys.remove("fusion")
        paper["labels"] = keys
        paper["tags"] = evidence
        if method:
            method["labels"] = keys
        for tag in keys:
            label = labels[tag]
            label["count"] += 1
            if label["latest"] is None:
                label["latest"] = paper


def extract_abstract_terms(records: list[dict]) -> None:
    """从摘要中提取词表内的多词术语，排除单词和缩写的歧义。

    Args:
        records: 各来源返回的题录列表，摘要字符串放在 `abstract` 字段。

    Returns:
        None: 原地移除原始摘要，将匹配短语按出现顺序去重后写入 `abstract_terms`。
            缺少摘要时保留已有术语。

    Examples:
        >>> rows = [{"abstract": "We study fault diagnosis using a CNN."}]
        >>> extract_abstract_terms(rows)
        >>> rows
        [{'abstract_terms': ['fault diagnosis']}]
    """
    entries = yaml.safe_load(TAGS.read_text(encoding="utf-8"))
    terms = {term for _, _, _, *aliases in entries for term in aliases if " " in term}
    patterns = [r"[\s_‐‑–—-]+".join(map(re.escape, term.split()))
                for term in sorted(terms, key=len, reverse=True)]
    pattern = re.compile(r"(?<!\w)(" + "|".join(patterns) + r")s?(?!\w)", re.IGNORECASE)
    for paper in records:
        text = paper.pop("abstract", "")
        if text:
            matches = (" ".join(match[1].split()) for match in pattern.finditer(text))
            paper["abstract_terms"] = list(dict.fromkeys(matches))


def annotate_papers(papers: list[dict], labels: dict[str, dict]) -> dict[str, dict]:
    """归并中英文别名，按题名、来源关键词和摘要术语标注技术与研究问题。

    Args:
        papers: 已由 `link_labels` 关联研究方向的题录，原地补充标签及其依据。
        labels: 脉络图的研究方向，复用其标识及显示名称。

    Returns:
        dict[str, dict]: 以稳定标识为键的词表，含类别、别名、名称和命中篇数。

    Raises:
        ValueError: 标识、类别无效，或同一规范化名称对应多个标识。

    Examples:
        >>> annotate_papers([], {})["cnn"]["name"]
        '卷积神经网络'
    """
    catalog = {}
    owners = {}
    entries = [(key, "technique", label["name"], *label["aliases"]) for key, label in labels.items()]
    entries.extend(yaml.safe_load(TAGS.read_text(encoding="utf-8")))
    for key, kind, name, *aliases in entries:
        if key in catalog or not re.fullmatch(r"[a-z][a-z0-9-]*", key) or kind not in ("technique", "problem"):
            raise ValueError(f"标签定义无效或重复：{key}")
        for alias in [name, *aliases]:
            token = library.normalized(alias)
            if not token or owners.setdefault(token, key) != key:
                raise ValueError(f"标签别名冲突：{alias} → {owners.get(token)} / {key}")
        catalog[key] = {"name": name, "kind": kind, "aliases": aliases, "count": 0}

    # 保留词界，避免 CNN 等缩写命中其他单词，也避免跨逗号拼接术语。
    patterns = {}
    for key, tag in catalog.items():
        if key in labels:
            continue
        phrases = sorted([tag["name"], *tag["aliases"]], key=len, reverse=True)
        alternatives = [r"[\s_‐‑–—-]+".join(map(re.escape, phrase.split())) for phrase in phrases]
        patterns[key] = re.compile(r"(?<!\w)(?:" + "|".join(alternatives) + r")s?(?!\w)", re.IGNORECASE)
    for paper in papers:
        tags = paper["tags"]
        # 电力设备的状态评估可能使用同一英文名称。
        title = re.sub(r"\b(?:power[ -]+transformers?|transformer(?=[ -]+condition))\b",
                       ",", paper["title"], flags=re.IGNORECASE)
        for key, pattern in patterns.items():
            match = pattern.search(title)
            if match:
                tags[key] = "title:" + match.group()
        for field, source in (("keywords", "keyword"), ("abstract_terms", "abstract")):
            for phrase in paper.get(field, []):
                key = owners.get(library.normalized(phrase))
                if key in patterns:
                    tags.setdefault(key, source + ":" + phrase)
        if "edl" in tags or "bayesian-evidential" in tags:
            tags.pop("evidential-learning", None)
        # 同一短语若已指明具体技术，不再从中截取通用任务词。
        for technique, problem in (("classification", "classify"), ("regression", "regress"),
                                   ("logistic", "regress"), ("rough-sets", "approximation"),
                                   ("clustering", "cluster"), ("fusion", "combine"), ("conflict", "combine")):
            if technique in tags and tags.get(problem, "").startswith("title:"):
                phrase = tags[problem].split(":", 1)[1].casefold()
                if phrase.removesuffix("s") in tags[technique].casefold() and title.casefold().count(phrase) == 1:
                    del tags[problem]
        for key in tags:
            catalog[key]["count"] += 1
    return catalog


def source_excerpt(api: str) -> tuple[str, str]:
    """从同一提交读取函数实现，省略在 API 页已有的长文档字符串。

    Args:
        api: 经校验的完整函数名。

    Returns:
        tuple[str, str]: GitHub 文件和行号定位，以及带签名的实现代码。

    Raises:
        ValueError: 目标不是模块中的顶层 Python 函数。

    Examples:
        >>> source_excerpt("dstz.edl.dirichlet")[0].startswith("dstz/edl.py#L")
        True
    """
    module, name = api.rsplit(".", 1)
    path = module.replace(".", "/") + ".py"
    source = (ROOT / path).read_text(encoding="utf-8")
    lines = source.splitlines()
    for node in ast.parse(source).body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            code = lines[node.lineno - 1:node.end_lineno]
            if ast.get_docstring(node) is not None:
                doc = node.body[0]
                del code[doc.lineno - node.lineno:doc.end_lineno - node.lineno + 1]
            return f"{path}#L{node.lineno}", "\n".join(code)
    raise ValueError(f"未找到 {api} 的实现")


def parse_feed(data: bytes) -> list[dict]:
    """从 Atom 数据提取题名、作者、首次提交日期及 arXiv 编号。

    响应不是完整的 XML 时，解析器抛出 `ET.ParseError`。

    Args:
        data (bytes): arXiv 返回的 XML 字节，含新旧编号及版本。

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
            rf"https?://arxiv\.org/abs/({library.ARXIV})v(\d+)", entry.findtext("{*}id", ""),
        )
        title = " ".join(entry.findtext("{*}title", "").split())
        authors = [node.text.strip() for node in entry.findall("{*}author/{*}name") if node.text]
        if not match or not title or not authors:
            continue
        identifier, version = match.groups()
        if identifier in records and records[identifier]["version"] >= int(version):
            continue
        published = date.fromisoformat(entry.findtext("{*}published", "")[:10])
        doi = entry.findtext("{*}doi", "").strip()
        records[identifier] = {
            "id": identifier, "version": int(version), "published": published,
            "title": title, "authors": authors,
            "abstract": entry.findtext("{*}summary") or "",
            "keywords": [node.get("term") for node in entry.findall("{*}category") if node.get("term")],
            "doi": doi if re.fullmatch(library.DOI, doi) else "",
        }
    if not records:
        raise ValueError("arXiv 未返回有效论文")
    return sorted(records.values(), key=lambda paper: paper["published"], reverse=True)


def fetch_papers(since: date | None = None) -> list[dict]:
    """按更新时间分页查询 arXiv，服务繁忙时补采最近提交的论文。

    Args:
        since: 需要覆盖的最早日期。默认 `None` 表示从种子库采集日开始。

    Returns:
        list[dict]: 读至时间边界的预印本题录及其最新版本。

    Raises:
        ValueError: 请求失败、响应超过 4 MiB 或没有有效题录。
        ET.ParseError: 最后一次响应仍无法解析。

    Examples:
        ```python
        papers = fetch_papers()
        ```
    """
    since = since or date.fromisoformat(library.SEED_DATE)
    terms = [term.lower() for term in library.QUERIES]
    terms[terms.index("belief function")] = "belief functions"
    for size, order, delay in ((200, "lastUpdatedDate", 4), (48, "submittedDate", 12),
                               (48, "submittedDate", 0)):
        params = {
            "search_query": " OR ".join(f'ti:"{term}"' for term in terms),
            "max_results": size, "sortBy": order, "sortOrder": "descending",
        }
        records = []
        try:
            while True:
                url = "https://export.arxiv.org/api/query?" + urlencode(params)
                data, _ = _fetch(url, 4 * 1024 * 1024, frozenset({"export.arxiv.org"}))
                for paper in parse_feed(data):
                    if not library.unrelated_title(paper["title"]):
                        records.append(paper)
                feed = ET.fromstring(data)
                entries = feed.findall("{*}entry")
                date_field = "{*}updated" if order == "lastUpdatedDate" else "{*}published"
                last_date = date.fromisoformat(entries[-1].findtext(date_field, "")[:10])
                offset = params.get("start", 0) + len(entries)
                if last_date < since or offset >= int(feed.findtext("{*}totalResults", "0")):
                    return records
                if offset >= 10000:
                    raise ValueError("arXiv 分页超出检索范围")
                params["start"] = offset
                time.sleep(4)
        except (ET.ParseError, ValueError):
            if not delay:
                raise
            print("::warning::arXiv 暂时不可用，将查询最近提交的 48 条并与历史库合并")
            time.sleep(delay)


def collect(output: Path, refresh: bool, deployed: bool) -> tuple[list[dict], dict]:
    """恢复存量，分别检索来源。某个来源失败时保留上次采集日期。

    Args:
        output: 站点目录，同时保存上次本地构建的论文库。
        refresh: `True` 检索 arXiv、OpenAlex 与 Crossref，`False` 仅合并离线题录。
        deployed: `True` 恢复已发布快照，`False` 恢复本地快照。

    Returns:
        tuple[list[dict], dict]: 去重后的完整题录及各来源上次成功扫描的日期。

    Raises:
        ValueError: 历史快照或种子数据无效，或所有检索来源均失败。

    Examples:
        ```python
        papers, updated = collect(Path("site"), False, False)
        ```
    """
    previous = library.history(output, deployed)
    updated = previous["updated"]
    seed = [json.loads(line) for line in library.SEED.read_text(encoding="utf-8").splitlines()]
    # 恢复历史题录时尊重种子库中人工更正和删除的关联。
    known = {code.lower(): row for row in seed for code in (row.get("doi"), row.get("arxiv")) if code}
    restored = []
    for paper in previous["papers"]:
        if library.unrelated_title(paper["title"]):
            continue
        current = known.get(paper.get("doi", "").lower()) or known.get(paper.get("arxiv", "").lower())
        if current:
            paper.pop("repository", None)
            if paper.get("version", 0) <= current.get("version", 0):
                paper.pop("abstract_terms", None)
        restored.append(paper)
    batches = [seed, restored]
    if refresh:
        today = datetime.now(timezone.utc).date()
        found = 0
        sources = (("arXiv", fetch_papers), ("OpenAlex", library.openalex), ("Crossref", library.crossref))
        for source, fetch in sources:
            since = date.fromisoformat(updated.get(source, library.SEED_DATE)) - timedelta(days=7)
            try:
                records = fetch(since)
                extract_abstract_terms(records)
                records = library.merge(records)
            except (ET.ParseError, ValueError, KeyError, TypeError, IndexError, AttributeError) as error:
                print(f"::warning::{source} 检索失败，保留已有题录（{type(error).__name__}）")
                continue
            batches.append(records)
            found += 1
            updated[source] = today.isoformat()
            print(f"{source} 命中 {len(records)} 条")
        # 没有 DOI 的会议录（NeurIPS、ICML、ICLR 等）只能从 Semantic Scholar 补。
        try:
            records = library.merge(conference_papers(today - timedelta(days=730), DAILY_CONFERENCES))
            batches.append(records)
            found += 1
            updated["Semantic Scholar"] = today.isoformat()
            print(f"Semantic Scholar 会议检索命中 {len(records)} 条")
        except (urllib.error.URLError, OSError, ValueError, KeyError, TypeError) as error:
            print(f"::warning::会议检索失败，保留已有题录（{type(error).__name__}）")
        if not found:
            raise ValueError("所有检索源均失败，停止发布")
    papers = library.merge(*batches)
    if refresh:
        try:
            count = library.enrich_citations(papers)
            print(f"Semantic Scholar 补充 {count} 条引用次数")
        except (urllib.error.URLError, ValueError, KeyError, TypeError) as error:
            print(f"::warning::引用次数补全失败，保留已有统计（{type(error).__name__}）")
        papers = library.merge(papers)
    return papers, updated


def load_paper_methods() -> list[dict]:
    """读取按原文定位的方法标签。

    **Args:** 无需传参，读取 data/paper_methods.yml。

    Returns:
        list[dict]: 每个方法的研究方向、出处及可选的实现与教学入口。

    Examples:
        >>> bool(load_paper_methods())
        True
    """
    return yaml.safe_load((ROOT / "data/paper_methods.yml").read_text(encoding="utf-8"))


def index_papers(methods: list[dict], papers: list[dict], annotations: list[dict]) -> tuple[list, dict, dict]:
    """合并题录，关联方法卡、自动标签和按原文核对的算法。

    Args:
        methods: 方法卡，原地补充研究方向。
        papers: 多来源题录，允许只构建部分论文。
        annotations: 各方法对应的 DOI 或带版本的 arXiv 编号与原文位置。

    Returns:
        tuple[list, dict, dict]: 论文索引、方向和标签词表。预印本只匹配指定版本。

    Raises:
        ValueError: 标签重复、分支未知或原文依据无效。

    Examples:
        >>> index_papers(load_methods(), [], [])[0]
        []
    """
    papers = library.consolidate(library.merge(papers))
    venues = venue_index(load_venues())
    paper_index = []
    modules = {m["url"].lower(): m["id"] for m in methods}
    for paper in papers:
        identifier = paper["arxiv"]
        preprint = "https://arxiv.org/abs/" + identifier
        doi_url = "https://doi.org/" + paper["doi"]
        link = paper.get("link", "")
        version = f'v{paper["version"]}' if paper["version"] else ""
        rank = venue_rank(paper["venue"], venues)
        if rank is None:
            rank = next((found for entry in paper.get("versions", [])
                         if (found := venue_rank(entry.get("venue", ""), venues))), None)
        entry = {
            **paper,
            "url": (preprint + version if identifier
                    else "https://doi.org/" + quote(paper["doi"]) if paper["doi"] else link),
            "citation": paper["doi"] or (f"10.48550/arXiv.{identifier}" if identifier else link),
            "module": (modules.get((preprint + version).lower()) or modules.get(preprint.lower())
                       or modules.get(doi_url.lower())),
        }
        if rank:
            entry.update(ccf=rank["ccf"], ccf_type=rank["type"], venue_short=rank["short"])
        paper_index.append(entry)

    labels = load_labels(methods)
    link_labels(methods, paper_index, labels)
    catalog = annotate_papers(paper_index, labels)
    identifiers = {}
    for paper in paper_index:
        if paper["doi"]:
            identifiers[paper["doi"].lower()] = paper
        if paper["arxiv"]:
            identifiers[f'{paper["arxiv"]}v{paper["version"]}'.lower()] = paper
    names = {library.normalized(alias) for tag in catalog.values() for alias in [tag["name"], *tag["aliases"]]}
    for item in annotations:
        key, name, branch = item["id"], item["name"], item["branch"]
        token = library.normalized(name)
        if (not re.fullmatch(r"[a-z][a-z0-9-]*", key) or key in catalog or not token or token in names
                or branch not in labels or not item["sources"]):
            raise ValueError(f"方法标签或来源无效：{key}")
        names.add(token)
        catalog[key] = {"name": name, "kind": "technique", "aliases": [], "count": 0}
        seen = set()
        for source, location in item["sources"]:
            if (not re.fullmatch(rf"{library.DOI}|{library.ARXIV}v[1-9]\d*", source)
                    or source.lower().startswith("10.48550/arxiv.")
                    or not location.strip() or source.lower() in seen):
                raise ValueError(f"方法来源重复或缺少原文定位：{key} {source}")
            seen.add(source.lower())
            paper = identifiers.get(source.lower())
            if paper is None:
                continue
            if key in paper["tags"]:
                raise ValueError(f"同一论文重复标注：{key} {source}")
            evidence = f"paper:{source} {location}"
            paper["tags"][key] = evidence
            catalog[key]["count"] += 1
            if branch not in paper["labels"]:
                paper["labels"].append(branch)
                paper["tags"][branch] = evidence
                catalog[branch]["count"] += 1
                labels[branch]["count"] += 1
                latest = labels[branch]["latest"]
                if latest is None or paper["published"] > latest["published"]:
                    labels[branch]["latest"] = paper
    return paper_index, labels, catalog


def build(output: Path, papers: list[dict], revision: str, updated: dict | None = None) -> None:
    """生成静态首页与样式脚本，核对指向同一版本 MkDocs 的函数链接。

    缺少文档或静态资源时，文件读取会抛出 `FileNotFoundError`。

    Args:
        output (Path): 站点根目录。须先将 MkDocs 构建到其 `docs` 子目录。
        papers (list[dict]): 完整题录或供单独预览的 Atom 记录。
        revision (str): 安装命令对应的 Git 提交号，或本地预览用的 `main`。
        updated: 各检索来源最后成功日期。默认 `None` 表示离线预览。

    Returns:
        None: 写入首页、静态资源和包含文档页的站点地图。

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
    relations = attach_materials(methods)
    by_id = {method["id"]: method for method in methods}
    image_hosts = set()
    frame_hosts = {"https://arxiv.org", "https://people.math.harvard.edu"}
    formatter = HtmlFormatter(nowrap=True)
    lexer = PythonLexer()
    for method in methods:
        path, anchor = method["api_path"].split("#")
        html = (output / path / "index.html").read_text(encoding="utf-8")
        if f'id="{anchor}"' not in html:
            raise ValueError(f"API 页面缺少 {anchor}")
        method["source"], method["implementation"] = source_excerpt(method["api"])
        if method["figure"]:
            source_host = "https://" + urlsplit(method["figure"]["source"]).netloc
            method["figure"]["embed"] = source_host in frame_hosts
        for field in ("code", "test", "implementation"):
            method[field + "_html"] = highlight(method[field].strip(), lexer, formatter).rstrip()
        if method["figure"] and method["figure"]["image"]:
            image = method["figure"]["image"]
            if image.startswith("https:"):
                image_hosts.add("https://" + urlsplit(image).netloc)
            else:
                (output / "figures").mkdir(exist_ok=True)
                shutil.copyfile(ASSETS / image, output / image)

    paper_index, labels, catalog = index_papers(methods, papers, load_paper_methods())
    environment = Environment(
        loader=FileSystemLoader(ASSETS), autoescape=True, undefined=StrictUndefined,
        trim_blocks=True, lstrip_blocks=True,
    )
    html = environment.get_template("index.html.jinja").render(
        site_url=SITE_URL, methods=methods, topics=TOPICS, revision=revision,
        image_hosts=sorted(image_hosts),
        frame_hosts=sorted(frame_hosts),
        paper_index=json.dumps(paper_index, ensure_ascii=False, separators=(",", ":")),
        labels=labels, by_id=by_id, catalog=catalog,
        years=sorted({method["year"] for method in methods}, reverse=True),
        updated=updated or {},
    )
    for asset in ("gallery.css", "gallery.js", "density.png"):
        shutil.copyfile(ASSETS / asset, output / asset)
    library.export(output, paper_index, updated or {}, catalog)
    (output / "index.html").write_text(html, encoding="utf-8")
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for page in [output / "index.html", *sorted((output / "docs").rglob("index.html"))]:
        path = page.relative_to(output).as_posix().removesuffix("index.html")
        ET.SubElement(ET.SubElement(sitemap, "url"), "loc").text = SITE_URL + quote(path)
    ET.ElementTree(sitemap).write(output / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    print(f"{len(methods)} 个方法，{len(relations)} 条关系，{len(papers)} 篇论文")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="已含 docs/ 的站点目录")
    parser.add_argument("--refresh", action="store_true", help="增量检索 arXiv、OpenAlex 与 Crossref")
    parser.add_argument("--resume-pages", action="store_true", help="恢复上次发布的题录快照")
    parser.add_argument("--revision", default="main", help="示例对应的 Git 提交号")
    args = parser.parse_args()
    papers, updated = collect(args.output, args.refresh, args.resume_pages)
    build(args.output, papers, args.revision, updated)
