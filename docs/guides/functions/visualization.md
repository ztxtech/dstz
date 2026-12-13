# 绘制证据分布

[`dstz.visualization` 的 API](../../api/visualization.md)

## 检查排名方向和图中连线 {#usage-dstz.visualization.plot_focals}

[`plot_focals` · 查看原理和参数](../../api/visualization.md#dstz.visualization.plot_focals)

在仓库根目录运行 `python -m pip install -e '.[plot]'` 安装 Matplotlib。
要看排名方向时用元组记录先后次序，要看一般连接关系时则另用一份图证据。
例中唯一的正质量排列从 B 指向 A，所以图中只有一个子图。
可将返回的图保存为图片，检查方向是否符合原始记录。

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.visualization import plot_focals
>>> figure = plot_focals(Evidence({Element(('B', 'A')): 1.0}))
>>> len(figure.axes)
1

```

## 对照天气判断的区间与决策概率 {#usage-dstz.visualization.plot_evidence}

[`plot_evidence` · 查看原理和参数](../../api/visualization.md#dstz.visualization.plot_evidence)

在仓库根目录运行 `python -m pip install -e '.[plot]'` 安装 Matplotlib。
把确定下雨的质量和暂时无法区分晴雨的质量分开记录。
示例生成上下两幅子图，下图的三个标签分别对应区间下界、上界和赌徒概率。
换成含正空集质量的输入后只剩两个端点，解读时要先检查冲突。

```pycon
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

```
