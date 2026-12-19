# Combiner des preuves d'ensembles, de permutations et de graphes

[`dstz.evpiece.dual` API](../../../api/evpiece/dual.md)

## Combiner deux rapports avec une opération d'ensemble personnalisée {#usage-dstz.evpiece.dual.combine_focals}

[`combine_focals` · Voir le principe et les paramètres](../../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals)

Lorsqu'on dispose déjà d'une règle traitant deux ensembles, vérifier d'abord qu'elle donne à chaque fois un seul résultat.
Dans l'exemple, l'union du rapport qui ne soutient que A avec lui-même donne le rapport d'origine, d'où la sortie True.
Si l'opération peut produire l'ensemble vide, il faudra décider séparément plus tard du traitement de sa masse.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import combine_focals
>>> source = Evidence({Element({'A'}): 1.0})
>>> combine_focals(source, source, set.union) == source
True

```

## Décider sur la partie compatible de deux rapports indépendants {#usage-dstz.evpiece.dual.ds_rule}

[`ds_rule` · Voir le principe et les paramètres](../../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule)

Aligner d'abord les classes des deux rapports, puis vérifier l'ampleur de la masse mutuellement exclusive.
Dans l'exemple, le conflit direct entre A et B représente 0.4, et le reste 0.6 sert de dénominateur ;
le soutien propre à A passe donc de 0.4 à environ 0.667. Pour analyser aussi le conflit, conserver d'abord le résultat conjonctif non normalisé.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import ds_rule
>>> ev1 = Evidence({Element({'A'}): 0.8, Element({'A', 'B'}): 0.2})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in ds_rule(ev1, ev2).items())
[(['A'], 0.667), (['A', 'B'], 0.167), (['B'], 0.167)]

```

## Conserver les classes possibles soutenues par au moins une source {#usage-dstz.evpiece.dual.disjunctive_rule}

