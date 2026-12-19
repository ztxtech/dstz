# Générer ou échantillonner des preuves à partir d'observations

[`dstz.evpiece.sampling` API](../../../api/evpiece/sampling.md)

## Dériver la masse des ensembles à partir des vraisemblances conditionnelles d'une observation {#usage-dstz.evpiece.sampling.generalized_bayes}

[`generalized_bayes` · Voir le principe et les paramètres](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes)

Remplissez la vraisemblance de l'observation sous chaque hypothèse ; les valeurs n'ont pas besoin de sommer à 1.
Dans l'exemple, 甲 est certain et 乙 a 0.2 de chance de rejoindre, donc seul l'ensemble contenant 甲 reçoit 0.8.
Le second exemple, avec la normalisation désactivée, laisse lire 0.75 sur l'ensemble vide, utile pour vérifier la possibilité que toutes les hypothèses soient écartées.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import generalized_bayes
>>> generalized_bayes({'甲': 1, '乙': 0.2})[Element({'甲'})]
0.8
>>> generalized_bayes({'甲': 0.25}, normalize=False)[Element(set())]
0.75

```

## Tirer directement des échantillons valides quand les événements non vides sont rares {#usage-dstz.evpiece.sampling.monte_carlo_bayes}

[`monte_carlo_bayes` · Voir le principe et les paramètres](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes)

Si seuls les cas où au moins une hypothèse tient importent, conservez le réglage de normalisation par défaut et notez le nombre d'échantillons et la graine.
Dans l'exemple, la vraisemblance brute de 甲 est extrêmement petite, mais c'est la seule hypothèse pouvant être sélectionnée ; dix échantillons valides donnent tous 甲,
d'où une fréquence conditionnelle de 1.0. Pour estimer la fréquence où toutes les hypothèses sont écartées, désactivez la normalisation.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import monte_carlo_bayes
>>> monte_carlo_bayes({'甲': 1e-30}, 10, seed=7)[Element({'甲'})]
1.0

```

## Générer un lot d'échantillons d'éléments focaux aux proportions cibles {#usage-dstz.evpiece.sampling.sample_focals}

[`sample_focals` · Voir le principe et les paramètres](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals)

Utilisez l'échantillonnage indépendant pour étudier les fluctuations aléatoires, ou la répartition par effectifs pour fabriquer des petits lots de démonstration.
Dans le premier exemple, 甲 est seul ; l'ensemble tiré correspond à l'attendu et la sortie vaut True.
Dans le second exemple, 甲 reçoit trois quarts de la masse et exactement trois des quatre places lui reviennent ; la graine aléatoire n'influe que sur l'ordre de ce lot.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import sample_focals
>>> sample_focals(Evidence({Element('甲'): 1.0}), 1)[0].value == {'甲'}
True
>>> source = Evidence({Element('甲'): 0.75, Element('乙'): 0.25})
>>> sample_focals(source, 4, quantization=True, seed=1).count(Element({'甲'}))
3

```

## Estimer par un nombre fini de tirages l'intersection de deux rapports {#usage-dstz.evpiece.sampling.monte_carlo_conjunctive}

[`monte_carlo_conjunctive` · Voir le principe et les paramètres](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive)

Pour estimer aussi la proportion de conflit, utilisez l'échantillonnage indépendant par défaut et conservez l'ensemble vide.
Dans l'exemple, les deux rapports ne soutiennent que 甲 et les intersections des deux paires d'échantillons valent 甲, d'où une masse empirique de 1.0.
Si les échantillons compatibles sont rares et que seul le résultat normalisé suffit, activez à la fois la normalisation et l'échantillonnage d'importance.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import monte_carlo_conjunctive
>>> ev = Evidence({Element('甲'): 1.0})
>>> monte_carlo_conjunctive(ev, ev, 2)[Element({'甲'})]
1.0

```

## Conserver la masse indéterminée à partir de peu d'observations {#usage-dstz.evpiece.sampling.from_histogram}

[`from_histogram` · Voir le principe et les paramètres](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram)

