"""合并公开题录与每日检索结果，生成站点快照和 SQLite 论文库。"""

from __future__ import annotations

import html
import json
import re
import sqlite3
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Iterator
from datetime import date
from pathlib import Path
from urllib.parse import urlencode

from scripts.paper_source import _fetch

SEED = Path(__file__).resolve().parents[1] / "data/papers.jsonl"
SEED_DATE = "2026-12-13"
QUERIES = (
    "evidential deep learning", "evidential regression", "belief function",
    "Dempster-Shafer", "evidence theory", "evidential classification",
    "belief rule base", "belief rule based", "belief rule mining", "deep evidential learning",
    "evidential reasoning", "transferable belief model", "basic probability assignment",
    "basic belief assignment", "belief entropy", "evidential fusion", "evidential neural network",
    "evidential clustering", "Deng entropy", "random graph set", "random permutation set",
)
TITLE_TERMS = QUERIES + (
    "belief assignment", "evidential learning", "evidential c-means",
    "proportional conflict redistribution", "belief entropies", "evidential classifier", "D numbers theory",
)
ARXIV = r"(?:\d{4}\.\d{4,5}|[a-z-]+(?:\.[A-Z]{2})?/\d{7})"
DOI = r"10\.\d{4,9}/\S+"
METADATA = ("type", "publisher", "language", "volume", "issue", "pages", "openalex_id", "article_number",
            "repository")
MULTIPLE = ("keywords", "issn", "isbn", "abstract_terms")
VERSION_FIELDS = ("doi", "arxiv", "link", "version", "venue", "published", "type", "source")


def normalized(text: str) -> str:
    """统一大小写、重音符号和标点，用于跨来源核对题名及作者。

    Args:
        text: 原始题名、检索词或作者名。

    Returns:
        str: 只保留字母与数字的检索键。

    Examples:
        >>> normalized("Dempster–Shafer")
        'dempstershafer'
    """
    text = unicodedata.normalize("NFKD", text.casefold().replace("œ", "oe"))
    return "".join(char for char in text if char.isalnum())


def unrelated_title(title: str) -> bool:
    """识别跨领域同名词和并列词造成的题名误命中。

    Args:
        title: 尚未去除标点的题名。

    Returns:
        bool: 仅由并列词、考据学或写作与论证研究造成的匹配返回真。

    Examples:
        >>> unrelated_title("Evidential reasoning in EFL argument writing")
        True
    """
    if re.search(r"\b(?:Dempster|Shafer|belief functions?)\b", title, re.IGNORECASE):
        return False
    return bool(re.search(
        r"\b(?:evidence\s*[,;]\s*theor(?:y|ies)|antiquarianism|Qing evidential learning|"
        r"scholar of evidential learning|argument writing|writing style|regulatory impact assessment)\b",
        title, re.IGNORECASE,
    ))


def relevant_title(title: str) -> bool:
    """检查题名中的研究短语，避免将列举的两个名词拼成术语。

    Args:
        title: 来源返回的论文题名。

    Returns:
        bool: 至少一个短语命中且题名没有撤稿或更正标记时为真。

    Examples:
        >>> relevant_title("Markets: Evidence, Theory and Practice")
        False
        >>> relevant_title("Dempster–Shafer fusion")
        True
    """
    if unrelated_title(title) or re.search(
        r"\b(?:retracted|retraction|corrigendum|erratum|correction to)\b", title, re.IGNORECASE
    ):
        return False
    parts = " ".join(normalized(part) for part in re.split(r"[,;，；]", title))
    return any(normalized(term) in parts for term in TITLE_TERMS)


