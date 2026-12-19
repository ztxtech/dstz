# Inférer des distributions marginales à partir de relations multivariées

[`dstz.evpiece.network` API](../../../api/evpiece/network.md)

## Inférer l'état de la chaussée à partir de la relation temps-chaussée {#usage-dstz.evpiece.network.infer_marginal}

[`infer_marginal` · Voir le principe et les paramètres](../../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal)

Appariez le temps et la chaussée en lignes selon l'ordre des noms de colonnes, et placez dans un même élément focal les lignes indiscernables.
Dans l'exemple, que ce soit la pluie ou la neige, la chaussée est mouillée ; en ne demandant que la chaussée, l'état mouillé obtient donc 1.0.
Après ajout d'autres rapports, pour voir les parts contradictoires, désactivez la normalisation et examinez la masse de l'ensemble vide.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import infer_marginal
>>> source = Evidence({Element({('雨', '湿'), ('雪', '湿')}): 1.0})
>>> infer_marginal([(('天气', '路面'), source)], ('路面',))[Element({'湿'})]
1.0

```

## Implémentation interne

Ces fonctions auxiliaires sont fournies pour la lecture du code source et le débogage.

### Contrôler les noms de colonnes avant de joindre des tables {#usage-dstz.evpiece.network._check_scope}

[`_check_scope` · Voir le principe et les paramètres](../../../api/evpiece/network.md#dstz.evpiece.network._check_scope)

Lors de l'import d'une table de relations, placez les noms de colonnes dans un tuple dans leur ordre d'origine, pour repérer d'abord les doublons et les colonnes blanches.
Dans l'exemple, le temps et l'état de la route sont deux noms valides ; la valeur renvoyée est donc None et le test vaut True.
Il faut ensuite vérifier le nombre de colonnes et l'ordre des lignes de données réelles.

```pycon
>>> from dstz.evpiece.network import _check_scope
>>> _check_scope(('天气', '路况')) is None
True

```

### Fusionner plusieurs chemins menant à une même relation {#usage-dstz.evpiece.network._accumulate}

[`_accumulate` · Voir le principe et les paramètres](../../../api/evpiece/network.md#dstz.evpiece.network._accumulate)

Pour diagnostiquer la masse totale d'un résultat d'inférence, vérifiez d'abord si la table stocke des masses ordinaires ou des masses en logarithme naturel.
L'exemple écrit un chemin ordinaire dans une table vide, puis la lecture de la table donne 0.5. En mode logarithmique,
tous les chemins doivent d'abord être passés au logarithme ; additionner directement les valeurs de la table ne représente plus la masse totale.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _accumulate
>>> result = Evidence()
>>> _accumulate(result, Element({(1,)}), 0.5, False)
>>> sum(result.values())
0.5

```

### Aligner les colonnes communes de deux rapports de capteurs {#usage-dstz.evpiece.network._join}

[`_join` · Voir le principe et les paramètres](../../../api/evpiece/network.md#dstz.evpiece.network._join)

Une même grandeur physique doit utiliser le même nom de colonne et la même unité dans les deux tables pour être appariée par valeur.
Dans l'exemple, les deux côtés ne soutiennent que la température 30 ; après jointure, on obtient toujours la même colonne, la même ligne et la masse unité, d'où le résultat True.
Si les noms des deux colonnes diffèrent, la jointure les considère comme des variables différentes.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> factor = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _join(factor, factor) == factor
True

```

### Trouver la raison de l'absence de lignes appariées dans les colonnes de même nom {#usage-dstz.evpiece.network._join.connect}

[`_join.connect` · Voir le principe et les paramètres](../../../api/evpiece/network.md#dstz.evpiece.network._join.connect)

Passez à la fonction de jointure externe deux rapports ne contenant que la colonne température, en conservant les masses brutes pour voir le conflit.
Dans l'exemple, un côté n'a que 30 et l'autre n'a que 31 ; aucune ligne ne satisfait les deux enregistrements à la fois, d'où l'ensemble vide.
Vérifiez d'abord les unités et la précision de mesure, puis déterminez si les deux observations sont réellement exclusives.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()

```

### Vérifier la masse compatible après élimination de la dernière colonne {#usage-dstz.evpiece.network._project}

[`_project` · Voir le principe et les paramètres](../../../api/evpiece/network.md#dstz.evpiece.network._project)

Lorsqu'un groupe de variables n'intéresse pas la requête, on peut utiliser le tuple vide comme colonnes cibles pour vérifier quelle masse compatible il reste.
Dans l'exemple, la ligne de température 30 devient le tuple vide après projection, et l'ensemble qui la contient garde une masse de 1.0.
Distinguez la relation à zéro colonne contenant une ligne de la relation vide sans aucune ligne, cette dernière représentant un conflit.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _project
>>> source = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _project(source, ())[1][Element({()})]
1.0

```
