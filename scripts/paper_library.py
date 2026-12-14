"""合并公开题录与每日检索结果，生成站点快照和 SQLite 论文库。"""

from __future__ import annotations

import json
import re
import sqlite3
import time
import unicodedata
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
            摘要中命中的术语和已核对的 GitHub 仓库主页。

    Returns:
        dict: 可直接存档的公开字段。

    Raises:
        ValueError: 标识、版本、日期或题录字段无效。

    Examples:
        >>> record({"id": "2402.13058", "published": "2024", "title": "A",
        ...         "authors": ["B"]})["arxiv"]
        '2402.13058'
    """
    arxiv = item.get("arxiv", item.get("id", ""))
    doi = item.get("doi", "")
    if doi.lower().startswith("10.48550/arxiv."):
        arxiv = arxiv or doi.split(".", 2)[2]
        doi = ""
    version = item.get("version", 0)
    published = str(item.get("published", ""))
    authors = item.get("authors")
    title = item.get("title")
    venue = item.get("venue", "")
    source = item.get("source", "arXiv")
    if (not (arxiv or doi) or (arxiv and not re.fullmatch(ARXIV, arxiv))
            or (doi and not re.fullmatch(DOI, doi))
            or type(version) is not int or version < 0
            or not isinstance(authors, list) or not authors
            or not all(isinstance(name, str) and name.strip() for name in authors)
            or not isinstance(title, str) or not title.strip() or not isinstance(venue, str)
            or source not in ("arXiv", "Crossref", "OpenAlex", "gallery")
            or not re.fullmatch(r"\d{4}(-\d{2}(-\d{2})?)?", published)):
        raise ValueError("无效的论文题录")
    date.fromisoformat(published + {4: "-01-01", 7: "-01", 10: ""}[len(published)])
    extra = {key: item[key].strip() for key in METADATA
             if isinstance(item.get(key), str) and item[key].strip()}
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
    return {
        "title": title.strip(), "authors": authors, "published": published, "doi": doi,
        "arxiv": arxiv, "version": version, "venue": venue, "source": source, **extra,
    }


def merge(*batches: list[dict]) -> list[dict]:
    """合并多次扫描，保留正式出版信息和预印本最高版本。

    Args:
        *batches: 按来源或时间分组的记录。无共同编号时要求题名、第一作者一致，
            且同类标识互不矛盾。

    Returns:
        list[dict]: 按出版日期倒序、同日按题名排序的独立论文。

    Raises:
        ValueError: 题录格式错误。同一标识指向冲突编号时，保留原记录并报告。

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
            key = normalized(paper["title"]), normalized(paper["authors"][0])
            matches = {identifiers[code] for code in (doi, arxiv) if code in identifiers}
            if not matches and key in titles:
                candidate = rows[titles[key]]
                if ((not doi or not candidate["doi"] or candidate["doi"].lower() == doi)
                        and (not arxiv or not candidate["arxiv"] or candidate["arxiv"] == arxiv)):
                    matches.add(titles[key])
            conflicts = any(
                (doi and rows[i]["doi"] and doi != rows[i]["doi"].lower())
                or (arxiv and rows[i]["arxiv"] and arxiv != rows[i]["arxiv"])
                for i in matches
            )
            if conflicts:
                print("::warning::论文标识冲突，保留原记录，跳过争议题录")
                continue
            index = min(matches) if matches else len(identifiers)
            for match in sorted(matches):
                old = rows.pop(match)
                # 正式刊物优先。仅更新预印本时以版本号决定标题和作者。
                if ((old["source"] != "arXiv" and paper["source"] == "arXiv")
                        or (old["source"] == paper["source"] == "arXiv"
                            and old["version"] >= paper["version"])):
                    old, paper = paper, old
                # 预印本改版时仅沿用最新版本的摘要术语。
                if paper["arxiv"] and paper["arxiv"] == old["arxiv"] and paper["version"] != old["version"]:
                    older = old if old["version"] < paper["version"] else paper
                    older.pop("abstract_terms", None)
                paper["doi"] = paper["doi"] or old["doi"]
                paper["arxiv"] = paper["arxiv"] or old["arxiv"]
                paper["version"] = max(old["version"], paper["version"])
                paper["venue"] = paper["venue"] or old["venue"]
                for field in METADATA:
                    if field in old:
                        paper.setdefault(field, old[field])
                for field in MULTIPLE:
                    if field in old:
                        paper[field] = list(dict.fromkeys(paper.get(field, []) + old[field]))
                if match != index:
                    titles = {k: index if v == match else v for k, v in titles.items()}
            rows[index] = paper
            for code in (paper["doi"].lower(), paper["arxiv"]):
                if code:
                    identifiers[code] = index
            titles[key] = index
    ordered = sorted(rows.values(), key=lambda row: row["title"])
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
                type TEXT, publisher TEXT, language TEXT, volume TEXT, issue TEXT,
                pages TEXT, openalex_id TEXT, article_number TEXT, repository TEXT,
                keywords TEXT, issn TEXT, isbn TEXT, abstract_terms TEXT)""")
            db.executemany(
                "INSERT INTO papers VALUES (" + ", ".join(["?"] * (11 + len(METADATA) + len(MULTIPLE))) + ")",
                ((item["title"], json.dumps(item["authors"], ensure_ascii=False),
                  item["published"], item["doi"] or None, item["arxiv"] or None,
                  item["version"], item["venue"], item["source"],
                  item["doi"] or "10.48550/arXiv." + item["arxiv"], item.get("url"), item.get("module"),
                  *(item.get(field) for field in METADATA),
                  *(json.dumps(item.get(field, []), ensure_ascii=False) for field in MULTIPLE))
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