def record(item: dict) -> dict:
    """校验标识、作者和出版日期，保留原有日期精度。

    Args:
        item: 公开题录或 Atom 解析结果。未知版本用 0。可选字段包括来源关键词、
            摘要中命中的术语和已核对的 GitHub 仓库主页，以及引用次数、CCF 等级和
            同题目的期刊、会议录或预印本版本。没有 DOI 和 arXiv 编号的会议录
            可以用 `link` 给出 PMLR、OpenReview 等平台的原文页。

    Returns:
        dict: 可直接存档的公开字段。

    Raises:
        ValueError: 标识、原文链接、版本、日期或题录字段无效。

    Examples:
        >>> record({"id": "2402.13058", "published": "2024", "title": "A",
        ...         "authors": ["B"]})["arxiv"]
        '2402.13058'
    """
    arxiv = item.get("arxiv", item.get("id", ""))
    doi = item.get("doi", "")
    link = item.get("link", "")
    if doi.lower().startswith("10.48550/arxiv."):
        arxiv = arxiv or doi.split(".", 2)[2]
        doi = ""
    version = item.get("version", 0)
    published = str(item.get("published", ""))
    authors = item.get("authors")
    title = item.get("title")
    venue = item.get("venue", "")
    source = item.get("source", "arXiv")
    if (not (arxiv or doi or link) or (arxiv and not re.fullmatch(ARXIV, arxiv))
            or (doi and not re.fullmatch(DOI, doi))
            or (link and (not isinstance(link, str) or not re.fullmatch(r"https://\S+", link)))
            or type(version) is not int or version < 0
            or not isinstance(authors, list) or not authors
            or not all(isinstance(name, str) and name.strip() for name in authors)
            or not isinstance(title, str) or not title.strip() or not isinstance(venue, str)
            or source not in ("arXiv", "Crossref", "OpenAlex", "Semantic Scholar", "PMLR", "gallery")
            or not re.fullmatch(r"\d{4}(-\d{2}(-\d{2})?)?", published)):
        raise ValueError("无效的论文题录")
    title = html.unescape(title)
    venue = html.unescape(venue)
    authors = [html.unescape(name) for name in authors]
    date.fromisoformat(published + {4: "-01-01", 7: "-01", 10: ""}[len(published)])
    extra = {key: item[key].strip() for key in METADATA
             if isinstance(item.get(key), str) and item[key].strip()}
    for key in extra:
        extra[key] = html.unescape(extra[key])
    if "repository" in extra and not re.fullmatch(
        r"https://github\.com/[a-zA-Z0-9-]+/[a-zA-Z0-9_-][a-zA-Z0-9_.-]*", extra["repository"]
    ):
        raise ValueError("无效的论文代码仓库地址")
    for field in MULTIPLE:
        words = item.get(field)
        if isinstance(words, list):
            values = [word.strip() for word in words if isinstance(word, str) and word.strip()]
            if values:
                extra[field] = list(dict.fromkeys(values))
    result = {
        "title": title.strip(), "authors": authors, "published": published, "doi": doi,
        "arxiv": arxiv, "version": version, "venue": venue, "source": source, **extra,
    }
    if link:
        result["link"] = link
    cited_by = item.get("cited_by")
    if cited_by is not None:
        if type(cited_by) is not int or cited_by < 0:
            raise ValueError("引用次数无效")
        result["cited_by"] = cited_by
    citation_source = item.get("citation_source", "")
    if citation_source:
        if citation_source not in ("Semantic Scholar", "Crossref", "OpenAlex"):
            raise ValueError("引用来源无效")
        result["citation_source"] = citation_source
    cited_at = item.get("cited_at", "")
    if cited_at:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", cited_at):
            raise ValueError("引用统计日期无效")
        result["cited_at"] = cited_at
    rank = item.get("ccf", "")
    if rank:
        if rank not in ("A", "B", "C"):
            raise ValueError("CCF 等级无效")
        result["ccf"] = rank
    ccf_type = item.get("ccf_type", "")
    if ccf_type:
        if ccf_type not in ("会议", "期刊"):
            raise ValueError("CCF 类型无效")
        result["ccf_type"] = ccf_type
    short = item.get("venue_short", "")
    if short:
        result["venue_short"] = html.unescape(short)
    versions = item.get("versions", [])
    if versions:
        if not isinstance(versions, list) or not all(isinstance(v, dict) for v in versions):
            raise ValueError("版本信息无效")
        cleaned = []
        for version in versions:
            entry = {key: version[key] for key in VERSION_FIELDS
                     if isinstance(version.get(key), (str, int)) and version.get(key) != ""}
            if not entry:
                continue
            if "doi" in entry and not re.fullmatch(DOI, entry["doi"]):
                raise ValueError("版本 DOI 无效")
            if "arxiv" in entry and not re.fullmatch(ARXIV, entry["arxiv"]):
                raise ValueError("版本 arXiv 编号无效")
            if "published" in entry and not re.fullmatch(r"\d{4}(-\d{2}(-\d{2})?)?", entry["published"]):
                raise ValueError("版本日期无效")
            cleaned.append(entry)
        if cleaned:
            result["versions"] = cleaned
    return result


def _version(paper: dict) -> dict:
    """取出一条题录的版本标识，用于记录同一工作的其他发表形式。

    Args:
        paper: 已校验的题录。

    Returns:
        dict: 只含编号、日期、会议或期刊名、类型和来源。

    Examples:
        >>> _version({"doi": "10.1/x", "version": 0, "venue": "A",
        ...           "published": "2024", "type": "journal-article",
        ...           "source": "Crossref"})
        {'doi': '10.1/x', 'version': 0, 'venue': 'A', 'published': '2024', 'type': 'journal-article', 'source': 'Crossref'}
    """
    return {key: paper[key] for key in VERSION_FIELDS
            if key in paper and paper[key] not in ("", None)}

