"""将论文图解、方法实现、测试和累计题录构建成 DSTZ 项目站。"""

from __future__ import annotations

import argparse
import ast
import copy
import hashlib
import html as html_lib
import json
import re
import shutil
import time
import unicodedata
import urllib.error
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote, unquote, urlencode, urlsplit

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from latex2mathml.converter import convert
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer

from scripts import paper_library as library
from scripts import gallery_i18n as site_i18n
from scripts.paper_curate import DAILY_CONFERENCES, conference_papers
from scripts.paper_source import _fetch
from scripts.paper_venues import load_venues, venue_index, venue_rank

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets/gallery"
SITE_URL = "https://ztxtech.github.io/dstz/"
TOPICS = ("证据融合", "推理与决策", "结构化证据", "不确定性", "证据学习")
LABELS = ROOT / "data/labels.yml"
TAGS = ROOT / "data/tags.yml"
SCHOLARS = ROOT / "data/scholars.json"
OPENALEX_SCHOLAR_CONCEPT = "C178011137"
OPENALEX_SCHOLAR_URL = f"https://openalex.org/{OPENALEX_SCHOLAR_CONCEPT}"
RULE_PAPER_KEYS = frozenset({
    "combination", "conflict", "pcr", "cautious", "rule-base", "brb-learning",
    "rule-extraction", "conflict-handling",
})
RULE_TITLE = re.compile(r"(?<![A-Za-z])rules?(?![A-Za-z])", re.IGNORECASE)
TOP_TIERS = (
    (10, "top-10"),
    (20, "top-20"),
    (50, "top-50"),
    (200, "top-200"),
)


def scholar_sort_key(name: str) -> str:
    """把姓名转换成忽略大小写和常见重音的稳定排序键。

    Args:
        name: 作者显示名，默认按名在前、姓在后的顺序书写。

    Returns:
        str: 用于 A 到 Z 排序的规范化字符串，重音符号会被移除。

    Examples:
        >>> scholar_sort_key("Sébastien Destercke")
        'sebastien destercke'
    """
    decomposed = unicodedata.normalize("NFKD", name.casefold().replace("œ", "oe"))
    return "".join(char for char in decomposed if not unicodedata.combining(char))


def scholar_initials(name: str) -> str:
    """提取作者显示名的首字母标记。

    Args:
        name: 至少包含一个字母的作者显示名。

    Returns:
        str: 多词姓名返回首词和末词的首字母，单词姓名返回一个首字母。

    Raises:
        ValueError: 姓名为空或不含可显示字符。

    Examples:
        >>> scholar_initials("Wei Deng")
        'WD'
        >>> scholar_initials("Yager")
        'Y'
    """
    parts = [part for part in re.split(r"[\s-]+", name.strip()) if part]
    if not parts:
        raise ValueError("作者姓名不能为空")
    if len(parts) == 1:
        return parts[0][0].upper()
    return (parts[0][0] + parts[-1][0]).upper()


def _scholar_record(raw: object) -> dict:
    """校验并整理一条学者快照记录。

    Args:
        raw: JSON 快照中的学者对象。

    Returns:
        dict: 含排序键、首字母、展示用引用数字和公开链接的页面记录。

    Raises:
        ValueError: 标识、姓名、统计量、主页或 ORCID 格式无效。

    Examples:
        >>> _scholar_record({
        ...     "id": "A1", "name": "Ada Example", "works": 2, "citations": 3,
        ...     "profile_url": "https://openalex.org/A1"
        ... })["initials"]
        'AE'
    """
    if not isinstance(raw, dict):
        raise ValueError("学者记录必须是对象")
    raw_identifier = raw.get("id")
    identifier = (
        raw_identifier.rstrip("/").rsplit("/", 1)[-1]
        if isinstance(raw_identifier, str) else ""
    )
    name = raw.get("name")
    works = raw.get("works")
    citations = raw.get("citations")
    if not re.fullmatch(r"A\d+", identifier):
        raise ValueError("OpenAlex 作者 ID 无效")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("学者姓名无效")
    if type(works) is not int or works <= 0:
        raise ValueError("学者论文数无效")
    if type(citations) is not int or citations < 0:
        raise ValueError("学者引用量无效")
    name = name.strip()
    affiliation = raw.get("affiliation", "")
    if affiliation is None:
        affiliation = ""
    if not isinstance(affiliation, str):
        raise ValueError("学者机构字段无效")
    profile_url = raw.get("profile_url") or f"https://openalex.org/{identifier}"
    if not isinstance(profile_url, str) or not profile_url.startswith("https://openalex.org/"):
        raise ValueError("学者 OpenAlex 主页无效")
    orcid = raw.get("orcid") or raw.get("orcid_url") or ""
    orcid_url = ""
    if orcid:
        if not isinstance(orcid, str):
            raise ValueError("学者 ORCID 无效")
        match = re.search(r"\d{4}-\d{4}-\d{4}-\d{3}[\dX]", orcid, re.IGNORECASE)
        if match is None:
            raise ValueError("学者 ORCID 无效")
        orcid_url = "https://orcid.org/" + match.group(0).upper()
    sort_key = scholar_sort_key(name)
    letter = next((char.upper() for char in sort_key if char.isalnum()), "#")
    tone = int(hashlib.sha256(identifier.encode("utf-8")).hexdigest()[:8], 16) % 5
    return {
        "id": identifier,
        "name": name,
        "works": works,
        "citations": citations,
        "citations_text": f"{citations:,}",
        "profile_url": profile_url,
        "affiliation": affiliation.strip(),
        "orcid_url": orcid_url,
        "initials": scholar_initials(name),
        "sort_key": sort_key,
        "letter": letter,
        "tone": tone,
    }


