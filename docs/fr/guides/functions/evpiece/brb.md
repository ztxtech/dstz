# Inférer des distributions de grades avec une base de règles de croyance

[`dstz.evpiece.brb` API](../../../api/evpiece/brb.md)

## Convertir une valeur mesurée en degrés de correspondance pour chaque niveau {#usage-dstz.evpiece.brb.reference_matching}

[`reference_matching` · Voir le principe et les paramètres](../../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching)

Chaque attribut utilise ses propres valeurs de référence croissantes. Dans l'exemple, 70 se situe entre 60 et 100,
les degrés de correspondance pour le niveau moyen et le niveau élevé valent respectivement 0.75 et 0.25. Choisir la colonne correspondante selon la prémisse de la règle.

```pycon
>>> from dstz.evpiece import reference_matching
>>> reference_matching([60, 70], [0, 60, 100]).tolist()
[[0.0, 1.0, 0.0], [0.0, 0.75, 0.25]]

```

## Vérifier quelles règles sont activées par l'entrée courante {#usage-dstz.evpiece.brb.rule_activation}

[`rule_activation` · Voir le principe et les paramètres](../../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation)

Chaque ligne est une règle, chaque colonne est le degré de correspondance de l'entrée avec une prémisse de cette règle.
Dans l'exemple, le poids de la seconde règle est divisé par deux, le rapport d'activation passe de 3 contre 2 à 3 contre 1.

```pycon
>>> from dstz.evpiece import rule_activation
>>> rule_activation([[0.6], [0.4]], rule_weights=[1, 0.5]).round(4).tolist()
[0.75, 0.25]

```

## Inférer une distribution de niveaux à partir de plusieurs règles de croyance {#usage-dstz.evpiece.brb.brb_inference}

[`brb_inference` · Voir le principe et les paramètres](../../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference)

Les règles sont alignées par ligne et les colonnes des conséquents sont remplies dans le même ordre de niveaux. Dans l'exemple, les deux règles ont la même activation,
la moitié de la croyance de la première est non allouée. Le dernier terme de la sortie est la part qui reste non attribuée à aucun niveau après la combinaison.

```pycon
>>> from dstz.evpiece import brb_inference
>>> result = brb_inference([[1], [1]], [[0.5, 0], [0, 1]])
>>> result.round(4).tolist()
[0.2, 0.6, 0.2]

```
