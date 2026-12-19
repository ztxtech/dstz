# Calculer l'entropie, le contenu informationnel et les moments

[`dstz.math.stat.moment` API](../../../../api/math/stat/moment.md)

## Calculer la moyenne pondérée du carré du contenu informationnel {#usage-dstz.math.stat.moment.high_order_moment}

[`high_order_moment` · Voir le principe et les paramètres](../../../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment)

Pour donner plus de poids dans la statistique aux éléments focaux de fort contenu informationnel, on peut choisir le contenu informationnel comme fonction de valeur et fixer l'ordre à 2.
Dans l'exemple, les contenus informationnels des trois éléments focaux valent respectivement 1, 2 et 2 ; après élévation au carré du nombre de bits et pondération par la masse, on obtient 2.5.
Si l'on s'intéresse aux fluctuations du contenu informationnel autour de la moyenne, utiliser information_var, qui soustrait d'abord la moyenne.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import high_order_moment, information_content
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> high_order_moment(ev, information_content, 2)
2.5
>>> high_order_moment({}, information_content, 1)
0

```

## Mesurer l'incertitude tant que les classes candidates ne sont pas distinguées {#usage-dstz.math.stat.moment.deng_entropy}

[`deng_entropy` · Voir le principe et les paramètres](../../../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy)

Lorsqu'un enregistrement permet seulement de déterminer que la classe se situe entre A et B, on place toute la masse sur l'ensemble contenant les deux.
Cet ensemble a trois sous-ensembles non vides ; même avec un seul élément focal, l'entropie de Deng vaut donc environ 1.585 bit.
Supprimez avant l'entrée les termes de masse nulle ; sinon, le calcul du contenu informationnel d'un seul élément focal lève une erreur.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import deng_entropy
>>> round(deng_entropy({Element({'A', 'B'}): 1.0}), 4)
1.585
>>> deng_entropy({})
0

```

## Calculer directement l'entropie de Deng maximale à partir du nombre d'atomes {#usage-dstz.math.stat.moment.max_deng_entropy}

[`max_deng_entropy` · Voir le principe et les paramètres](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy)

