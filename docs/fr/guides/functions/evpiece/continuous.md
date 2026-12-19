# Représenter et combiner des preuves continues avec des intervalles

[`dstz.evpiece.continuous` API](../../../api/evpiece/continuous.md)

## Décrire une plage de mesure par la distribution des extrémités {#usage-dstz.evpiece.continuous.IntervalEvidence}

[`IntervalEvidence` · Voir le principe et les paramètres](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence)

Si chaque mesure ne donne qu'une plage, déterminez d'abord les bornes inférieure et supérieure de toutes les extrémités possibles, puis décrivez par une fonction la densité d'apparition des différents couples d'extrémités. L'exemple limite les extrémités à `[0, 1]` ; l'extrémité gauche ne peut pas dépasser la droite, donc l'aire de la zone admissible vaut `0.5` et la densité uniforme doit valoir `2`.
`bel(0, 0.5)` renvoie `0.25`, soit un quart des intervalles entièrement contenus dans la moitié gauche.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(0, 0.5), 6)
0.25

```

## Régler la précision d'intégration d'une densité lisse {#usage-dstz.evpiece.continuous.IntervalEvidence.\_\_init\_\_}

[`IntervalEvidence.__init__` · Voir le principe et les paramètres](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__)

Calculez d'abord avec la valeur par défaut `panels=2`, puis doublez le nombre de segments et comparez si le résultat de requête qui vous intéresse est stable.
Chaque segment estime l'erreur par Gauss–Kronrod et se subdivise de façon adaptative. À la construction, seuls les points d'échantillonnage et les trois sommets sont vérifiés ; un pic étroit ou une valeur localement négative peut échapper au contrôle.
L'exemple porte le domaine de support à `[0, 2]` ; l'aire admissible des couples d'extrémités devient `2`, et une densité constante de `0.5` est nécessaire pour que la masse totale vaille `1`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 2, lambda l, r: 0.5, panels=3)
>>> round(e.bel(0, 2), 8)
1.0

```

## Distinguer densité et masse d'intervalle {#usage-dstz.evpiece.continuous.IntervalEvidence.density}

[`IntervalEvidence.density` · Voir le principe et les paramètres](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density)

Pour vérifier une fonction de densité personnalisée, passez un couple d'extrémités. L'exemple renvoie `2.0` en `(0.2, 0.8)`.
Une densité peut dépasser 1 alors que la probabilité d'un couple d'extrémités donné reste nulle. Pour calculer la masse tombant dans une plage, utilisez `bel`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda l, r: 2).density(0.2, 0.8)
2.0

```

## Calculer la masse entièrement contenue dans la plage visée {#usage-dstz.evpiece.continuous.IntervalEvidence.bel}

[`IntervalEvidence.bel` · Voir le principe et les paramètres](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel)

Utilisez `bel` lorsqu'on exige que toute la plage de mesure soit comprise dans l'intervalle autorisé. L'exemple interroge `[-1, 0.5]` ; les extrémités ne peuvent être que dans `[0, 1]`, donc la plage effective est `[0, 0.5]`. La valeur `0.25` renvoyée
ne compte que les intervalles dont les deux extrémités sont dans cette plage ; ceux qui franchissent `0.5` ne sont pas comptés.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(-1, 0.5), 6)
0.25

```

## Calculer la masse ayant au moins un point commun avec la requête {#usage-dstz.evpiece.continuous.IntervalEvidence.pl}

[`IntervalEvidence.pl` · Voir le principe et les paramètres](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl)

Pour savoir si la plage de mesure peut contenir une valeur, passez-la comme les deux extrémités de la requête.
Dans l'exemple, la moitié des intervalles couvrent `0.5`, donc `pl(0.5, 0.5)` renvoie `0.5`.
Pour les mêmes données, `bel(0.5, 0.5)` vaut zéro, car une densité continue n'a pas de masse concentrée en ce point.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> ranges = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(ranges.pl(0.5, 0.5), 6), ranges.bel(0.5, 0.5)
(0.5, 0.0)

```

## Interroger la masse qui contient tout l'intervalle visé {#usage-dstz.evpiece.continuous.IntervalEvidence.q}

[`IntervalEvidence.q` · Voir le principe et les paramètres](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q)

Utilisez `q` lorsqu'on exige qu'une mesure recouvre simultanément toutes les valeurs de `0.25` à `0.75`.
L'extrémité gauche ne peut être que dans `[0, 0.25]` et l'extrémité droite que dans `[0.75, 1]`.
Dans l'exemple, la densité vaut `2` ; les intervalles admissibles occupent donc `2 × 0.25 × 0.25 = 0.125`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).q(0.25, 0.75), 6)
0.125

```

## Vérifier la proportion de conflit après fusion {#usage-dstz.evpiece.continuous.IntervalEvidence.combine}

[`IntervalEvidence.combine` · Voir le principe et les paramètres](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine)

