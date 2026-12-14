"""增量维护论文库：补引用次数、合并重复题录、标注 CCF 等级并写回种子库。

种子库是站点快照之外的长期底库。站点每日检索到的新论文会先出现在快照里，
运行本脚本后把引用、等级和版本信息固化到 `data/papers.jsonl`，供离线构建和
后续去重使用。默认全部步骤都做，可单独指定以续接中断的任务。
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import re
import time
import urllib.error
import urllib.parse
from datetime import date
from pathlib import Path

from scripts import paper_library as library
from scripts.paper_venues import load_venues, venue_index, venue_rank

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / ".agents/local/paper-duplicates.md"
CACHE = ROOT / ".agents/local/citation-cache.json"
S2_SEARCH = "https://api.semanticscholar.org/graph/v1/paper/search/bulk?"
S2_QUERY = '"evidential" | "belief function" | "Dempster-Shafer" | "evidence theory" | "mass function"'
S2_FIELDS = "title,authors,year,venue,externalIds,citationCount,publicationTypes"
CONFERENCES = {
    "AAAI": "AAAI Conference on Artificial Intelligence",
    "NeurIPS": "Conference on Neural Information Processing Systems",
    "ICML": "International Conference on Machine Learning",
    "ICLR": "International Conference on Learning Representations",
    "IJCAI": "International Joint Conference on Artificial Intelligence",
    "CVPR": "IEEE/CVF Computer Vision and Pattern Recognition Conference",
    "ICCV": "International Conference on Computer Vision",
    "ECCV": "European Conference on Computer Vision",
    "ACL": "Annual Meeting of the Association for Computational Linguistics",
    "NAACL": "North American Chapter of the Association for Computational Linguistics",
    "EMNLP": "Conference on Empirical Methods in Natural Language Processing",
    "SIGKDD": "ACM SIGKDD Conference on Knowledge Discovery and Data Mining",
    "SIGIR": "International ACM SIGIR Conference on Research and Development in Information Retrieval",
    "WWW": "The Web Conference",
    "MM": "ACM International Conference on Multimedia",
    "ICDM": "IEEE International Conference on Data Mining",
    "CIKM": "ACM International Conference on Information and Knowledge Management",
    "WSDM": "ACM International Conference on Web Search and Data Mining",
    "UAI": "Conference on Uncertainty in Artificial Intelligence",
    "COLT": "Annual Conference on Computational Learning Theory",
    "AISTATS": "International Conference on Artificial Intelligence and Statistics",
    "AAMAS": "International Joint Conference on Autonomous Agents and Multiagent Systems",
    "ICASSP": "IEEE International Conference on Acoustics, Speech and Signal Processing",
}
S2_NAMES = {"SIGKDD": "KDD"}
DAILY_CONFERENCES = ("NeurIPS", "ICML", "ICLR", "UAI")
DOMAIN = re.compile(
    r"\b(?:Dempster|Shafer|D-S|belief functions?|evidence theory|evidential|mass functions?|"
    r"basic probability assignment|basic belief assignment|belief entrop\w+|"
    r"imprecise probabilit(?:y|ies)|credal|random permutation sets?|random graph sets?|"
    r"possibility theory|transferable belief model)\b", re.IGNORECASE)
IRRELEVANT = re.compile(
    r"\b(?:belief revision|belief base|belief update|belief change|AGM|argumentation|"
    r"theory of mind|belief propagation)\b", re.IGNORECASE)

def load_seed() -> list[dict]:
    """读取种子库的全部题录。

    Args:
        无参数，读取 `data/papers.jsonl`。

    Returns:
        list[dict]: 每行一条 JSON 题录。

    Raises:
        ValueError: 某行不是合法 JSON 对象。

    Examples:
        ```python
        papers = load_seed()
        ```
    """
    papers = []
    for number, line in enumerate(library.SEED.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        item = json.loads(line)
        if not isinstance(item, dict):
            raise ValueError(f"第 {number} 行不是题录对象")
        papers.append(item)
    return papers

def rank_papers(papers: list[dict]) -> int:
    """按题录所属会议或期刊补上 CCF 等级，主记录没有命中时查版本信息。

    Args:
        papers: 待标注的题录，原地写入 `ccf`、`ccf_type` 和 `venue_short`。

    Returns:
        int: 命中 CCF 目录的题录数量。

    Examples:
        ```python
        ranked = rank_papers(papers)
        ```
    """
    index = venue_index(load_venues())
    hits = 0
    for paper in papers:
        venue = paper.get("venue", "")
        rank = venue_rank(venue, index)
        if rank is None:
            rank = next((found for version in paper.get("versions", [])
                         if (found := venue_rank(version.get("venue", ""), index))), None)
        for key in ("ccf", "ccf_type", "venue_short"):
            paper.pop(key, None)
        if rank:
            paper.update(ccf=rank["ccf"], ccf_type=rank["type"], venue_short=rank["short"])
            hits += 1
    return hits

def fallback_citations(papers: list[dict], workers: int = 4, chunk: int = 200,
                       cache_path: Path = CACHE) -> int:
    """对 Semantic Scholar 未返回的 DOI 逐条查询 Crossref 引用次数。

    Args:
        papers: 已尝试过 Semantic Scholar 的题录，原地补充引用字段。
        workers: 并发请求数，默认 4。继续调高会触发 Crossref 限流。
        chunk: 每批提交的 DOI 数量，默认 200，每批结束后写入缓存。
        cache_path: 本地缓存位置，默认 `.agents/local/citation-cache.json`。
            缓存记录 DOI 对应的引用次数，值为 `null` 表示 Crossref 没有该 DOI。

    Returns:
        int: 补到引用次数的题录数量。

    Examples:
        ```python
        updated = fallback_citations(papers)
        ```
    """
    today = date.today().isoformat()
    cache = {}
    if cache_path.exists():
        cache = json.loads(cache_path.read_text(encoding="utf-8"))
    pending = sorted({paper["doi"] for paper in papers
                      if paper.get("cited_by") is None and paper.get("doi")
                      and paper["doi"] not in cache})
    failed = set()
    def fetch(doi: str) -> int | None:
        try:
            return library.crossref_citation(doi)
        except (urllib.error.URLError, OSError, ValueError):
            failed.add(doi)
            return None
    total, done = len(pending), 0
    with concurrent.futures.ThreadPoolExecutor(workers) as pool:
        for start in range(0, total, chunk):
            part = pending[start:start + chunk]
            for doi, count in zip(part, pool.map(fetch, part)):
                if doi not in failed:
                    cache[doi] = count
            done += len(part)
            cache_path.parent.mkdir(parents=True, exist_ok=True)
            cache_path.write_text(json.dumps(cache), encoding="utf-8")
            print(f"Crossref {done}/{total}，失败 {len(failed)}", flush=True)
    if failed:
        print(f"::warning::{len(failed)} 条 DOI 未取到引用次数，下次运行重试", flush=True)
    updated = 0
    for paper in papers:
        if paper.get("cited_by") is not None or not paper.get("doi"):
            continue
        count = cache.get(paper["doi"])
        if count is None:
            continue
        paper.update(cited_by=count, citation_source="Crossref", cited_at=today)
        updated += 1
    return updated

def conference_papers(since: date, venues: tuple[str, ...] | None = None,
                      pause: float = 5.0) -> list[dict]:
    """检索 CCF A、B 类会议中与证据理论直接相关的论文。

    使用 Semantic Scholar 的会议过滤，按题名中的证据理论术语筛选，避免把会议里
    只泛泛提到 uncertainty 的论文整批拉进来。接口限流时逐会议退避重试，
    单个会议失败不影响其他会议。

    Args:
        since: 最早发表年份，含该年。
        venues: 要检索的会议简称，默认检索 `CONFERENCES` 的全部会议。
            每日构建只查没有 DOI 的会议录，避免重复请求。
        pause: 两次会议查询之间的等待秒数，默认 5，避免触发公共接口限流。

    Returns:
        list[dict]: 校验后的题录，`venue` 使用 CCF 目录全称，`ccf` 由后续步骤标注。

    Examples:
        ```python
        papers = conference_papers(date(2024, 1, 1))
        ```
    """
    papers, seen = [], set()
    index = venue_index(load_venues())
    for short in venues or CONFERENCES:
        name = CONFERENCES[short]
        params = urllib.parse.urlencode({
            "query": S2_QUERY, "venue": S2_NAMES.get(short, short),
            "year": f"{since.year}-{date.today().year}",
            "fields": S2_FIELDS, "limit": 1000,
        })
        data = None
        try:
            data = library._request_json(S2_SEARCH + params, attempts=2, pause=4, timeout=25)
        except (urllib.error.URLError, OSError, ValueError) as error:
            print(f"::warning::{short} 会议检索失败（{type(error).__name__}）")
            continue
        finally:
            time.sleep(pause)
        for item in data.get("data", []):
            title = " ".join((item.get("title") or "").split())
            if (not title or not DOMAIN.search(title) or IRRELEVANT.search(title)
                    or library.unrelated_title(title)):
                continue
            found = venue_rank(item.get("venue", ""), index)
            if found and found["short"] != short:
                continue
            external = item.get("externalIds") or {}
            doi = external.get("DOI", "")
            if doi.lower().startswith("10.48550/arxiv."):
                doi = ""
            arxiv = external.get("ArXiv", "")
            if not (doi or arxiv) or (doi.lower(), arxiv) in seen:
                continue
            authors = [author.get("name", "").strip() for author in item.get("authors") or []]
            published = str(item.get("year") or "")
            if not authors or not re.fullmatch(r"\d{4}", published) or int(published) < since.year:
                continue
            fields = {
                "title": title, "authors": authors, "published": published,
                "doi": doi, "arxiv": arxiv, "version": 0, "venue": name,
                "source": "Semantic Scholar", "type": "proceedings-article",
                "keywords": item.get("publicationTypes") or [],
            }
            if isinstance(item.get("citationCount"), int):
                fields.update(cited_by=item["citationCount"],
                              citation_source="Semantic Scholar",
                              cited_at=date.today().isoformat())
            try:
                papers.append(library.record(fields))
            except ValueError:
                continue
            seen.add((doi.lower(), arxiv))
    return papers

def write_seed(papers: list[dict]) -> None:
    """按出版日期倒序写回种子库，先写临时文件再替换。

    Args:
        papers: 已校验的完整题录。

    Returns:
        None: `data/papers.jsonl` 被原子替换。

    Examples:
        ```python
        write_seed(papers)
        ```
    """
    ordered = sorted(papers, key=lambda row: row["title"])
    ordered.sort(key=lambda row: row["published"], reverse=True)
    temporary = library.SEED.with_suffix(".jsonl.tmp")
    temporary.write_text("".join(json.dumps(paper, ensure_ascii=False) + "\n"
                                 for paper in ordered), encoding="utf-8")
    temporary.replace(library.SEED)

def duplicate_report(papers: list[dict]) -> str:
    """生成同题版本清单，记录主记录和合并进来的其他编号。

    Args:
        papers: 合并后的题录。

    Returns:
        str: Markdown 报告，按题名排序，只保留带 `versions` 的记录。

    Examples:
        ```python
        text = duplicate_report(consolidate(merge(papers)))
        ```
    """
    lines = [f"# 同题版本与合并记录（截至 {date.today().isoformat()}，"
             f"{len(papers)} 篇）", "",
             "题名相同或题名只差限定词的工作合并为一条主记录，其余 DOI、arXiv 编号",
             "和出版信息保留在 `versions` 字段，站点列出时不再重复。", ""]
    merged = sorted((paper for paper in papers if paper.get("versions")),
                    key=lambda paper: paper["title"].lower())
    for paper in merged:
        lines.append(f"## {paper['title']}")
        lines.append(f"- 主记录：{paper['doi'] or 'arXiv:' + paper['arxiv']}"
                     f" | {paper['venue'] or '预印本'} | {paper['published']}")
        for version in paper["versions"]:
            lines.append(f"- 版本：{version.get('doi') or 'arXiv:' + version.get('arxiv', '')}"
                         f" | {version.get('venue') or '预印本'}"
                         f" | {version.get('published', '')}")
        lines.append("")
    return "\n".join(lines)

def main() -> None:
    """从命令行补引用、合并题录、标注等级并写回种子库。

    Returns:
        None: 报告写入标准输出，按参数写回种子库和重复清单。

    Examples:
        ```bash
        python -m scripts.paper_curate --enrich --write
        ```
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--enrich", action="store_true", help="补 Semantic Scholar 与 Crossref 引用次数")
    parser.add_argument("--conferences", action="store_true", help="检索 CCF A、B 类会议论文")
    parser.add_argument("--merge", action="store_true", help="合并同题记录并整理版本")
    parser.add_argument("--rank", action="store_true", help="标注 CCF 会议或期刊等级")
    parser.add_argument("--write", action="store_true", help="把结果写回 data/papers.jsonl")
    parser.add_argument("--report", action="store_true", help="写同题版本清单")
    args = parser.parse_args()
    steps = [args.enrich, args.conferences, args.merge, args.rank, args.write, args.report]
    if not any(steps):
        args.enrich = args.conferences = args.merge = args.rank = True
        args.write = args.report = True
    papers = library.merge(load_seed())
    print(f"种子库 {len(papers)} 篇")
    if args.conferences:
        found = conference_papers(date(2024, 1, 1))
        papers = library.merge(papers, found)
        print(f"会议检索新增 {len(found)} 条，合并后 {len(papers)} 篇")
    if args.enrich:
        before = sum(paper.get("cited_by") is not None for paper in papers)
        try:
            added = library.enrich_citations(papers, attempts=3)
            print(f"Semantic Scholar 补 {added} 条，已有 {before} 条")
        except (urllib.error.URLError, OSError, ValueError) as error:
            print(f"Semantic Scholar 暂不可用，改用 Crossref（{type(error).__name__}）")
        added = fallback_citations(papers)
        print(f"Crossref 补 {added} 条")
    if args.merge:
        papers = library.consolidate(papers)
        print(f"合并后 {len(papers)} 篇")
    if args.rank:
        print(f"CCF 命中 {rank_papers(papers)} 篇")
    if args.write:
        write_seed(papers)
    if args.report:
        REPORT.write_text(duplicate_report(papers), encoding="utf-8")

if __name__ == "__main__":
    main()
