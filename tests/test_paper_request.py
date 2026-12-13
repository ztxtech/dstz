"""离线验证论文请求解析。"""

import pytest

from scripts.paper_request import parse_request

_DOI = "10.1234/example"
_FORM = f"### 论文标题\n10.9999/other\n### DOI\n{_DOI}\n### 目标公式或算法\n"


@pytest.mark.parametrize(("body", "expected"), [
    ("参考：（HTTPS://DOI.ORG/10.48550/arXiv.2402.13058）。", "10.48550/arxiv.2402.13058"),
    ("(10.48550/arXiv.hep-th/9901001v2)", "10.48550/arxiv.hep-th/9901001v2"),
    ("(10.1234/a(b)).", "10.1234/a(b)"),
    ("DOI:10.1234/Example", _DOI),
    ("10.1234/EXAMPLE，doi.org/10.1234/example", _DOI),
    ("[附件](https://example.org/files/10.1234/example.pdf)", ""),
    ("https://example.org/doi.org/10.1234/example", ""),
    ("10.1234/example+suffix", ""), ("10.1234/example?query", ""),
    ("10.1234/" + "a" * 505, ""), ("普通问题", ""),
])
def test_plain_issue(body: str, expected: str) -> None:
    """识别完整独立的 DOI。

    Args:
        body: 普通正文。
        expected: 预期 DOI 或空字符串。

    Returns:
        None: 检查解析结果。

    Examples:
        >>> test_plain_issue("普通问题", "")
    """
    assert parse_request({"action": "opened", "issue": {"body": body}}) == (expected, "")


def test_fields() -> None:
    """检查字段隔离和单行长度限制。

    Returns:
        None: 核对标题、正文和手动触发。

    Examples:
        >>> test_fields()
    """
    issue = {"title": "[Paper] 10.9876/title", "body": _FORM + "_No response_"}
    event = {"action": "opened", "issue": issue}
    assert parse_request(event) == (_DOI, "")
    issue["body"] = (_FORM + "公式\n10.9999/other").replace("\n", "\r\n")
    assert parse_request(event) == (_DOI, "公式 10.9999/other")
    issue["body"] = None
    assert parse_request(event) == ("10.9876/title", "")
    inputs = {"doi": _DOI.upper(), "focus": "式\n" + "甲" * 200}
    assert parse_request({"inputs": inputs}) == (_DOI, "式 " + "甲" * 158)
    report = {"title": "参考文献链接失效", "body": f"<!-- dstz-page-report -->\n{_DOI}"}
    assert parse_request({"action": "opened", "issue": report}) == ("", "")
    edit = {"action": "edited", "issue": report, "changes": {"body": {"from": ""}}}
    assert parse_request(edit) == ("", "")
    edit["changes"]["body"]["from"] = report["body"]
    report["body"] = _DOI
    assert parse_request(edit) == (_DOI, "")


def test_edits() -> None:
    """仅重新处理请求内容的变化。

    Returns:
        None: 检查编辑前后的实际差异。

    Examples:
        >>> test_edits()
    """
    changes = {"title": {"from": "旧标题"}}
    event = {"action": "edited", "issue": {"body": _FORM + "算法"}, "changes": changes}
    assert parse_request(event) == ("", "")
    changes["body"] = {"from": _FORM}
    assert parse_request(event) == (_DOI, "算法")
    changes["body"] = {"from": "### DOI\n错误"}
    assert parse_request(event) == (_DOI, "算法")


@pytest.mark.parametrize("event", [
    {"inputs": {"doi": "10.1234/../x"}}, {"inputs": {"doi": "10.48550/arxiv.2402.13"}},
    {"action": "opened", "issue": {"body": "### 论文标题\n10.1234/a"}},
    {"action": "opened", "issue": {"body": "### DOI\n_No response_"}},
    {"action": "opened", "issue": {"title": _DOI, "body": "10.1234/other"}},
])
def test_invalid(event: dict) -> None:
    """错误信息不能回显输入。

    Args:
        event: 无效请求。

    Returns:
        None: 核对固定错误信息。

    Examples:
        >>> test_invalid({"inputs": {}})
    """
    with pytest.raises(ValueError, match="^请填写一个完整且唯一的 DOI。$"):
        parse_request(event)
