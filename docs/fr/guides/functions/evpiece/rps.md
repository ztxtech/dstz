# Calculer le support et les classements pour les preuves de permutation

[`dstz.evpiece.rps` API](../../../api/evpiece/rps.md)

## Additionner la masse des groupes de candidats en ignorant l'ordre {#usage-dstz.evpiece.rps.rps_support_mass}

[`rps_support_mass` · Voir le principe et les paramètres](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_support_mass)

Deux classements ne diffèrent que par la place de A et de B ; après fusion, toute la masse tombe sur le même ensemble.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_support_mass
>>> ev = Evidence({Element(('A', 'B')): 0.3, Element(('B', 'A')): 0.7})
>>> rps_support_mass(ev)[Element({'A', 'B'})]
1.0

```

## Quantifier l'effet d'une inversion sur un classement {#usage-dstz.evpiece.rps.rps_measures}

[`rps_measures` · Voir le principe et les paramètres](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_measures)

B, A et A, B partagent tous leurs membres ; la plausibilité par support vaut 1. Les ordres relatifs des deux classements sont en conflit,
la plausibilité par ordre cohérent vaut 0. La masse n'est comptée dans cette dernière que si les membres communs sont non vides et que les projections des deux côtés coïncident.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_measures
>>> scores = rps_measures('AB', Evidence({Element(('B', 'A')): 1.0}))
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.0)

```

## Comparer l'ordre des deux côtés et vérifier la masse de conflit {#usage-dstz.evpiece.rps.adjacency_rule}

[`adjacency_rule` · Voir le principe et les paramètres](../../../api/evpiece/rps.md#dstz.evpiece.rps.adjacency_rule)

La combinaison suit l'ordre gauche par défaut et normalise sur les événements non vides. Passer `normalize=False` permet de lire le conflit sur la clé du tuple vide.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import adjacency_rule
>>> first = Evidence({Element(('A', 'B')): 1.0})
>>> second = Evidence({Element(('B', 'A')): 1.0})
>>> adjacency_rule(first, second, 'AB', side='right') == second
True

```

## Estimer une distribution de classement à partir de plusieurs notations {#usage-dstz.evpiece.rps.sample_rankings}

[`sample_rankings` · Voir le principe et les paramètres](../../../api/evpiece/rps.md#dstz.evpiece.rps.sample_rankings)

Transmettre les scores répétés d'un évaluateur pour chaque candidat. Dans l'exemple, les scores de A et de B sont fixes et C n'a qu'un seul score,
si bien que tous les échantillons donnent le classement A, B.

```pycon
>>> from dstz import Element
>>> from dstz.evpiece.rps import sample_rankings
>>> ev, errors = sample_rankings({'A': [9, 9], 'B': [7, 7], 'C': [8]}, seed=1)
>>> ev[Element(('A', 'B'))], errors['A']
(1.0, 0.0)

```

## Fusionner des sources de scores aux couvertures différentes {#usage-dstz.evpiece.rps.fuse_rankings}

[`fuse_rankings` · Voir le principe et les paramètres](../../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

Lister dans l'ordre d'entrée les résultats de `sample_rankings` de chaque source. Dans l'exemple, les deux parties ont des scores stables ;
la source qui couvre tous les candidats obtient un score plus élevé. Le seul candidat commun est A, et seul A est conservé au final.

```pycon
>>> from dstz.evpiece.rps import sample_rankings, fuse_rankings
>>> a = sample_rankings({'A': [9, 9], 'B': [6, 6]})
>>> b = sample_rankings({'A': [8, 8]})
>>> result, scores = fuse_rankings([a, b], 'AB')
>>> next(iter(result)).value, scores
(('A',), {0: 1.0, 1: 0.75})

```

## Obtenir des probabilités par candidat à partir de classements inverses {#usage-dstz.evpiece.rps.rps_marginal}

[`rps_marginal` · Voir le principe et les paramètres](../../../api/evpiece/rps.md#dstz.evpiece.rps.rps_marginal)

La masse de A en première position vaut 0.6, en seconde position 0.4. Avec une répartition 0.7, 0.3, on obtient 0.54.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import rps_marginal
>>> ev = Evidence({Element(('A', 'B')): 0.6, Element(('B', 'A')): 0.4})
>>> round(rps_marginal(ev)[Element('A')], 2)
0.54

```

## Implémentation interne

Ces fonctions auxiliaires sont fournies pour la lecture du code source et le débogage.

### S'assurer qu'une distribution peut servir aux calculs de probabilité {#usage-dstz.evpiece.rps._check_rps}

[`_check_rps` · Voir le principe et les paramètres](../../../api/evpiece/rps.md#dstz.evpiece.rps._check_rps)

Après avoir transmis l'évidence, la fonction vérifie élément par élément les permutations, la masse de l'événement vide et la masse totale.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.rps import _check_rps
>>> _check_rps(Evidence({Element(('A',)): 1.0})) is None
True

```

### Vérifier la part attribuée à chaque rang {#usage-dstz.evpiece.rps._meowa_weights}

[`_meowa_weights` · Voir le principe et les paramètres](../../../api/evpiece/rps.md#dstz.evpiece.rps._meowa_weights)

Pour un classement de deux éléments, le premier reçoit directement la proportion de préférence donnée. Un classement d'un seul élément reçoit toujours toute la masse.

```pycon
>>> from dstz.evpiece.rps import _meowa_weights
>>> [round(w, 2) for w in _meowa_weights(2, 0.7)]
[0.7, 0.3]

```
