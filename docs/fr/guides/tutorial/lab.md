# Expérience complète : une prévision relayée

Demain, une livraison en extérieur doit avoir lieu. Passer à un véhicule bâché coûte 7.5 unités de coût supplémentaires. Un véhicule découvert perd 10 s'il pleut et 0 s'il ne pleut pas. Le décideur utilise BetP pour calculer le coût espéré. Un radar et une station au sol fournissent chacun une observation, et la plateforme relaie le relevé brut du radar. Si l'on traite les trois messages comme des observations indépendantes, quel est l'effet sur le choix du véhicule ?

[![Le rapport radar R7 arrive deux fois, directement et par la plateforme. Le rapport de la station S3 arrive une fois.](../../assets/forwarded.png){ .lesson-figure }](../../assets/forwarded.png)

Cette expérience comporte trois vérifications de l'effet d'observations répétées sur la décision.

1. Calculez à partir de deux relevés indépendants le conflit, les bornes inférieure et supérieure de la pluie et le coût attendu.
2. Si la transmission est comptée comme une troisième source indépendante, le choix du véhicule change-t-il ?
3. À partir du seul vecteur de masses final, peut-on retrouver quel message est une copie ?

## Étape 1  Fixer d'abord les sources et le cadre

On considère ici les processus de génération des deux observations d'origine comme indépendants, et le cadre est pluie et temps sec. Pour chaque message, on consigne dans l'ordre le canal, le numéro d'observation d'origine et la table de masses. Lorsqu'on dédoublonne par numéro d'observation d'origine, on vérifie d'abord que les tables de masses associées au même numéro concordent.

```pycon
>>> from functools import reduce
>>> from dstz import Element, Evidence, Graph, bel, pl, ds_rule
>>> from dstz.evpiece import conjunctive_rule, conflict_mass
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> messages = [("雷达", "R7", radar), ("地面站", "S3", station), ("平台", "R7", radar)]
>>> unique = {}
>>> for channel, origin, observation in messages:
...     if origin in unique and unique[origin] != observation:
...         raise ValueError("同一观测出现两个版本")
...     unique[origin] = observation
>>> len(messages), len(unique)
(3, 2)
>>> raw = reduce(conjunctive_rule, unique.values())
>>> valid = reduce(ds_rule, unique.values())
>>> round(raw[Element(set())], 3), round(bel(rain, valid), 4), round(pl(rain, valid), 4)
(0.18, 0.5122, 0.8537)

```

## Étape 2  Vérifier le résultat par un autre chemin de calcul

Le chemin creux intersecte les éléments focaux. Le chemin vectoriel s'ordonne par indices binaires et réalise la conjonction par la multiplication de la fonction commune. Ici, les trois fonctions de combinaison prennent deux entrées à la fois. `reduce` combine d'abord les deux premières, puis intègre successivement les observations restantes. Pour une comparaison terme à terme, les quatre composantes, y compris l'ensemble vide, doivent toutes être comparées.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors, mass_vector
>>> frame = ["雨", "晴"]
>>> arrays = [mass_vector(m, frame) for m in unique.values()]
>>> via_vector = reduce(combine_vectors, arrays)
>>> via_vector.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> float(abs(via_vector - mass_vector(raw, frame)).max()) < 1e-12
True

```

Les deux vecteurs ont la même longueur, mais il faut aussi vérifier quel temps représente chaque position. En gardant l'ordre pluie, temps sec pour le radar et en changeant seulement l'ordre du relevé de la station en temps sec, pluie, recalculez la conjonction.

```pycon
>>> wrong_order = mass_vector(station, ["晴", "雨"])
>>> combine_vectors(arrays[0], wrong_order).round(4).tolist()
[0.0, 0.72, 0.0, 0.28]

