"""论文原文选段测试。"""

import pytest

from scripts.paper_text import fraction_hints, locate_equation, select_pages


def test_equation_location() -> None:
    """区分正文引用、双栏公式和有歧义的页码。

    Returns:
        None: 只有明确的独立编号才会绑定到原文页码。

    Examples:
        >>> test_equation_location()
    """
    pages = {1: "See Eq. (1) for details.", 3: "bk =      and u = ,       (1)   Right column"}
    for focus in ("公式（1）", "Eq. (1)", "Equation 1", "式 (1)", "式1的值",
                  "Equation (1) with [2,0] and [0,0]", "式 (1) 输入为 0.5",
                  "式（1）输入为 -0.5", "式（1） -0.5 代入求值", "式（1）的不确定性 u，比较 [2, 0] 与 [0, 0]"):
        assert locate_equation(pages, focus) == (3, "(1)")
    assert locate_equation(pages, "uncertainty mass") is None
    for focus in ("式 (1) 至 (3)", "公式1到3", "公式1、2", "Equation 1 and 2", "公式1～3",
                  "公式1至第3式", "[式2] 式1", "式 (1) 和 (3)", "Eq. (1)–(3)",
                  "公式（1）以及（2）", "公式1-3", "公式1- 3", "公式1 -3（共三式）",
                  "式（1） - 3", "式（1） -（3）", "式1.1-1.5"):
        assert locate_equation(pages, focus) is None
    assert locate_equation({**pages, 5: "x = y    (1.2)"}, "公式（1.2）") == (5, "(1.2)")
    assert locate_equation({**pages, 8: "other = x     (1)"}, "式(1)") is None
    with pytest.raises(ValueError, match="未定位"):
        locate_equation(pages, "Equation (2)")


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


def test_aligned_fractions() -> None:
    r"""只提取上下对齐、等号后留白的分式，避免把正文或复杂算式拼成错误比值。

    Returns:
        None: 核对两个并排分式、单个分式、错位与歧义。

    Examples:
        >>> test_aligned_fractions()
    """
    page = "    a        z\nx =   and y =    (12)\n    b        t"
    assert fraction_hints(page, "(12)") == ["x = a / b", "y = z / t"]
    assert fraction_hints("     N\nu =        (5)\n     D", "(5)") == ["u = N / D"]
    assert fraction_hints(page, "(1)") == []
    for invalid in (
        page.replace("b", " b"), page.replace("a  ", "a+c"), page.replace("x = ", "x =1"),
        page + "\nSee (12)", "x =    (12)", "    a\nx =   (12)\n    denominator",
    ):
        assert fraction_hints(invalid, "(12)") == []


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