def _preferred(first: dict, second: dict) -> dict:
    """选出应作为主记录的版本，正式发表优先于预印本。

    Args:
        first: 已有题录。
        second: 待合并题录。

    Returns:
        dict: 期刊论文优先于会议论文，有 DOI 优先于预印本，其余条件相同时
            保留引用更多、日期更晚的记录。

    Examples:
        >>> a = {"source": "arXiv", "doi": "", "type": "", "published": "2024"}
        >>> b = {"source": "Crossref", "doi": "10.1/x", "type": "journal-article",
        ...      "published": "2025"}
        >>> _preferred(a, b) is b
        True
    """
    def rank(paper: dict) -> tuple:
        return (
            paper["source"] != "arXiv",
            bool(paper["doi"]),
            {"journal-article": 4, "proceedings-article": 3, "book-chapter": 2,
             "posted-content": 1, "article": 1}.get(paper.get("type", ""), 0),
            paper.get("cited_by", 0),
            paper["published"],
        )
    return first if rank(first) >= rank(second) else second

def _combine(first: dict, second: dict) -> dict:
    """把两条同工作题录并成一条，保留主记录并附上其他版本。

    Args:
        first: 一条题录。
        second: 另一条题录，允许 DOI、arXiv 编号或会议录与预印本不同。

    Returns:
        dict: 字段较全的一条，`versions` 列出其余版本，引用次数取最大值。

    Examples:
        ```python
        merged = _combine(preprint, published)
        ```
    """
    primary = _preferred(first, second)
    other = second if primary is first else first
    merged = dict(primary)
    for key in ("doi", "arxiv", "link", "venue", "published", "type", "source",
                *METADATA, *MULTIPLE, "abstract"):
        if not merged.get(key) and other.get(key):
            merged[key] = other[key]
    # 正式发表版没有 arXiv 版本号时，沿用预印本记录的最高版本。
    known = [paper["version"] for paper in (first, second)
             if paper["arxiv"] and paper["arxiv"] == merged["arxiv"]]
    if known:
        merged["version"] = max(known)
    for key in ("keywords", "issn", "isbn", "abstract_terms"):
        values = list(dict.fromkeys(primary.get(key, []) + other.get(key, [])))
        if values:
            merged[key] = values
    # 预印本改版后只保留最新版本的摘要术语，旧版可能对应已删除的段落。
    if (first["arxiv"] and first["arxiv"] == second["arxiv"]
            and first["version"] != second["version"]):
        newer = first if first["version"] > second["version"] else second
        if newer.get("abstract_terms"):
            merged["abstract_terms"] = list(newer["abstract_terms"])
        else:
            merged.pop("abstract_terms", None)
    cited = max((paper.get("cited_by", -1), paper.get("citation_source", ""),
                 paper.get("cited_at", "")) for paper in (first, second))
    if cited[0] >= 0:
        merged["cited_by"] = cited[0]
        if cited[1]:
            merged["citation_source"] = cited[1]
        if cited[2]:
            merged["cited_at"] = cited[2]
    versions, seen = [], set()
    for paper in (first, second):
        for version in [paper, *paper.get("versions", [])]:
            entry = _version(version)
            if not entry:
                continue
            key = (entry.get("doi", "").lower(), entry.get("arxiv", ""),
                   entry.get("version", 0))
            same_doi = (merged["doi"] and entry.get("doi", "").lower() == merged["doi"].lower())
            plain_preprint = (not entry.get("doi") and merged["arxiv"]
                              and entry.get("arxiv", "") == merged["arxiv"])
            same_link = (merged.get("link") and entry.get("link") == merged["link"])
            if same_doi or plain_preprint or same_link or key in seen:
                continue
            seen.add(key)
            versions.append(entry)
    if versions:
        merged["versions"] = versions
    return merged

