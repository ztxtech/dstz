---
title: Calculer en Python la fonction de croyance Bel, la fonction de vraisemblance Pl et la probabilité pignistique BetP
description: La station météorologique attribue un soutien de 0.42 à la pluie ; pourquoi la borne supérieure peut-elle atteindre 0.82 ? Calculez et tracez l'intervalle de croyance avec DSTZ, puis comparez le résultat de fusion quand deux prévisions entrent en conflit.
image: assets/rain-bounds.png
---

# Comprendre la preuve à partir d'une prévision

Supposons que demain n'ait que deux issues possibles : il pleut ou il ne pleut pas. La station météorologique attribue 0.42 de soutien à la pluie, 0.18 à l'absence de pluie, et les 0.40 restants ne permettent que d'affirmer qu'ils appartiennent à l'une de ces deux situations. Comment utiliser cette dernière part ?

## Garder d'abord la partie encore indéterminée

L'ensemble de toutes les situations possibles s'appelle le **cadre de discernement**, noté Ω. Chaque ensemble recevant une masse positive s'appelle un **élément focal**. Écrire `m(Ω) = 0.40` revient à conserver séparément la partie encore indéterminée. La répartir également entre les deux temps est une étape que l'on peut choisir plus tard, au moment de décider.

```pycon
>>> from dstz import Element, Evidence, bel, pl, plot_evidence
>>> from dstz.evpiece import pignistic_probability_transformation
>>> rain = Element({"rain"})
>>> dry = Element({"dry"})
>>> sky = Element({"rain", "dry"})
>>> forecast = Evidence({rain: 0.42, dry: 0.18, sky: 0.40})
>>> round(bel(rain, forecast), 2), round(pl(rain, forecast), 2)
(0.42, 0.82)
>>> decision = pignistic_probability_transformation(forecast)
>>> round(decision[Element("rain")], 2)
0.62

```

`Bel` n'additionne que la masse qui soutient pleinement la pluie, et donne 0.42. `Pl` compte en plus les 0.40 qui n'excluent pas la pluie, et donne 0.82. La probabilité pignistique `BetP` partage ces 0.40 également et ajoute 0.20 à la pluie. Ici, `BetP` tombe exactement au milieu de l'intervalle ; avec trois atomes ou plus, ce n'est pas nécessairement le cas.

[![La pluie a pour croyance 0.42, pour vraisemblance 0.82 et pour probabilité pignistique 0.62.](../assets/rain-bounds.png){ .lesson-figure }](../assets/rain-bounds.png)

Installez l'extension de tracé avec `python -m pip install -e '.[plot]'`, puis exécutez la ligne ci-dessous.

```pycon
>>> figure = plot_evidence(forecast)
>>> len(figure.axes)
2

```

![En haut, les masses des trois éléments focaux ; en bas, le segment va de Bel à Pl et le losange représente BetP.](evidence.png)

Utilisez `figure.savefig("forecast.svg")` pour exporter en vectoriel ; l'extension peut aussi être `.pdf` ou `.png`. Lorsqu'on transmet le résultat d'une conjonction comportant un conflit, la figure affiche la masse de l'ensemble vide et omet la BetP. Les valeurs de `Evidence` sont des nombres flottants ; pour une preuve certaine, écrivez `1.0`.

## Quand deux prévisions entrent en conflit, où va la masse {#forecast-conflict}

Prenons deux autres sources. Le radar attribue une masse de 0.6 au soutien de la pluie, la station au sol une masse de 0.3 au soutien de l'absence de pluie, et les sources attribuent toutes deux le reste à l'univers. L'intersection deux à deux ne comporte que quatre termes.

