# 22　Caractéristiques de graphe et raisonnement par motifs

!!! abstract "Points clés du chapitre"
    - **Question** : Deux inspections ont exactement les mêmes sommets et arêtes mais des jugements différents ; comme un élément focal ne contient que sommets et arêtes, les deux se réduisent au même graphe et l'on ne peut lire ni la confirmation ni l'indétermination.
    - **Pistes** : Un sommet n'a que deux valeurs, vrai et faux ; peut-il représenter l'indéterminé ? Comment placer ensemble le jugement et le graphe dans un élément focal pour qu'un même graphe porte des jugements différents ? Lors de la fusion de deux graphes, selon quelle règle fusionner les jugements des sommets ?
    - **Méthode** : Le graphe entier forme l'élément focal ; chaque sommet porte une caractéristique ternaire : $-1$ pour faux, 0 pour semi-vrai, $+1$ pour vrai ; l'intersection des graphes prend les sommets et arêtes communs, et les caractéristiques sont fusionnées selon une règle donnée par la tâche (minimum ou maximum par exemple).
    - **Limites** : L'espace de codage comporte $3^n$ lignes, soit 27 lignes pour $n=3$ ; pour le calcul de l'entropie de Deng maximale, on exclut les 8 lignes ne prenant que $\pm1$, il en reste 19.

**Structure du chapitre**

```mermaid
mindmap
  root((Caractéristiques de graphe et raisonnement par motifs))
    22.1 Un même graphe, deux tables de vérité
      Caractéristique ternaire par sommet
      Écrire le jugement dans la caractéristique
    22.2 La condition d'au moins un 0
      Limitation pour l'entropie de Deng maximale
      Les 27 lignes et les 19 lignes
    22.3 Comment les caractéristiques participent à la fusion
      Intersection des arêtes communes
      Règle du minimum ou du maximum
    22.4 Inférer un graphe de classement à partir d'intervalles de notes
      Comptage et stratification
      Dénominateur nul non défini
    Limites
      Règle de caractéristique non unique
```

### Retour sur les chapitres précédents

L'unité 13 prenait le graphe orienté entier comme élément focal et calculait l'intersection deux à deux de deux enregistrements en ne conservant que les sommets et les arêtes directes communs : le premier enregistrement donne la masse 0.6 à la chaîne A → B → C et 0.4 au graphe à ramifications A → B, A → C ; le second donne 0.75 au graphe direct ne contenant que A → C et 0.25 au graphe ne contenant que D. Après conjonction non normalisée, le graphe direct reçoit $0.4\times0.75=0.30$, le graphe à deux sommets isolés A, C reçoit $0.6\times0.75=0.45$, et le graphe vide 0.25 ; après suppression du graphe vide et normalisation, on obtient respectivement 0.40 et 0.60. L'unité 21 écrit ensuite les chemins sous forme de matrice d'adjacence sur le cadre ABC : les 1 sur la diagonale marquent les stations apparues, les autres 1 marquent les arêtes directes ; B → C → A n'occupe que ce tableau fixe.

Ces deux représentations prennent le sommet et l'arête comme toute l'information : l'intersection de graphes lit ce qui est dessiné en commun, et la diagonale de la matrice d'adjacence ne note que la présence des stations. Si deux inspections ont les mêmes sommets et arêtes et ne diffèrent que par le jugement sur les sommets (l'une confirme que les deux sont ouverts, l'autre reste indéterminée), après suppression des caractéristiques des sommets les deux graphes forment le même élément focal de graphe ; les masses 0.2 et 0.8 s'additionnent en 1.0, et le jugement lui-même n'a aucune place dans le tableau. Si l'on projette en ternaire en ne gardant que les sommets de valeur 0 ou $+1$, les deux enregistrements se réduisent à l'ensemble $\{A,B\}$ et C est exclu car sa valeur est $-1$. Placer le jugement avec le graphe dans l'élément focal et fixer comment la valeur d'un sommet représente un état intermédiaire et comment la fusion les combine, voilà la question à laquelle ce chapitre répond.

### Limites antérieures

- **Représentation sans jugement** : l'unité 13 fait contenir le graphe dans l'élément focal et l'intersection de graphes prend sommets et arêtes communs ; l'unité 21 stocke les chemins en matrice d'adjacence ; aucune ne laisse de place au jugement sur les sommets.
- **Pas de place pour le jugement** : deux inspections ont les mêmes sommets et arêtes ; sans caractéristique elles se réduisent au même élément focal de graphe, et les masses 0.2 et 0.8 s'additionnent en 1.0 ; en projection ternaire, C est exclu car sa valeur vaut $-1$, et toutes deux se réduisent à $\{A,B\}$ (masses voir 22.1).
- **Jugement non récupérable** : 22.1 remplace 0.8 par 0.3 et l'autre par 0.7 ; la masse de l'ensemble projeté ne change pas et la différence ne peut être récupérée.
- **L'enregistrement binaire ne suffit pas** : l'état intermédiaire ne peut choisir qu'entre faux et vrai, et partage le même codage que le vrai ou le faux réel.

