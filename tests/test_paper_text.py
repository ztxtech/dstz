"""论文原文选段测试。"""

import pytest

from scripts.paper_text import select_pages


def test_focus() -> None:
    """检查空白页计数、双栏公式及算法名匹配。

    Returns:
        None: 断言通过后结束。

    Examples:
        >>> test_focus()
    """
    text = "\f" + "See Eq.(6) for details. " * 200 + "m(C) = x     (6)   next column"
    text += "\f" + "background " * 500 + "Recursive Fusion algorithm\f"
    result = select_pages(text, "Recursive Fusion 公式（6）")
    assert list(result) == [2, 3]
    assert "m(C) = x" in result[2]
    assert "Recursive Fusion" in result[3]
    algorithms = ("Algorithm 1 " * 200 + "\f") * 6 + "Algorithm 2"
    assert select_pages(algorithms, "Algorithm 2")[7] == "Algorithm 2"


def test_default_budget() -> None:
    """检查无目标时的方法、算例和总字符预算。

    Returns:
        None: 断言通过后结束。

    Examples:
        >>> test_default_budget()
    """
    text = ("Introduction " * 500 + "\f") * 8
    result = select_pages(text + "Methods\fNumerical example", "")
    assert result[9] == "Methods"
    assert result[10] == "Numerical example"
    assert sum(map(len, result.values())) <= 9500


@pytest.mark.parametrize("text", ["", " \f\n\t", "1\f2\f...\ufffd"])
def test_unreadable(text: str) -> None:
    r"""检查无文字的论文会被拒绝。

    Args:
        text: 仅含空白、页码或乱码的文本。

    Returns:
        None: 断言通过后结束。

    Examples:
        >>> test_unreadable("\f")
    """
    with pytest.raises(ValueError):
        select_pages(text, "")
