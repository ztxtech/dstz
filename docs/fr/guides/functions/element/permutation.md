# Préserver l'ordre des candidats

[`dstz.element.permutation` API](../../../api/element/permutation.md)

## Lister tous les classements non vides de deux candidats {#usage-dstz.element.permutation.permutation_set}

[`permutation_set` · Voir le principe et les paramètres](../../../api/element/permutation.md#dstz.element.permutation.permutation_set)

Pour considérer à la fois le choix d'un seul candidat et celui des deux, passez deux candidats et conservez les réglages par défaut.
L'exemple liste quatre résultats, où A en tête et B en tête comptent chacun pour un classement.
Pour représenter aussi un conflit, activez l'option de permutation vide.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import permutation_set
>>> s = {Element('A'), Element('B')}
>>> sorted(x.value for x in permutation_set(s))
[('A',), ('A', 'B'), ('B',), ('B', 'A')]

```

## Filtrer les candidats communs dans l'ordre de la liste principale {#usage-dstz.element.permutation.left_intersection}

[`left_intersection` · Voir le principe et les paramètres](../../../api/element/permutation.md#dstz.element.permutation.left_intersection)

Placez à gauche la liste dont il faut conserver le classement ; l'autre liste ne sert qu'au filtrage.
Dans le premier exemple, 3 reste avant 2 ; dans le second, les deux 1 sont supprimés parce que le côté droit ne les contient pas.
Si l'on échange les deux listes, l'ordre des éléments conservés peut changer.

```pycon
>>> from dstz.element.permutation import left_intersection
>>> left_intersection((1, 3, 2), (2, 3))
(3, 2)
>>> left_intersection((1, 1, 2), (2,))
(2,)

```

## Fusionner deux classements et repérer les ex æquo {#usage-dstz.element.permutation.order_code_intersection}

[`order_code_intersection` · Voir le principe et les paramètres](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection)

Les deux classements doivent être lus plusieurs fois : convertissez d'abord les itérateurs à usage unique en tuples.
Dans le premier exemple, la position fusionnée de c précède celle de b, d'où un seul résultat.
Dans le second, a et b sont ex æquo et l'on obtient deux candidats d'un seul élément ; il faut tenir compte des deux résultats lors de la répartition de la masse.

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('b', 'c'), ('c', 'a', 'b'))
[('c', 'b')]
>>> order_code_intersection('ab', 'ba')
[('a',), ('b',)]

```

## Implémentation interne

Ces fonctions auxiliaires sont fournies pour la lecture du code source et le débogage.

### Vérifier l'ordre des étiquettes avant le développement des permutations {#usage-dstz.element.permutation._raw_atoms}

[`_raw_atoms` · Voir le principe et les paramètres](../../../api/element/permutation.md#dstz.element.permutation._raw_atoms)

Lorsqu'un classement mêle des éléments enveloppés et des étiquettes brutes, vérifiez si les membres passés au constructeur de permutations ont été déballés.
L'exemple lit B, A, ce qui montre que le premier élément reste en tête après retrait de son enveloppe.
Si l'entrée est déjà un ensemble, il est impossible d'en reconstituer le classement initial.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import _raw_atoms
>>> _raw_atoms([Element('B'), 'A'])
['B', 'A']

```

### Retrouver les résultats multiples produits par des positions ex æquo {#usage-dstz.element.permutation.order_code_intersection.swap_key_value}

[`order_code_intersection.swap_key_value` · Voir le principe et les paramètres](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value)

Pour déboguer l'intersection par codes d'ordre, on peut déclencher l'étape de regroupement interne avec deux classements de couleurs complètement opposés.
Le rouge et le bleu tombent tous deux au code de position 1 ; comme le groupe ne choisit qu'une seule couleur à la fois, l'appel externe renvoie deux tuples d'un seul élément.
Cette étape a lieu à l'intérieur de la fonction ; on peut vérifier son effet de regroupement à partir des ordres candidats renvoyés.

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]

```
