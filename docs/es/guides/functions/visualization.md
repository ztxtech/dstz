# Graficar distribuciones de evidencia

[`dstz.visualization` API](../../api/visualization.md)

## Comprobar la dirección del ordenamiento y las conexiones de un grafo {#usage-dstz.visualization.plot_focals}

[`plot_focals` · Ver principio y parámetros](../../api/visualization.md#dstz.visualization.plot_focals)

Ejecuta `python -m pip install -e '.[plot]'` en la raíz del repositorio para instalar Matplotlib.
Usa una tupla para anotar el orden cuando quieras ver la dirección del ordenamiento, y una evidencia de grafos aparte para ver conexiones generales.
La única permutación con masa positiva del ejemplo apunta de B a A, así que en la figura hay un solo subgráfico.
La figura devuelta se puede guardar como imagen para comprobar si la dirección coincide con el registro original.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.visualization import plot_focals
>>> figure = plot_focals(Evidence({Element(('B', 'A')): 1.0}))
>>> len(figure.axes)
1

```

## Comparar el intervalo y la probabilidad de decisión de un juicio sobre el tiempo {#usage-dstz.visualization.plot_evidence}

[`plot_evidence` · Ver principio y parámetros](../../api/visualization.md#dstz.visualization.plot_evidence)

Ejecuta `python -m pip install -e '.[plot]'` en la raíz del repositorio para instalar Matplotlib.
Registra por separado la masa segura de lluvia y la masa que por ahora no distingue entre despejado y lluvioso.
El ejemplo genera dos subgráficos, superior e inferior; las tres etiquetas del inferior corresponden al límite inferior, al límite superior y a la probabilidad de apuesta del intervalo.
Con una entrada que contiene masa positiva en el conjunto vacío solo quedan los dos extremos; al interpretarla hay que comprobar primero el conflicto.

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
