# Plot evidence distributions

[`dstz.visualization` API](../../api/visualization.md)

## Check ranking direction and connections in a graph {#usage-dstz.visualization.plot_focals}

[`plot_focals` · View principle and parameters](../../api/visualization.md#dstz.visualization.plot_focals)

Run `python -m pip install -e '.[plot]'` in the repository root to install Matplotlib.
Use a tuple to record order when checking ranking direction, and a separate graph evidence when checking general connections.
The only positive-mass permutation in the example points from B to A, so there is only one subplot.
The returned figure can be saved as an image to check whether the direction matches the original record.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.visualization import plot_focals
>>> figure = plot_focals(Evidence({Element(('B', 'A')): 1.0}))
>>> len(figure.axes)
1

```

## Compare the interval and decision probability of a weather judgment {#usage-dstz.visualization.plot_evidence}

[`plot_evidence` · View principle and parameters](../../api/visualization.md#dstz.visualization.plot_evidence)

Run `python -m pip install -e '.[plot]'` in the repository root to install Matplotlib.
Record separately the mass certain of rain and the mass that temporarily cannot distinguish clear from rainy.
The example produces two subplots, upper and lower; the three labels in the lower panel correspond to the lower bound, upper bound, and pignistic probability of the interval.
With an input containing positive empty-set mass, only the two endpoints remain; check conflict first when interpreting.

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
