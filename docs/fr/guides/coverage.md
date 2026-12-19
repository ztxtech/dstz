# Migration depuis d'autres bibliothèques d'évidence

Alignez d'abord le cadre de discernement, la signification de l'ensemble vide et le mode de normalisation, puis comparez les deux sorties. Si une bibliothèque fournit un vecteur, vérifiez aussi dans quel ordre elle range les atomes.

## Choisir la fonctionnalité correspondante

| Projet et version vérifiée | Ce que l'on peut faire dans DSTZ | Ce qui demande encore un traitement séparé lors de la migration |
| --- | --- | --- |
| [reineking/pyds 0.7, commit 30d669c](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py) | Bel, Pl, Q et inversion ; conjonction, disjonction et conjonction prudente ; conditionnement ; décomposition canonique ; bayésien généralisé et échantillonnage direct ; échantillonnage indépendant et par nombre de tirages ; échantillonnage d'importance conditionnel ; BetP et BetP inverse ; estimation de comptes IDM ; [prédiction exacte de Markov](network.md) | Rappels de transition aléatoires, estimation d'histogrammes par intervalles de confiance, échantillonnage de distributions de probabilités compatibles |
| [pybelief 0.1.0](https://pypi.org/project/pybelief/0.1.0/) | Masses creuses, vecteurs à masque de bits, requêtes, conjonction, Dempster, Yager, conflit, actualisation, conditionnement, BetP, Pl normalisée, non-spécificité et entropie de Deng | Méthodes d'objets et seuils d'élagage. Les JSON externes doivent être convertis au [format DSTZ](serialization.md) |
| [R ibelief 1.3.1](https://cran.r-project.org/web/packages/ibelief/ibelief.pdf) | Conversion mutuelle entre masses et Bel, Pl, Q, sommes de sous-ensembles et poids conjonctifs ; PCR6, moyenne arithmétique, actualisation et six critères de décision | Poids de décomposition disjonctive `v`, mappage complet des indices de combinaison, génération aléatoire de masses. Pour le choix des poids de Florea, voir le tableau ci-dessous |
| [R dst 1.8.0](https://cran.r-project.org/package=dst) | Extension vide et marginalisation sur des cadres produits binaires, raffinement, grossissement, fonction commune et inversion de Möbius, [élimination locale multivariée](network.md) | Les tables relationnelles et les noms de colonnes doivent être convertis en tuples de noms de variables et en éléments focaux d'ensembles. L'élimination actuelle suit l'ordre de première apparition |
| [R evclust 2.0.3](https://cran.r-project.org/src/contrib/Archive/evclust/evclust_2.0.3.tar.gz) et [Python evclust 0.2.1](https://pypi.org/project/evclust/0.2.1/) | [ECM sur l'ensemble des parties](learning.md) avec centres initiaux donnés, produisant les masses des sous-ensembles de clusters et la valeur objectif pour chaque échantillon | RECM, regroupement avec contraintes, KEVCLUS, BPEC, évaluation du regroupement et prédiction par modèle, etc. doivent être comparés séparément pour chaque version |

## Convertir les masses à masque de bits en éléments focaux

Sur `["雨", "晴"]`, le masque de bits 1 désigne la pluie, 2 le temps sec et 3 l'ensemble complet formé des deux. Les indices absents sont remplis par zéro. Changer l'ordre des atomes change la signification de chaque indice.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector, mass_vector
>>> frame = ["雨", "晴"]
>>> weights = {1: 0.6, 3: 0.4}
>>> vector = [weights.get(mask, 0.0) for mask in range(2 ** len(frame))]
>>> source = from_mass_vector(vector, frame)
>>> source[Element({"雨"})], source[Element({"雨", "晴"})]
(0.6, 0.4)
>>> mass_vector(source, frame).tolist()
[0.0, 0.6, 0.0, 0.4]

```

## Conventions différentes pour des noms identiques

| Cas | Comment aligner |
| --- | --- |
| Conjonction | `conjunctive_rule` conserve le conflit. `ds_rule` normalise les termes non vides par la somme réelle, ce qui correspond au comportement par défaut de `pyds.combine_conjunctive`. En cas de conflit total, `ds_rule` lève une `ValueError` |
| Conflit | `conflict_mass` renvoie la masse de l'ensemble vide K de deux sources en monde fermé. `pyds.conflict` renvoie le poids de conflit `−ln(1−K)`, qui vaut l'infini positif en cas de conflit total |
| Actualisation | `shafer_discounting(ev, 0.8)` conserve 80 % du soutien et correspond à `discount(0.2)` de `pybelief` |
| Fonction commune | La requête creuse `q(∅)` exclut la masse de l'ensemble vide. La somme rapide des sur-ensembles inclut l'ensemble vide, et son terme d'indice zéro est la masse totale. La décomposition canonique utilise cette dernière |
| Règle de fusion | `florea_rule` adopte des poids symétriques et, en cas de conflit total, prend la disjonction. La règle 7 d'`ibelief` utilise des poids logarithmiques |
| Décision | Par défaut, BetP refuse les éléments focaux vides. `normalize_conflict=True` retire d'abord le conflit. `decide` conserve tous les résultats ex æquo, et `bel_reject` peut renvoyer l'ensemble vide pour signifier un rejet |
| Quantité d'information | `pybelief.specificity()` correspond à `nonspecificity`. La quantité d'information est en bits, et la perte EDL utilise le logarithme naturel |

Les comparaisons numériques entre versions, les différences connues et les sources des articles figurent dans [validation et reproduction des algorithmes](../development/validation.md).