Pour comparer l'entropie d'une preuve ensembliste à sa borne supérieure théorique, passer le nombre d'atomes de tout le cadre.
Trois atomes correspondent à 19 états de masse égale. Si l'on veut aussi la masse optimale de chaque ensemble, on peut appeler `max_deng_entropy_distribution` sur un petit cadre.

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy
>>> [round(max_deng_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 2.3219, 4.2479]

```

## Comparer la dispersion de la masse entre éléments focaux {#usage-dstz.math.stat.moment.shannon_entropy}

[`shannon_entropy` · Voir le principe et les paramètres](../../../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy)

Si l'on s'intéresse seulement au nombre d'options distinctes qui reçoivent de la masse et à l'égalité de leur part, on traite chaque option comme une clé.
Dans l'exemple ci-dessous, deux singletons reçoivent chacun la moitié, l'entropie vaut 1 bit.
Si l'on place plutôt toute la masse sur le même ensemble contenant les deux classes, il ne reste qu'une option et l'entropie tombe à zéro.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import shannon_entropy
>>> shannon_entropy({Element('A'): 0.5, Element('B'): 0.5})
1.0

```

## Quantifier combien de choix chaque preuve laisse encore {#usage-dstz.math.stat.moment.nonspecificity}

[`nonspecificity` · Voir le principe et les paramètres](../../../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity)

Lorsqu'un annotateur ne peut fournir qu'un ensemble d'étiquettes alternatives, on place ces étiquettes dans le même ensemble et on conserve la masse globale du groupe.
Dans l'exemple, toute la masse pointe vers un ensemble à deux choix, la non-spécificité vaut 1 bit.
Si on la répartit en deux singletons de masse égale, chaque preuve ne laisse plus qu'un choix et cet indicateur devient nul.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import nonspecificity
>>> nonspecificity({Element({'A', 'B'}): 1.0})
1.0

```

## Évaluer l'incertitude dans une preuve d'ordre {#usage-dstz.math.stat.moment.rps_entropy}

[`rps_entropy` · Voir le principe et les paramètres](../../../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy)

Lorsqu'on enregistre un résultat de classement, on conserve l'ordre à l'aide d'un tuple et on attribue séparément une masse aux ordres opposés.
Dans l'exemple, toute la masse tombe sur le tuple où A précède B ; ces deux atomes forment deux permutations à un élément et deux permutations complètes.
Les quatre états internes correspondent à 2 bits ; le calcul n'a pas besoin de décomposer manuellement cet enregistrement en quatre.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import rps_entropy
>>> rps_entropy({Element(('A', 'B')): 1.0})
2.0

```

## Calculer la borne supérieure d'entropie en conservant l'ordre des permutations {#usage-dstz.math.stat.moment.max_rps_entropy}

[`max_rps_entropy` · Voir le principe et les paramètres](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy)

Entrer le nombre total d'atomes pouvant participer à un classement. Avec trois atomes, le total des états internes groupés par longueur vaut `3 × 1 + 6 × 4 + 6 × 15 = 117`. Pour voir la masse optimale de chaque ordre, on peut appeler `max_rps_entropy_distribution` sur un petit cadre.

```pycon
>>> from dstz.math.stat.moment import max_rps_entropy
>>> [round(max_rps_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 3.3219, 6.8704]

```

## Vérifier à quel point le contenu informationnel des différents éléments focaux diffère {#usage-dstz.math.stat.moment.information_var}

[`information_var` · Voir le principe et les paramètres](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

Pour comparer deux distributions de contenu informationnel moyen voisin, vérifiez d'abord que chaque somme de masses vaut 1, puis comparez la variance du contenu informationnel.
Dans l'exemple, les contenus informationnels des trois singletons valent 1, 2 et 2 bits, chacun à un demi-bit de la moyenne pondérée 1.5, d'où une variance de 0.25 bit².
Une correspondance vide renvoie aussi zéro ; en présence d'une variance nulle, vérifiez donc d'abord que l'entrée contient bien des données.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_var
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> information_var(ev)
0.25
>>> information_var({})
0

```

## Comparer le contenu informationnel d'un événement singleton et d'un événement ordonné {#usage-dstz.math.stat.moment.information_content}

[`information_content` · Voir le principe et les paramètres](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_content)

Déterminez d'abord quels états internes compter, puis passez la masse de cet élément focal dans la distribution d'origine.
À masse égale de 0.5, le singleton A n'a qu'un état interne, son contenu informationnel vaut 1 bit.
Pour A et B ordonnés, en choisissant le générateur de permutations, quatre états internes font passer le contenu informationnel à 3 bits ; en gardant l'ensemble des parties par défaut, un ordre serait omis.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_content
>>> information_content(Element('A'), 0.5)
1.0
>>> from dstz.element.permutation import permutation_set
>>> information_content(Element(('A', 'B')), 0.5, event_generator=permutation_set)
3.0

```

## Repérer les éléments focaux de contenu informationnel supérieur à la moyenne de la distribution {#usage-dstz.math.stat.moment.central_information_content}

[`central_information_content` · Voir le principe et les paramètres](../../../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content)

On extrait l'élément focal et sa masse de la même allocation, en conservant la distribution complète pour calculer la moyenne.
Avec un seul singleton, l'écart est nul. Dans le second exemple, le contenu informationnel de A vaut 1 bit, inférieur à la moyenne 1.5, le résultat est donc moins 0.5 bit.
Pour sélectionner les entrées de contenu informationnel supérieur à la moyenne, il suffit de garder les éléments focaux d'écart positif.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import central_information_content
>>> central_information_content(Element('A'), 1, {Element('A'): 1})
0.0
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> central_information_content(Element('A'), 0.5, ev)
-0.5

```

## Implémentation interne

Ces fonctions auxiliaires sont fournies pour la lecture du code source et le débogage.

### Vérifier le domaine d'entrée de l'entropie maximale {#usage-dstz.math.stat.moment._check_frame_size}

[`_check_frame_size` · Voir le principe et les paramètres](../../../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size)

On compte d'abord le nombre d'atomes distincts dans les données avant de calculer la borne supérieure. Avec un seul atome, il subsiste un état réalisable ; un cadre vide ne possède aucun élément focal non vide auquel attribuer une masse positive.

```pycon
>>> from dstz.math.stat.moment import _check_frame_size
>>> _check_frame_size(1) is None
True

```

### Repérer les entrées de masse nulle ignorées lors du calcul d'entropie {#usage-dstz.math.stat.moment._positive_items}

[`_positive_items` · Voir le principe et les paramètres](../../../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items)

Lors du débogage de fonctions statistiques, parcourir ce générateur interne montre quelles entrées participent réellement à la somme.
Dans l'exemple, A a une masse nulle et seul B de masse 1 est produit ; une correspondance vide ne produit aucun élément.
Pour vérifier l'ensemble des données, il faut parcourir jusqu'au bout : une valeur illégale dans une entrée ultérieure ne lève une erreur qu'à sa lecture.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import _positive_items
>>> ev = {Element('A'): 0.0, Element('B'): 1.0}
>>> [(key.value, mass) for key, mass in _positive_items(ev)]
[('B', 1.0)]
>>> list(_positive_items({}))
[]

```

### Vérifier le nombre d'états internes d'un élément focal de permutation {#usage-dstz.math.stat.moment._rps_state_count}

[`_rps_state_count` · Voir le principe et les paramètres](../../../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count)

Passer le nombre d'atomes distincts de l'élément focal. Trois atomes forment respectivement 3 permutations à un élément, 6 permutations à deux éléments et 6 permutations complètes, soit 15 au total.

```pycon
>>> from dstz.math.stat.moment import _rps_state_count
>>> [_rps_state_count(k) for k in range(4)]
[0, 1, 4, 15]

```