[![L'aire de chaque cellule est le produit des masses des deux sources.](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

| Radar | Station au sol | Intersection | Produit des masses |
| --- | --- | --- | ---: |
| Pluie | Absence de pluie | Ensemble vide | 0.18 |
| Pluie | Ω | Pluie | 0.42 |
| Ω | Absence de pluie | Absence de pluie | 0.12 |
| Ω | Ω | Ω | 0.28 |

```pycon
>>> from dstz.evpiece import conjunctive_rule, ds_rule, yager_rule, pcr5_rule
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conjunctive_rule(radar, station)[Element(set())], 2)
0.18
>>> for rule in (ds_rule, yager_rule, pcr5_rule):
...     fused = rule(radar, station)
...     print([round(fused[key], 4) for key in (rain, dry, sky)])
[0.5122, 0.1463, 0.3415]
[0.42, 0.12, 0.46]
[0.54, 0.18, 0.28]

```

- La règle de Dempster divise la masse non vide par 0.82. En cas de conflit total, il n'y a plus de masse à normaliser et la fonction lève `ValueError`.
- Yager attribue le conflit 0.18 à l'univers. Si le cadre inclut aussi la neige, il faut passer explicitement `frame={"rain", "dry", "snow"}`.
- Dubois–Prade attribue chaque paire conflictuelle à l'union des deux éléments focaux. Lorsque le cadre contient la neige, cette paire conflictuelle ne donne toujours que `{rain, dry}`.
- La PCR5 à deux sources partage 0.18 en 0.12 et 0.06 dans le rapport de 0.6 à 0.3, et les ajoute respectivement aux deux sources.

Si chaque rapport comporte des milliers d'éléments focaux, faut-il encore lister tous les appariements ? La [méthode matricielle et la combinaison rapide de Smets](matrix.md) montrent avec la même prévision comment transformer l'intersection en multiplication terme à terme, et comment retrouver ce conflit de 0.18 à partir du résultat.

## Et si les deux prévisions venaient en fait du même radar

Lorsqu'un même message est transmis deux fois, la fusion directe en tant que preuves indépendantes amplifie le soutien à la pluie de 0.6 à 0.84. La conjonction prudente décompose d'abord la preuve en facteurs de soutien simples, puis prend le plus petit poids de chaque facteur. Si l'on fusionne plusieurs fois une même entrée, le résultat reste inchangé.

```pycon
>>> from dstz.evpiece import canonical_weights, cautious_rule, from_canonical_weights
>>> weights = canonical_weights(radar)
>>> round(weights[rain], 2)
0.4
>>> restored = from_canonical_weights(weights, sky.value)
>>> [round(source[rain], 2) for source in (restored, ds_rule(radar, radar), cautious_rule(radar, radar))]
[0.6, 0.84, 0.6]

```

Ici, le poids 0.4 représente la masse que ce facteur laisse à l'univers. En général, un poids canonique peut dépasser 1. L'implémentation actuelle exige que les deux côtés partagent le même cadre et que la masse de l'univers soit strictement positive des deux côtés. La conjonction prudente conserve le conflit sur l'ensemble vide.

## Changer de cadre

Si la prévision ne connaît que le temps et n'a pas encore observé le vent, on apparie chaque atome de temps avec tous les niveaux de vent. C'est ce qu'on appelle l'**extension vide**. En projetant ensuite sur la coordonnée du temps, on retrouve la distribution d'origine.

```pycon
>>> from dstz.evpiece import vacuous_extension, marginalization, refinement, coarsening
>>> joint = vacuous_extension(forecast, {"calm", "windy"})
>>> marginalization(joint) == forecast
True
>>> mapping = {"rain": {"drizzle", "shower"}, "dry": {"dry"}}
>>> coarsening(refinement(forecast, mapping), mapping) == forecast
True

```

Dans le cadre produit, `Element({("rain", "calm")})` représente un ensemble formé d'un atome qui est un couple. Écrire directement `Element(("rain", "calm"))` représente une permutation ordonnée, de sens différent.

## Quand on ne dispose que de vraisemblances

Supposons que la même observation ait pour vraisemblance conditionnelle 0.6 sous la pluie et 0.3 sous le temps sec. Le théorème de Bayes généralisé donne au point « pluie » une masse non normalisée de `0.6 × (1 − 0.3) = 0.42`, et à l'ensemble vide une masse de `0.4 × 0.7 = 0.28`. Après avoir conservé les termes non vides et normalisé, la masse du point « pluie » vaut `0.42 / 0.72`.

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> likelihoods = {"rain": 0.6, "dry": 0.3}
>>> exact = generalized_bayes(likelihoods)
>>> estimate = monte_carlo_bayes(likelihoods, 10000, seed=42)
>>> round(exact[rain], 4), round(estimate[rain], 4)
(0.5833, 0.5874)

```

La méthode exacte énumère toutes les combinaisons d'hypothèses incertaines. Lorsque le cadre est grand, on peut échantillonner directement. Par défaut, on ne tire que des ensembles non vides ; en passant `normalize=False`, l'ensemble vide entre aussi dans les fréquences. Fixer `seed` rend un tirage reproductible, sans éliminer l'erreur d'échantillonnage.

## Intégration et fusion d'observations par intervalle {#interval-evidence}

Supposons que la prévision donne un intervalle de précipitations possibles $[l,r]$, en millimètres. Les extrémités gauche et droite portent elles-mêmes une incertitude. Notons $f(l,r)$ la densité jointe des deux extrémités, en unité par millimètre carré. Sur le triangle $0\leq l\leq r\leq 1$, l'intégrale de la densité constante 2 vaut exactement 1.

Pour une plage cible $[a,b]$, la croyance `bel` additionne les intervalles entièrement contenus dans cette plage. La formule ci-dessous suppose que la cible est dans le domaine de support.

$$
\operatorname{Bel}([a,b])=\int_a^b\int_l^b f(l,r)\,dr\,dl.
$$

La vraisemblance `pl` additionne les intervalles qui ont un point commun avec la cible, et la fonction commune `q` les intervalles qui couvrent toute la cible. Sous le même modèle de prévision, deux observations indépendantes peuvent être vues comme le tirage d'une paire d'extrémités dans le triangle chacune. Lors de la fusion, on prend l'intersection des deux intervalles.

```pycon
>>> from dstz import IntervalEvidence
>>> rain_range = IntervalEvidence(0, 1, lambda left, right: 2.0)
>>> round(rain_range.bel(0.25, 0.75), 7), round(rain_range.q(0.25, 0.75), 7)
(0.25, 0.125)
>>> raw = rain_range.combine(rain_range, normalize=False)
>>> round(raw.conflict, 6), round(raw.bel(0, 1), 6)
(0.333333, 0.666667)
>>> fused = rain_range.combine(rain_range)
>>> round(fused.bel(0.25, 0.75), 7), round(fused.pl(0.25, 0.75), 7)
(0.5, 0.8984375)

```

Les deux observations ont une masse de `1/3` sur l'intersection vide. Par défaut, on normalise seulement sur les intersections non vides, et `conflict` enregistre la quantité de conflit avant cette normalisation. En cas de conflit total, on peut passer `normalize=False` pour voir le résultat brut.

Ajoutons une troisième observation indépendante. Les trois intervalles ont une intersection commune si et seulement si les trois extrémités gauches précèdent toutes les trois extrémités droites ; la probabilité d'extrémités égales est nulle. En rangeant les six extrémités de la plus petite à la plus grande, la probabilité que les trois premières viennent d'observations différentes vaut $(4/5)(2/4)=2/5$. Pour obtenir le conflit total de trois observations, on conserve la masse brute à chaque étape.

```pycon
>>> triple = raw.combine(rain_range, normalize=False)
>>> round(triple.bel(0, 1), 6), round(triple.conflict, 6)
(0.4, 0.6)
>>> round(fused.combine(rain_range).conflict, 6)
0.4

```

La dernière ligne normalise d'abord le résultat non vide des deux premières observations. Lorsque la troisième s'ajoute, la probabilité conditionnelle de compatibilité est $(2/5)/(2/3)=3/5$, et le conflit de cette étape vaut $2/5$.

On adopte ici les [fonctions de croyance sur l'axe réel de Smets](https://doi.org/10.1016/j.ijar.2005.04.001). `IntervalEvidence` s'applique aux densités d'extrémités lisses sur un domaine fini. Une masse concentrée sur un point ou sur toute la diagonale doit être modélisée séparément. Par défaut, l'intégration numérique commence par deux segments par dimension, compare les estimations des formules de Gauss à 7 points et de Kronrod à 15 points, et subdivise en deux lorsque l'écart est important. Un pic étroit peut encore tomber entre les points d'échantillonnage ; on peut augmenter le nombre initial de segments `panels` pour vérifier la stabilité du résultat.

Pour traiter des horodatages, il est conseillé de soustraire d'abord l'instant de départ commun et d'exprimer les extrémités en secondes écoulées. L'intégrateur découpe en segments sur les coordonnées locales. Si l'offset est arrondi lorsqu'on rajoute le point de départ, il interpole linéairement avec la densité aux coordonnées flottantes voisines. Si un pic est plus étroit que l'écart entre deux nombres flottants voisins, la fonction de rappel décrit difficilement ce pic.

Vous pouvez ensuite découvrir la [structure des éléments focaux et les backends numériques](structure.md), ou utiliser cette prévision pour [inférer l'état de la chaussée](network.md).