def merge(*batches: list[dict]) -> list[dict]:
    """合并多次扫描，保留正式出版信息和预印本最高版本。

    Args:
        *batches: 按来源或时间分组的记录。无共同编号时要求题名、第一作者一致。
            同一工作同时有期刊论文、会议论文和预印本时合并为一条主记录，
            其余编号写入 `versions`，不再作为独立论文重复出现。

    Returns:
        list[dict]: 按出版日期倒序、同日按题名排序的独立论文。

    Raises:
        ValueError: 题录格式错误。

    Examples:
        >>> merge([], [])
        []
    """
    rows = {}
    identifiers = {}
    titles = {}
    for batch in batches:
        for item in batch:
            paper = record(item)
            doi, arxiv = paper["doi"].lower(), paper["arxiv"]
            # 同一篇论文在不同来源中可能用全名或缩写，题名相同时按姓氏核对。
            key = (normalized(paper["title"]),
                   normalized(paper["authors"][0].split()[-1]))
            link = paper.get("link", "")
            matches = {identifiers[code] for code in (doi, arxiv, link) if code in identifiers}
            if not matches and key in titles:
                matches.add(titles[key])
            if matches:
                index = min(matches)
                for match in sorted(matches):
                    paper = _combine(rows.pop(match), paper)
                identifiers = {code: index if target in matches else target
                               for code, target in identifiers.items()}
                titles = {key: index if target in matches else target
                          for key, target in titles.items()}
            else:
                index = max(rows, default=-1) + 1
            rows[index] = paper
            for code in (paper["doi"].lower(), paper["arxiv"], link):
                if code:
                    identifiers[code] = index
            for version in paper.get("versions", []):
                if version.get("doi"):
                    identifiers[version["doi"].lower()] = index
                if version.get("arxiv"):
                    identifiers[version["arxiv"]] = index
                if version.get("link"):
                    identifiers[version["link"]] = index
            for title in {paper["title"], item["title"]}:
                titles[(normalized(title), normalized(paper["authors"][0].split()[-1]))] = index
    ordered = sorted(rows.values(), key=lambda row: row["title"])
    return sorted(ordered, key=lambda row: row["published"], reverse=True)


def _title_tokens(title: str) -> set[str]:
    """把题名拆成去掉虚词的小写词集合，用于识别同一工作的改写题名。

    Args:
        title: 题名，可含连字符、冒号和数学符号。

    Returns:
        set[str]: 不含 a、the、of 等虚词的词集合。

    Examples:
        >>> sorted(_title_tokens("A Note on Belief Functions"))
        ['belief', 'functions', 'note']
    """
    text = unicodedata.normalize("NFKD", title.casefold())
    words = re.findall(r"[a-z0-9]+", text)
    return {word for word in words if word not in {
        "a", "an", "and", "the", "of", "for", "on", "in", "to", "with", "by",
        "from", "based", "using", "via", "under", "its", "their", "is", "about",
    }}

def _surnames(paper: dict) -> set[str]:
    """取作者姓氏集合，核对合并候选是否属于同一组作者。

    Args:
        paper: 已校验的题录。

    Returns:
        set[str]: 规范化后的姓氏，名字只有一段时取该段。

    Examples:
        >>> sorted(_surnames({"authors": ["Yong Deng", "Yuanpeng He"]}))
        ['deng', 'he']
    """
    return {normalized(name.split()[-1]) for name in paper["authors"] if name.split()}

def _same_work(first: dict, second: dict) -> bool:
    """判断一条预印本和一条正式论文是否为同一工作的改写题名。

    Args:
        first: 一条题录。
        second: 另一条题录。要求只有一方有 DOI，另一方的来源是 arXiv。

    Returns:
        bool: 第一作者姓氏相同，题名词集合的 Jaccard 相似度不低于 0.8，
            作者姓氏重合不少于两组作者的 60%，且题名完全相同或出版年份
            相差不超过三年时为真。题名仅标出 Part、Volume 或 Chapter
            序号时始终为假。

    Examples:
        >>> a = {"title": "Evidential Fusion for Medical Image Segmentation",
        ...      "authors": ["A. Example", "B. Sample"], "published": "2025-06",
        ...      "doi": "", "arxiv": "2506.00001", "version": 1, "venue": "",
        ...      "source": "arXiv"}
        >>> b = {"title": "Evidential Fusion for Image Segmentation",
        ...      "authors": ["A. Example", "B. Sample"], "published": "2025-10",
        ...      "doi": "10.0000/example.2025.0001", "arxiv": "", "version": 0,
        ...      "venue": "Journal of Examples", "source": "Crossref"}
        >>> _same_work(a, b)
        True
    """
    if (normalized(first["authors"][0].split()[-1])
            != normalized(second["authors"][0].split()[-1])):
        return False
    if bool(first["doi"]) == bool(second["doi"]):
        return False
    preprint = first if not first["doi"] else second
    if preprint["source"] != "arXiv" and not preprint["venue"].lower().startswith("arxiv"):
        return False
    left, right = _title_tokens(first["title"]), _title_tokens(second["title"])
    if not left or not right:
        return False
    if left != right and abs(int(first["published"][:4]) - int(second["published"][:4])) > 3:
        return False
    markers = [re.search(r"\b(?:part|volume|chapter)\s+(?:i{1,3}|iv|v|\d+)\b",
                         paper["title"], re.IGNORECASE) for paper in (first, second)]
    labels = [(match.group(0).lower() if match else None) for match in markers]
    if labels[0] != labels[1]:
        return False
    if len(left & right) / len(left | right) < 0.8:
        return False
    shared = _surnames(first) & _surnames(second)
    return len(shared) / len(_surnames(first) | _surnames(second)) >= 0.6