Écrivez d'abord toutes les catégories possibles dans le tableau de comptages, même si une catégorie n'est pas encore apparue.
Dans l'exemple, on observe deux jours de pluie et zéro jour sec, avec une intensité d'a priori de 2, si bien que la pluie reçoit 0.5
et que le 0.5 restant demeure sur l'ensemble complet. Si l'on supprime l'entrée du jour sec, la pluie fusionne avec l'ensemble complet et le résultat devient 1.0.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import from_histogram
>>> from_histogram({"rain": 2, "dry": 0}, strength=2)[Element({"rain"})]
0.5

```

## Implémentation interne

Ces fonctions auxiliaires sont fournies pour la lecture du code source et le débogage.

### Vérifier les valeurs de vraisemblance d'une table externe {#usage-dstz.evpiece.sampling._probability}

[`_probability` · Voir le principe et les paramètres](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability)

Avant l'échantillonnage, confirmez que l'entrée est un nombre compris entre zéro et un ; les pourcentages doivent d'abord être divisés par cent.
Dans l'exemple, l'entier 1 devient le flottant 1.0, ce qui signifie que la sélection est certaine. Même si un booléen semble égal à 1,
sa signification doit d'abord être confirmée ; il ne peut pas être passé directement comme probabilité.

```pycon
>>> from dstz.evpiece.sampling import _probability
>>> _probability(1)
1.0

```

### Trouver quelles hypothèses doivent être tirées au hasard {#usage-dstz.evpiece.sampling._split_likelihoods}

[`_split_likelihoods` · Voir le principe et les paramètres](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods)

Listez d'abord chaque hypothèse et sa vraisemblance conditionnelle une fois, puis décidez si seuls les résultats non vides importent.
Dans l'exemple, 甲 est certain et 乙 ne peut être sélectionné : le premier élément ne contient que 甲 et le second est une liste vide ;
inutile de tirer d'autres hypothèses ensuite. Si toutes les vraisemblances sont nulles, la suite n'est possible qu'en conservant l'ensemble vide.

```pycon
>>> from dstz.evpiece.sampling import _split_likelihoods
>>> _split_likelihoods({'甲': 1, '乙': 0}, True)
({'甲'}, [])

```

### Vérifier que les candidats d'échantillonnage correspondent aux poids {#usage-dstz.evpiece.sampling._population}

[`_population` · Voir le principe et les paramètres](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._population)

Si les résultats d'échantillonnage semblent anormaux, vérifiez que chaque élément focal de masse positive et son poids occupent la même position dans les deux listes.
Dans l'exemple, 甲 est le seul candidat et la seconde liste ne contient que 1.0 ; tous les tirages doivent donc tomber sur 甲.
Pour réordonner les candidats, déplacez aussi les poids correspondants.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import _population
>>> _population(Evidence({Element('甲'): 1.0}))[1]
[1.0]

```

### Préparer une source aléatoire indépendante pour une expérience d'échantillonnage {#usage-dstz.evpiece.sampling._generator}

[`_generator` · Voir le principe et les paramètres](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator)

Un essai exploratoire peut laisser le système initialiser la graine automatiquement ; une expérience reproductible doit fixer une graine entière et l'ordre des candidats.
Dans l'exemple, True montre qu'un générateur indépendant est obtenu mais qu'aucun échantillon n'a encore été tiré.
Pour des tirages successifs dans une même expérience, réutilisez ce générateur ; le recréer avec la même graine à chaque fois rejoue le début de la séquence.

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _generator
>>> isinstance(_generator(1, None), random.Random)
True

```

### Vérifier la contribution de chaque occurrence dans l'échantillonnage conditionnel {#usage-dstz.evpiece.sampling._conditional_hits}

[`_conditional_hits` · Voir le principe et les paramètres](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits)

Pour un lot d'éléments focaux gauches déjà tirés, préparez les candidats de droite et leurs poids, puis ne choisissez que parmi les éléments compatibles.
Dans l'exemple, les deux côtés ne contiennent que du rouge, la masse compatible vaut 1.0 et le compte pondéré d'une occurrence vaut aussi 1.0.
Si seule une partie de la masse de droite est compatible avec la gauche, la contribution de chaque occurrence devient inférieure à 1, et il faut normaliser globalement à la fin.

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _conditional_hits
>>> focal = frozenset({"red"})
>>> _conditional_hits([focal], ([focal], [1.0]), random.Random(1))[focal]
1.0

```
