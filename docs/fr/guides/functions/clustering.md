# Regroupement évidentiel

[`dstz.clustering` API](../../api/clustering.md)

## Trouver un échantillon situé exactement entre deux centres d'amas {#usage-dstz.clustering.ECMResult}

[`ECMResult` · Voir le principe et les paramètres](../../api/clustering.md#dstz.clustering.ECMResult)

Confirmez d'abord que le regroupement a convergé, puis inspectez la masse de chaque ligne par sous-ensemble d'amas.
Dans l'exemple ci-dessous, l'échantillon intermédiaire tombe exactement à la position moyenne des deux centres, et la dernière colonne vaut 1, ce qui signifie que toute la masse va à l'ensemble formé de ces deux amas.
Si vous devez conserver ce type d'appartenance ambiguë, sauvegardez aussi la colonne combinée ; ne prenez pas seulement le maximum des deux premières colonnes mono-amas.

```pycon
>>> from dstz.clustering import ECMResult, evidential_cmeans
>>> result: ECMResult = evidential_cmeans([[0], [1], [2]], [[0], [2]])
>>> result.converged, result.centers.tolist()
(True, [[0.0], [2.0]])
>>> result.masses[1].tolist()
[0.0, 0.0, 0.0, 1.0]

```

## Vérifier l'affectation du regroupement avec deux centres connus {#usage-dstz.clustering.evidential_cmeans}

[`evidential_cmeans` · Voir le principe et les paramètres](../../api/clustering.md#dstz.clustering.evidential_cmeans)

Organisez d'abord les échantillons et les centres initiaux en matrices comptant un point par ligne et une caractéristique par colonne, puis choisissez la distance d'aberration selon l'échelle des caractéristiques.
Dans l'exemple, les deux échantillons coïncident chacun avec un centre ; chaque ligne n'a donc de masse 1 que sur l'amas simple correspondant.
La première mise à jour ne produit aucun déplacement, l'objectif est nul et l'indicateur de convergence vaut true. Si des données réelles portent une masse importante sur l'ensemble vide, vérifiez si la distance d'aberration n'a pas été fixée trop petite.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> result = evidential_cmeans([[0], [2]], [[0], [2]])
>>> result.masses.tolist()
[[0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0]]
>>> result.objective, result.iterations, result.converged
(0.0, 1, True)

```
