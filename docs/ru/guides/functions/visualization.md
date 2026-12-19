# Построение графиков распределений свидетельств

[`dstz.visualization` API](../../api/visualization.md)

## Проверить направление ранжирования и связи на графе {#usage-dstz.visualization.plot_focals}

[`plot_focals` · Принцип и параметры](../../api/visualization.md#dstz.visualization.plot_focals)

В корне репозитория выполните `python -m pip install -e '.[plot]'`, чтобы установить Matplotlib.
Для проверки направления ранжирования записывайте порядок кортежем, а для проверки общих связей используйте отдельные графовые свидетельства.
Единственная перестановка с положительной массой в примере направлена из B в A, поэтому на рисунке только один подграфик.
Возвращённый рисунок можно сохранить как изображение и проверить, соответствует ли направление исходной записи.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.visualization import plot_focals
>>> figure = plot_focals(Evidence({Element(('B', 'A')): 1.0}))
>>> len(figure.axes)
1

```

## Сопоставить интервал и вероятность решения для суждения о погоде {#usage-dstz.visualization.plot_evidence}

[`plot_evidence` · Принцип и параметры](../../api/visualization.md#dstz.visualization.plot_evidence)

В корне репозитория выполните `python -m pip install -e '.[plot]'`, чтобы установить Matplotlib.
Отдельно записывайте массу, определённо указывающую на дождь, и массу, пока не различающую ясную и дождливую погоду.
В примере создаются два подграфика, верхний и нижний; три метки на нижнем графике соответствуют нижней границе, верхней границе и пигнистической вероятности интервала.
При входе с положительной массой пустого множества остаются только два конца; при интерпретации сначала проверьте конфликт.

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
