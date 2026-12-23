---
title: Installer DSTZ et fusionner deux pièces d'évidence en Python
description: Installer DSTZ avec pip et exécuter un premier exemple de fusion d'évidence. Installer à la demande les extensions de tracé, d'entraînement PyTorch et de différentiation automatique JAX.
---

# Installation et démarrage rapide

Si vous savez déjà quel problème vous voulez résoudre, vous pouvez chercher directement [l'usage par tâche](functions/index.md).
Par exemple, pour savoir à quel point deux appareils sont en désaccord, consultez d'abord [comment calculer le conflit](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.conjunctive_rule), puis passez de l'exemple à l'entrée API correspondante pour voir les formules, les paramètres et les valeurs renvoyées.

## Installation

La version publiée s'installe avec `python -m pip install dstz`. Ce guide suit le code source du dépôt ; pour exécuter toutes les fonctionnalités nouvelles, installez la version courante depuis la racine du dépôt.

```bash
git clone https://github.com/ztxtech/dstz.git
cd dstz
python -m pip install -e .
```

Le paquet de base demande Python 3.9 ou plus et NumPy. Les extensions `plot`, `edl` et `torch` prennent aussi en charge Python 3.9 ou plus ; l'extension `jax` installe JAX 0.8.1 ou plus, qui exige Python 3.11 ou plus. Pour suivre tout le tutoriel, Python 3.12 est recommandé, avec les extensions installées selon les besoins.

| Usage | Python minimum | Commande d'installation |
| --- | --- | --- |
| Tracer et exporter des graphiques d'évidence | 3.9 | `python -m pip install -e '.[plot]'` |
| Calculer avec NumPy des pertes à fonctions spéciales | 3.9 | `python -m pip install -e '.[edl]'` |
| Entraînement PyTorch et lecture des données MAT à six vues | 3.9 | `python -m pip install -e '.[torch,edl]'` |
| Tableaux JAX et différentiation automatique | 3.11 | `python -m pip install -e '.[jax]'` |
| Exécuter tous les exemples de cette rubrique | 3.11 | `python -m pip install -e '.[plot,edl,torch,jax]'` |

## Première fusion

Le radar attribue une masse de 0.6 à la pluie et laisse le reste, 0.4, aux deux temps possibles. La station au sol dispose de 0.3 de masse soutenant le beau temps. Regardons d'abord le conflit entre les deux prévisions.

[![Les rapports du radar et de la station se recoupent de quatre façons. La pluie et le beau temps entrent en conflit avec une masse de 0.18.](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

```pycon
>>> from dstz import Element, Evidence, bel, ds_rule, pl
>>> from dstz.evpiece import conflict_mass
>>> rain, dry = Element({"雨"}), Element({"晴"})
>>> sky = Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conflict_mass(radar, station), 2)
0.18
>>> forecast = ds_rule(radar, station)
>>> round(bel(rain, forecast), 4), round(pl(rain, forecast), 4)
(0.5122, 0.8537)

```

Lorsque les deux sources sont indépendantes, on peut diviser la masse non vide par `1 − 0.18` avec la règle de Dempster. Après fusion, la masse qui soutient clairement la pluie vaut 0.5122. En comptant aussi les cas où la pluie n'est pas encore exclue, la borne supérieure atteint 0.8537.

## Lire l'API en parallèle de l'exemple

Depuis [l'usage de deux rapports indépendants](functions/evpiece/dual.md#usage-dstz.evpiece.dual.ds_rule), cliquez sur [l'API de `ds_rule`](../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule) pour vérifier point par point le `forecast = ds_rule(radar, station)` précédent.

| Ce que vous voulez vérifier | Quelle rubrique regarder | Comment lire cet appel |
| --- | --- | --- |
| Pourquoi ne passer que deux paramètres ? | `Parameters` | `ev1`, `ev2` reçoivent respectivement `radar`, `station`. `curItem` construit par défaut les éléments focaux avec `Element` et peut être omis. |
| Le résultat peut-il servir directement de probabilité de pluie ? | `Returns` | `forecast` est une nouvelle `Evidence`. Utilisez `forecast[rain]` pour lire la masse d'un élément focal, et `bel`, `pl` pour voir l'intervalle de soutien d'un événement. |
| Pourquoi le dénominateur est-il 0.82 ? | Formule et `References` | Remplacez la quantité de conflit `K = 0.18` dans `1 − K`. Ici, la masse totale de chacune des deux entrées vaut 1. |
| Et si les deux appareils sont complètement opposés ? | `Raises` | En cas de conflit total, le dénominateur est nul et `ds_rule` lève `ValueError`. On peut d'abord vérifier le conflit avec `conflict_mass`. |

Avec vos propres données, faites d'abord tourner `Examples` seul, vérifiez la sortie attendue sous l'invite, puis remplacez les entrées. Cliquez sur « Voir l'usage » pour revenir à la description opérationnelle de la même fonction.

## Continuer par tâche

Pour comprendre pourquoi les formules sont définies ainsi, lisez [Apprendre la théorie de l'évidence par la pratique](tutorial/index.md). Depuis [comment fusionner deux messages](tutorial/combination.md), vous verrez l'origine des quatre produits de masses ci-dessus, puis vous pourrez essayer dans [conflit et dépendance des sources](tutorial/conflict.md) le cas d'une même prévision transmise deux fois.

| Ce que vous voulez faire | Exemple |
| --- | --- |
| Comprendre Bel, Pl, BetP, comparer le traitement du conflit et tracer les intervalles | [Lire l'évidence à partir d'une prévision](evidence.md) |
| Passer de la table d'intersections à la multiplication élément par élément et fusionner par lots plusieurs rapports | [La méthode matricielle de Smets et la combinaison rapide](matrix.md) |
| Exprimer l'ordre et les relations de connexion, changer de bibliothèque de tableaux, calculer la quantité d'information | [Ensembles, permutations, graphes et backends numériques](structure.md) |
| Inférer l'état de la chaussée à partir du temps, ou prédire l'instant suivant | [Inférence multivariée et prédiction d'état](network.md) |
| Construire une évidence à partir d'une sortie de réseau, entraîner des modèles de classification, de régression et multivues | [Entraîner des modèles de classification et de régression évidentielle](learning.md) |
| Enregistrer des ensembles, des permutations, des graphes et des masses nulles explicites | [Enregistrer et restaurer une évidence avec JSON](serialization.md) |
| Aligner les conventions de conflit, de remise en cause et de transformation d'autres bibliothèques | [Migrer depuis d'autres bibliothèques d'évidence](coverage.md) |
| Soumettre un DOI d'article, voir les fonctions candidates et des exemples numériques | [Demander la reproduction d'un algorithme d'article](paper.md) |
