# Construire des distributions à entropie maximale

[`dstz.math.stat.distribution` API](../../../../api/math/stat/distribution.md)

## Construire une référence d'entropie maximale avec une règle d'événements personnalisée {#usage-dstz.math.stat.distribution.max_entropy_distribution}

[`max_entropy_distribution` · Voir le principe et les paramètres](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution)

Choisir d'abord l'espace des atomes, puis décider si les événements distinguent l'ordre. L'exemple utilise l'ensemble des parties pour engendrer deux classes uniques et une combinaison, soit trois événements candidats.
Les deux classes uniques ont chacune un état interne, la combinaison en a trois ; les masses valent donc 0.2, 0.2 et 0.6 dans l'ordre.
Pour limiter seulement la plage de comptage des états internes, passer une fonction de filtrage ; les événements candidats restent conservés.

```pycon
>>> from dstz.element.combination import powerset, simple_space
>>> from dstz.math.stat.distribution import max_entropy_distribution
>>> len(max_entropy_distribution(2, simple_space, powerset))
3
>>> ev = max_entropy_distribution(2, simple_space, powerset)
>>> sorted(round(mass, 2) for mass in ev.values())
[0.2, 0.2, 0.6]

```

## Calculer la borne supérieure de l'entropie de Deng pour un cadre de petite taille {#usage-dstz.math.stat.distribution.max_deng_entropy_distribution}

[`max_deng_entropy_distribution` · Voir le principe et les paramètres](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution)

Pour savoir à quelle distance une distribution se trouve de la borne supérieure de l'entropie de Deng, construire d'abord la référence avec le même nombre d'atomes, puis calculer l'entropie de la référence avec deng_entropy.
Avec deux atomes, l'univers complet contient trois sous-ensembles non vides et reçoit donc une masse 0.6, les deux classes uniques se partageant le reste 0.4.
Pour un nombre d'atomes nul, l'association renvoyée est vide ; vérifier d'abord que le cadre contient des classes candidates avant de comparer.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution
>>> round(max_deng_entropy_distribution(2)[Element({'A', 'B'})], 2)
0.6
>>> len(max_deng_entropy_distribution(0))
0

```

## Établir une référence d'entropie maximale pour des événements ordonnés {#usage-dstz.math.stat.distribution.max_rps_entropy_distribution}

[`max_rps_entropy_distribution` · Voir le principe et les paramètres](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution)

Pour comparer l'entropie de permutation d'un classement, engendrer la distribution de référence avec le nombre d'atomes pouvant participer au classement.
Dans l'exemple, A avant B et B avant A reçoivent chacun 0.4, et les deux permutations à un seul élément reçoivent chacune 0.1.
Conserver l'ordre dans les tuples avant de calculer l'entropie de permutation ; la conversion en ensemble fusionnerait les ordres inverses.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_rps_entropy_distribution
>>> max_rps_entropy_distribution(2)[Element(('A', 'B'))]
0.4
>>> sorted(round(mass, 2) for mass in max_rps_entropy_distribution(2).values())
[0.1, 0.1, 0.4, 0.4]

```
