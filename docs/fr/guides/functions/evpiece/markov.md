# Prédire le pas de temps suivant

[`dstz.evpiece.markov` API](../../../api/evpiece/markov.md)

## Prédire le pas suivant lorsque l'état courant est incertain {#usage-dstz.evpiece.markov.markov_predict}

[`markov_predict` · Voir le principe et les paramètres](../../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict)

Lorsque l'état courant est connu comme étant a ou b sans pouvoir les distinguer, placez-les dans le même élément focal et fournissez séparément leurs tables de transition.
Dans l'exemple, a passe de façon déterministe à x et b à y, donc l'ensemble contenant x et y reçoit 1.0.
Pour poursuivre la prédiction, la table de transition suivante doit couvrir x et y à la fois.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.markov import markov_predict
>>> prior = Evidence({Element({'a', 'b'}): 1.0})
>>> model = {'a': Evidence({Element('x'): 1.0}), 'b': Evidence({Element('y'): 1.0})}
>>> markov_predict(prior, model)[Element({'x', 'y'})]
1.0

```
