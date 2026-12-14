"""抓取并查询 CCF 推荐目录，给论文题录补上会议或期刊等级。

目录来源为中国计算机学会每年发布的推荐国际学术会议和期刊目录。网站只保存
解析后的简表，构建站点时不联网。
"""

from __future__ import annotations

import html
import re
import unicodedata
import urllib.request
from pathlib import Path

import yaml

from scripts.paper_library import normalized

ROOT = Path(__file__).resolve().parents[1]
VENUES = ROOT / "data/venues.yml"
CATALOG = "https://ccf.atom.im/"
RANKS = frozenset({"A", "B", "C"})
KINDS = ("会议", "期刊")

# 来源题名与目录简称的常见写法。只补无法由全称直接匹配的别名。
ALIASES = {
    "NeurIPS": ("Advances in Neural Information Processing Systems", "NIPS",
                "Conference on Neural Information Processing Systems"),
    "CVPR": ("IEEE/CVF Conference on Computer Vision and Pattern Recognition",
             "IEEE Conference on Computer Vision and Pattern Recognition"),
    "ICCV": ("IEEE/CVF International Conference on Computer Vision",
             "IEEE International Conference on Computer Vision"),
    "AAAI": ("Proceedings of the AAAI Conference on Artificial Intelligence",),
    "IJCAI": ("Proceedings of the International Joint Conference on Artificial Intelligence",),
    "ICML": ("Proceedings of the International Conference on Machine Learning",),
    "ICLR": ("International Conference on Learning Representations",),
    "ACL": ("Proceedings of the Annual Meeting of the Association for Computational Linguistics",),
    "SIGKDD": ("ACM SIGKDD Conference on Knowledge Discovery and Data Mining", "KDD"),
    "SIGIR": ("International ACM SIGIR Conference on Research and Development in Information Retrieval",),
    "WWW": ("The Web Conference", "International World Wide Web Conference"),
    "MM": ("ACM International Conference on Multimedia",),
    "ICDM": ("IEEE International Conference on Data Mining",),
    "CIKM": ("ACM International Conference on Information and Knowledge Management",),
    "ICASSP": ("IEEE International Conference on Acoustics, Speech and Signal Processing",),
    "ECCV": ("European Conference on Computer Vision",),
    "NAACL": ("North American Chapter of the Association for Computational Linguistics",),
    "EMNLP": ("Conference on Empirical Methods in Natural Language Processing",),
    "UAI": ("Conference on Uncertainty in Artificial Intelligence",),
    "AAMAS": ("International Joint Conference on Autonomous Agents and Multiagent Systems",),
    "ICRA": ("IEEE International Conference on Robotics and Automation",),
    "IROS": ("IEEE/RSJ International Conference on Intelligent Robots and Systems",),
}

def _rows(page: str) -> list[list[str]]:
    """从目录网页中按表格行读出单元格文本。

    Args:
        page: CCF 目录页的 HTML 文本。

    Returns:
        list[list[str]]: 每个六列表格行，去掉标签并反转义字符。

    Examples:
        ```python
        rows = _rows(urllib.request.urlopen(CATALOG).read().decode())
        ```
    """
    rows = []
    for table in re.findall(r"<table.*?</table>", page, re.S):
        for row in re.findall(r"<tr.*?</tr>", table, re.S):
            cells = [html.unescape(re.sub(r"<[^>]+>", "", cell)).strip()
                     for cell in re.findall(r"<t[dh].*?</t[dh]>", row, re.S)]
            if len(cells) == 6 and cells[0].isdigit():
                rows.append(cells)
    return rows

def parse_catalog(page: str) -> list[dict]:
    """把目录网页解析为按简称索引的会议和期刊记录。

    Args:
        page: CCF 目录页的 HTML 文本。

    Returns:
        list[dict]: 含 `short`、`name`、`ccf`、`type` 和 `field` 的记录。

    Raises:
        ValueError: 页面结构变化或等级、类型不在允许范围内。

    Examples:
        >>> rows = parse_catalog("<table></table>")
        >>> rows
        []
    """
    venues = []
    for serial, short, name, rank, kind, field in _rows(page):
        if rank not in RANKS or kind not in KINDS:
            raise ValueError(f"目录条目无效：{serial} {short} {rank} {kind}")
        venues.append({"short": short, "name": name, "ccf": rank, "type": kind, "field": field})
    if len(venues) < 600:
        raise ValueError("目录页未返回完整的会议和期刊表")
    return venues