### Points clés de cette unité

- **Le jugement est enregistré avec l'élément focal** : l'élément focal est déterminé conjointement par le graphe et un ensemble de caractéristiques de sommets ; les deux enregistrements deviennent deux éléments focaux distincts, chacun portant une masse.
- **Le ternaire accueille l'état intermédiaire** : $-1$ faux, 0 semi-vrai, $+1$ vrai ; dans l'ordre A, B, C, $(0,0,-1)$ et $(1,1,-1)$ sont distincts dans le codage.
- **Répartition dans la fusion** : l'intersection de graphes prend toujours les sommets et arêtes communs, les caractéristiques des sommets communs sont déterminées par une règle donnée séparément.
- **Seuil lisible** : 22.3 associe le minimum ou le maximum au fait que les deux appareils atteignent le seuil ou qu'un seul l'atteigne ; le seuil $t$ se lit directement sur la valeur de caractéristique.
- **Structure de comptage interne** : un élément focal non vide $S$ a $2^{|S|}-1$ choix internes ; leur somme donne les 19 lignes obtenues en 22.2 par $3^3$ moins $2^3$.

!!! important "Conclusion clé"
    La caractéristique ternaire fait de $(0,0,-1)$ et $(1,1,-1)$ deux éléments focaux portant chacun une masse ; lors de la fusion, l'intersection de graphes prend les sommets et arêtes communs, et les caractéristiques des sommets prennent leur valeur selon une règle donnée par la tâche.

### Limites et coûts

- **Règle non unique** : lectures 0 et 0.6, le minimum donne 0, le maximum 0.6 ; au seuil 0.5 on juge respectivement non atteint et atteint.
- **Note numérique et modèle d'intervalle diffèrent** : ici la valeur de caractéristique est une note réelle, la règle doit être donnée par la tâche ; pour représenter une plage aléatoire entre bornes, il faut construire un autre modèle de preuve par intervalles.
- **Le classement par intervalles repose sur le comptage** : quand les notes ne sont que des intervalles, l'ordre se déduit du comptage et de la stratification, et la masse du graphe de classement vient du rapport entre les comptages de groupe et le comptage total (22.4).
- **Comptage nul non défini** : en 22.4, les intervalles des deux candidats sont tous deux $[2,2]$, toutes les observations sont ignorées, le dénominateur de normalisation est nul et le code lève `ValueError`.

!!! warning "Pièges à éviter"
    La règle de fusion n'est pas déterminée automatiquement par les données : prendre le minimum ou le maximum change la conclusion, elle doit d'abord être convenue par la tâche.

## 22.1　Un même graphe, deux tables de vérité {#truth}

Pour séparer « indéterminé » et « confirmé » en deux éléments focaux, il faut d'abord donner à chaque sommet une coordonnée pouvant porter une valeur intermédiaire. Dans l'ordre A, B, C, on utilise $-1$ pour faux, 0 pour semi-vrai, $+1$ pour vrai. Dans le premier enregistrement, on reste indéterminé sur l'ouverture de A et de B ; chaque membre d'un élément focal à plusieurs membres est noté semi-vrai 0, l'extérieur de l'élément focal est noté $-1$, ce qui donne le codage $(0,0,-1)$. Le second enregistrement confirme que les deux sont ouverts, codage $(1,1,-1)$. Les deux graphes ont les mêmes sommets et arêtes mais des caractéristiques de sommets différentes ; ils peuvent donc être conservés comme deux éléments focaux distincts. 0.2 et 0.8 sont respectivement les masses de ces deux éléments focaux.

[![Les trois mêmes sommets portent deux vecteurs de caractéristiques, (0, 0, −1) et (+1, +1, −1).](../../assets/features.png){ .lesson-figure }](../../assets/features.png)

```pycon
>>> from dstz import Element, Evidence, Graph, ternary_features, graph_rule
>>> from dstz.evpiece import ternary_mass
>>> pending = Graph('ABC', features=ternary_features('ABC', {'A', 'B'}))
>>> confirmed = Graph('ABC', features={'A': 1, 'B': 1, 'C': -1})
>>> reports = Evidence({Element(pending): 0.2, Element(confirmed): 0.8})
>>> for key, mass in reports.items():
...     print(tuple(dict(key.value.features)[x] for x in 'ABC'), mass)
(0, 0, -1) 0.2
(1, 1, -1) 0.8
>>> ternary_mass(reports) == {Element(set('AB')): 1.0}
True

```

