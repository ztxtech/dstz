"""展示集合证据的信任区间以及排列和图焦元的结构。"""

from math import cos, isclose, sin, tau
from textwrap import fill
from typing import TYPE_CHECKING

from dstz.core.atom import Element
from dstz.core.distribution import Evidence
from dstz.element.combination import focal_set
from dstz.element.graph import Graph
from dstz.evpiece.single import pignistic_probability_transformation
from dstz.math.func import bel, pl

if TYPE_CHECKING:
    import matplotlib.figure


def plot_focals(ev: Evidence, *, title: str = "Structured evidence") -> "matplotlib.figure.Figure":
    r"""按质量降序绘制小规模排列或有向图，空焦元表示冲突。

    图中已赋值的顶点在名称下方显示特征值。排列沿水平方向连接相邻项。图有 $n>2$ 个顶点时，按 `repr` 排序，
    从正上方顺时针排列，第 $i$ 个顶点的坐标为

    $$
    (x_i,y_i)=(\sin(2\pi i/n),\cos(2\pi i/n)),\quad 0\le i<n.
    $$

    Usage:
        检查排名方向和图中连线

        在仓库根目录运行 `python -m pip install -e '.[plot]'` 安装 Matplotlib。
        要看排名方向时用元组记录先后次序，要看一般连接关系时则另用一份图证据。
        例中唯一的正质量排列从 B 指向 A，所以图中只有一个子图。
        可将返回的图保存为图片，检查方向是否符合原始记录。

    Args:
        ev (Evidence): 全部取值为元组或全部取值为 Graph 的 Element 及其质量。
            每项质量在 $[0,1]$ 内，总和按 `math.isclose` 默认容差等于 1。
            只展示正质量焦元。
        title (str): 整图标题，默认为 Structured evidence。

    Returns:
        matplotlib.figure.Figure: 由调用者显示或保存的图，每个焦元占一个子图。

    Raises:
        ImportError: 未安装绘图依赖 dstz[plot]。
        TypeError: 输入类型错误或混用不同类型的焦元。
        ValueError: 质量越界或总和不为 1。

    References:
        `dstz/visualization.py @ v0.0.8` 的布局约定，使用 Matplotlib `Figure`
        和 `FancyArrowPatch`，图的边取自 `dstz.element.graph.Graph`。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.visualization import plot_focals
        >>> figure = plot_focals(Evidence({Element(('B', 'A')): 1.0}))
        >>> len(figure.axes)
        1
    """
    try:
        from matplotlib.figure import Figure
        from matplotlib.patches import FancyArrowPatch
    except ImportError as exc:
        raise ImportError('Install plotting support with pip install "dstz[plot]"') from exc

    if not isinstance(ev, Evidence):
        raise TypeError("Expected Evidence")
    if not all(isinstance(key, Element) for key in ev):
        raise TypeError("Expected Element keys")
    graphs = all(isinstance(key.value, Graph) for key in ev)
    if not graphs and not all(isinstance(key.value, tuple) for key in ev):
        raise TypeError("Expected only RPS tuples or only Graph values")
    if not all(0 <= mass <= 1 for mass in ev.values()) or not isclose(sum(ev.values()), 1):
        raise ValueError("Masses must be in [0, 1] and sum to 1")

    focals = sorted((key for key in ev if ev[key]), key=ev.__getitem__, reverse=True)
    columns = min(3, len(focals))
    rows = (len(focals) + columns - 1) // columns
    width = 3.2 if graphs else max(3.2, 0.85 * max(len(key.value) for key in focals))
    height = (2.7 if graphs else 1.45) * rows + 0.65
    ink, blue, teal, rust = "#172F47", "#3569A0", "#00786F", "#BA4826"
    figure = Figure(figsize=(width * columns, height), facecolor="white", layout="constrained")
    figure.suptitle(fill(title, int(width * columns * 5)), fontsize=17, color=ink,
                    weight="bold", parse_math=False)
    for panel, key in enumerate(focals, start=1):
        axis = figure.add_subplot(rows, columns, panel)
        axis.set_axis_off()
        axis.set(xlim=(-1.45, 1.45), ylim=(-1.45, 1.45))
        focal = key.value
        nodes = sorted(focal.vertices, key=repr) if graphs else focal
        count = len(nodes)
        axis.set_title(f"m = {ev[key]:.3g}", color=blue if count else rust, fontsize=12)
        if not count:
            axis.text(0, 0, "∅  Conflict", ha="center", va="center", color=rust)
            continue
        if graphs and count > 2:
            angles = [tau * index / count for index in range(count)]
            positions = [(sin(angle), cos(angle)) for angle in angles]
        else:
            positions = [((index - (count - 1) / 2) * 2.9 / count, 0) for index in range(count)]
        if graphs:
            indices = {node: index for index, node in enumerate(nodes)}
            edges = {(indices[source], indices[target]) for source, target in focal.edges}
        else:
            edges = {(index, index + 1) for index in range(count - 1)}
        for source, target in sorted(edges):
            # 反向边沿自身前进方向弯曲，分别落在连线两侧。
            radius = 0.26 if (target, source) in edges else 0
            axis.add_patch(FancyArrowPatch(
                positions[source], positions[target], connectionstyle=f"arc3,rad={radius}",
                arrowstyle="-|>", mutation_scale=13, shrinkA=15, shrinkB=15,
                color=teal, linewidth=1.5,
            ))
        labels = [str(node) for node in nodes]
        if len(set(labels)) < len(set(nodes)):
            labels = [repr(node) for node in nodes]
        if graphs and focal.features:
            for node, value in focal.features:
                index = indices[node]
                labels[index] = f"{labels[index]}\n{value}"
        for index, label in enumerate(labels):
            axis.text(*positions[index], label, ha="center", va="center", color=ink,
                      parse_math=False, bbox=dict(boxstyle="circle,pad=0.42", fc="white", ec=blue))
    return figure