def fetch_catalog() -> list[dict]:
    """下载当前 CCF 目录并返回解析结果。

    Returns:
        list[dict]: 与 `parse_catalog` 相同的记录。

    Raises:
        OSError: 网络请求失败。

    Examples:
        ```python
        venues = fetch_catalog()
        ```
    """
    request = urllib.request.Request(CATALOG, headers={"User-Agent": "dstz-paper-library/1.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return parse_catalog(response.read().decode("utf-8"))

def write_venues(venues: list[dict], path: Path = VENUES) -> None:
    """写入带来源说明的简表，保留简称、全称和等级。

    Args:
        venues: `fetch_catalog` 返回的记录。
        path: 输出文件，默认 `data/venues.yml`。

    Returns:
        None: 文件按稳定顺序重写。

    Examples:
        ```python
        write_venues(fetch_catalog())
        ```
    """
    for venue in venues:
        aliases = ALIASES.get(venue["short"], ())
        if aliases:
            venue["aliases"] = list(aliases)
    venues = sorted(venues, key=lambda item: (item["type"], item["field"], item["short"]))
    text = ("# 中国计算机学会推荐国际学术会议和期刊目录（2026 年 3 月，第七版）。\n"
            "# 来源：https://ccf.atom.im/  用 `python -m scripts.paper_venues --update` 更新。\n"
            + yaml.safe_dump(venues, allow_unicode=True, sort_keys=False, width=200))
    path.write_text(text, encoding="utf-8")

def load_venues(path: Path = VENUES) -> list[dict]:
    """读取仓库内的等级简表。

    Args:
        path: 简表位置，默认 `data/venues.yml`。

    Returns:
        list[dict]: 会议与期刊记录。

    Examples:
        >>> load_venues()[0]["ccf"] in {"A", "B", "C"}
        True
    """
    return yaml.safe_load(path.read_text(encoding="utf-8"))

def venue_index(venues: list[dict]) -> dict[str, dict]:
    """建立规范化全称与简称的查表，冲突时保留先出现的条目。

    Args:
        venues: `load_venues` 返回的记录。

    Returns:
        dict[str, dict]: 从规范化名称到等级记录的映射，附带 `tokens` 字段时
            以空格分隔的词序列，用于匹配题录里夹在会议录名称中的简称。

    Examples:
        >>> index = venue_index(load_venues())
        >>> index["aaai"]["ccf"]
        'A'
    """
    index = {}
    for venue in venues:
        names = [venue["name"], venue["short"], *venue.get("aliases", ())]
        for name in names:
            index.setdefault(normalized(name), venue)
    return index

def _words(text: str) -> str:
    """把名称拆成带边界的英文词序列，避免简称命中其他单词内部。

    Args:
        text: 期刊名、会议名或会议录名称。

    Returns:
        str: 两侧带空格的纯小写词序列。

    Examples:
        >>> _words("ACM SIGKDD (KDD)")
        ' acm sigkdd kdd '
    """
    text = unicodedata.normalize("NFKD", text.casefold().replace("œ", "oe"))
    ascii_text = "".join(char if char.isascii() else " " for char in text)
    return " " + " ".join(re.findall(r"[a-z0-9]+", ascii_text)) + " "

def venue_rank(venue: str, index: dict[str, dict] | None = None) -> dict | None:
    """按全称或简称查出题录所属的 CCF 会议或期刊。

    Args:
        venue: 题录中的期刊名、会议名或会议录名称。
        index: `venue_index` 的结果。默认 `None` 表示读取 `data/venues.yml`。

    Returns:
        dict | None: 命中时返回 `short`、`ccf`、`type` 和 `field`，否则返回 `None`。

    Examples:
        >>> venue_rank("Proceedings of the AAAI Conference on Artificial Intelligence")["ccf"]
        'A'
    """
    if not venue:
        return None
    index = index if index is not None else venue_index(load_venues())
    key = normalized(venue)
    if key in index:
        return index[key]
    # 会议录常在名称前后加 "Proceedings of" 或年份，用全称包含关系兜底。
    # 期刊名只做精确和别名匹配：像 "Computational Intelligence" 这样的短语
    # 会出现在其他刊名中，包含关系会误判等级。
    hits = [(name, item) for name, item in index.items()
            if item["type"] == "会议" and len(name) >= 8 and name in key]
    if not hits:
        words = _words(venue)
        seen = set()
        for item in index.values():
            short = _words(item["short"])
            if id(item) not in seen and len(item["short"]) >= 3 and short in words:
                seen.add(id(item))
                hits.append((short, item))
    if not hits:
        return None
    return max(hits, key=lambda pair: len(pair[0]))[1]

def main() -> None:
    """从命令行更新目录简表并报告条目数。

    Returns:
        None: 只在标准输出打印会议、期刊数量。

    Examples:
        ```bash
        python -m scripts.paper_venues --update
        ```
    """
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--update", action="store_true", help="重新下载并写入 data/venues.yml")
    args = parser.parse_args()
    if args.update:
        venues = fetch_catalog()
        write_venues(venues)
    else:
        venues = load_venues()
    print(f"{sum(v['type'] == '会议' for v in venues)} 个会议，"
          f"{sum(v['type'] == '期刊' for v in venues)} 个期刊")

if __name__ == "__main__":
    main()
