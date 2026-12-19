# Architecture et extension

## Quels modules traverse une preuve

Prenons l'exemple de deux prévisions météorologiques : `Element({"雨"})` détermine le sens d'un événement, `Evidence` enregistre la masse qu'il reçoit. `ds_rule` intersecte les éléments focaux, cumule les produits de masses, puis normalise par la somme des masses non vides. Si l'on passe aux permutations, l'ordre conservé est déterminé par l'intersection des permutations. Les étapes qui combinent les masses restent réutilisables.

| Responsabilité | Module | Convention à préserver lors de l'extension |
| --- | --- | --- |
| Événements et distributions | [atom](../api/core/atom.md), [distribution](../api/core/distribution.md) | La valeur d'une clé détermine l'égalité. Ne pas modifier une clé après son insertion dans un dictionnaire. Les poids sont des flottants, chaque algorithme vérifie ses propres exigences de normalisation |
| Structures d'éléments focaux | [combination](../api/element/combination.md), [permutation](../api/element/permutation.md), [graph](../api/element/graph.md) | Ensembles, permutations et graphes ont des valeurs vides et des opérations d'intersection différentes. Les atomes tuples d'un cadre produit sont placés dans un ensemble |
| Opérations sur les preuves | [evpiece](../api/evpiece/index.md) | Les opérations unaires et binaires réutilisent `combine_focals`. La conservation, la normalisation ou la redistribution du conflit sont décidées par la règle |
| Représentation numérique | [transforms](../api/math/matrix/transforms.md), [backend](../api/math/backend.md) | Le dernier axe du tableau encode les sous-ensembles dans un même ordre d'atomes, les axes antérieurs servent aux lots. Les différences entre bibliothèques numériques sont concentrées dans le backend |
| Apprentissage | [EDL](../api/edl.md), [ENN](../api/enn.md), [ECM](../api/clustering.md) | Distinguer trois sorties : preuve catégorielle, masse sur une classe plus l'ensemble complet, masse sur le treillis complet |
| Sauvegarde et tracé | [serialization](../api/serialization.md), [visualization](../api/visualization.md) | JSON enregistre le type des éléments focaux et les poids. Le tracé charge Matplotlib à la demande |

## Comment ajouter un backend numérique

Les algorithmes sur tableaux obtiennent l'espace de noms de tableaux, la conversion en double précision et les fonctions spéciales via `dstz.math.backend`. Le backend courant est stocké dans un `ContextVar`, et `use_backend` restaure le choix précédent à la sortie. Même si le bloc de code lève une exception, le réglage extérieur reste en vigueur.

```pycon
>>> from dstz import get_backend, use_backend
>>> from dstz.math.matrix.transforms import combine_vectors
>>> with use_backend("numpy"):
...     result = combine_vectors([0.0, 0.6, 0.0, 0.4], [0.0, 0.0, 0.3, 0.7])
...     print([round(value, 2) for value in result.tolist()])
[0.18, 0.42, 0.12, 0.28]
>>> get_backend()
'numpy'

```

Pour ajouter un backend, enregistrer son nom dans `dstz/math/backend.py` et traiter dans le même module les différences d'appareil, de précision, de diffusion (broadcasting) et de fonctions spéciales. Les algorithmes de plus haut niveau qui utilisent les opérateurs communs n'ont pas à changer. `tests/test_backend.py` vérifie les emplacements d'import des bibliothèques numériques dans le paquet, la restauration du contexte et la cohérence entre résultats creux et résultats de tableaux. Un nouveau backend doit encore ajouter les tests de gradient et de lots correspondants.

`Evidence` creux stocke des flottants Python. `mass_vector` l'encode en tableau, et `from_mass_vector` ainsi que `edl.to_evidence` convertissent un résultat unique en objet. La perte d'entraînement doit utiliser directement le tenseur ; après conversion en objet, la rétropropagation n'est plus possible le long de ce chemin.

## Comment l'élimination locale préserve le conflit

[L'inférence sur réseau](../api/evpiece/network.md) représente un élément focal multivarié comme un ensemble d'affectations autorisées. Pour éliminer une variable, on joint d'abord les facteurs qui contiennent cette variable, on exige l'égalité de toutes les colonnes de même nom, puis on supprime cette colonne et on fusionne les éléments focaux de même projection. Les variables sont traitées dans l'ordre de première apparition, et les valeurs renvoyées sont ordonnées selon la requête.

Un composant indépendant auquel il ne reste aucune colonne a encore deux résultats possibles. `{()}` signifie qu'une affectation compatible existe, l'ensemble vide qu'il n'en existe aucune. Supprimer le composant sous-estime le conflit. Lorsqu'on exige les masses brutes, la jointure utilise le produit des masses. Lorsqu'on exige une normalisation, l'ensemble vide ne peut redevenir non vide et peut être écarté à l'avance. Les chemins non vides cumulent dans le domaine logarithmique, puis on soustrait le logarithme de la masse maximale avant d'exponentier, ce qui évite de classer à tort comme nulle une masse compatible extrêmement petite.
