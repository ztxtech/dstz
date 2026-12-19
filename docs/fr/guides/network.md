# Inférence multivariée et prédiction d'état

## Inférer l'état de la chaussée à partir de la preuve de pluie

La station météorologique attribue une masse de 0.8 à « pluie » ; le reste, 0.2, indique seulement qu'il peut pleuvoir ou non.
Dans ce scénario simplifié, la route est mouillée quand il pleut et sèche quand il ne pleut pas. Placer ces deux cas admissibles dans un même élément focal
signifie que l'on connaît seulement cette relation, sans encore retenir l'un des deux cas.

[![La pluie implique une route mouillée. L'absence de pluie implique une route sèche.](../assets/wet-road.png){ .lesson-figure }](../assets/wet-road.png)

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece import infer_marginal
>>> weather = Evidence({Element({'雨'}): 0.8, Element({'雨', '晴'}): 0.2})
>>> road = Evidence({Element({('雨', '湿'), ('晴', '干')}): 1.0})
>>> factors = [(('天气',), weather), (('天气', '路面'), road)]
>>> result = infer_marginal(factors, ('路面',))
>>> result[Element({'湿'})], result[Element({'湿', '干'})]
(0.8, 0.2)
>>> joint = infer_marginal(factors, ('路面', '天气'))
>>> joint[Element({('湿', '雨')})]
0.8

```

Une variable unique utilise des ensembles d'atomes, plusieurs variables des ensembles de tuples. L'ordre des colonnes de chaque ligne correspond aux noms de variables de ce facteur,
et la sortie suit l'ordre de la requête. Deux variables de même nom doivent employer la même convention de valeurs. La somme des masses de chaque preuve vaut un.

## Vérifier le conflit

Si le capteur de chaussée affirme que la route est sèche, il entre en conflit avec la partie de la preuve de la station météorologique qui soutient explicitement la pluie.
Utilisez d'abord `normalize=False` pour examiner la masse de l'ensemble vide, puis décidez si vous adoptez le résultat normalisé.

```pycon
>>> observed = factors + [(('路面',), Evidence({Element({'干'}): 1.0}))]
>>> raw = infer_marginal(observed, ('路面',), normalize=False)
>>> raw[Element(set())], raw[Element({'干'})]
(0.8, 0.2)
>>> infer_marginal(observed, ('路面',))[Element({'干'})]
1.0

```

Le 1.0 normalisé ne reflète que le 0.2 restant. Le conflit de toutes les composantes est compté dans l'ensemble vide, y compris les composantes
non reliées aux variables interrogées. En cas de conflit total, on ne peut consulter que le résultat non normalisé ; l'appel par défaut lève `ValueError`.

Ne combinez que des preuves sur ensembles finis adaptées à la conjonction. Réutiliser une même source compte la preuve plusieurs fois. Les relations intermédiaires dans les réseaux denses peuvent être volumineuses, et l'ordre des facteurs influe sur le coût du calcul. Les produits de masses extrêmement petites peuvent sortir de la plage de représentation des flottants. Si le résultat normalisé suffit, appelez directement le mode par défaut ; il calcule dans le domaine logarithmique.

## Prédire l'instant suivant

Supposons que s'il pleut aujourd'hui, la masse de pluie demain soit de 0.75 et celle du retour au beau temps de 0.25. S'il fait beau aujourd'hui, il fera certainement beau demain. La prévision d'aujourd'hui laisse 0.2 aux deux temps ; comment calculer où va cette part demain ?

```pycon
>>> from dstz.evpiece import markov_predict
>>> transitions = {
...     "雨": Evidence({Element({"雨"}): 0.75, Element({"晴"}): 0.25}),
...     "晴": Evidence({Element({"晴"}): 1.0}),
... }
>>> tomorrow = markov_predict(weather, transitions)
>>> [round(tomorrow[Element(key)], 2) for key in ({"雨"}, {"晴"}, {"雨", "晴"})]
[0.6, 0.25, 0.15]

```

Les 0.8 qui soutiennent explicitement la pluie aujourd'hui se répartissent entre pluie et beau temps demain, donnant 0.6 et 0.2. Pour les 0.2 qu'on ne peut distinguer aujourd'hui, on prend l'union des successeurs des deux états. Parmi eux, 0.05 provient de deux transitions qui pointent toutes deux vers le beau temps, et les 0.15 restants demeurent ambigus. On obtient ainsi 0.6, 0.25 et 0.15.

`markov_predict` s'applique lorsqu'on donne la preuve de succession de chaque état et que les transitions sont indépendantes. Si ce que l'on connaît est l'ensemble des valeurs conjointes admissibles entre plusieurs variables, décrivez directement ces contraintes avec [infer_marginal](../api/evpiece/network.md).