def consolidate(papers: list[dict]) -> list[dict]:
    """把改写题名的预印本并入正式论文，避免同一工作出现两条记录。

    Args:
        papers: 已由 `merge` 去重的题录。

    Returns:
        list[dict]: 合并后的题录，按出版日期倒序、同日按题名排序。同一工作的
            预印本编号写入 `versions`。题名完全相同的记录已在 `merge` 中处理。

    Examples:
        >>> consolidate([])
        []
    """
    rows = sorted((record(paper) for paper in papers),
                  key=lambda paper: (not bool(paper["doi"]), -paper.get("cited_by", 0),
                                     paper["published"]))
    kept, buckets = [], {}
    for paper in rows:
        # 按第一作者姓氏分桶，容忍全名与缩写的差异。
        key = normalized(paper["authors"][0].split()[-1])
        target = next((index for index in buckets.get(key, []) if _same_work(kept[index], paper)),
                      None)
        if target is None:
            buckets.setdefault(key, []).append(len(kept))
            kept.append(paper)
        else:
            kept[target] = _combine(kept[target], paper)
    ordered = sorted(kept, key=lambda row: row["title"])
    return sorted(ordered, key=lambda row: row["published"], reverse=True)

def crossref_works(since: date) -> Iterator[dict]:
    """分页读取 Crossref 候选集，遇到丢页或截断时终止本轮来源更新。

    Args:
        since: 纳入检索的首日，含当日。

    Yields:
        dict: Crossref 返回的单篇元数据。

    Raises:
        ValueError: 查询失败、响应截断或翻页未前进。

    Examples:
        ```python
        works = list(crossref_works(date.today()))
        ```
    """
    offset = 0
    while True:
        query = urlencode({
            "query.title": "evidential Dempster Shafer belief", "filter": f"from-created-date:{since}",
            "select": ("title,author,DOI,issued,container-title,type,publisher,volume,issue,page,"
                       "subject,ISSN,ISBN,article-number,abstract"),
            "rows": 100, "offset": offset,
        })
        data, _ = _fetch("https://api.crossref.org/works?" + query, 4 * 1024**2,
                         frozenset({"api.crossref.org"}))
        message = json.loads(data)["message"]
        items = message["items"]
        if not isinstance(items, list) or not all(isinstance(item, dict) for item in items):
            raise ValueError("Crossref 题录格式异常")
        yield from items
        offset += len(items)
        time.sleep(1)
        if offset >= message["total-results"]:
            return
        if not items or offset >= 10000:
            raise ValueError("Crossref 检索不完整")


def crossref(since: date) -> list[dict]:
    """按 DOI 注册时间检索 Crossref，再过滤题名近似匹配。

    Args:
        since: 纳入检索的首日，含当日。

    Returns:
        list[dict]: 候选中完整命中检索词且有作者、日期及 DOI 的题录。

    Raises:
        ValueError: 查询失败或响应不可解析。

    Examples:
        ```python
        papers = crossref(date.today())
        ```
    """
    papers = []
    for work in crossref_works(since):
        title = (work.get("title") or [""])[0]
        if not relevant_title(title):
            continue
        authors = [
            author.get("name") or " ".join(filter(None, (author.get("given"), author.get("family"))))
            for author in work.get("author", [])
        ]
        parts = work.get("issued", {}).get("date-parts", [[]])[0]
        if not parts or not all(parts) or not authors or not all(authors):
            continue
        if not re.fullmatch(DOI, work.get("DOI", "")):
            continue
        paper = record({
            "title": title, "authors": authors, "source": "Crossref", "doi": work["DOI"],
            "published": "-".join(f"{value:02d}" for value in parts),
            "venue": (work.get("container-title") or [""])[0],
            "type": work.get("type"), "publisher": work.get("publisher"),
            "keywords": work.get("subject"), "article_number": work.get("article-number"),
            "issn": work.get("ISSN"), "isbn": work.get("ISBN"),
            "volume": work.get("volume"), "issue": work.get("issue"), "pages": work.get("page"),
        })
        paper["abstract"] = re.sub(r"<[^>]+>", " ", work.get("abstract") or "")
        papers.append(paper)
    return papers