[`disjunctive_rule` · Voir le principe et les paramètres](../../../api/evpiece/dual.md#dstz.evpiece.dual.disjunctive_rule)

Si l'on sait seulement qu'au moins un des deux rapports est fiable, on peut prendre l'union de chaque paire d'ensembles candidats.
Dans l'exemple, chaque côté a deux singletons de même poids ; les quatre appariements valent chacun 0.25 et seul le choix de B des deux côtés laisse le singleton B.
Les trois autres termes restent des événements composés ; il ne faut pas attribuer toute leur masse à l'une de leurs classes.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import disjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'C'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in disjunctive_rule(ev1, ev2).items())
[(['A', 'B'], 0.25), (['A', 'C'], 0.25), (['B'], 0.25), (['B', 'C'], 0.25)]

```

## Conserver la part de contradiction lors de la combinaison de rapports {#usage-dstz.evpiece.dual.conjunctive_rule}

[`conjunctive_rule` · Voir le principe et les paramètres](../../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule)

Pour comparer la cohérence de deux observations, conserver toutes les intersections et examiner d'abord l'ensemble vide dans la sortie.
Dans l'exemple, les deux rapports attribuent la moitié de leur masse à A et à B ; cette paire contribue à 0.25 de conflit,
et les trois autres termes valent chacun 0.25. Pour exclure le conflit et décider, normaliser ensuite la partie non vide.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import conjunctive_rule
>>> ev1 = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> ev2 = Evidence({Element({'B'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), v) for k, v in conjunctive_rule(ev1, ev2).items())
[([], 0.25), (['A'], 0.25), (['A', 'B'], 0.25), (['B'], 0.25)]

```

## Extraire la structure soutenue conjointement par deux graphes de relations {#usage-dstz.evpiece.dual.graph_rule}

[`graph_rule` · Voir le principe et les paramètres](../../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule)

Aligner d'abord les identifiants de nœuds et le sens des arêtes ; par défaut, l'intersection de graphes conserve les sommets et arêtes communs aux deux côtés.
Dans l'exemple, les deux graphes n'ont que le sommet a sans arête ; le résultat combiné reste égal au graphe d'origine, d'où la sortie True.
Pour savoir aussi quelle masse tombe sur les paires sans sommet commun, désactiver la normalisation.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.element.graph import Graph
>>> from dstz.evpiece.dual import graph_rule
>>> ev = Evidence({Element(Graph('a')): 1.0})
>>> graph_rule(ev, ev) == ev
True

```

## Filtrer selon le premier classement les options communes aux deux côtés {#usage-dstz.evpiece.dual.rps_left_rule}

[`rps_left_rule` · Voir le principe et les paramètres](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_left_rule)

Placer le classement digne de confiance à gauche ; le côté droit ne fournit que la liste de sélection.
Dans l'exemple, 1 est éliminé et 3 reste classé avant 2 ; la seule permutation conservée reçoit 1.0.
Avec l'ordre du côté droit, les deux options inverseraient leur rang.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_left_rule
>>> ev1 = Evidence({Element((1, 3, 2)): 1.0})
>>> ev2 = Evidence({Element((2, 3)): 1.0})
>>> {str(k): v for k, v in rps_left_rule(ev1, ev2).items()}
{'(3, 2)': 1.0}

```

## Filtrer les options avec une ancienne liste tout en conservant le nouveau classement {#usage-dstz.evpiece.dual.rps_right_rule}

[`rps_right_rule` · Voir le principe et les paramètres](../../../api/evpiece/dual.md#dstz.evpiece.dual.rps_right_rule)

Placer l'ancienne liste à gauche et le dernier classement à droite, chaque classement étant représenté par un tuple ordonné.
Dans l'exemple, les deux listes ont les mêmes membres dans l'ordre inverse ; le résultat égale le classement de droite, d'où la comparaison True.
Pour conserver l'ancien classement, utiliser la règle d'intersection gauche.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import rps_right_rule
>>> left = Evidence({Element((1, 2)): 1.0})
>>> right = Evidence({Element((2, 1)): 1.0})
>>> rps_right_rule(left, right) == right
True

```

## Traiter les options dont les ordres se contredisent dans deux classements {#usage-dstz.evpiece.dual.wang_orthogonal_rule}

[`wang_orthogonal_rule` · Voir le principe et les paramètres](../../../api/evpiece/dual.md#dstz.evpiece.dual.wang_orthogonal_rule)

Lorsque les deux classements doivent participer à l'ordonnancement, conserver les positions d'origine dans des tuples. Dans le premier exemple, le tri sert seulement à afficher les membres ;
les résultats contenant b et c représentent environ 0.783, et il faut lire l'ordre réel directement dans les tuples.
Dans le second exemple, les deux classements sont exactement inverses ; a et b ont le même code de position, chacun forme un candidat et se partagent la masse à 0.5.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import wang_orthogonal_rule
>>> ev1 = Evidence({Element(('b', 'c')): 0.9, Element(('a',)): 0.1})
>>> ev2 = Evidence({Element(('c', 'a', 'b')): 0.4, Element(('a',)): 0.6})
>>> sorted((sorted(k.value), round(v, 3)) for k, v in wang_orthogonal_rule(ev1, ev2).items())
[(['a'], 0.217), (['b', 'c'], 0.783)]
>>> left = Evidence({Element(('a', 'b')): 1.0})
>>> right = Evidence({Element(('b', 'a')): 1.0})
>>> sorted((key.value, mass) for key, mass in wang_orthogonal_rule(left, right).items())
[(('a',), 0.5), (('b',), 0.5)]

```

## Implémentation interne

Ces fonctions auxiliaires sont fournies pour la lecture du code source et le débogage.

### Déduire le conflit d'un résultat de combinaison et redistribuer la masse {#usage-dstz.evpiece.dual._drop_empty_and_renormalize}

[`_drop_empty_and_renormalize` · Voir le principe et les paramètres](../../../api/evpiece/dual.md#dstz.evpiece.dual._drop_empty_and_renormalize)

Si l'on veut conserver la quantité de conflit d'origine pour l'analyse, noter d'abord la masse de la clé vide, puis passer une clé vide du même type que les éléments focaux.
Dans l'exemple, après retrait de 0.75, il ne reste que A, et le 0.25 initial se normalise à 1.0.
Cette opération modifie directement le tableau fourni ; la quantité de conflit d'origine n'y est plus lisible ensuite.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.dual import _drop_empty_and_renormalize
>>> masses = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> _drop_empty_and_renormalize(masses, Element(set()))[Element({'A'})]
1.0

```