```

Après l'échange d'ordre, le 0.3 que la station attribuait au temps sec est interprété comme un soutien à la pluie. Les deux termes auparavant disjoints pointent maintenant vers le même résultat, et le conflit passe de 0.18 à 0. La masse de la pluie vaut alors $1-0.4\times0.7=0.72$. Cela montre que les opérations vectorielles exigent que toutes les sources adoptent le même ordre d'atomes.

## Étape 3  Retrouver le message qui change la décision

```pycon
>>> counted_twice = ds_rule(valid, radar)
>>> for fused in (valid, counted_twice):
...     probability = betp(fused)[Element("雨")]
...     cost = probability * 10
...     print(round(probability, 4), round(cost, 2), "带顶棚" if cost > 7.5 else "敞篷")
0.6829 6.83 敞篷
0.861 8.61 带顶棚
>>> duplicate_pair = ds_rule(radar, radar)
>>> round(duplicate_pair[rain], 2), round(conflict_mass(duplicate_pair, station), 3)
(0.84, 0.252)

```

Lorsqu'on combine le même relevé radar comme deux évidences indépendantes, la masse de la pluie passe de 0.6 à $1-0.4^2=0.84$. En combinant ensuite l'observation de la station au sol, le conflit passe de 0.18 à 0.252. La masse non normalisée de la pluie vaut $0.84\times0.7=0.588$, et celle de l'ensemble complet $0.16\times0.7=0.112$. BetP vaut $(0.588+0.112/2)/0.748$. Compter une fois de trop le même relevé suffit à faire franchir 7.5 au coût attendu.

## Étape 4  Lire ensemble l'évidence et le relevé des sources

```pycon
>>> provenance = Graph({"R7", "S3", "雷达", "地面站", "平台"},
...                    [(origin, channel) for channel, origin, _ in messages])
>>> sorted(target for origin, target in provenance.edges if origin == "R7")
['平台', '雷达']

```

Les arêtes du graphe consignent ici « quel relevé d'origine a produit quel message ». Deux instruments réellement indépendants peuvent aussi rapporter par hasard exactement les mêmes nombres, et le vecteur final ne permet pas de distinguer ces deux situations. Le dédoublonnage repose sur l'identifiant d'observation. Si la relation de sources elle-même est incertaine, on peut, comme dans [l'expérience sur les ensembles de graphes](graphset.md), attribuer des masses à des graphes de sources candidats ; il faut alors préciser aussi comment traiter la dépendance sous chaque graphe.

## Variante  Un autre radar donne exactement les mêmes valeurs

Cette fois, ce que transmet la plateforme est une observation indépendante d'un autre radar R8. La masse qu'il fournit est exactement la même que celle de R7. En reprenant les variables des quatre premières étapes, prédisez les quatre composantes et le choix du véhicule pour ce cas.

```pycon
>>> independent = {**unique, "R8": Evidence({rain: 0.6, sky: 0.4})}
>>> raw_three = reduce(conjunctive_rule, independent.values())
>>> vectors = [mass_vector(m, frame) for m in independent.values()]
>>> vector_three = reduce(combine_vectors, vectors)
>>> len(independent), vector_three.round(4).tolist()
(3, [0.252, 0.588, 0.048, 0.112])
>>> float(abs(vector_three - mass_vector(raw_three, frame)).max()) < 1e-12
True
>>> fused_three = reduce(ds_rule, independent.values())
>>> cost_three = 10 * betp(fused_three)[Element("雨")]
>>> round(cost_three, 2), "带顶棚" if cost_three > 7.5 else "敞篷"
(8.61, '带顶棚')

