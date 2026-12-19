# Evidenzverteilungen darstellen

[`dstz.visualization` API](../../api/visualization.md)

## Rangrichtung und Verbindungen in einem Graphen prüfen {#usage-dstz.visualization.plot_focals}

[`plot_focals` · Prinzip und Parameter ansehen](../../api/visualization.md#dstz.visualization.plot_focals)

Im Wurzelverzeichnis des Repositorys wird mit `python -m pip install -e '.[plot]'` Matplotlib installiert.
Für die Prüfung der Rangrichtung werden Tupel verwendet, für allgemeine Verbindungen eine gesonderte Graphenevidenz.
Die einzige Permutation mit positiver Masse im Beispiel zeigt von B nach A, daher gibt es nur ein Teilbild.
Die zurückgegebene Abbildung lässt sich als Bild speichern, um zu prüfen, ob die Richtung der ursprünglichen Aufzeichnung entspricht.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.visualization import plot_focals
>>> figure = plot_focals(Evidence({Element(('B', 'A')): 1.0}))
>>> len(figure.axes)
1

```

## Intervall und Entscheidungswahrscheinlichkeit eines Wetterurteils vergleichen {#usage-dstz.visualization.plot_evidence}

[`plot_evidence` · Prinzip und Parameter ansehen](../../api/visualization.md#dstz.visualization.plot_evidence)

Im Wurzelverzeichnis des Repositorys wird mit `python -m pip install -e '.[plot]'` Matplotlib installiert.
Die Masse, die Regen sicher macht, und die Masse, die Regen und Trockenheit vorübergehend nicht unterscheiden kann, werden getrennt erfasst.
Das Beispiel erzeugt zwei Teilbilder oben und unten; die drei Beschriftungen im unteren Bild entsprechen der unteren Schranke, der oberen Schranke und der pignistischen Wahrscheinlichkeit des Intervalls.
Bei einer Eingabe mit positiver Masse auf der leeren Menge bleiben nur die beiden Endpunkte; bei der Deutung ist zuerst der Konflikt zu prüfen.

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
