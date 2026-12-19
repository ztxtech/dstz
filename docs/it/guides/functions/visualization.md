# Traccia distribuzioni di evidenza

[`dstz.visualization` API](../../api/visualization.md)

## Controllare la direzione della classifica e i collegamenti in un grafo {#usage-dstz.visualization.plot_focals}

[`plot_focals` · Vedi principio e parametri](../../api/visualization.md#dstz.visualization.plot_focals)

Eseguire `python -m pip install -e '.[plot]'` nella radice del repository per installare Matplotlib.
Per controllare la direzione della classifica usare una tupla che registri l'ordine; per controllare collegamenti generici usare invece un'evidenza di grafi.
L'unica permutazione con massa positiva nell'esempio va da B ad A, quindi nel grafico c'è un solo pannello.
La figura restituita si può salvare come immagine per verificare che la direzione corrisponda alla registrazione originale.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.visualization import plot_focals
>>> figure = plot_focals(Evidence({Element(('B', 'A')): 1.0}))
>>> len(figure.axes)
1

```

## Confrontare intervallo e probabilità decisionale di un giudizio meteorologico {#usage-dstz.visualization.plot_evidence}

[`plot_evidence` · Vedi principio e parametri](../../api/visualization.md#dstz.visualization.plot_evidence)

Eseguire `python -m pip install -e '.[plot]'` nella radice del repository per installare Matplotlib.
Registrare separatamente la massa certa di pioggia e la massa che per ora non distingue sereno e piovoso.
L'esempio produce due pannelli, superiore e inferiore; le tre etichette del pannello inferiore corrispondono a limite inferiore, limite superiore e probabilità pignistica dell'intervallo.
Con un input che contiene massa positiva sull'insieme vuoto restano solo i due estremi; nell'interpretare occorre prima controllare il conflitto.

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