def openalex(since: date) -> list[dict]:
    """用 OpenAlex 题名短语补录近期发表、有 DOI 的正式论文与预印本。

    Args:
        since: 出版日期下限，含当日。

    Returns:
        list[dict]: 带作者、DOI 和首次发表日期的题录，排除撤稿条目。

    Raises:
        ValueError: 请求失败、题录无效或响应不完整。

    Examples:
        ```python
        papers = openalex(date.today())
        ```
    """
    phrases = "|".join(f'"{term}"' for term in TITLE_TERMS)
    papers = []
    seen = 0
    for page in range(1, 101):
        query = urlencode({
            "filter": f"title.search:{phrases},from_publication_date:{since}",
            "per_page": 100, "page": page,
            "select": ("id,doi,title,publication_date,authorships,primary_location,is_retracted,"
                       "type,language,keywords,biblio,abstract_inverted_index"),
        })
        data, _ = _fetch("https://api.openalex.org/works?" + query, 8 * 1024**2,
                         frozenset({"api.openalex.org"}), retry_openalex=True)
        result = json.loads(data)
        for work in result["results"]:
            title = work.get("title") or ""
            doi = (work.get("doi") or "").removeprefix("https://doi.org/")
            if work.get("is_retracted") or not re.fullmatch(DOI, doi):
                continue
            if not relevant_title(title):
                continue
            authors = [person["author"]["display_name"] for person in work["authorships"]]
            if not authors or not all(authors):
                continue
            venue = (work.get("primary_location") or {}).get("source") or {}
            biblio = work.get("biblio") or {}
            pages = [biblio.get("first_page"), biblio.get("last_page")]
            paper = record({
                "title": title, "authors": authors, "source": "OpenAlex", "doi": doi,
                "published": work["publication_date"], "venue": venue.get("display_name") or "",
                "openalex_id": work.get("id"), "language": work.get("language"), "type": work.get("type"),
                "issn": venue.get("issn"), "volume": biblio.get("volume"), "issue": biblio.get("issue"),
                "pages": "-".join(dict.fromkeys(str(page) for page in pages if page)),
                "keywords": [word.get("display_name") for word in work.get("keywords") or []],
            })
            index = work.get("abstract_inverted_index") or {}
            words = sorted((pos, word) for word, positions in index.items() for pos in positions)
            paper["abstract"] = " ".join(word for _, word in words)
            papers.append(paper)
        seen += len(result["results"])
        if seen >= result["meta"]["count"]:
            return papers
        if not result["results"]:
            break
        time.sleep(1)
    raise ValueError("OpenAlex 检索不完整")


S2_BATCH = "https://api.semanticscholar.org/graph/v1/paper/batch?fields="
S2_FIELDS = "title,year,venue,citationCount,externalIds"

