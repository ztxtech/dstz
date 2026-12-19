# Tracer les distributions de preuves

[`dstz.visualization` API](../../api/visualization.md)

## Vérifier le sens du classement et les liaisons dans un graphe {#usage-dstz.visualization.plot_focals}

[`plot_focals` · Voir le principe et les paramètres](../../api/visualization.md#dstz.visualization.plot_focals)

Exécutez `python -m pip install -e '.[plot]'` à la racine du dépôt pour installer Matplotlib.
Utilisez un tuple pour enregistrer l'ordre quand vous vérifiez le sens du classement, et une autre preuve de graphes pour les relations de connexion générales.
Dans l'exemple, la seule permutation de masse positive va de B vers A, donc la figure ne comporte qu'un seul sous-graphique.
La figure renvoyée peut être enregistrée comme image pour vérifier si le sens correspond à l'enregistrement d'origine.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.visualization import plot_focals
>>> figure = plot_focals(Evidence({Element(('B', 'A')): 1.0}))
>>> len(figure.axes)
1

```

## Comparer l'intervalle et la probabilité de décision d'un jugement météo {#usage-dstz.visualization.plot_evidence}

[`plot_evidence` · Voir le principe et les paramètres](../../api/visualization.md#dstz.visualization.plot_evidence)

Exécutez `python -m pip install -e '.[plot]'` à la racine du dépôt pour installer Matplotlib.
Enregistrez séparément la masse assurant la pluie et la masse qui ne permet pas encore de distinguer clair et pluvieux.
L'exemple produit deux sous-graphiques, en haut et en bas ; les trois étiquettes de la figure du bas correspondent à la borne inférieure, à la borne supérieure et à la probabilité pignistique de l'intervalle.
Avec une entrée contenant une masse positive sur l'ensemble vide, il ne reste que deux extrémités ; vérifiez d'abord le conflit avant d'interpréter.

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