Lorsque deux sources indépendantes partagent la même distribution des extrémités, on peut utiliser le même objet de distribution pour démontrer la fusion. Dans l'exemple, un tiers des
couples d'intervalles ne s'intersectent pas. Avec `normalize=False`, la masse non vide sur tout le domaine de support vaut environ `0.666667`.
Après la normalisation par défaut, cette valeur est `1.0`, et l'on peut encore lire le conflit avant normalisation dans `conflict`.
En cas de fort conflit, la précision flottante peut faire afficher `1.0` par `conflict`. Les communalités et les dérivées sont combinées couche par couche,
et le nombre de segments prend la plus grande valeur des deux sources.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> source = IntervalEvidence(0, 1, lambda left, right: 2)
>>> raw = source.combine(source, normalize=False)
>>> normalized = source.combine(source)
>>> round(raw.bel(0, 1), 6), round(normalized.bel(0, 1), 6)
(0.666667, 1.0)
>>> round(normalized.conflict, 6)
0.333333

```

## Implémentation interne

Ces fonctions auxiliaires sont fournies pour la lecture du code source et le débogage.

### Vérifier le type des données d'intervalle {#usage-dstz.evpiece.continuous._finite}

[`_finite` · Voir le principe et les paramètres](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite)

En cas d'erreur sur une extrémité ou une densité, vérifiez d'abord séparément les valeurs lues. L'exemple convertit l'entier `2` en `2.0`.
Si l'entrée est un indicateur booléen ou l'infini, il faut revenir au relevé d'origine pour en trouver la cause.

```pycon
>>> from dstz.evpiece.continuous import _finite
>>> _finite(2)
2.0

```

### Intégrer une extrémité unique {#usage-dstz.evpiece.continuous.IntervalEvidence._integrate}

[`IntervalEvidence._integrate` · Voir le principe et les paramètres](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate)

Pour déboguer l'intégration d'une extrémité, vérifiez d'abord les bornes avec une fonction d'une seule variable calculable à la main. L'exemple intègre `x` de 0 à 1 et renvoie `0.5`, l'aire du triangle délimité par la droite et l'axe horizontal.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda l, r: 2)
>>> round(e._integrate(lambda x: x, 0, 1), 8)
0.5

```

### Vérifier la densité aux nœuds d'intégration {#usage-dstz.evpiece.continuous.IntervalEvidence._value}

[`IntervalEvidence._value` · Voir le principe et les paramètres](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value)

L'intégrateur a déjà fixé l'ordre des extrémités gauche et droite ; il suffit de vérifier la valeur renvoyée par le rappel.

```pycon
>>> from dstz import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda x, y: 6 * x)._value(0.5, 0.8)
3.0

```

### Traiter un petit intervalle éloigné de zéro {#usage-dstz.evpiece.continuous.IntervalEvidence._sample}

[`IntervalEvidence._sample` · Voir le principe et les paramètres](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample)

Supposons que l'origine soit un horodatage très grand. Si les bits de poids faible sont arrondis lorsqu'on ajoute un décalage de mesure, on restaure la variation linéaire avec la densité aux coordonnées voisines. La grille est découpée le long de la diagonale du bas-gauche vers le haut-droite, de sorte que l'échantillonnage vérifie toujours que l'extrémité gauche est inférieure ou égale à l'extrémité droite. Pour une densité très courbée, mieux vaut d'abord convertir l'horodatage en secondes relatives au point de départ.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(1e9, 1e9 + 1, lambda x, y: 6 * (x - 1e9))
>>> round(e._sample(1e9, 0.1, 1e9, 0.2), 10)
0.6

```

### Intégrer l'extrémité gauche de l'intersection {#usage-dstz.evpiece.continuous.IntervalEvidence._left_mass}

[`IntervalEvidence._left_mass` · Voir le principe et les paramètres](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass)

On prend `a` comme origine locale. La longueur de l'intervalle d'intégration est donnée directement par la différence des extrémités ; l'origine n'est ajoutée que lorsqu'une fonction de densité est transmise. Ainsi, même si `a` est très grand, les distances entre les nœuds des segments sont conservées.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._left_mass(0, 0.5, None), 6)
0.75

```

### Vérifier la masse d'un intervalle de requête étroit {#usage-dstz.evpiece.continuous.IntervalEvidence._slice}

[`IntervalEvidence._slice` · Voir le principe et les paramètres](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice)

On intègre directement le premier groupe pour éviter de soustraire deux communalités presque égales. Dans l'exemple, l'extrémité gauche est fixée à
`0.25` et on intègre l'extrémité droite de `0.25` à `0.75`, ce qui donne une densité de bord de `1`.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._slice(0, 0.25, 0.75)[1], 6)
1.0

```

### Vérifier la densité locale après plusieurs fusions {#usage-dstz.evpiece.continuous.IntervalEvidence._terms}

[`IntervalEvidence._terms` · Voir le principe et les paramètres](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms)

Choisissez des extrémités dans le domaine de support de l'intersection et lisez le dernier terme avec `density`. Pour deux sources uniformes,
la densité non normalisée vaut $16x(1-y)$ et elle égale 1 en $(0.25,0.75)$.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(e.combine(e, False).density(0.25, 0.75), 6)
1.0

```

### Vérifier une requête ponctuelle {#usage-dstz.evpiece.continuous._interval}

[`_interval` · Voir le principe et les paramètres](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval)

Pour une requête ponctuelle, passez la même valeur aux deux extrémités. Dans l'exemple, les deux `1` deviennent tous deux `1.0`, et l'intervalle reste valide. Seule une extrémité gauche supérieure à l'extrémité droite déclenche une erreur d'ordre.

```pycon
>>> from dstz.evpiece.continuous import _interval
>>> _interval(1, 1)
(1.0, 1.0)

```
