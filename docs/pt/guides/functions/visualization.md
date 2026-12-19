# Representar distribuições de evidência

[`dstz.visualization` API](../../api/visualization.md)

## Verificar a direção da ordenação e as ligações do grafo {#usage-dstz.visualization.plot_focals}

[`plot_focals` · Ver princípio e parâmetros](../../api/visualization.md#dstz.visualization.plot_focals)

Execute `python -m pip install -e '.[plot]'` na raiz do repositório para instalar o Matplotlib.
Para ver a direção da ordenação use um tuplo que registe a ordem, e para relações de ligação em geral use outra evidência de grafo.
No exemplo, a única permutação com massa positiva aponta de B para A, pelo que a figura tem apenas um painel.
A figura devolvida pode ser guardada como imagem para verificar se a direção corresponde ao registo original.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.visualization import plot_focals
>>> figure = plot_focals(Evidence({Element(('B', 'A')): 1.0}))
>>> len(figure.axes)
1

```

## Comparar o intervalo e a probabilidade de decisão de um juízo sobre o tempo {#usage-dstz.visualization.plot_evidence}

[`plot_evidence` · Ver princípio e parâmetros](../../api/visualization.md#dstz.visualization.plot_evidence)

Execute `python -m pip install -e '.[plot]'` na raiz do repositório para instalar o Matplotlib.
Registe separadamente a massa que garante chuva e a massa que ainda não distingue claro de chuvoso.
O exemplo gera dois painéis, superior e inferior; as três etiquetas do painel inferior correspondem ao limite inferior, ao limite superior e à probabilidade pignística do intervalo.
Com uma entrada que tenha massa positiva no conjunto vazio só restam os dois extremos; ao interpretar, verifique primeiro o conflito.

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