def load_scholars(path: Path | None = None) -> tuple[list[dict], dict]:
    """读取并校验学者快照，返回按姓名排列的作者和页面元数据。

    Args:
        path: 学者 JSON 快照路径；默认使用仓库中的 ``data/scholars.json``。

    Returns:
        tuple[list[dict], dict]: 第一项为按姓名排序的作者记录，第二项含
        快照日期和 OpenAlex 证据理论概念地址。

    Raises:
        FileNotFoundError: 快照文件不存在。
        json.JSONDecodeError: 快照不是合法 JSON。
        ValueError: 顶层结构、概念范围、检索日期或作者字段无效，或作者为空。

    Examples:
        >>> authors, metadata = load_scholars()
        >>> isinstance(authors, list) and metadata["source_url"].startswith("https://openalex.org/")
        True
    """
    snapshot_path = path or SCHOLARS
    data = json.loads(snapshot_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("学者快照必须是对象")
    metadata = data.get("metadata")
    raw_authors = data.get("authors")
    if not isinstance(metadata, dict):
        raise ValueError("学者快照缺少 metadata")
    if not isinstance(raw_authors, list) or not raw_authors:
        raise ValueError("学者快照缺少非空 authors")
    concept = str(metadata.get("concept_id") or "").rstrip("/").rsplit("/", 1)[-1]
    if concept and concept != OPENALEX_SCHOLAR_CONCEPT:
        raise ValueError("学者快照使用了错误的 OpenAlex 概念")
    retrieved = next(
        (
            metadata[key] for key in (
                "retrieved_at", "retrieved", "updated_at", "generated_at", "date",
            )
            if isinstance(metadata.get(key), str) and metadata[key]
        ),
        "",
    )
    if not re.match(r"\d{4}-\d{2}-\d{2}", retrieved):
        raise ValueError("学者快照缺少有效的检索日期")
    source_url = (
        metadata.get("concept_url")
        or metadata.get("source_url")
        or OPENALEX_SCHOLAR_URL
    )
    if not isinstance(source_url, str) or not source_url.startswith("https://openalex.org/"):
        raise ValueError("学者快照的 OpenAlex 概念地址无效")
    authors = [_scholar_record(record) for record in raw_authors]
    authors.sort(key=lambda record: (record["sort_key"], record["name"].casefold(), record["id"]))
    identifier_count = len({record["id"] for record in authors})
    if identifier_count != len(authors):
        raise ValueError("学者快照包含重复的 OpenAlex 作者 ID")
    return authors, {"date": retrieved[:10], "source_url": source_url}


def group_scholars(authors: list[dict]) -> list[dict]:
    """把已排序的作者按姓名首字母分组，供页面字母导航使用。

    Args:
        authors: ``load_scholars`` 返回的作者记录，已按姓名字典序排列。

    Returns:
        list[dict]: 每项含 ``letter`` 与 ``authors``；没有作者时返回空列表。

    Examples:
        >>> groups = group_scholars([
        ...     {"letter": "A", "name": "Ada"}, {"letter": "A", "name": "Alan"},
        ...     {"letter": "Z", "name": "Zadeh"},
        ... ])
        >>> [(group["letter"], len(group["authors"])) for group in groups]
        [('A', 2), ('Z', 1)]
    """
    groups: list[dict] = []
    for author in authors:
        letter = author["letter"]
        if not groups or groups[-1]["letter"] != letter:
            groups.append({"letter": letter, "authors": []})
        groups[-1]["authors"].append(author)
    return groups


def paper_identifier(value: str) -> str | None:
    """把 DOI 或 arXiv 地址整理成跨来源可比较的论文标识。

    Args:
        value: DOI、arXiv 编号、论文页面地址或带百分号编码的链接。

    Returns:
        str | None: DOI 返回 ``doi:`` 前缀的小写键，arXiv 返回去掉版本号的
        ``arxiv:`` 键；无法识别时返回 ``None``。

    Examples:
        >>> paper_identifier("https://doi.org/10.1234%2FA%28B%29")
        'doi:10.1234/a(b)'
        >>> paper_identifier("https://arxiv.org/abs/2402.13058v3")
        'arxiv:2402.13058'
    """
    value = value.strip()
    if re.match(r"https?://(?:dx\.)?doi\.org/", value, re.IGNORECASE):
        value = unquote(urlsplit(value).path.lstrip("/"))
    elif re.match(r"https?://arxiv\.org/(?:abs|pdf)/", value, re.IGNORECASE):
        path = urlsplit(value).path.removeprefix("/abs/").removeprefix("/pdf/").removesuffix(".pdf")
        value = unquote(path)
    else:
        value = unquote(value)
    value = value.rstrip(".,;")
    arxiv = re.fullmatch(r"(?:10\.48550/arxiv\.)?(.+?)(?:v[1-9]\d*)?", value, re.IGNORECASE)
    if arxiv and re.fullmatch(library.ARXIV, arxiv.group(1), re.IGNORECASE):
        return "arxiv:" + arxiv.group(1).casefold()
    if re.fullmatch(library.DOI, value, re.IGNORECASE):
        if value.casefold().startswith("10.48550/arxiv."):
            return "arxiv:" + value.split(".", 1)[1].casefold()
        return "doi:" + value.casefold()
    return None


def paper_identifiers(paper: dict) -> set[str]:
    """取得一条合并题录拥有的全部论文标识。

    Args:
        paper: 题录，主记录与 ``versions`` 中的每个版本都可含 DOI、arXiv
            编号或可解析的论文链接。

    Returns:
        set[str]: 去重后的可比较标识；无法解析或为空的字段不参与结果。

    Examples:
        >>> sorted(paper_identifiers({"doi": "10.1000/a", "arxiv": "1201.0001"}))
        ['arxiv:1201.0001', 'doi:10.1000/a']
        >>> sorted(paper_identifiers({
        ...     "doi": "10.1000/a",
        ...     "versions": [{"doi": "10.1000/b", "link": "https://arxiv.org/abs/2402.13058v3"}],
        ... }))
        ['arxiv:2402.13058', 'doi:10.1000/a', 'doi:10.1000/b']
    """
    records = [paper, *(paper.get("versions") or [])]
    values = [
        record.get(field)
        for record in records if isinstance(record, dict)
        for field in ("doi", "arxiv", "link")
    ]
    identifiers = {
        paper_identifier(value) for value in values
        if isinstance(value, str) and value.strip()
    }
    identifiers.discard(None)
    return identifiers


def _paper_urls(text: str) -> list[str]:
    """从 Markdown 正文中提取完整的 DOI 和 arXiv 目标地址。

    Args:
        text: Markdown 原文。

    Returns:
        list[str]: 保留 DOI 内成对括号、排除 Markdown 闭合括号和中文标点的链接。

    Examples:
        >>> _paper_urls("[文](https://doi.org/10.1/a(2))，另见下文")
        ['https://doi.org/10.1/a(2)']
    """
    starts = re.compile(
        r"https?://(?:(?:dx\.)?doi\.org/|arxiv\.org/(?:abs|pdf)/)",
        re.IGNORECASE,
    )
    urls = []
    for match in starts.finditer(text):
        depth = 0
        cursor = match.end()
        while cursor < len(text):
            char = text[cursor]
            if char in " \t\r\n<>\"']`，。；、）】》":
                break
            if char == "(":
                depth += 1
            elif char == ")":
                if depth == 0:
                    break
                depth -= 1
            cursor += 1
        urls.append(text[match.start():cursor].rstrip(".,;:!?"))
    return urls


def used_paper_identifiers(root: Path = ROOT) -> set[str]:
    """收集文档、方法来源和示例直接引用过的论文。

    Args:
        root: 项目根目录；其中需有 ``docs``、``data/paper_methods.yml`` 和
        ``example/gallery.yml``，后两者缺失时按空集合处理。

    Returns:
        set[str]: 指向 DOI 或 arXiv 的规范标识，不包括一般网页链接。

    Examples:
        >>> "arxiv:1806.01768" in used_paper_identifiers(ROOT)
        True
    """
    used = set()
    for path in (root / "docs").rglob("*.md"):
        for url in _paper_urls(path.read_text(encoding="utf-8")):
            identifier = paper_identifier(url)
            if identifier:
                used.add(identifier)
    methods_path = root / "data/paper_methods.yml"
    if methods_path.exists():
        annotations = yaml.safe_load(methods_path.read_text(encoding="utf-8")) or []
        for annotation in annotations:
            for source, _location in annotation["sources"]:
                identifier = paper_identifier(source)
                if identifier:
                    used.add(identifier)
    gallery_path = root / "example/gallery.yml"
    if gallery_path.exists():
        examples = yaml.safe_load(gallery_path.read_text(encoding="utf-8")) or []
        for example in examples:
            identifier = paper_identifier(example["url"])
            if identifier:
                used.add(identifier)
    return used


def used_paper_titles(root: Path = ROOT) -> set[str]:
    """收集 Markdown 论文链接中用完整题名指向的论文。

    论文选集常把同一论文重新排版并赋予新 DOI。链接文字仍是原题名时，
    据此归到题录库里已有的原论文，避免把再版章节误当成另一篇论文。

    Args:
        root: 项目根目录，读取其中的 ``docs/**/*.md``。

    Returns:
        set[str]: 至少 20 个规范化字符的完整链接题名；简短按钮文字不参与。

    Examples:
        >>> "belief function formulas for audit risk" in used_paper_titles(ROOT)
        True
    """
    titles = set()
    for path in (root / "docs").rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for match in re.finditer(r"https?://(?:doi\.org/|arxiv\.org/abs/)", text, re.IGNORECASE):
            prefix = text[max(0, match.start() - 500):match.start()]
            link = re.search(r"\[([^\]\n]+)\]\s*\(\s*$", prefix)
            if not link:
                continue
            title = library.normalized(link.group(1))
            if len(title) >= 20:
                titles.add(title)
    return titles


def is_rule_paper(paper: dict) -> bool:
    """判断论文是否属于首页的“规则论文”集合。

    研究标签、技术标签和题名分别覆盖已归类工作与尚未被词表完整命中的
    规则论文。题名只匹配独立的 ``rule`` 或 ``rules``，不把 ``ruled`` 等
    普通单词算入。

    Args:
        paper: 已归并的题录，可含 ``labels``、``tags`` 与 ``title``。

    Returns:
        bool: 命中规则研究标签、规则相关标签，或题名含独立 rule/rules 时为
        ``True``；其余论文为 ``False``。

    Examples:
        >>> is_rule_paper({"title": "A new combination rule", "tags": {}})
        True
        >>> is_rule_paper({"title": "A ruled surface", "tags": {}})
        False
    """
    keys = set(paper.get("labels", [])) | set(paper.get("tags", {}))
    return bool(keys & RULE_PAPER_KEYS or RULE_TITLE.search(paper.get("title", "")))


def select_home_papers(
    papers: list[dict], used: set[str], limit: int = 200, used_titles: set[str] | None = None,
) -> tuple[list[dict], dict[str, int]]:
    """选择首页的 Top 200、已用论文与规则论文并集，保持全库引用排序。

    Args:
        papers: 已合并的当前题录，每项含标题、日期、引用量和规范 citation。
        used: 文档与示例引用过的规范论文标识。
        limit: Top 榜篇数，默认 200。
        used_titles: 再版链接里与题录相同题名的规范化文字；默认不按题名归并。

    Returns:
        tuple[list[dict], dict[str, int]]: 选中的题录，以及它们在完整题录中的
        Top 排名；三类来源重合的论文只返回一次。

    Examples:
        >>> select_home_papers([], set())[0]
        []
    """
    ranked = sorted(
        papers,
        key=lambda paper: (
            -(paper.get("cited_by") or 0),
            library.normalized(paper.get("title", "")),
            paper.get("published", ""),
            str(paper.get("citation", "")).casefold(),
        ),
    )
    top = ranked[:limit]
    selected = {paper["citation"] for paper in top}
    used_titles = used_titles or set()
    top_rank = {paper["citation"]: index for index, paper in enumerate(top, 1)}
    result = [
        paper for paper in ranked
        if (paper["citation"] in selected or paper_identifiers(paper) & used
            or library.normalized(paper.get("title", "")) in used_titles
            or is_rule_paper(paper))
    ]
    return result, top_rank


PAPER_VISUAL_FIELDS = {
    "formula", "preview_formula", "note", "source", "image", "label", "caption", "credit", "source_url",
}


def _https_url(value: str, field: str, key: str) -> str:
    """检查外链是可直接作为图片或出处使用的 HTTPS 地址。

    Args:
        value: 待检查的链接。
        field: 报错时说明的字段名。
        key: 所在论文视觉记录的键。

    Returns:
        str: 原样返回已通过检查的链接。

    Raises:
        ValueError: 链接不是带主机名的 HTTPS 地址。

    Examples:
        >>> _https_url("https://example.org/a", "source", "10.1/a")
        'https://example.org/a'
    """
    parsed = urlsplit(value)
    if parsed.scheme != "https" or not parsed.netloc:
        raise ValueError(f"{key} 的 {field} 必须是 HTTPS 链接")
    return value


def _formula_math(latex: str, key: str) -> str:
    """把论文公式转换为卡片可直接展示的 MathML。

    Args:
        latex: 完整 LaTeX 公式。
        key: 报错时说明的论文视觉键。

    Returns:
        str: 通过 XML 解析核对的块级 MathML。

    Raises:
        ValueError: LaTeX 为空或转换结果不是合法 MathML。

    Examples:
        >>> _formula_math("x", "10.1/a").startswith("<math")
        True
    """
    if not latex.strip():
        raise ValueError(f"{key} 的公式不能为空")
    try:
        result = convert(latex, display="block")
        ET.fromstring(result)
    except Exception as error:
        raise ValueError(f"{key} 的 LaTeX 无法转换为 MathML") from error
    return result


def load_paper_visuals(
    papers: list[dict], path: Path = ROOT / "data/paper_visuals.yml", assets: Path = ASSETS,
) -> dict[str, dict]:
    """读取论文公式与原图，拒绝重复键、无效来源及越界文件。

    Args:
        papers: 当前合并题录，用于核对视觉键确实指向库内论文。
        path: 论文视觉 YAML。
        assets: 本地图片允许所在的图集目录。

    Returns:
        dict[str, dict]: 以题录规范 citation 为键的视觉记录；公式已经转换，
        本地图片保留经核对的原相对路径。

    Raises:
        ValueError: YAML 不是映射、键重复或不存在、字段未知、公式无法转换、
        本地图片逃逸或缺失，以及链接不是 HTTPS。

    Examples:
        >>> callable(load_paper_visuals)
        True
    """
    text = path.read_text(encoding="utf-8")
    node = yaml.compose(text, Loader=yaml.SafeLoader)
    if node is None:
        return {}
    if not isinstance(node, yaml.MappingNode):
        raise ValueError("paper_visuals 必须是论文键到视觉记录的映射")
    raw_keys = []
    for key_node, _value_node in node.value:
        if not isinstance(key_node, yaml.ScalarNode):
            raise ValueError("paper_visuals 的键必须是字符串")
        raw_keys.append(key_node.value)
    if len(raw_keys) != len(set(raw_keys)):
        raise ValueError("paper_visuals 含有重复键")
    data = yaml.safe_load(text) or {}
    aliases = {
        identifier: paper["citation"]
        for paper in papers for identifier in paper_identifiers(paper)
    }
    known = set(aliases)
    if library.SEED.exists():
        for line in library.SEED.read_text(encoding="utf-8").splitlines():
            if line.strip():
                known.update(paper_identifiers(json.loads(line)))
    result = {}
    seen = set()
    seen_citations = {}
    assets_root = assets.resolve()
    for raw_key, record in data.items():
        identifier = paper_identifier(raw_key)
        if identifier is None or identifier not in known or identifier in seen:
            raise ValueError(f"paper_visuals 的键无效或重复：{raw_key}")
        seen.add(identifier)
        citation = aliases.get(identifier)
        if citation is not None:
            if citation in seen_citations:
                raise ValueError(
                    f"paper_visuals 的键重复指向同一论文：{seen_citations[citation]} 与 {raw_key}"
                )
            seen_citations[citation] = raw_key
        if not isinstance(record, dict) or record.keys() - PAPER_VISUAL_FIELDS:
            raise ValueError(f"paper_visuals 的记录格式无效：{raw_key}")
        item = dict(record)
        for field in PAPER_VISUAL_FIELDS - {"formula", "preview_formula"}:
            if field in item and (not isinstance(item[field], str) or not item[field].strip()):
                raise ValueError(f"paper_visuals 的 {raw_key} 中 {field} 必须是非空字符串")
        if "formula" in item:
            if "note" not in item:
                raise ValueError(f"paper_visuals 的公式缺少原文位置：{raw_key}")
            item["math"] = _formula_math(item["formula"], raw_key)
            compact = item.get("preview_formula") or re.split(r",\\q+uad", item["formula"])[0]
            item["preview_math"] = _formula_math(compact, raw_key)
        elif "preview_formula" in item:
            raise ValueError(f"paper_visuals 的 {raw_key} 只写了预览公式")
        if "source" in item:
            _https_url(item["source"], "source", raw_key)
        if "image" in item:
            image = item["image"]
            if image.startswith(("http://", "https://")):
                _https_url(image, "image", raw_key)
            else:
                relative = Path(image)
                resolved = (assets / relative).resolve()
                if relative.is_absolute() or not resolved.is_relative_to(assets_root) or not resolved.is_file():
                    raise ValueError(f"paper_visuals 的本地图片无效或越界：{raw_key}")
                if resolved.suffix.casefold() not in {".png", ".jpg", ".jpeg", ".webp", ".gif"}:
                    raise ValueError(f"paper_visuals 的本地图片类型不受支持：{raw_key}")
            if "source_url" not in item:
                raise ValueError(f"paper_visuals 的图片缺少 source_url：{raw_key}")
        elif "source_url" in item:
            raise ValueError(f"paper_visuals 的 source_url 没有对应图片：{raw_key}")
        if "source_url" in item:
            _https_url(item["source_url"], "source_url", raw_key)
        if identifier in aliases:
            result[aliases[identifier]] = item
    return result


def _text_width(text: str) -> int:
    """估算封面排版占用的字符宽度。

    Args:
        text: 待换行的文字。

    Returns:
        int: 半角字符计 1、全角字符计 2 的近似宽度。

    Examples:
        >>> _text_width("证据 A")
        5
    """
    return sum(2 if unicodedata.east_asian_width(char) in "WF" else 1 for char in text)


def _wrap_cover_text(text: str, width: int, maximum: int) -> list[str]:
    """按封面宽度切分标题和作者，超长时在末尾加省略号。

    Args:
        text: 原始文字。
        width: 每行允许的近似字符宽度。
        maximum: 最多保留的行数。

    Returns:
        list[str]: 至少一行、最多 ``maximum`` 行的封面文字。

    Examples:
        >>> _wrap_cover_text("A short title", 80, 3)
        ['A short title']
    """
    words = text.split()
    tokens = words if words and all(" " not in word for word in words) else list(text)
    lines = []
    current = ""
    for token in tokens:
        candidate = f"{current} {token}".strip() if words else current + token
        if current and _text_width(candidate) > width:
            lines.append(current)
            current = token
        else:
            current = candidate
        if len(lines) == maximum:
            break
    if current and len(lines) < maximum:
        lines.append(current)
    consumed = " ".join(lines) if words else "".join(lines)
    if _text_width(consumed) < _text_width(text) and lines:
        last = lines[-1]
        while last and _text_width(last + "…") > width:
            last = last[:-1]
        lines[-1] = last.rstrip() + "…"
    return lines or [""]


def write_cover(paper: dict, output: Path, translate=None) -> str:
    """为没有图片和公式的论文生成可复现的 SVG 封面。

    Args:
        paper: 完整的合并题录，需含标题、作者、日期、刊物和引用统计。
        output: 静态站点根目录。
        translate: 界面翻译函数。默认 ``None`` 表示使用中文源文。

    Returns:
        str: 相对站点根目录的 SVG 路径。

    Examples:
        >>> callable(write_cover)
        True
    """
    key = paper["citation"].casefold().encode("utf-8")
    digest = hashlib.sha256(key).hexdigest()[:16]
    palette = (("#173c73", "#6db6d9", "#f1c75b"), ("#283268", "#79a6df", "#ef9d78"),
               ("#224f55", "#72b9a6", "#f0bd73"), ("#493665", "#a58bca", "#e6bb74"))
    primary, accent, warm = palette[int(digest[:2], 16) % len(palette)]
    title_lines = _wrap_cover_text(paper["title"], 39, 3)
    missing_authors = translate("作者信息待补") if translate else "作者信息待补"
    authors = ", ".join(paper.get("authors") or [missing_authors])
    author_lines = _wrap_cover_text(authors, 58, 2)
    title = "".join(
        f'<text x="62" y="{122 + index * 55}" class="title">{html_lib.escape(line)}</text>'
        for index, line in enumerate(title_lines)
    )
    authors_markup = "".join(
        f'<text x="64" y="{306 + index * 28}" class="authors">{html_lib.escape(line)}</text>'
        for index, line in enumerate(author_lines)
    )
    meta = " · ".join(filter(None, [paper.get("published", "")[:4], paper.get("venue", "")]))
    cited = paper.get("cited_by")
    if isinstance(cited, int):
        citations = (translate("引用 {count}", count=f"{cited:,}")
                     if translate else f"引用 {cited:,}")
    else:
        citations = translate("引用数待统计") if translate else "引用数待统计"
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" role="img" aria-label="{html_lib.escape(paper['title'], quote=True)}">
  <defs><linearGradient id="paper-ground-{digest}" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{primary}"/><stop offset="1" stop-color="#0c203d"/></linearGradient></defs>
  <rect width="800" height="450" rx="24" fill="url(#paper-ground-{digest})"/>
  <circle cx="726" cy="70" r="118" fill="{accent}" opacity=".22"/><circle cx="726" cy="70" r="62" fill="{warm}" opacity=".78"/>
  <path d="M548 450C590 349 672 315 800 300V450Z" fill="{accent}" opacity=".22"/><path d="M648 450C674 397 729 376 800 370V450Z" fill="{warm}" opacity=".85"/>
  <g fill="none" stroke="#fff" opacity=".2"><path d="M604 42h138M633 24h109"/><circle cx="726" cy="70" r="88"/></g>
  {title}
  {authors_markup}
  <text x="64" y="382" class="meta">{html_lib.escape(meta)}</text>
  <text x="736" y="414" text-anchor="end" class="cited">{html_lib.escape(citations)}</text>
  <style>.title{{fill:#fff;font:700 34px Inter,"PingFang SC","Microsoft YaHei",sans-serif}}.authors{{fill:#dce8f6;font:500 18px Inter,"PingFang SC","Microsoft YaHei",sans-serif}}.meta{{fill:#c8d9ea;font:500 16px Inter,"PingFang SC",sans-serif}}.cited{{fill:{warm};font:700 18px Inter,"PingFang SC",sans-serif}}</style>
</svg>'''
    covers = output / "covers"
    covers.mkdir(parents=True, exist_ok=True)
    filename = f"covers/{digest}.svg"
    (output / filename).write_text(svg, encoding="utf-8")
    return filename


def paper_visual(
    paper: dict, method: dict | None, visual: dict | None, output: Path, translate=None,
) -> tuple[dict, bool, bool]:
    """按原文图、论文图、公式、封面的顺序选定卡片视觉。

    Args:
        paper: 合并题录。
        method: 同一论文对应的方法卡；没有时为 ``None``。
        visual: 经校验的论文视觉记录；没有时为 ``None``。
        output: 静态站点根目录。
        translate: 界面翻译函数。默认 ``None`` 表示使用中文源文。

    Returns:
        tuple[dict, bool, bool]: 视觉描述及是否具有图片、是否具有公式，后两项
        表示可用内容，不因图片优先级较高而抹去公式。

    Examples:
        >>> callable(paper_visual)
        True
    """
    figure = method.get("figure") if method else None
    image = figure.get("image") if figure else None
    label = ((translate("原文{label}", label=figure["label"]) if translate
              else f"原文{figure['label']}") if image else "")
    caption = figure.get("caption", "") if image else ""
    source = figure.get("source", "") if image else ""
    if not image and visual and visual.get("image"):
        image = visual["image"]
        label = visual.get("label") or (translate("原文图") if translate else "原文图")
        caption = visual.get("caption", "")
        source = visual["source_url"]
        if not image.startswith(("http://", "https://")):
            destination = output / image
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ASSETS / image, destination)
    has_formula = bool(method or (visual and visual.get("formula")))
    core = {"label": label, "caption": caption, "source": source}
    if image:
        preview = (
            f'<img src="{html_lib.escape(image, quote=True)}" '
            f'alt="{html_lib.escape(caption or paper["title"], quote=True)}" loading="lazy" '
            'decoding="async" referrerpolicy="no-referrer">'
        )
        if method:
            fallback = method["preview"]
            fallback_label = translate("核心公式") if translate else "核心公式"
        elif visual and visual.get("formula"):
            fallback = visual["preview_math"]
            fallback_label = translate("核心公式") if translate else "核心公式"
        else:
            cover = write_cover(paper, output, translate)
            alt = (translate("{title}的论文封面", title=paper["title"]) if translate
                   else f"{paper['title']}的论文封面")
            fallback = (
                f'<img src="{cover}" alt="{html_lib.escape(alt, quote=True)}" '
                'loading="lazy" decoding="async">'
            )
            fallback_label = translate("自动封面") if translate else "自动封面"
        return {
            **core, "kind": "image", "image": image, "html": preview,
            "fallback_html": fallback, "fallback_label": fallback_label,
        }, True, has_formula
    if method:
        note = translate("核心公式") if translate else "核心公式"
        return {
            **core, "kind": "formula", "html": method["preview"],
            "math": method.get("math", method["preview"]),
            "note": note, "caption": note, "label": note,
        }, False, True
    if visual and visual.get("formula"):
        note = visual.get("note") or (translate("原文公式") if translate else "原文公式")
        return {
            **core, "kind": "formula", "html": visual["preview_math"],
            "math": visual.get("math", visual["preview_math"]),
            "note": note, "caption": note,
            "label": translate("核心公式") if translate else "核心公式",
        }, False, True
    cover = write_cover(paper, output, translate)
    alt = (translate("{title}的论文封面", title=paper["title"]) if translate
           else f"{paper['title']}的论文封面")
    preview = (
        f'<img src="{cover}" alt="{html_lib.escape(alt, quote=True)}" '
        'loading="lazy" decoding="async">'
    )
    label = translate("自动封面") if translate else "自动封面"
    return {**core, "kind": "cover", "cover": cover, "html": preview, "label": label}, False, False


def prepare_home_papers(
    papers: list[dict], top_rank: dict[str, int], used: set[str], methods: list[dict],
    visuals: dict[str, dict], catalog: dict[str, dict], image_hosts: set[str], output: Path,
    translate=None,
) -> list[dict]:
    """准备论文墙卡片、详情数据和视觉效果所需的服务端内容。

    Args:
        papers: 已按首页顺序选出的题录。
        top_rank: 论文 citation 到完整题录 Top 排名的映射。
        used: 文档和示例引用过的规范标识。
        methods: 方法卡，用于保留原图、公式和完整详情入口。
        visuals: 经校验的论文视觉记录。
        catalog: 研究和技术标签词表。
        image_hosts: 将外链图片主机加入现有 CSP 的集合。
        output: 静态站点根目录。
        translate: 界面翻译函数。默认 ``None`` 表示使用中文源文。

    Returns:
        list[dict]: 模板和嵌入详情数据共用的论文墙记录。

    Examples:
        >>> prepare_home_papers([], {}, set(), [], {}, {}, set(), Path("site"))
        []
    """
    by_method = {method["id"]: method for method in methods}
    result = []
    for index, paper in enumerate(papers):
        method = by_method.get(paper.get("module"))
        visual, has_image, has_formula = paper_visual(
            paper, method, visuals.get(paper["citation"]), output, translate,
        )
        if visual["kind"] == "image" and visual["html"].find('src="https://') >= 0:
            source = re.search(r'src="(https://[^"/]+)', visual["html"])
            if source:
                image_hosts.add(source.group(1))
        tags = []
        for key in paper.get("tags", {}):
            info = catalog.get(key)
            if not info:
                continue
            library_url = (f"#papers/{key}" if info["kind"] == "technique" else
                           f"#papers//{key}" if info["kind"] == "problem" else
                           f"#papers/search/{quote(info['name'], safe='')}")
            tags.append({"key": key, "name": info["name"], "kind": info["kind"], "link": library_url})
        module = paper.get("module")
        label = next((key for key in paper.get("labels", []) if key in catalog), None)
        map_url = f"#map/{module}" if module else (
            f"#map/paper/{label}/{quote(paper['citation'], safe='')}" if label else "#map")
        identifiers = paper_identifiers(paper)
        rank = top_rank.get(paper["citation"])
        top_tiers = [key for limit, key in TOP_TIERS if rank is not None and rank <= limit]
        groups = ["all"]
        groups.extend(top_tiers)
        if identifiers & used:
            groups.append("docs")
        if is_rule_paper(paper):
            groups.append("rule")
        if module:
            groups.append("method")
        if has_image:
            groups.append("image")
        if has_formula:
            groups.append("formula")
        badges = [
            {"kind": "rank", "label": f"Top {limit}"}
            for limit, key in TOP_TIERS if key in top_tiers
        ]
        identifier = paper.get("doi") or paper.get("citation", "")
        authors = paper.get("authors", [])
        keyword_text = " ".join(paper.get("keywords", []))
        search = " ".join([
            paper.get("title", ""), *authors, paper.get("venue", ""), paper.get("citation", ""),
            *[tag["name"] for tag in tags], keyword_text,
        ]).casefold()
        pdf = paper["url"].replace("/abs/", "/pdf/") if paper.get("arxiv") else ""
        item = {
            "id": f"wall-paper-{index}", "index": index, "title": paper["title"],
            "authors": authors, "authors_text": " · ".join(authors), "year": paper.get("published", "")[:4],
            "published": paper.get("published", ""), "venue": paper.get("venue", ""),
            "citations": paper.get("cited_by") or 0, "citation": paper.get("citation", ""),
            "doi": paper.get("doi", ""), "identifier": identifier,
            "identifier_label": "DOI" if paper.get("doi") else (
                translate("引用键") if translate else "引用键"
            ),
            "original_url": paper.get("url", ""), "pdf_url": pdf, "repository": paper.get("repository", ""),
            "method": module, "map_url": map_url, "visual": visual, "groups": groups,
            "badges": badges, "tags": tags, "keywords": paper.get("keywords", []), "search": search,
            "ccf": paper.get("ccf", ""), "ccf_type": paper.get("ccf_type", ""),
            "labels": paper.get("labels", []), "tag_evidence": paper.get("tags", {}),
            "method_name": method["name"] if method else "",
            "top_rank": top_rank.get(paper["citation"]),
            "top_tiers": top_tiers,
            "is_top": paper["citation"] in top_rank, "is_docs": bool(identifiers & used),
            "is_rule": is_rule_paper(paper), "is_method": bool(module),
            "summary": method["summary"] if method else "",
            "stats": {"source": paper.get("citation_source", ""), "date": paper.get("cited_at", ""),
                      "count": paper.get("cited_by")},
        }
        result.append(item)
    return result


def prepare_graph_index(
    labels: dict[str, dict], wall: list[dict], catalog: dict[str, dict], relations: list[dict],
) -> dict:
    """整理论文脉络知识图谱所需的标签、论文和目录数据。

    Args:
        labels: 已计算经典论文、最新论文和前后继关系的研究标签。
        wall: 首页论文墙记录，每项含 citation、labels、visual、规则标记和来源分组。
        catalog: 技术与问题词表。
        relations: 方法之间的引用与对照关系。

    Returns:
        dict: 可直接序列化到页面 ``#graph-index`` 的知识图谱数据。

    Examples:
        >>> prepare_graph_index({}, [], {}, [])
        {'labels': {}, 'papers': [], 'catalog': {}, 'relations': []}
    """
    by_citation = {paper["citation"]: paper for paper in wall}
    method_names = {
        paper["method"]: paper.get("method_name", "") for paper in wall if paper.get("method")
    }
    label_nodes = {}
    for key, label in labels.items():
        classic = dict(label["classic"])
        if "citation" not in classic:
            match = by_citation.get(classic.get("url", "")) or next((
                paper for paper in wall
                if (classic.get("module") and paper.get("method") == classic["module"])
                or (paper.get("title") == classic.get("title") and paper.get("original_url") == classic.get("url"))
            ), None)
            if match:
                classic["citation"] = match["citation"]
        latest = label.get("latest")
        if latest:
            latest = {
                "title": latest.get("title", ""), "authors": latest.get("authors", []),
                "year": latest.get("published", "")[:4],
                "published": latest.get("published", ""), "venue": latest.get("venue", ""),
                "url": latest.get("url", ""), "module": latest.get("module"),
                "citation": latest.get("citation", ""),
            }
        label_nodes[key] = {
            "name": label["name"], "year": label["classic"]["year"], "count": label["count"],
            "previous": label["previous"], "next": label["next"], "similar": label["similar"],
            "methods": label["methods"], "classic": classic, "latest": latest,
            "methodNames": {method: method_names.get(method, method) for method in label["methods"]},
        }
    papers = []
    for paper in wall:
        papers.append({
            "citation": paper["citation"], "title": paper["title"], "authors": paper["authors"],
            "year": paper["year"], "published": paper["published"], "venue": paper["venue"],
            "url": paper["original_url"], "cited_by": paper["stats"]["count"] or 0,
            "module": paper["method"], "labels": paper["labels"], "tags": paper["tag_evidence"],
            "top_tiers": paper["top_tiers"], "is_top": paper["is_top"],
            "top_rank": paper["top_rank"], "is_docs": paper["is_docs"],
            "is_rule": paper["is_rule"], "is_method": paper["is_method"], "summary": paper["summary"],
            "visual": paper["visual"], "keywords": paper["keywords"],
            "repository": paper["repository"], "ccf": paper["ccf"], "ccf_type": paper["ccf_type"],
        })
    return {"labels": label_nodes, "papers": papers, "catalog": catalog, "relations": relations}


def _localized_gallery_data(
    locale: str, methods: list[dict], relations: list[dict], labels: dict[str, dict],
    catalog: dict[str, dict], visuals: dict[str, dict], resources: dict,
) -> dict:
    """为一页论文墙建立只改显示字段的本地化数据副本。

    稳定的方法、标签、引用键与图关系始终沿用中文源数据。目标语言只覆盖
    页面可见的标题、说明和题注；任何缺失的译文都会使构建失败。

    Args:
        locale: 当前语言代码。
        methods: 已关联图源、公式和阅读关系的方法记录。
        relations: 方法之间的引用与对照关系。
        labels: 已定位经典论文的研究方向。
        catalog: 研究方向、技术与论文方法共用的显示目录。
        visuals: 已经校验过的论文公式与原图记录。
        resources: ``load_gallery_resources`` 返回的当前语言资源。

    Returns:
        dict: 含 ``methods``、``relations``、``labels``、``catalog`` 和
        ``visuals`` 五个本地化副本的映射。

    Raises:
        KeyError: 目标语言缺少某个源记录或显示字段。
        ValueError: 译文为空、关系重复，或资源结构与源数据不一致。

    Examples:
        >>> data = _localized_gallery_data("zh-CN", [], [], {}, {}, {}, {})
        >>> sorted(data) == ["catalog", "labels", "methods", "relations", "visuals"]
        True
    """
    data = {
        "methods": copy.deepcopy(methods),
        "relations": copy.deepcopy(relations),
        "labels": copy.deepcopy(labels),
        "catalog": copy.deepcopy(catalog),
        "visuals": copy.deepcopy(visuals),
    }
    if locale == site_i18n.DEFAULT_LOCALE:
        return data

    method_overlays = resources["methods"]
    method_ids = {method["id"] for method in data["methods"]}
    if set(method_overlays) != method_ids:
        raise ValueError(f"{locale} 的方法译文与源方法标识不一致")
    method_fields = (
        "topic", "name", "summary", "authors", "intuition", "derivation", "test_case",
    )
    for method in data["methods"]:
        overlay = method_overlays[method["id"]]
        if not isinstance(overlay, dict):
            raise ValueError(f"{locale} 的方法译文格式无效：{method['id']}")
        for field in method_fields:
            translated = overlay.get(field)
            if not isinstance(translated, str) or not translated.strip():
                raise KeyError(f"{locale} 缺少方法字段 {method['id']}.{field}")
            method[field] = translated

    display_by_id = {method["id"]: method for method in data["methods"]}
    figure_overlays = resources["figures"]
    for method in data["methods"]:
        figure = method.get("figure")
        if not figure:
            continue
        overlay = figure_overlays.get(method["id"])
        if not isinstance(overlay, dict):
            raise KeyError(f"{locale} 缺少原图译文：{method['id']}")
        for field in ("label", "caption", "credit"):
            translated = overlay.get(field)
            if not isinstance(translated, str) or not translated.strip():
                raise KeyError(f"{locale} 缺少原图字段 {method['id']}.{field}")
            figure[field] = translated

    source_relations = {(edge["from"], edge["to"]): edge for edge in relations}
    relation_overlays = {}
    for edge in resources["relations"]:
        if not isinstance(edge, dict) or not edge.get("from") or not edge.get("to"):
            raise ValueError(f"{locale} 的关系译文格式无效")
        pair = (edge["from"], edge["to"])
        if pair in relation_overlays:
            raise ValueError(f"{locale} 的关系译文重复：{pair}")
        relation_overlays[pair] = edge
    if set(relation_overlays) != set(source_relations):
        raise ValueError(f"{locale} 的关系译文与源关系不一致")
    for relation in data["relations"]:
        pair = (relation["from"], relation["to"])
        overlay = relation_overlays[pair]
        if "note" in relation:
            note = overlay.get("note")
            if not isinstance(note, str) or not note.strip():
                raise KeyError(f"{locale} 缺少关系说明：{pair}")
            relation["note"] = note
        if "reference" in relation:
            reference = overlay.get("reference")
            if not isinstance(reference, str) or not reference.strip():
                raise KeyError(f"{locale} 缺少引用说明：{pair}")
            relation["reference"] = reference
        else:
            relation.pop("reference", None)
    for method in data["methods"]:
        for edge in method["related"]:
            pair = (edge["from"], edge["to"])
            overlay = relation_overlays[pair]
            source = source_relations[pair]
            if "note" in source:
                edge["note"] = overlay["note"]
            else:
                edge.pop("note", None)
            if "reference" in source:
                edge["reference"] = overlay["reference"]
            else:
                edge.pop("reference", None)
            edge["name"] = display_by_id[edge["key"]]["name"]

    label_overlays = resources["labels"]
    if set(label_overlays) != set(data["labels"]):
        raise ValueError(f"{locale} 的研究方向译文与源方向不一致")
    for key, label in data["labels"].items():
        name = label_overlays[key]
        if not isinstance(name, str) or not name.strip():
            raise KeyError(f"{locale} 缺少研究方向名称：{key}")
        label["name"] = name
        module = label["classic"].get("module")
        if module in display_by_id:
            label["classic"]["authors"] = display_by_id[module]["authors"]

    for key, entry in data["catalog"].items():
        names = []
        if key in resources["labels"]:
            names.append(resources["labels"][key])
        if key in resources["tags"]:
            names.append(resources["tags"][key])
        if key in resources["paper_methods"]:
            method = resources["paper_methods"][key]
            if isinstance(method, dict):
                names.append(method.get("name"))
        names = [name for name in names if isinstance(name, str) and name.strip()]
        if not names:
            raise KeyError(f"{locale} 缺少显示目录名称：{key}")
        if len(set(names)) != 1:
            raise ValueError(f"{locale} 的显示目录名称互相冲突：{key} {names}")
        entry["name"] = names[0]
        aliases = entry.get("aliases")
        if isinstance(aliases, list):
            entry["displayAliases"] = [
                alias for alias in aliases
                if isinstance(alias, str)
                and not re.search(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]", alias)
            ]

    for citation, visual in data["visuals"].items():
        if "note" not in visual:
            continue
        overlay = resources["visuals"].get(citation)
        if not isinstance(overlay, dict) or set(overlay) != {"note"}:
            raise ValueError(f"{locale} 的论文视觉译文格式无效：{citation}")
        note = overlay.get("note")
        if not isinstance(note, str) or not note.strip():
            raise KeyError(f"{locale} 缺少论文视觉说明：{citation}")
        visual["note"] = note
    return data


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
    """生成四种语言的静态首页与样式脚本，并核对 MkDocs 函数链接。

    缺少文档或静态资源时，文件读取会抛出 `FileNotFoundError`。

    Args:
        output (Path): 站点根目录。须先将 MkDocs 构建到其 `docs` 子目录。
        papers (list[dict]): 完整题录或供单独预览的 Atom 记录。
        revision (str): 安装命令对应的 Git 提交号，或本地预览用的 `main`。
        updated: 各检索来源最后成功日期。默认 `None` 表示离线预览。

    Returns:
        None: 写入简体中文首页、英日韩语言首页、共享静态资源及站点地图。

    Raises:
        ValueError: 版本号无效、API 锚点缺失，或目标语言内容与源数据不一致。
        KeyError: 页面实际调用的某个界面或数据源文缺少目标语言译文。

    Examples:
        ```python
        build(Path("site"), [], "main")
        ```
    """
    if revision != "main" and not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("请使用完整 Git 提交号或 main")
    methods = load_methods()
    relations = attach_materials(methods)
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

    paper_index, labels, catalog = index_papers(methods, papers, load_paper_methods())
    used = used_paper_identifiers()
    used_titles = used_paper_titles()
    wall_papers, top_rank = select_home_papers(paper_index, used, used_titles=used_titles)
    visuals = load_paper_visuals(paper_index)
    scholars, scholar_meta = load_scholars()
    scholar_groups = group_scholars(scholars)
    environment = Environment(
        loader=FileSystemLoader(ASSETS), autoescape=True, undefined=StrictUndefined,
        trim_blocks=True, lstrip_blocks=True,
    )
    pages = []
    wall_count = len(wall_papers)
    for locale, config in site_i18n.LOCALES.items():
        resources = site_i18n.load_gallery_resources(locale)
        localized = _localized_gallery_data(
            locale, methods, relations, labels, catalog, visuals, resources,
        )
        translate = site_i18n.make_translator(resources["template"], locale)
        page_dir = output / config["path"]
        page_dir.mkdir(parents=True, exist_ok=True)
        image_hosts = set()
        for method in localized["methods"]:
            figure = method.get("figure")
            image = figure.get("image") if figure else ""
            if not image:
                continue
            if image.startswith("https:"):
                image_hosts.add("https://" + urlsplit(image).netloc)
            else:
                destination = page_dir / image
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ASSETS / image, destination)
        wall = prepare_home_papers(
            wall_papers, top_rank, used, localized["methods"], localized["visuals"],
            localized["catalog"], image_hosts, page_dir, translate,
        )
        graph_index = prepare_graph_index(
            localized["labels"], wall, localized["catalog"], localized["relations"],
        )
        prefix = "../" if config["path"] else ""
        docs_url = prefix + "docs/" + config["docs"]
        for method in localized["methods"]:
            method["api_path"] = docs_url + method["api_path"].removeprefix("docs/")
        language_links = []
        for other_locale, other in site_i18n.LOCALES.items():
            href = "./" if other_locale == locale else prefix + other["path"]
            language_links.append({
                "locale": other_locale,
                "name": other["name"],
                "href": href,
                "current": other_locale == locale,
            })
        alternate_urls = [
            {"hreflang": item["hreflang"], "href": SITE_URL + item["path"]}
            for item in site_i18n.LOCALES.values()
        ]
        alternate_urls.append({
            "hreflang": "x-default",
            "href": SITE_URL + site_i18n.LOCALES[site_i18n.DEFAULT_LOCALE]["path"],
        })
        script_messages = site_i18n.merge_ui_catalogs(
            [resources["gallery"], resources["graph"]], locale,
        )
        html = environment.get_template("index.html.jinja").render(
            site_url=SITE_URL,
            canonical_url=SITE_URL + config["path"],
            asset_prefix=prefix,
            docs_url=docs_url,
            locale=locale,
            html_lang=config["hreflang"],
            og_locale=config["og_locale"],
            language_name=config["name"],
            language_links=language_links,
            alternate_urls=alternate_urls,
            t=translate,
            ui_messages=script_messages,
            methods=localized["methods"], topics=TOPICS, revision=revision,
            image_hosts=sorted(image_hosts),
            frame_hosts=sorted(frame_hosts),
            paper_index=json.dumps(paper_index, ensure_ascii=False, separators=(",", ":")),
            paper_wall=wall,
            wall_data=json.dumps(wall, ensure_ascii=False, separators=(",", ":")),
            graph_index=json.dumps(graph_index, ensure_ascii=False, separators=(",", ":")),
            scholar_count=len(scholars),
            scholar_groups=scholar_groups,
            scholar_updated=scholar_meta["date"],
            scholar_source_url=scholar_meta["source_url"],
            labels=localized["labels"],
            by_id={method["id"]: method for method in localized["methods"]},
            catalog=localized["catalog"],
            years=sorted({item["year"] for item in wall if item["year"]}, reverse=True),
            updated=updated or {},
        )
        page_path = page_dir / "index.html"
        page_path.write_text(html, encoding="utf-8")
        library.export(page_dir, paper_index, updated or {}, localized["catalog"])
        pages.append(page_path)
    for asset in (
        "gallery.css", "gallery.js", "graph.css", "graph.js",
        "safe-url.js", "i18n.js", "density.png",
    ):
        shutil.copyfile(ASSETS / asset, output / asset)
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for page in [*sorted(pages), *sorted((output / "docs").rglob("index.html"))]:
        path = page.relative_to(output).as_posix().removesuffix("index.html")
        ET.SubElement(ET.SubElement(sitemap, "url"), "loc").text = SITE_URL + quote(path)
    ET.ElementTree(sitemap).write(output / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    print(f"{len(methods)} 个方法，{wall_count} 篇首页论文，{len(papers)} 条题录")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="已含 docs/ 的站点目录")
    parser.add_argument("--refresh", action="store_true", help="增量检索 arXiv、OpenAlex 与 Crossref")
    parser.add_argument("--resume-pages", action="store_true", help="恢复上次发布的题录快照")
    parser.add_argument("--revision", default="main", help="示例对应的 Git 提交号")
    args = parser.parse_args()
    papers, updated = collect(args.output, args.refresh, args.resume_pages)
    build(args.output, papers, args.revision, updated)