```

Le coût vaut ici exactement 8.61, la valeur calculée à l'étape 3 en comptant à tort une copie. La différence doit se chercher dans les relevés d'acquisition. R8 possède son propre processus de mesure, tandis que le relais de R7 par la plateforme n'ajoute qu'un canal de transmission. En pratique, même avec des numéros différents, il faut vérifier si deux appareils partagent des données en amont.

## Pour aller plus loin  Changer de véhicule quand le graphe des sources est aussi incertain {#uncertain-source}

La plateforme a perdu le numéro d'observation. Le journal n'admet que deux interprétations : soit un relais de R7, soit un R8 indépendant. Pour décider, il faut estimer la probabilité que le message de la plateforme provienne de R8 et trouver la probabilité critique où le choix du véhicule change.

Estimer la probabilité de la source demande des relevés d'acquisition ou un modèle supplémentaires. On cherche d'abord la probabilité critique ci-dessous. On utilise le `provenance` ci-dessus pour représenter le cas du relais, et on construit un autre graphe pour représenter R8. On convient que ces deux graphes sont des cas complets mutuellement exclusifs et exhaustifs, et que leur masse respective est la probabilité attribuée à chaque cas après examen des relevés. Sous chaque graphe, on reprend le coût attendu conditionnel calculé plus haut.

```pycon
>>> independent_graph = Graph({"R7", "S3", "R8", "雷达", "地面站", "平台"},
...                           [("R7", "雷达"), ("S3", "地面站"), ("R8", "平台")])
>>> copy_case, new_case = Element(provenance), Element(independent_graph)
>>> cost_two = 10 * betp(valid)[Element("雨")]
>>> costs = {copy_case: cost_two, new_case: cost_three}
>>> for p in (0.3, 0.4):
...     scenarios = Evidence({copy_case: 1 - p, new_case: p})
...     expected = sum(weight * costs[case] for case, weight in scenarios.items())
...     print(p, round(expected, 2), "带顶棚" if expected > 7.5 else "敞篷")
0.3 7.36 敞篷
0.4 7.54 带顶棚

```

Notons $p$ la probabilité du cas R8. Le coût attendu du véhicule découvert est $(1-p)C_2+pC_3$, où $C_2$ et $C_3$ proviennent respectivement de deux et trois observations indépendantes. En l'égalant à 7.5, on obtient le point critique à partir des coûts non arrondis.

[![Les coûts attendus se croisent à la probabilité de 0.3767 que la plateforme dispose d'une observation indépendante.](../../assets/vehicle-cost.png){ .lesson-figure }](../../assets/vehicle-cost.png)

```pycon
>>> threshold = (7.5 - cost_two) / (cost_three - cost_two)
>>> round(threshold, 4)
0.3767

```

Lorsque $p$ vaut exactement la valeur critique non arrondie, les coûts attendus des deux véhicules sont égaux. Le code ci-dessus retient le véhicule découvert en cas d'égalité.

**Décision par intervalle.** Si le journal ne peut borner $p$ qu'à $[0.3,0.4]$, cet intervalle franchit le point critique. Chacun des deux véhicules est moins cher pour une partie des probabilités compatibles. Si l'on adopte le critère de [minimisation de la pire perte espérée](decisions.md), le pire coût du véhicule découvert est d'environ 7.54, alors que le véhicule bâché reste à 7.5 ; on choisit donc le véhicule bâché. Si l'on peut ensuite confirmer que $p$ est au plus 0.3, le véhicule découvert est moins cher sur tout l'intervalle.

On fait ici une moyenne pondérée des coûts sous les deux graphes. Si l'on prend directement [l'intersection des deux graphes](graphset.md#partial-graphs), les deux arêtes pointant vers la plateforme disparaissent toutes les deux, il ne reste que les relevés communs, et l'on ne peut pas lire lequel des deux coûts utiliser.

**Trois vérifications lors de la lecture du code source.** [Comment la conjonction s'accumule](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals), [comment les vecteurs se multiplient et s'inversent](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors), [comment BetP traite l'ensemble vide](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation). Pour réexaminer les implémentations d'autres travaux, vous pouvez continuer avec [articles originaux et expériences de reproduction](../../development/validation.md).

## Ressources associées {#resources}

[BFTA 2025 exposé 2 · Incohérence des mesures](https://www.bfasociety.org/BFTA2025/index.html#programme) propose des notes de cours publiques. Comptez une fois, puis deux fois, le rapport relayé par la plateforme. Comparez la masse de l'ensemble vide et le changement d'action final.

## Références {#references}

1. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
2. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
3. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.

[Lire la filiation de la recherche à travers les controverses](traditions.md) · [Guide chapitre par chapitre de l'anthologie classique](classics.md) · [Parcours d'apprentissage](index.md)
