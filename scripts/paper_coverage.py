"""用论文原文标注反查题录、实现和动手学练习。"""

from __future__ import annotations

import argparse
import doctest
import json
import re
from collections import Counter
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import unquote

from scripts import build_gallery as gallery
from scripts import paper_library as library

COURSE = gallery.ROOT / "docs/guides/tutorial"
LOCAL = gallery.ROOT / ".agents/local"


def check_links(item: dict, pages: dict[str, str]) -> None:
    """核对方法的公开函数和精确到小节的练习入口。

    Args:
        item: 单个方法标注，可选 api、tutorial 或 exercise。
        pages: 按文件名保存的教程原文。

    Returns:
        None: 缺少关联由报告列出，已填写的入口必须可用。

    Raises:
        ValueError: 函数不存在、章节缺少示例或重复声明教学范围。

    Examples:
        >>> check_links({'id': 'sample'}, {})
    """
    if "api" in item:
        api = item["api"]
        if not re.fullmatch(r"dstz(?:\.[a-zA-Z_]\w*){2,}", api):
            raise ValueError(f"无效的函数名：{api}")
        try:
            gallery.source_excerpt(api)
        except FileNotFoundError as error:
            raise ValueError(f"找不到函数：{api}") from error
    if "exercise" in item and "tutorial" in item:
        raise ValueError(f"请注明练习是否只讲特例：{item['id']}")
    for field in ("tutorial", "exercise"):
        if field not in item:
            continue
        target = item[field]
        page, _, anchor = target.partition("#")
        text = pages.get(page, "")
        headings = list(re.finditer(rf"^##+ .*\{{#{re.escape(anchor)}\}}$", text, re.MULTILINE))
        if not anchor or len(headings) != 1:
            raise ValueError(f"找不到唯一的练习小节：{target}")
        section = re.split(r"^##+ ", text[headings[0].end() :], maxsplit=1, flags=re.MULTILINE)[0]
        examples = doctest.DocTestParser().get_examples(section)
        if not examples:
            raise ValueError(f"小节缺少可运行示例：{target}")
        if field == "tutorial" and "api" in item:
            name = item["api"].rsplit(".", 1)[1]
            if not any(re.search(rf"\b{re.escape(name)}\s*\(", example.source) for example in examples):
                raise ValueError(f"小节缺少 {name} 调用：{target}")


def coverage(papers: list[dict], annotations: list[dict], pages: dict[str, str]) -> dict:
    """比较题录、原文标注、教程引用和方法入口。

    Args:
        papers: 由项目站 index_papers 生成的去重题录与标签依据。
        annotations: 按方法列出的原文位置和可选入口。
        pages: 教程 Markdown 文件名与内容。

    Returns:
        dict: 标注统计、待复核版本、待补题录、逐方法关联和阅读队列。

    Examples:
        >>> coverage([], [], {})['counts']['papers']
        0
    """
    known = {}
    for paper in papers:
        for identifier in (paper["doi"], paper["arxiv"]):
            if identifier:
                known[identifier.lower()] = paper
        # 合并后的其他版本编号仍应能定位到同一篇论文，教程里可能引用书章或旧版编号。
        for version in paper.get("versions", []):
            entry = {**paper, "version": version.get("version", paper["version"])}
            for identifier in (version.get("doi", ""), version.get("arxiv", "")):
                if identifier:
                    known[identifier.lower()] = entry
    stale = []
    references = {}
    link = re.compile(r"\]\(https://(?:doi\.org/|arxiv\.org/abs/)((?:[^\s()#?]|\([^()\s]*\))+)")
    for page, text in sorted(pages.items()):
        for url in sorted(set(link.findall(text))):
            source = unquote(url).lower().removeprefix("10.48550/arxiv.")
            match = re.fullmatch(rf"({library.ARXIV})v(\d+)", source, re.IGNORECASE)
            identifier = match[1] if match else source
            if match and identifier in known and int(match[2]) != known[identifier]["version"]:
                stale.append({"page": page, "source": source, "version": known[identifier]["version"]})
                continue
            references.setdefault(identifier, set()).add(page)
    missing = {key: sorted(files) for key, files in references.items() if key not in known}
    methods = []
    per_paper = {}
    for item in annotations:
        check_links(item, pages)
        current = []
        for source, _ in item["sources"]:
            match = re.fullmatch(rf"({library.ARXIV})v(\d+)", source)
            key = match[1].lower() if match else source.lower()
            paper = known.get(key)
            if not paper:
                missing.setdefault(key, []).append(item["id"])
            elif match and int(match[2]) != paper["version"]:
                stale.append({"method": item["id"], "source": source, "version": paper["version"]})
            else:
                current.append(paper["citation"])
                per_paper.setdefault(paper["citation"], []).append(item["id"])
        if current:
            methods.append({**item, "citations": current})
    queue = []
    for paper in papers:
        if paper["citation"] in per_paper:
            continue
        cited = sorted(
            references.get(paper["doi"].lower(), set()) | references.get(paper["arxiv"].lower(), set())
        )
        queue.append(
            {
                "citation": paper["citation"],
                "version": paper["version"],
                "title": paper["title"],
                "url": paper["url"],
                "branches": paper["labels"],
                "repository": paper.get("repository"),
                "cited_in": cited,
            }
        )
    queue.sort(key=lambda row: (bool(row["branches"]), not row["cited_in"]))
    branches = Counter(method["branch"] for method in methods)
    candidates = Counter(branch for paper in papers for branch in paper["labels"])
    return {
        "counts": {
            "papers": len(papers),
            "annotated": len(per_paper),
            "unannotated": len(queue),
            "methods": len(methods),
            "with_abstract_terms": sum(bool(p.get("abstract_terms")) for p in papers),
            "with_repository": sum(bool(p.get("repository")) for p in papers),
            "branches": dict(branches),
        },
        "branches_without_annotations": {key: n for key, n in candidates.items() if not branches[key]},
        "missing_papers": missing,
        "untagged": [p["citation"] for p in papers if not p.get("tags")],
        "changed_versions": stale,
        "without_api": [m["id"] for m in methods if "api" not in m],
        "without_lesson": [m["id"] for m in methods if not {"tutorial", "exercise"}.intersection(m)],
        "partial_lessons": [m["id"] for m in methods if "exercise" in m],
        "methods": methods,
        "by_paper": per_paper,
        "reading_queue": queue,
    }


def main() -> None:
    """离线生成本地核对结果，支持合并已发布的论文快照。

    **Args:** 命令行 `--site` 指向含 papers.json 的目录，默认使用仓库 site。
        `--resume-pages` 改用已发布的快照，默认关闭。

    Returns:
        None: 原子替换本地报告，保留原始标注。

    Examples:
        ```python
        from scripts.paper_coverage import main
        main()
        ```
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, default=gallery.ROOT / "site")
    parser.add_argument("--resume-pages", action="store_true")
    args = parser.parse_args()
    records, _ = gallery.collect(args.site, False, args.resume_pages)
    annotations = gallery.load_paper_methods()
    papers, _, _ = gallery.index_papers(gallery.load_methods(), records, annotations)
    pages = {page.name: page.read_text(encoding="utf-8") for page in COURSE.glob("*.md")}
    result = coverage(papers, annotations, pages)
    LOCAL.mkdir(parents=True, exist_ok=True)
    target = LOCAL / "paper-coverage.json"
    temporary = None
    try:
        with NamedTemporaryFile(dir=LOCAL, delete=False, mode="w", encoding="utf-8") as stream:
            temporary = Path(stream.name)
            json.dump(result, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        temporary.replace(target)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    print(target)


if __name__ == "__main__":
    main()
