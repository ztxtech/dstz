# Construire des matrices de transformation

[`dstz.math.matrix.const` API](../../../../api/math/matrix/const.md)

## Étendre la transformation d'un atome au cadre entier {#usage-dstz.math.matrix.const.matrix_self_kron}

[`matrix_self_kron` · Voir le principe et les paramètres](../../../../api/math/matrix/const.md#dstz.math.matrix.const.matrix_self_kron)

Lorsqu'on dispose d'une matrice de base pour un atome, passer le nombre d'atomes du cadre comme `n`. L'exemple étend `QFRM` à deux atomes et produit quatre lignes et quatre colonnes ; la deuxième ligne sélectionne les sous-ensembles 1 et 3.
Pour obtenir seulement la matrice standard de fonction commune, utiliser directement `get_qfrm`.

```pycon
>>> from dstz.math.matrix.const import QFRM, matrix_self_kron
>>> matrix_self_kron(QFRM, 2).shape
(4, 4)
>>> matrix_self_kron(QFRM, 2)[1].tolist()
[0.0, 1.0, 0.0, 1.0]
>>> matrix_self_kron(QFRM, 0).tolist()
[[1.0]]

```

## Voir quelles masses s'additionnent lors de la conjonction {#usage-dstz.math.matrix.const.get_qfrm}

[`get_qfrm` · Voir le principe et les paramètres](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_qfrm)

Commencer par examiner la matrice pour un atome. Les deux 1 de la première ligne additionnent les masses de l'ensemble vide et du singleton ; la deuxième ligne ne prend que le singleton.
Pour effectuer la conjonction dans `matrix_rule`, passer la matrice correspondant au nombre d'atomes du cadre.

```pycon
>>> from dstz.math.matrix.const import get_qfrm
>>> get_qfrm(1).tolist()
[[1.0, 1.0], [0.0, 1.0]]

```

## Vérifier si les sommes sur les sous-ensembles utilisées pour la disjonction incluent l'ensemble vide {#usage-dstz.math.matrix.const.get_bfrm}

[`get_bfrm` · Voir le principe et les paramètres](../../../../api/math/matrix/const.md#dstz.math.matrix.const.get_bfrm)

Pour vérifier la disjonction terme par terme, générer la matrice avec `get_bfrm`. Dans l'exemple, la première ligne ne prend que la masse de l'ensemble vide,
la deuxième additionne les deux positions. Pour obtenir la fonction de croyance qui exclut l'ensemble vide, utiliser `belief_transform`.

```pycon
>>> from dstz.math.matrix.const import get_bfrm
>>> get_bfrm(1).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```
