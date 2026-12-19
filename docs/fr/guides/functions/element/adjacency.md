# Encoder et reconstruire des permutations avec des matrices d'adjacence

[`dstz.element.adjacency` API](../../../api/element/adjacency.md)

## Enregistrer un classement partiel dans un cadre fixe {#usage-dstz.element.adjacency.encode_adjacency}

[`encode_adjacency` · Voir le principe et les paramètres](../../../api/element/adjacency.md#dstz.element.adjacency.encode_adjacency)

Tous les classements partagent le même ordre de lignes et de colonnes. Dans l'exemple, B précède A, donc la deuxième ligne, première colonne vaut 1.

```pycon
>>> from dstz.element.adjacency import encode_adjacency
>>> encode_adjacency(('B', 'A'), ('A', 'B')).tolist()
[[1.0, 0.0], [1.0, 1.0]]

```

## Restaurer un classement à partir d'une matrice d'adjacence {#usage-dstz.element.adjacency.decode_adjacency}

[`decode_adjacency` · Voir le principe et les paramètres](../../../api/element/adjacency.md#dstz.element.adjacency.decode_adjacency)

Passer les labels dans l'ordre de lignes et de colonnes utilisé à l'encodage. Si la matrice n'a qu'un seul nœud actif, le décodage donne une permutation à un seul élément.

```pycon
>>> from dstz.element.adjacency import decode_adjacency
>>> decode_adjacency([[0, 0], [0, 1]], ('A', 'B')).value
('B',)

```

## Écarter les encodages de permutation invalides {#usage-dstz.element.adjacency.is_valid_adjacency}

[`is_valid_adjacency` · Voir le principe et les paramètres](../../../api/element/adjacency.md#dstz.element.adjacency.is_valid_adjacency)

Dans l'exemple, les deux éléments apparaissent mais ne sont pas reliés, l'ordre ne peut donc être déterminé. Pour connaître la raison précise, appeler directement la fonction de décodage.

```pycon
>>> from dstz.element.adjacency import is_valid_adjacency
>>> is_valid_adjacency([[1, 0], [0, 1]])
False

```

## Supprimer des candidats au milieu d'un classement {#usage-dstz.element.adjacency.restrict_adjacency}

[`restrict_adjacency` · Voir le principe et les paramètres](../../../api/element/adjacency.md#dstz.element.adjacency.restrict_adjacency)

Après avoir choisi le premier et le troisième élément, la nouvelle matrice reliant directement ces deux éléments se trouve en première ligne, troisième colonne.

```pycon
>>> from dstz.element.adjacency import encode_adjacency, restrict_adjacency
>>> matrix = encode_adjacency('ABC', 'ABC')
>>> restrict_adjacency(matrix, [[1, 0, 0], [0, 0, 0], [0, 0, 1]]).tolist()[0]
[1.0, 0.0, 1.0]

```

## Distinguer l'égalité des membres de l'égalité de l'ordre {#usage-dstz.element.adjacency.adjacency_contains}

[`adjacency_contains` · Voir le principe et les paramètres](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_contains)

Dans l'exemple, les deux membres figurent dans le classement d'origine, mais dans l'ordre inverse. Pour ne vérifier que les membres, passer `ordered=False`.

```pycon
>>> from dstz.element.adjacency import adjacency_contains, encode_adjacency
>>> adjacency_contains(encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC'))
False

```

## Décider quel classement les candidats communs reprennent {#usage-dstz.element.adjacency.adjacency_intersection}

[`adjacency_intersection` · Voir le principe et les paramètres](../../../api/element/adjacency.md#dstz.element.adjacency.adjacency_intersection)

Le côté gauche place A avant C, le côté droit dans l'ordre inverse. L'intersection à droite donne C, A.

```pycon
>>> from dstz.element.adjacency import adjacency_intersection, decode_adjacency, encode_adjacency
>>> a, b = encode_adjacency('ABC', 'ABC'), encode_adjacency('CA', 'ABC')
>>> decode_adjacency(adjacency_intersection(a, b, side='right'), 'ABC').value
('C', 'A')

```

## Implémentation interne

Ces fonctions auxiliaires sont fournies pour la lecture du code source et le débogage.

### Vérifier les labels d'une permutation {#usage-dstz.element.adjacency._labels}

[`_labels` · Voir le principe et les paramètres](../../../api/element/adjacency.md#dstz.element.adjacency._labels)

Passer un élément focal de permutation à cette fonction pour lire son ordre d'origine. Le cadre est vérifié par les mêmes règles.

```pycon
>>> from dstz import Element
>>> from dstz.element.adjacency import _labels
>>> _labels(Element(('B', 'A')))
('B', 'A')

```

### Lire les entrées brutes d'une matrice discrète {#usage-dstz.element.adjacency._binary_square}

[`_binary_square` · Voir le principe et les paramètres](../../../api/element/adjacency.md#dstz.element.adjacency._binary_square)

Vérifier les valeurs brutes avant d'extraire les arêtes, pour éviter d'arrondir un décimal et de prendre à tort un chemin pour valide.

```pycon
>>> from dstz.element.adjacency import _binary_square
>>> _binary_square(((1, 0), (0, 0)))
[[1, 0], [0, 0]]

```