def plot_evidence(ev: Evidence, *, title: str = "Evidence profile") -> "matplotlib.figure.Figure":
    r"""绘制 DST 焦元质量及单原子的信任度、似然度与赌徒概率。

    标量和同名的单元素焦元合并。上图仅列正质量焦元，下图覆盖输入中
    出现的全部原子。空集质量为正时保留原始区间，不计算 BetP。

    记 $m(A)$ 为合并后的焦元质量。原子 $x$ 对应的区间端点为

    $$
    \operatorname{Bel}(\{x\})=m(\{x\}).
    $$

    $$
    \operatorname{Pl}(\{x\})=\sum_{A\ni x}m(A).
    $$

    当 $m(\varnothing)=0$ 时，另标出各焦元将质量均分给成员后的概率。

    $$
    \operatorname{BetP}(x)=\sum_{A\ni x}\frac{m(A)}{|A|}.
    $$

    Usage:
        对照天气判断的区间与决策概率

        在仓库根目录运行 `python -m pip install -e '.[plot]'` 安装 Matplotlib。
        把确定下雨的质量和暂时无法区分晴雨的质量分开记录。
        示例生成上下两幅子图，下图的三个标签分别对应区间下界、上界和赌徒概率。
        换成含正空集质量的输入后只剩两个端点，解读时要先检查冲突。

    Args:
        ev (Evidence): 键为 `Element`，取值为集合或标量。每项质量在 $[0,1]$ 内，
            合并后总和按 `math.isclose` 默认容差等于 1。
        title (str): 整图标题，默认为英文 Evidence profile。

    Returns:
        matplotlib.figure.Figure: 可用 savefig 导出 SVG、PNG 或 PDF 的图，
            由调用者保存或显示。函数不修改输入、全局字体或绘图后端。

    Raises:
        ImportError: 未安装绘图依赖，可安装 dstz[plot]。
        TypeError: 输入并非 Evidence，或焦元为 RPS 排列等不支持的类型。
        ValueError: 质量越界或总和不为 1。

    References:
        Shafer（1976），《A Mathematical Theory of Evidence》。
        Smets 与 Kennes（1994），《The transferable belief model》。
        `dstz/visualization.py @ v0.0.8` 在有冲突时省略赌徒概率。

    Examples:
        >>> from dstz.core.atom import Element
        >>> from dstz.core.distribution import Evidence
        >>> from dstz.visualization import plot_evidence
        >>> ev = Evidence({Element('rain'): 0.6, Element({'dry', 'rain'}): 0.4})
        >>> fig = plot_evidence(ev, title='Forecast')
        >>> len(fig.axes)
        2
        >>> [line.get_label() for line in fig.axes[1].lines]
        ['Bel', 'Pl', 'BetP']
        >>> conflict = Evidence({Element(set()): 0.2, Element('rain'): 0.8})
        >>> [line.get_label() for line in plot_evidence(conflict).axes[1].lines]
        ['Bel', 'Pl']
    """
    try:
        from matplotlib.figure import Figure
    except ImportError as exc:
        raise ImportError(
            'Install plotting support with pip install "dstz[plot]"'
        ) from exc

    if not isinstance(ev, Evidence):
        raise TypeError("Expected Evidence")
    masses = Evidence()
    for key, weight in ev.items():
        if not isinstance(key, Element):
            raise TypeError("Expected Element keys")
        if not 0 <= weight <= 1:
            raise ValueError("Mass must be in [0, 1]")
        focal = Element(focal_set(key.value))
        masses[focal] = masses.get(focal, 0.0) + weight
    if not isclose(sum(masses.values()), 1.0):
        raise ValueError("Masses must sum to 1")

    conflict = masses.get(Element(set()), 0.0)
    order = {atom: (type(atom).__name__, repr(atom)) for key in masses for atom in key.value}
    atoms = sorted(order, key=order.__getitem__)
    names = {atom: repr(atom) if "," in str(atom) else str(atom) for atom in atoms}
    if len(set(names.values())) != len(atoms):
        names = {atom: repr(atom) for atom in atoms}
    focals = sorted(
        (key for key in masses if masses[key]),
        key=lambda key: (len(key), sorted(map(order.__getitem__, key.value))),
    )
    labels = [
        "{" + ", ".join(names[atom] for atom in sorted(key.value, key=order.__getitem__)) + "}"
        if key.value
        else "∅  Conflict"
        for key in focals
    ]
    groups = [
        [fill(label, 24) for label in labels],
        [fill(names[atom], 24) for atom in atoms],
    ]
    heights = [
        max(1, len(group))
        * (0.45 + 0.19 * max((label.count("\n") for label in group), default=0))
        for group in groups
    ]
    ink, muted, blue, teal, rust = "#172F47", "#486075", "#3569A0", "#00786F", "#BA4826"
    title = fill(title, 46)
    height = sum(heights) + 2.55 + title.count("\n") * 0.32
    fig = Figure(figsize=(9.6, height), facecolor="white")
    fig.suptitle(
        title,
        x=0.04,
        y=1 - 0.16 / height,
        ha="left",
        color=ink,
        fontsize=17,
        weight="bold",
        parse_math=False,
    )
    margin = max(
        len(line) for group in groups for label in group for line in label.split("\n")
    )
    grid = fig.add_gridspec(
        2,
        height_ratios=heights,
        left=0.08 + margin * 0.014,
        right=0.85,
        bottom=0.45 / height,
        top=(sum(heights) + 1.5) / height,
        hspace=2.1 / sum(heights),
    )
    mass, bounds = [fig.add_subplot(row) for row in grid]
    for ax, rows, heading in (
        (mass, groups[0], "Focal mass   m(A)"),
        (bounds, groups[1], "Singleton bounds"),
    ):
        ax.set_title(heading, loc="left", color=ink, weight="bold", fontsize=12, pad=13)
        ax.set_xlim(0, 1)
        ax.set_ylim(max(len(rows), 1) - 0.5, -0.5)
        ax.set_yticks(
            range(len(rows)), labels=rows, color=ink, fontsize=10, parse_math=False
        )
        ax.set_xticks(
            [0, 0.25, 0.5, 0.75, 1],
            labels=["0", "0.25", "0.50", "0.75", "1"],
            color=muted,
            fontsize=9,
        )
        ax.tick_params(length=0, pad=8)
        ax.set_axisbelow(True)
        ax.grid(axis="x", color="#DDE6ED", linewidth=0.8)
        ax.spines[:].set_visible(False)
    for index, focal in enumerate(focals):
        weight = masses[focal]
        color = blue if focal.value else rust
        mass.barh(index, weight, height=0.47, color=color)
        mass.text(1.04, index, f"{weight:.3g}", color=color, va="center", weight="bold")
    if not atoms:
        bounds.text(
            0.5, 0, "No atoms in the evidence", ha="center", va="center", color=muted
        )
        return fig

    positions = range(len(atoms))
    lows = [bel(Element({atom}), masses) for atom in atoms]
    highs = [pl(Element({atom}), masses) for atom in atoms]
    bounds.hlines(positions, lows, highs, color=teal, linewidth=3)
    probabilities = []
    if not conflict:
        positive = Evidence({key: masses[key] for key in focals})
        decision = pignistic_probability_transformation(positive)
        probabilities = [decision.get(Element(atom), 0.0) for atom in atoms]

    # 按图上 9 磅的间距错开相邻标记，保留横轴概率值。
    spacing = 9 / (72 * fig.get_figwidth() * bounds.get_position().width)
    offset = 9 / (72 * heights[1] / len(atoms))
    bel_rows, pl_rows = [], []
    for index, low in enumerate(lows):
        high = highs[index]
        if conflict:
            shift = offset / 2 if high - low < spacing else 0
            bel_rows.append(index - shift)
            pl_rows.append(index + shift)
        else:
            probability = probabilities[index]
            bel_rows.append(index - offset if probability - low < spacing else index)
            pl_rows.append(index + offset if high - probability < spacing else index)
    bounds.plot(lows, bel_rows, "o", color=teal, label="Bel")
    bounds.plot(highs, pl_rows, "o", color=teal, markerfacecolor="white", label="Pl")
    if not conflict:
        bounds.plot(
            probabilities,
            positions,
            "D",
            color=rust,
            markeredgecolor="white",
            label="BetP",
        )
    for line in bounds.lines:
        line.set_clip_on(False)
    for index, low in enumerate(lows):
        bounds.text(1.04, index, f"{low:.2f} – {highs[index]:.2f}", color=ink, va="center")
    bounds.legend(
        loc="lower right",
        bbox_to_anchor=(1, 1.0),
        ncol=3,
        frameon=False,
        fontsize=9,
        handlelength=1,
        columnspacing=1.2,
        borderaxespad=0.6,
    )
    return fig
