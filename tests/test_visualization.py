"""检查证据图的数值、输入边界与文件导出。"""

from io import BytesIO

import pytest

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.graph import Graph
from dstz.visualization import plot_evidence, plot_focals

pytest.importorskip("matplotlib")


def test_graph_focals() -> None:
    """检查降序质量、孤立点、双向弧线和空图冲突。

    Returns:
        None: 断言成功时正常返回。

    Examples:
        >>> test_graph_focals()
    """
    graph = Graph("ABCD", [("A", "B"), ("B", "A"), ("B", "C")])
    evidence = Evidence({Element(Graph(())): 0.1, Element(graph): 0.55,
                         Element(Graph.from_order("AC")): 0.35})
    figure = plot_focals(evidence)
    figure.savefig(BytesIO(), format="png")
    main, chain, empty = figure.axes
    assert [axis.get_title() for axis in figure.axes] == ["m = 0.55", "m = 0.35", "m = 0.1"]
    assert [label.get_text() for label in main.texts] == list("ABCD")
    assert len(main.patches) == 3
    forward, backward, onward = [arrow.get_path().vertices for arrow in main.patches]
    assert forward[0, 0] < forward[2, 0] and backward[0, 0] > backward[2, 0]
    assert forward[1, 1] != pytest.approx(backward[1, 1])
    assert onward[0, 1] > onward[2, 1]
    assert len(chain.patches) == 1
    assert "Conflict" in empty.texts[0].get_text()


def test_ordered_focals() -> None:
    """检查排列顺序、链方向、单点和空排列冲突。

    Returns:
        None: 断言成功时正常返回。

    Examples:
        >>> test_ordered_focals()
    """
    evidence = Evidence({Element(tuple("CAB")): 0.6, Element(("C",)): 0.3, Element(()): 0.1})
    chain, single, empty = plot_focals(evidence, title="Orders").axes
    assert [label.get_text() for label in chain.texts] == list("CAB")
    assert len(chain.patches) == 2
    for arrow in chain.patches:
        vertices = arrow.get_path().vertices
        assert vertices[0, 0] < vertices[2, 0]
    assert single.texts[0].get_text() == "C" and not single.patches
    assert "Conflict" in empty.texts[0].get_text()


def test_invalid_focals() -> None:
    """拒绝混合焦元、集合和不合法的质量。

    Returns:
        None: 断言成功时正常返回。

    Examples:
        >>> test_invalid_focals()
    """
    with pytest.raises(TypeError, match="RPS"):
        plot_focals(Evidence({Element(Graph("A")): 0.5, Element(("A",)): 0.5}))
    with pytest.raises(TypeError):
        plot_focals(Evidence({Element({"A"}): 1.0}))
    for mass in [0.9, -0.1, float("nan")]:
        with pytest.raises(ValueError):
            plot_focals(Evidence({Element(()): mass}))


def test_evidence_figure() -> None:
    """检查混合标量、焦元合并、区间、决策点与三种导出格式。

    Returns:
        None: 断言成功时正常返回。

    Examples:
        >>> test_evidence_figure()
    """
    ev = Evidence(
        {
            Element("rain"): 0.3,
            Element({"rain"}): 0.12,
            Element(0): 0.18,
            Element({"rain", 0}): 0.4,
        }
    )
    fig = plot_evidence(ev, title="Forecast")
    mass, bounds = fig.axes
    assert [bar.get_width() for bar in mass.patches] == pytest.approx([0.18, 0.42, 0.4])
    assert [tick.get_text() for tick in bounds.get_yticklabels()] == ["0", "rain"]
    assert all(line.get_ydata().tolist() == [0, 1] for line in bounds.lines)
    assert [line.get_xdata().tolist() for line in bounds.lines] == [
        pytest.approx([0.18, 0.42]),
        pytest.approx([0.58, 0.82]),
        pytest.approx([0.38, 0.62]),
    ]
    for fmt, header in [("svg", b"<?xml"), ("png", b"\x89PNG"), ("pdf", b"%PDF")]:
        buffer = BytesIO()
        fig.savefig(buffer, format=fmt)
        assert buffer.getvalue().startswith(header)


@pytest.mark.parametrize("conflict", [0.2, 1.0])
def test_conflict(conflict) -> None:
    """检查部分冲突和完全冲突下的空集标识与决策点缺省。

    Args:
        conflict (float): 空集质量，取 0.2 或 1.0。

    Returns:
        None: 断言成功时正常返回。

    Examples:
        >>> test_conflict(0.2)
    """
    ev = Evidence({Element(set()): conflict})
    if conflict < 1:
        ev[Element("a" * 90)] = 1.0 - conflict
    fig = plot_evidence(ev)
    mass, bounds = fig.axes
    assert "Conflict" in mass.get_yticklabels()[0].get_text()
    assert "BetP" not in bounds.get_legend_handles_labels()[1]
    if conflict < 1:
        assert len(bounds.lines) == 2
        assert bounds.lines[0].get_xdata()[0] == pytest.approx(0.8)
        assert bounds.lines[0].get_ydata()[0] != bounds.lines[1].get_ydata()[0]
        assert "\n" in bounds.get_yticklabels()[0].get_text()


def test_comma_and_close_markers() -> None:
    """检查含逗号的标量与集合可区分，重合及极近的标记可分辨。

    Returns:
        None: 断言成功时正常返回。

    Examples:
        >>> test_comma_and_close_markers()
    """
    evidence = Evidence({Element("a, b"): 0.3, Element({"a", "b"}): 0.7})
    mass, bounds = plot_evidence(evidence).axes
    assert [tick.get_text() for tick in mass.get_yticklabels()] == ["{'a, b'}", "{a, b}"]
    assert "'a, b'" in [tick.get_text() for tick in bounds.get_yticklabels()]
    for width in (0.0, 0.001):
        evidence = Evidence({Element("a"): 1.0 - width})
        if width:
            evidence[Element({"a", "b"})] = width
        bounds = plot_evidence(evidence).axes[1]
        assert [line.get_xdata()[0] for line in bounds.lines] == pytest.approx(
            [1 - width, 1, 1 - width / 2]
        )
        assert len({line.get_ydata()[0] for line in bounds.lines}) == 3


def test_invalid_evidence() -> None:
    """拒绝有序焦元和非概率质量。

    Returns:
        None: 断言成功时正常返回。

    Examples:
        >>> test_invalid_evidence()
    """
    with pytest.raises(TypeError, match="RPS"):
        plot_evidence(Evidence({Element(("rain", "dry")): 1.0}))
    for mass in [0.9, -0.1, float("nan")]:
        with pytest.raises(ValueError):
            plot_evidence(Evidence({Element("rain"): mass}))
