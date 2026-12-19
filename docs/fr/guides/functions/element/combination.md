# Générer des ensembles et des sous-ensembles

[`dstz.element.combination` API](../../../api/element/combination.md)

## Fusionner les enregistrements d'un scalaire et d'un singleton {#usage-dstz.element.combination.focal_set}

[`focal_set` · Voir le principe et les paramètres](../../../api/element/combination.md#dstz.element.combination.focal_set)

Des sources différentes peuvent écrire une même couleur comme une chaîne ou comme un ensemble à un élément ; unifiez la représentation avant d'agréger les masses.
L'exemple confirme que red devient un ensemble contenant une seule couleur.
Avec une permutation, il faut d'abord décider si l'ordre est abandonné, puis convertir explicitement.

```pycon
>>> from dstz.element.combination import focal_set
>>> focal_set('red') == {'red'}
True

```

## Distinguer les candidats encore à départager des événements simultanés {#usage-dstz.element.combination.ternary_features}

[`ternary_features` · Voir le principe et les paramètres](../../../api/element/combination.md#dstz.element.combination.ternary_features)

Fixez l'ordre des propositions et générez les caractéristiques des sommets élément focal par élément focal. Si l'on sait que A et B sont vrais en même temps, attribuez directement 1 aux deux.
L'enregistrement ci-dessous signifie que A et B restent à départager et que C est déjà exclu.

```pycon
>>> from dstz.element.combination import ternary_features
>>> ternary_features('ABC', {'A', 'B'})
{'A': 0, 'B': 0, 'C': -1}
>>> ternary_features('ABC', 'A')
{'A': 1, 'B': -1, 'C': -1}

```

## Construire la table de vérité ternaire complète {#usage-dstz.element.combination.ternary_codes}

[`ternary_codes` · Voir le principe et les paramètres](../../../api/element/combination.md#dstz.element.combination.ternary_codes)

Fixez d'abord l'ordre des propositions, puis associez chaque ligne codée aux propositions. Pour deux tests, il y a neuf enregistrements, y compris les cas où les deux sont détectés, où les deux sont écartés et où l'un des résultats est semi-vrai.

```pycon
>>> from dstz.element.combination import ternary_codes
>>> list(ternary_codes(1))
[(-1,), (0,), (1,)]
>>> len(list(ternary_codes(2)))
9

```

## Vérifier combien d'états contient chaque élément focal de la distribution d'entropie maximale {#usage-dstz.element.combination.max_deng_codes}

[`max_deng_codes` · Voir le principe et les paramètres](../../../api/element/combination.md#dstz.element.combination.max_deng_codes)

Fixez la taille du cadre, appliquez position par position la règle qui exclut −1 et conservez les atomes associés à 0 et à 1.
Avec deux atomes, il y a cinq encodages équiprobables, dont trois se projettent sur le même ensemble à deux éléments.

```pycon
>>> from dstz.element.combination import max_deng_codes
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]

```

## Préparer des étiquettes alphabétiques pour un petit calcul à la main {#usage-dstz.element.combination.simple_space}

[`simple_space` · Voir le principe et les paramètres](../../../api/element/combination.md#dstz.element.combination.simple_space)

Pour calculer trois hypothèses mutuellement exclusives, il suffit de passer le nombre d'hypothèses pour obtenir des étiquettes faciles à écrire.
L'exemple trie avant d'afficher A, B et C ; l'ensemble d'origine n'a pas d'ordre fixe.
Pour un indice de vecteur, conservez cet ordre trié.

```pycon
>>> from dstz.element.combination import simple_space
>>> sorted(str(x) for x in simple_space(3))
['A', 'B', 'C']

```

## Lister les événements candidats, ensemble vide compris {#usage-dstz.element.combination.powerset}

[`powerset` · Voir le principe et les paramètres](../../../api/element/combination.md#dstz.element.combination.powerset)

Pour vérifier le conflit produit par une combinaison, placez deux atomes dans le même cadre et activez l'option de l'ensemble vide.
Dans l'exemple, les quatre termes désignent dans l'ordre l'ensemble vide, A seul, l'ensemble formé des deux, et B seul.
Le premier terme s'affiche comme un tuple vide à cause du tri ; l'élément focal réel stocke bien un ensemble.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import powerset
>>> s = {Element('A'), Element('B')}
>>> sorted(tuple(sorted(x.value)) for x in powerset(s, allow_empty=True))
[(), ('A',), ('A', 'B'), ('B',)]

```

## Implémentation interne

Ces fonctions auxiliaires sont fournies pour la lecture du code source et le débogage.

### Dépanner des membres de sous-ensembles emballés deux fois {#usage-dstz.element.combination._raw_atoms}

[`_raw_atoms` · Voir le principe et les paramètres](../../../api/element/combination.md#dstz.element.combination._raw_atoms)

Quand on mélange des atomes construits à la main et des éléments produits par l'outil, on peut inspecter les valeurs intermédiaires avant de composer le sous-ensemble.
Dans l'exemple, A perd une couche d'emballage et B est conservé tel quel ; l'ensemble construit ensuite se compare directement aux étiquettes d'origine.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import _raw_atoms
>>> _raw_atoms([Element('A'), 'B'])
['A', 'B']

```
