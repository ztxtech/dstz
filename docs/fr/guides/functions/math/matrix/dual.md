# Combiner et rétracter des preuves avec des matrices

[`dstz.math.matrix.dual` API](../../../../api/math/matrix/dual.md)

## Vérifier une règle de combinaison avec une matrice personnalisée {#usage-dstz.math.matrix.dual.matrix_rule}

[`matrix_rule` · Voir le principe et les paramètres](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule)

Passez l'ordre des atomes de la matrice tel quel à `fod`. L'exemple utilise `get_qfrm(2)` pour vérifier la conjonction :
lisez d'abord le conflit `0.75` et le `0.25` laissé pour `A`, puis placez le résultat en premier et fixez `mul=False` pour retirer la seconde pièce d'évidence.
La seconde pièce d'évidence conserve `0.25` pour l'univers ; chaque somme sur les sur-ensembles est donc supérieure à zéro, et le retrait permet de retrouver la première pièce d'évidence.
Si elle ne soutient que `B`, la conjonction ne permet plus de distinguer si la première pièce d'évidence soutenait `A` ou l'ensemble vide. En présence de `0/0`, on n'obtient qu'une solution candidate.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.const import get_qfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> matrix, frame = get_qfrm(2), ['A', 'B']
>>> result = matrix_rule(first, second, matrix, frame)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)
>>> matrix_rule(result, second, matrix, frame, mul=False) == first
True

```

## Conserver le désaccord entre deux appareils {#usage-dstz.math.matrix.dual.conjunctive_rule}

[`conjunctive_rule` · Voir le principe et les paramètres](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule)

Lorsque deux appareils évaluent indépendamment une même cible, on peut d'abord calculer la conjonction pour voir la quantité d'évidence contradictoire.
Dans l'exemple, le premier ne soutient que `A`, le second attribue `0.75` à `B` et laisse le reste possible pour `A` ou `B`.
Le `0.75` sur l'ensemble vide dans le résultat est le conflit, et la masse laissée à `A` vaut `0.25`.
Si une normalisation supplémentaire par la masse non vide est nécessaire, envisagez `dstz.ds_rule`.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import conjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> result = conjunctive_rule(first, second)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)

```

## Retirer un appareil d'un résultat conjonctif {#usage-dstz.math.matrix.dual.de_conjunctive_rule}

[`de_conjunctive_rule` · Voir le principe et les paramètres](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule)

Lorsqu'un appareil doit être recalibré, on peut d'abord retirer l'évidence qu'il a contribuée auparavant. Passez le résultat conjonctif qui conserve le conflit à
`ev1`, et l'évidence de l'appareil d'origine à `ev2`. L'exemple retrouve une masse `1.0` sur `A` pour l'autre appareil.
Ici `ev2` attribue `0.25` à l'univers, de sorte que chaque somme sur les sur-ensembles est non nulle. Si une somme sur les sur-ensembles est nulle,
plusieurs pièces d'évidence peuvent produire le même résultat même si le conflit est conservé. Si seul le résultat normalisé a été enregistré, la quantité de conflit d'origine
est déjà perdue. Dans ces deux cas, il est recommandé de recalculer à partir des données brutes.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> combined = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> known = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> de_conjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## Regrouper les candidats soutenus par au moins un appareil {#usage-dstz.math.matrix.dual.disjunctive_rule}

[`disjunctive_rule` · Voir le principe et les paramètres](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule)

Lorsque l'on sait seulement qu'au moins un appareil est fiable sans pouvoir dire lequel, on peut conserver les candidats proposés des deux côtés.
Dans l'exemple, le premier ne choisit que `A`, le second choisit `B` ou autorise les deux. Après combinaison, la masse de `{'A', 'B'}` vaut `1.0`,
ce qui signifie que les deux candidats ne sont pas encore distinguables ; on ne peut pas en conclure qu'ils comptent chacun pour moitié.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import disjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> disjunctive_rule(first, second)[Element({'A', 'B'})]
1.0

```

## Restaurer l'autre pièce d'évidence à partir d'une union de candidats {#usage-dstz.math.matrix.dual.de_disjunctive_rule}

[`de_disjunctive_rule` · Voir le principe et les paramètres](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule)

Lorsque l'allocation d'origine d'une source et le résultat disjonctif des deux sources sont connus, passez-les dans l'ordre « résultat, source connue ».
Dans l'exemple, la source connue possède une masse `0.25` sur l'ensemble vide, qui conserve l'information nécessaire pour distinguer l'autre pièce d'évidence,
et permet donc de restaurer une masse `1.0` sur `A`. Si les sommes sur les sous-ensembles de la source connue contiennent un zéro, il vaut mieux conserver aussi l'enregistrement d'origine.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_disjunctive_rule
>>> combined = Evidence({Element({'A'}): 0.25, Element({'A', 'B'}): 0.75})
>>> known = Evidence({Element(set()): 0.25, Element({'B'}): 0.75})
>>> de_disjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## Implémentation interne

Ces fonctions auxiliaires sont fournies pour la lecture du code source et le débogage.

### Diagnostiquer les composantes nulles d'une combinaison inverse {#usage-dstz.math.matrix.dual._combine}

[`_combine` · Voir le principe et les paramètres](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine)

Lors du débogage de `matrix_rule`, observez d'abord les deux tableaux transformés. Placez la valeur déjà combinée à gauche,
le facteur connu à droite et passez `False`. Dans l'exemple, le premier terme donne `0.5`,
tandis que les deux nombres du second terme sont nuls, et le zéro renvoyé n'est qu'une valeur candidate. Pour travailler sur l'évidence d'origine, appelez directement la fonction de combinaison inverse correspondante.

```pycon
>>> from dstz.math.backend import as_array
>>> from dstz.math.matrix.dual import _combine
>>> _combine(as_array([1, 0]), as_array([2, 0]), False).tolist()
[0.5, 0.0]

```

### Déterminer si un résultat d'inversion peut servir d'allocation de masse {#usage-dstz.math.matrix.dual._positive_masses}

[`_positive_masses` · Voir le principe et les paramètres](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses)

Lors de l'examen d'un résultat d'inversion, passez l'ordre d'atomes d'origine. Dans l'exemple, les deux positions représentent respectivement l'ensemble vide et `{'A'}`,
et la distribution renvoyée ne conserve que le second, de masse `1.0`. Si une valeur négative dépasse la tolérance, revérifiez la matrice et le facteur connu ;
prendre directement la valeur absolue modifierait l'allocation de masse.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.dual import _positive_masses
>>> _positive_masses([0, 1], ['A'])[Element({'A'})]
1.0

```

### Vérifier la transformée choisie par une règle de combinaison {#usage-dstz.math.matrix.dual._standard_rule}

[`_standard_rule` · Voir le principe et les paramètres](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule)

Lors du débogage d'une règle standard, commencez par une pièce d'évidence ne soutenant que `A` comme autocontrôle. La conjonction utilise `commonality`
et passe `True` ; les deux entrées étant toutes deux `A`, le résultat doit rester inchangé. Pour les données réelles, appelez directement
`conjunctive_rule` ou `disjunctive_rule`, qui choisissent la transformée.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import _standard_rule
>>> source = Evidence({Element({'A'}): 1.0})
>>> _standard_rule(source, source, 'commonality', True) == source
True

```