`ternary_mass` conserve les sommets de valeur 0 ou $+1$, puis additionne les masses projetées sur un même ensemble. Les deux enregistrements se projettent sur AB, de masse totale $0.2+0.8=1$. Avant projection, on peut lire que la masse confirmant l'ouverture des deux vaut 0.8. Si on la remplace par 0.3 et l'autre par 0.7, le résultat de projection reste le même ; il est donc impossible de récupérer ce jugement à partir de la masse des ensembles.

## 22.2　Quand exige-t-on au moins un 0 {#0}

```pycon
>>> from dstz import ternary_codes, max_deng_codes
>>> all_rows = set(ternary_codes(3))
>>> entropy_rows = set(max_deng_codes(3))
>>> len(all_rows), len(entropy_rows), (1, 1, -1) in entropy_rows
(27, 19, False)
>>> entropy_rows == {row for row in all_rows if 0 in row}
True

```

Quand on enregistre l'état d'un interrupteur, toutes les lignes de codage sont utilisables ; pour l'entropie de Deng maximale, seule une partie participe au comptage. Il faut d'abord compter la différence. Dans l'espace de codage du calcul de l'entropie de Deng maximale, chaque élément focal non vide $S$ correspond à $2^{|S|}-1$ choix internes. Pour $S$ fixé, pour chaque $T\subseteq S$ non vide, en mettant les bits de $S\setminus T$ à $+1$, ceux de $T$ à 0 et ceux hors de $S$ à $-1$, on obtient exactement $2^{|S|}-1$ lignes ; quand $T=\varnothing$, les bits dans $S$ valent tous $+1$ et ceux hors de $S$ restent $-1$, et ces lignes, avec la ligne tout à $-1$ ($S=\varnothing$), forment exactement les $2^n$ lignes ne contenant que $-1$ et $+1$, qui sont donc exclues. Prenons $S=\{A,B\}$ : on conserve $(0,0,-1)$, $(0,1,-1)$ et $(1,0,-1)$. Sur tout le cadre à trois éléments, on retranche de $3^3$ lignes les $2^3$ lignes ne contenant que $-1$ et $+1$, il reste 19 lignes. Pour l'état d'un interrupteur, les 27 lignes sont utilisables, y compris $(1,1,-1)$. Voir [l'article sur le codage ternaire et les exemples tabulés](../structure.md) et [la dérivation de l'entropie maximale](information.md#maximum).

## 22.3　Comment les caractéristiques participent à la fusion {#_1}

Une fois fixée l'intersection de la structure du graphe (sommets et arêtes communs), les caractéristiques des sommets communs exigent encore une règle de fusion convenue séparément. On utilise ici des notes flottantes : 0.0 est la lecture réelle 0 et non le codage semi-vrai de 22.1. Deux instruments donnent respectivement les notes 0 et 0.6 à A sur la même échelle. Posons que la condition de jugement est une note au moins égale au seuil $t$. Si les deux instruments doivent atteindre le seuil, la condition équivalente est $\min(x,y)\ge t$. Si un seul suffit, la condition équivalente est $\max(x,y)\ge t$. Ci-dessous, on fixe l'intersection de graphes et ne change que la règle de caractéristique des sommets communs.

```pycon
>>> from functools import partial
>>> first = Evidence({Element(Graph('A', features={'A': 0.0})): 1.0})
>>> second = Evidence({Element(Graph('A', features={'A': 0.6})): 1.0})
>>> for rule in (min, max):
...     operation = partial(Graph.intersection, feature_rule=lambda node, x, y: rule(x, y))
...     fused = graph_rule(first, second, operation)
...     key = next(iter(fused))
...     print(dict(key.value.features)['A'], fused[key])
0.0 1.0
0.6 1.0

```

Par exemple avec $t=0.5$, A n'atteint pas le seuil selon le minimum et l'atteint selon le maximum. Les deux fusions n'ont qu'une paire d'éléments focaux de graphe de masse 1, le graphe intersection contient tous deux A, donc la masse du graphe résultant vaut 1 dans les deux cas. La valeur de caractéristique 0 est ici une note réelle. Pour représenter une plage de mesure à bornes aléatoires, il faut construire un autre [modèle de preuve par intervalles](continuous.md).

## 22.4　Inférer un graphe de classement à partir d'intervalles de notes {#eprm}

Quand la note est un seul nombre, l'ordre est donné directement par sa valeur ; quand chaque candidat n'a qu'une plage, l'ordre se lit par comptage et stratification. Le modèle de raisonnement par motifs d'evidence (EPRM) spécifie séparément la règle de fusion des éléments focaux et la règle de décision fondée sur le résultat de fusion. On construit d'abord des intervalles fermés avec le minimum et le maximum de chaque note, obtenant pour A $[1,2]$, pour B $[2,3]$ et pour C $[4,4]$.

Pour chaque observation, on trouve tous les intervalles contenant cette note et on compte une fois chaque sous-ensemble non vide du candidat correspondant. Si la note tombe dans les intervalles de tous les candidats, l'observation est ignorée. La note 2 se trouve sur la frontière commune de A et B ; ses deux occurrences contribuent chacune une fois à A, B et AB. Les notes 1, 3, 4 contribuent chacune une fois à A, B, C respectivement ; les cinq observations produisent donc neuf comptages.

```pycon
>>> from dstz import pattern_fusion, eprm
>>> from dstz.evpiece import score_interval_counts, score_evidence, ranking_pattern, ranking_decision
>>> scores = {'A': [1, 2], 'B': [2, 3], 'C': [4]}
>>> counts = score_interval_counts(scores)
>>> sorted((''.join(sorted(k)), v) for k, v in counts.items())
[('A', 3), ('AB', 2), ('B', 3), ('C', 1)]
>>> group = score_evidence(scores)
>>> sorted((round(p, 4), sorted(k.value.edges)) for k, p in group.items())
[(0.2222, [('A', 'C'), ('B', 'C')]), (0.7778, [('A', 'B'), ('B', 'C')])]

```

Les candidats d'un même groupe partagent la moyenne de toutes les observations du groupe ; les candidats hors groupe gardent leur propre moyenne. On stratifie par moyenne croissante et on trace des arêtes entre couches adjacentes, du score bas vers le score haut.

- Les groupes à un élément A, B, C gardent leurs moyennes 1.5, 2.5, 4 et génèrent la même chaîne A → B → C, de masse totale $(3+3+1)/9=7/9$.
- La moyenne fusionnée du groupe AB vaut $(1+2+2+3)/4=2$. A et B sont à égalité et pointent chacun vers C ; ce graphe a pour masse $2/9$.

Pour que le comptage donne des masses, il faut que le comptage total soit strictement positif. Si seuls deux candidats A et B existent et reçoivent chacun une seule note 2, leurs deux intervalles fermés sont $[2,2]$. Les deux observations tombent dans tous les intervalles et sont donc ignorées selon la règle. Alors `score_evidence` lève `ValueError`, car le dénominateur de normalisation est nul.

Ajoutons une preuve qui donne toute sa masse à A → B → C, et vérifions la masse du graphe et le chemin de décision après fusion.

```pycon
>>> clear = score_evidence({'A': [1], 'B': [2], 'C': [3]})
>>> result = pattern_fusion([group, clear], ranking_pattern)
>>> list(result.values())
[1.0]
>>> sorted(eprm([group, clear], ranking_pattern, ranking_decision))
[('A', 'B', 'C')]

```

`ranking_pattern` compare d'abord le nombre d'apparitions de chaque arête et de son inverse, et conserve la direction strictement majoritaire. Deux chaînes appariées redonnent la chaîne d'origine. Lorsqu'un graphe à égalité est apparié à une chaîne, les arêtes A → B, B → C, A → C n'ont pas d'arête inverse. Dans ce graphe acyclique, le plus long chemin du départ A à l'arrivée C est A → B → C ; l'opérateur de classement écarte donc l'arête directe A → C. Les deux appariements donnent le même graphe, de masse $(7/9)\times1+(2/9)\times1=1$. `ranking_decision` lit dans ce graphe unique de masse maximale le chemin du score bas vers le score haut. Si l'on prend l'intersection ordinaire du graphe à égalité et de la chaîne, quelles arêtes disparaissent ? Lire [la préimpression v2, algorithmes 1–5](https://arxiv.org/abs/2402.13058v2), [le code source de l'opérateur de classement](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern) et [l'exercice sur l'intersection de graphes](graphset.md).

Les questions qui restent se situent des deux côtés du comptage et de la sémantique : $3^n$ croît exponentiellement avec le nombre de sommets, et la convention d'enregistrement (27 lignes) et celle du comptage d'entropie (19 lignes) doivent être convenues séparément ; avec le minimum ou le maximum, la lecture sur le sommet commun vaut respectivement 0 et 0.6, et la règle n'a pas de réponse unique. Le corps du texte s'arrête ici ; la page suivante d'expérience synthétique ne fait que combiner des représentations existantes et appliquer masses, conflits et décisions déjà vus à une prévision transférée.

## 22.5　Ressources associées {#resources}

Utilisez la [réduction transitive de NetworkX](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_reduction.html) pour vérifier le graphe orienté acyclique à trois points de ce chapitre. Ajoutez A → B, B → C, A → C et observez quelle arête peut être supprimée tout en conservant la joignabilité entre toute paire de points.

## 22.6　Références {#references}

1. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
2. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.

[Expérience synthétique　Une prévision transférée](lab.md) · [Parcours d'apprentissage](index.md)
