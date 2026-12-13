"""从 GitHub 事件提取论文请求。"""

import re

_ERROR = "请填写一个完整且唯一的 DOI。"
_FIELD = re.compile(r"^###[ \t]+(.+?)[ \t]*\r?$", re.MULTILINE)
_TOKEN = re.compile(
    r"(?<![^\s（【「《(\[<：，。；、\x22\x27\x60,])"
    r"(?:doi:)?(?:(?:https?://)?doi\.org/)?(10\.[0-9]{4,9}/[^\s，。；、！？）】」》\]>\x22\x27\x60,]+)",
    re.IGNORECASE | re.ASCII,
)
_ARXIV = re.compile(
    r"10\.48550/arxiv\.(?:[0-9]{4}\.[0-9]{4,5}|[a-z][a-z-]*/[0-9]{7})(?:v[1-9][0-9]*)?"
)


def _request(title: str, body: str, required: bool = False, focus: str = "") -> tuple[str, str]:
    """跳过带页面反馈标记的 Issue，提取复现表单或普通文本中的唯一 DOI。

    Args:
        title: Issue 标题。
        body: Issue 正文或手动输入的 DOI。
        required: True 表示手动输入，默认 False 按 Issue 处理。
        focus: 手动指定的目标，默认为空。

    Returns:
        tuple[str, str]: 小写 DOI 和单行目标，无请求时两者均为空。

    Raises:
        ValueError: DOI 缺失、格式错误或有多个不同的 DOI。

    Examples:
        >>> _request("", "（10.1234/Test）") == ("10.1234/test", "")
        True
    """
    if not required:
        if "<!-- dstz-page-report -->" in body:
            return "", ""
        parts = _FIELD.split(body)
        names = parts[1::2]
        if {"论文标题", "DOI", "目标公式或算法"}.intersection(names):
            if names.count("DOI") != 1 or names.count("目标公式或算法") > 1:
                raise ValueError(_ERROR)
            fields = {parts[i]: parts[i + 1] for i in range(1, len(parts), 2)}
            body = fields["DOI"]
            focus = fields.get("目标公式或算法", "")
            required = True
        else:
            body = f"{title}\n{body}"

    dois = set()
    for match in _TOKEN.finditer(body):
        doi = match[1].lower().rstrip(".;")
        closing = doi.count(")") - doi.count("(")
        if closing > 0 and doi.endswith(")" * closing):
            doi = doi[:-closing]
        if (len(doi) > 512 or not re.fullmatch(r"10\.[0-9]{4,9}/[-._;()/:a-z0-9]+", doi)
                or ".." in doi.split("/") or doi.count("(") != doi.count(")")
                or (doi.startswith("10.48550/arxiv.") and not _ARXIV.fullmatch(doi))):
            if required:
                raise ValueError(_ERROR)
            continue
        dois.add(doi)
    if not dois and not required:
        return "", ""
    if len(dois) != 1:
        raise ValueError(_ERROR)
    focus = " ".join(focus.split())[:160]
    return dois.pop(), "" if focus == "_No response_" else focus


def parse_request(event: dict) -> tuple[str, str]:
    """解析新建、编辑 Issue 或手动触发的事件。

    Args:
        event: GitHub 事件载荷。

    Returns:
        tuple[str, str]: 小写 DOI 和目标，忽略无关事件时返回两个空字符串。

    Raises:
        ValueError: 请求缺少有效 DOI 或包含多个不同 DOI。

    Examples:
        >>> parse_request({"inputs": {"doi": "10.1234/ABC"}}) == ("10.1234/abc", "")
        True
    """
    if "inputs" in event:
        inputs = event["inputs"]
        return _request("", inputs.get("doi") or "", True, inputs.get("focus") or "")
    if event.get("action") not in ("opened", "edited"):
        return "", ""
    issue = event["issue"]
    title = issue.get("title") or ""
    body = issue.get("body") or ""
    changes = event.get("changes", {})
    if event["action"] == "edited":
        if not {"title", "body"}.intersection(changes):
            return "", ""
        try:
            previous = _request(changes.get("title", {}).get("from", title) or "",
                                changes.get("body", {}).get("from", body) or "")
        except ValueError:
            previous = None
        current = _request(title, body)
        return ("", "") if current == previous else current
    return _request(title, body)
