# Calculer les bornes de croyance et de plausibilité

[`dstz.math.func` API](../../../api/math/func.md)

## Estimer la borne supérieure de soutien que peut recevoir une classe candidate {#usage-dstz.math.func.pl}

[`pl` · Voir le principe et les paramètres](../../../api/math/func.md#dstz.math.func.pl)

Lors du filtrage des classes candidates, réunissez séparément dans un ensemble les classes à conserver et observez combien de masse lui est compatible.
Dans l'exemple, 0.4 de masse ne soutient que A, le reste 0.6 reste indéterminé entre A et B ; B peut donc recevoir au plus 0.6.
Pour voir la part de soutien explicite à B, interrogez ensuite la croyance pour le même ensemble.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import pl
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(pl(Element({'B'}), ev), 12)
0.6

```

## Trouver la preuve qui laisse survivre plusieurs classes candidates à la fois {#usage-dstz.math.func.q}

[`q` · Voir le principe et les paramètres](../../../api/math/func.md#dstz.math.func.q)

Pour savoir combien de preuve admet encore A et B ensemble, placez les deux dans le même ensemble de requête.
Dans le premier exemple, seul l'élément focal couvrant les deux classes convient, d'où 0.6.
Le second exemple interroge l'ensemble vide pour tous les éléments focaux non vides ; on obtient 0.75, et les 0.25 restants sont la masse déjà attribuée à l'ensemble vide.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import q
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(q(Element({'A', 'B'}), ev), 12)
0.6
>>> empty = Element(set())
>>> q(empty, Evidence({empty: 0.25, Element('A'): 0.75}))
0.75

```

## Vérifier le soutien explicite déjà reçu par une classe unique {#usage-dstz.math.func.bel}

[`bel` · Voir le principe et les paramètres](../../../api/math/func.md#dstz.math.func.bel)

Si la décision exige qu'au moins la moitié de la masse soutienne explicitement A, placez seulement A dans l'ensemble de requête.
Dans l'exemple, 0.6 de la masse admet aussi B ; seuls 0.4 sont attribuables explicitement à A, ce qui n'atteint pas encore l'exigence de décision.
On peut alors conserver les deux classes candidates en attendant d'autres preuves.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.math.func import bel
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> round(bel(Element({'A'}), ev), 12)
0.4

```