def _request_json(url: str, payload: dict | None = None, attempts: int = 5,
                  pause: float = 8.0, timeout: float = 60) -> dict | list:
    """请求返回 JSON 的公开接口，对限流按次数退避重试。

    Args:
        url: 完整的 HTTPS 地址。调用方只传入固定来源。
        payload: 需要以 POST 发送的 JSON 对象。默认 `None` 表示 GET。
        attempts: 最多尝试次数，默认 5。
        pause: 第一次重试前的等待秒数，默认 8，之后逐次加倍。
        timeout: 单次请求的超时秒数，默认 60。每日构建会调低，避免接口卡住。

    Returns:
        dict | list: 解析后的响应，结构由接口决定。

    Raises:
        urllib.error.URLError: 网络不可用或重试耗尽。
        ValueError: 响应不是合法 JSON。

    Examples:
        ```python
        data = _request_json("https://api.crossref.org/works/10.1109/21.376493")
        ```
    """
    body = json.dumps(payload).encode() if payload is not None else None
    headers = {"User-Agent": "dstz-paper-library/1.0", "Accept": "application/json"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    for attempt in range(attempts):
        request = urllib.request.Request(url, data=body, headers=headers)
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code != 429 or attempt == attempts - 1:
                raise
            wait = pause * (2 ** attempt)
            retry = error.headers.get("Retry-After")
            if retry and retry.isdigit():
                wait = max(wait, min(int(retry), 120))
            time.sleep(wait)
    raise urllib.error.URLError("请求重试耗尽")

def _close_title(first: str, second: str) -> bool:
    """比较两个题名是否为同一工作，容忍大小写、标点和少量增删词。

    Args:
        first: 一个题名。
        second: 另一个题名。

    Returns:
        bool: 去掉虚词后的词集合 Jaccard 相似度不低于 0.8 时为真。

    Examples:
        >>> _close_title("Deep Evidential Regression",
        ...              "Deep Evidential Regression.")
        True
    """
    left, right = _title_tokens(first), _title_tokens(second)
    return bool(left and right) and len(left & right) / len(left | right) >= 0.8

def enrich_citations(papers: list[dict], today: date | None = None, attempts: int = 3) -> int:
    """用 Semantic Scholar 补全引用次数，并顺带发现预印本的正式 DOI。

    只处理缺少 `cited_by` 的题录，按 DOI 优先、arXiv 编号其次查询，每批 500 条。
    接口不可用时不修改题录，由调用方保留原有统计。

    Args:
        papers: 已校验或待校验的题录，原地补充 `cited_by`、`citation_source`、
            `cited_at`，题名一致时可用返回的 DOI 补上正式发表编号。
        today: 统计日期，默认当前 UTC 日期。
        attempts: 单批请求的最多尝试次数，默认 3。公共接口限流时调用方可以调低，
            改用 Crossref 逐条补齐。

    Returns:
        int: 实际补到引用次数的题录数量。

    Raises:
        urllib.error.URLError: 连续三批请求重试耗尽。单批失败会跳过，
            已补到的题录保留。

    Examples:
        ```python
        updated = enrich_citations(papers)
        ```
    """
    today = today or date.today()
    pending = [paper for paper in papers if paper.get("cited_by") is None]
    identifiers = [(paper["doi"] and "DOI:" + paper["doi"])
                   or (paper["arxiv"] and "ARXIV:" + paper["arxiv"]) for paper in pending]
    pairs = [(paper, code) for paper, code in zip(pending, identifiers) if code]
    updated = 0
    failures = 0
    for start in range(0, len(pairs), 500):
        chunk = pairs[start:start + 500]
        try:
            results = _request_json(S2_BATCH + S2_FIELDS,
                                    {"ids": [code for _, code in chunk]}, attempts=attempts)
        except (urllib.error.URLError, OSError, ValueError):
            failures += 1
            if failures >= 3:
                raise
            continue
        failures = 0
        for (paper, _), result in zip(chunk, results):
            if not result or result.get("citationCount") is None:
                continue
            paper["cited_by"] = int(result["citationCount"])
            paper["citation_source"] = "Semantic Scholar"
            paper["cited_at"] = today.isoformat()
            updated += 1
            doi = (result.get("externalIds") or {}).get("DOI", "")
            if (not paper["doi"] and re.fullmatch(DOI, doi)
                    and not doi.lower().startswith("10.48550/arxiv.")
                    and _close_title(paper["title"], result.get("title", ""))):
                paper["doi"] = doi
            if not paper["venue"] and result.get("venue"):
                paper["venue"] = result["venue"]
    return updated

def crossref_citation(doi: str) -> int | None:
    """查询单篇 DOI 在 Crossref 的被引次数，作为 Semantic Scholar 的备用来源。

    Args:
        doi: 论文 DOI。

    Returns:
        int | None: Crossref 记录的引用次数；DOI 未注册或字段缺失时返回 `None`。

    Raises:
        urllib.error.URLError: 网络不可用或限流重试耗尽，调用方可以稍后再试。

    Examples:
        ```python
        count = crossref_citation("10.1109/21.376493")
        ```
    """
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
    try:
        result = _request_json(url, attempts=3, pause=3)
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        raise
    count = result.get("message", {}).get("is-referenced-by-count")
    return int(count) if isinstance(count, int) else None

def history(output: Path, deployed: bool) -> dict:
    """恢复上一期快照。首次从旧版站点迁移时使用仓库内的种子数据。

    Args:
        output: 预览或待发布目录。
        deployed: `True` 从 GitHub Pages 恢复，读取失败时停止发布。`False` 读取本地快照。

    Returns:
        dict: 已收录论文与各来源成功检索日期。首次构建返回空库。

    Raises:
        ValueError: 线上历史读取失败、快照格式无效或计数不匹配。

    Examples:
        ```python
        previous = history(Path("site"), False)
        ```
    """
    empty = {"papers": [], "updated": {}}
    if deployed:
        base = "https://ztxtech.github.io/dstz/"
        hosts = frozenset({"ztxtech.github.io"})
        page, _ = _fetch(base, 32 * 1024**2, hosts)
        if b'class="paper" data-year=' in page and b'papers.json' not in page:
            return empty
        data, _ = _fetch(base + "papers.json", 64 * 1024**2, hosts)
    else:
        path = output / "papers.json"
        if not path.exists():
            return empty
        data = path.read_bytes()
    snapshot = json.loads(data)
    if not snapshot["papers"] or snapshot["count"] != len(snapshot["papers"]):
        raise ValueError("论文库快照不完整")
    return snapshot


def export(output: Path, papers: list[dict], updated: dict, catalog: dict | None = None) -> None:
    """导出下轮检索需要的 JSON 快照和可直接查询的 SQLite 论文库。

    Args:
        output: 已创建的站点目录。
        papers: 去重且已校验的题录，作者按原始顺序保存。
        updated: 每个来源最近一次成功检索的 UTC 日期字符串。
        catalog: 标签词表。默认只导出无标注的基础题录。

    Returns:
        None: 成功写入后替换同名文件，数据库写入失败时保留旧文件。

    Examples:
        ```python
        export(Path("site"), merge(papers), {"arXiv": "2026-01-01"})
        ```
    """
    catalog = catalog or {}
    snapshot = {"count": len(papers), "updated": updated, "papers": papers, "tags": catalog}
    text = json.dumps(snapshot, ensure_ascii=False, separators=(",", ":"))
    temporary = output / "papers.sqlite.tmp"
    temporary.unlink(missing_ok=True)
    db = sqlite3.connect(temporary)
    try:
        db.execute("PRAGMA foreign_keys = ON")
        with db:
            db.execute("""CREATE TABLE papers (
                title TEXT, authors TEXT, published TEXT, doi TEXT COLLATE NOCASE UNIQUE,
                arxiv TEXT UNIQUE, version INTEGER, venue TEXT, source TEXT,
                citation TEXT COLLATE NOCASE PRIMARY KEY NOT NULL, url TEXT, module TEXT,
                link TEXT, type TEXT, publisher TEXT, language TEXT, volume TEXT, issue TEXT,
                pages TEXT, openalex_id TEXT, article_number TEXT, repository TEXT,
                keywords TEXT, issn TEXT, isbn TEXT, abstract_terms TEXT,
                cited_by INTEGER, citation_source TEXT, cited_at TEXT,
                ccf TEXT, ccf_type TEXT, venue_short TEXT, versions TEXT)""")
            db.executemany(
                "INSERT INTO papers VALUES (" + ", ".join(
                    ["?"] * (19 + len(METADATA) + len(MULTIPLE))) + ")",
                ((item["title"], json.dumps(item["authors"], ensure_ascii=False),
                  item["published"], item["doi"] or None, item["arxiv"] or None,
                  item["version"], item["venue"], item["source"],
                  item.get("citation") or item["doi"] or (
                      f"10.48550/arXiv.{item['arxiv']}" if item["arxiv"] else item.get("link")),
                  item.get("url"), item.get("module"), item.get("link"),
                  *(item.get(field) for field in METADATA),
                  *(json.dumps(item.get(field, []), ensure_ascii=False) for field in MULTIPLE),
                  item.get("cited_by"), item.get("citation_source"), item.get("cited_at"),
                  item.get("ccf"), item.get("ccf_type"), item.get("venue_short"),
                  json.dumps(item.get("versions", []), ensure_ascii=False))
                 for item in papers),
            )
            db.execute("CREATE INDEX publication_date ON papers (published DESC)")
            db.execute("CREATE TABLE sources (source TEXT PRIMARY KEY, updated TEXT NOT NULL)")
            db.executemany("INSERT INTO sources VALUES (?, ?)", updated.items())
            db.execute("""CREATE TABLE tags (
                tag_id TEXT PRIMARY KEY, name TEXT UNIQUE NOT NULL, kind TEXT NOT NULL)""")
            db.execute("""CREATE TABLE tag_aliases (
                alias TEXT PRIMARY KEY, normalized TEXT NOT NULL, tag_id TEXT NOT NULL REFERENCES tags)""")
            db.execute("CREATE INDEX alias_lookup ON tag_aliases (normalized)")
            db.execute("""CREATE TABLE paper_tags (
                citation TEXT COLLATE NOCASE REFERENCES papers, tag_id TEXT REFERENCES tags,
                evidence TEXT NOT NULL, PRIMARY KEY (citation, tag_id)) WITHOUT ROWID""")
            db.execute("CREATE INDEX papers_by_tag ON paper_tags (tag_id, citation)")
            for key, tag in catalog.items():
                db.execute("INSERT INTO tags VALUES (?, ?, ?)", (key, tag["name"], tag["kind"]))
                names = dict.fromkeys([tag["name"], *tag["aliases"]])
                db.executemany("INSERT INTO tag_aliases VALUES (?, ?, ?)",
                               ((name, normalized(name), key) for name in names))
            db.executemany("INSERT INTO paper_tags VALUES (?, ?, ?)", (
                (paper["citation"], key, evidence)
                for paper in papers for key, evidence in paper.get("tags", {}).items()
            ))
    finally:
        db.close()
    temporary.replace(output / "papers.sqlite")
    snapshot_path = output / "papers.json.tmp"
    snapshot_path.write_text(text, encoding="utf-8")
    snapshot_path.replace(output / "papers.json")
