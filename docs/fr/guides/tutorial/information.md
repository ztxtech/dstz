---
title: Formule de l'entropie de Deng et calcul en Python · L'incertitude en théorie de l'évidence
description: Calculer l'entropie de Shannon, la non-spécificité de Hartley pondérée et l'entropie de Deng sur un même ensemble d'éléments focaux, comparer la façon dont ces trois mesures envisagent la taille des ensembles candidats et dériver la distribution d'entropie maximale.
image: assets/entropy.png
---

# 12　Incertitude et quantité d'information

!!! abstract "Points clés du chapitre"
    - **Question** : À quel point une fonction de masse est-elle incertaine ? Il faut un seul nombre qui couvre à la fois la dispersion des étiquettes des éléments focaux et le nombre de candidats à l'intérieur de chaque élément focal.
    - **Pistes** : La dispersion des étiquettes des éléments focaux et le nombre de candidats à l'intérieur d'un élément focal, comment chacun peut-il s'écrire comme une quantité ? Pour qu'un terme ne compte que la dispersion des étiquettes et l'autre que la taille interne, que faut-il placer dans le logarithme ? Quand le nombre d'états internes se compte-t-il en sous-ensembles, et quand en permutations ?
    - **Méthode** : $H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$, les deux termes s'additionnent dans une même expression, $g(A)$ étant spécifié par l'utilisateur.
    - **Limites** : éléments focaux non vides, masse normalisée, sommation sur les éléments focaux de masse positive, logarithme de base 2 ; la borne supérieure dépend aussi de la famille d'éléments focaux.

**Structure du chapitre**

```mermaid
mindmap
  root((Incertitude et quantité d'information))
    12.1 Deux problèmes aléatoires
      Dispersion des étiquettes H
      Taille interne N
    12.2 Nombre d'états internes
      Comptage des sous-ensembles non vides
      Permutations pour les événements ordonnés
    12.3-12.4 Entropie maximale et borne
      Masse proportionnelle au nombre d'états
      La borne dépend de la famille de focal
    12.5 Variance et température
      Variance de l'information
      Transformation de température
    Limites et coûts
      Unifier le mode de comptage
```

### Retour sur les chapitres précédents

Les onze premières unités représentent une pièce de preuve par une fonction de masse $m$ : la masse est répartie entre plusieurs ensembles candidats (les éléments focaux), et la somme des masses des éléments focaux vaut 1. Pour un événement requête $A$, additionner les masses des éléments focaux entièrement contenus dans $A$ donne la borne inférieure $\operatorname{Bel}(A)$, et additionner les masses des éléments focaux qui intersectent $A$ donne la borne supérieure $\operatorname{Pl}(A)$ (unité 1) ; le radar attribue 0.6 à la pluie et 0.4 à l'univers, ce qui donne pour la pluie une borne inférieure de 0.6 et une borne supérieure de 1, tandis que la station au sol attribue 0.3 au beau temps et 0.7 à l'univers. L'unité 4 multiplie deux à deux les éléments focaux de deux rapports et regroupe par intersection ; la masse d'intersection vide est notée $K=0.6\times0.3=0.18$, et chaque terme non vide est divisé par $1-K=0.82$ ; les unités 7 à 11 construisent ensuite de tels tableaux à partir des vraisemblances, de règles, de tables de relations, du voisinage et de sorties de réseau.

Ces lectures ne se font que pour un événement ou une paire d'entrées : les bornes parcourent la table des sous-ensembles événement par événement, et la masse de conflit ne mesure que la partie d'intersection vide après appariement ; aucune n'est un nombre unique décrivant l'incertitude de toute la pièce de preuve. Lorsque la masse est dispersée entre plusieurs éléments focaux, il est plus difficile de deviner lequel sera tiré ; lorsque la masse est concentrée sur un grand élément focal, il est plus difficile de deviner lequel de ses candidats sera tiré. Ces deux formes d'incertitude n'avaient auparavant ni définition propre ni moyen de figurer dans une même expression, et le nombre d'états à compter à l'intérieur d'un élément focal n'était pas défini non plus.

### Limites antérieures

- **Lecture événement par événement** : le radar attribue 0.6 à la pluie et 0.4 à l'univers ; avec Bel/Pl de l'unité 1 on ne lit pour la pluie qu'une borne inférieure de 0.6 et une borne supérieure de 1, et chaque événement lu demande de parcourir la table des sous-ensembles ; après fusion avec la station au sol à l'unité 4, la masse de l'ensemble vide vaut 0.18. Aucune de ces valeurs n'est une lecture de l'incertitude de toute la pièce de preuve.
- **Deux termes en sens opposé** : lorsque toute la masse va à $\{甲,乙\}$, la dispersion des étiquettes vaut 0 et la taille interne vaut 1 ; en la répartissant entre $\{甲\}$ et $\{乙\}$ à 0.5 chacun, les deux termes valent 1 et 0 (12.1) ; les deux termes sont classés en ordre inverse, et leur lecture côte à côte ne donne pas non plus un nombre unique.
- **Tirages différents** : la dispersion des étiquettes tire l'étiquette d'un élément focal, tandis que la taille interne tire d'abord un élément focal puis regarde combien de candidats il contient ; les deux expériences portent sur des objets de tirage différents, et une estimation plus fine de l'une ne compense pas l'autre ; dans l'exemple numérique de 12.1, les deux mesures sont classées en ordre inverse.
- **Aucun comptage interne** : les chapitres précédents ne traitaient l'élément focal que comme un ensemble de membres ; le nombre d'états distinguables à l'intérieur d'un élément focal de taille $k$ n'était pas défini ; 12.2 inscrit dans $g(A)$ le comptage par sous-ensembles ($2^k-1$) ou par permutations, deux modes de comptage qui donnent des nombres différents.

### Idées clés de cette unité

- **Nombre d'états internes** : un ensemble de taille $k$ possède $2^k-1$ sous-ensembles non vides ; en notant ce nombre $g(A)$ comme nombre d'états internes dans le terme logarithmique de $H_g$, l'ordre de grandeur du second terme est déterminé par les $g(A)$ de chaque élément focal.
- **Coexistence des deux termes** : $H(m)$ compte la façon dont se répartissent les étiquettes des éléments focaux, et le terme logarithmique interne $\sum_A m(A)\log_2 g(A)$ compte combien d'états distinguables contient chaque élément focal ; une fois réunis dans $H_g$, les deux termes s'additionnent dans une même expression, sans qu'il faille choisir une autre fonction de combinaison. $N(m)$ n'est que le terme interne obtenu pour $g(A)=|A|$ et ne coïncide pas avec le terme interne de l'entropie de Deng.
- **Entropie de Deng** : prendre $g(A)=2^{|A|}-1$ ; lorsque toute la masse va à $\{甲,乙\}$, on obtient $\log_2 3\approx1.585$ bit, et lorsqu'elle est répartie entre deux singletons, $H=1$ et $N=0$, les deux termes étant classés en ordre inverse.
- **Événements ordonnés** : utiliser plutôt le nombre de toutes les permutations partielles non vides d'un événement ordonné de longueur $k$, $\sum_{j=1}^k k!/(k-j)!$ ; 甲, 乙, 甲乙 et 乙甲 donnent 4 états internes, et la même paire d'atomes donne 2 bit.
- **Distribution optimale** : sur la famille d'éléments focaux autorisée, poser $Z=\sum_A g(A)$ et $p_g(A)=g(A)/Z$ ; $H_g$ égale $\log_2 Z$ moins la divergence KL entre $m$ et $p_g$, donc le maximum est $\log_2 Z$.

!!! important "Formule clé"
    $$H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$$

    L'entropie de Deng prend $g(A)=2^{|A|}-1$ ; l'entropie RPS prend le nombre de permutations partielles non vides.

### Limites et coûts

- **Conventions** : on ne somme que les éléments focaux de masse positive ; l'entropie de Shannon, la non-spécificité et l'entropie d'ensemble de permutations ignorent automatiquement les termes de masse nulle, tandis que `deng_entropy` et `information_var` exigent de retirer d'abord les entrées de masse nulle avant l'appel, sinon ils lèvent `ValueError` ; le logarithme est de base 2 et l'unité est le bit ; $g(A)$ est donné par l'utilisateur.
- **Conventions de comptage** : un même élément focal binaire, lorsque toute la masse y est concentrée, vaut 1.585 bit en comptage par sous-ensembles et 2 bit en comptage par permutations ; deux pièces de preuve ne peuvent être comparées que sous la même convention.
- **La borne dépend de la famille d'éléments focaux** : pour trois atomes, le total côté ensembles est de 19 états internes et le total côté permutations de 117, soit des bornes de 4.2479 bit et 6.8704 bit ; avec seul l'ensemble ternaire on obtient $\log_2 7$, soit 1.4406 bit de moins que la borne côté ensembles $\log_2 19$ ; lorsque seuls certains éléments focaux apparaissent réellement, il faut recalculer $Z$ sur les éléments focaux autorisés.
- **Trois mesures aux accents différents** : ce ne sont pas trois approximations d'une même quantité ; dans l'exemple de 12.1, la dispersion des étiquettes et la taille interne sont classées en ordre inverse, et lorsque les événements ordonnés passent au comptage par permutations, l'entropie du même élément focal binaire passe de 1.585 bit à 2 bit (12.2). La fusion entre permutations et les éléments focaux graphes sont laissés à l'unité suivante.

!!! warning "Pièges à éviter"
    Prendre le nombre de sous-ensembles ou le nombre de permutations change l'entropie : le même élément focal binaire, lorsque toute la masse y est concentrée, vaut 1.585 bit en comptage par ensembles et 2 bit en comptage par permutations ; il faut unifier la convention de comptage avant de comparer.

## 12.1　Deux problèmes aléatoires différents {#_1}

Chacune des deux mesures correspond à une expérience aléatoire ; cette section commence par les séparer : l'une tire l'étiquette d'un élément focal, l'autre tire d'abord un élément focal puis regarde combien de candidats restent à l'intérieur. On suppose les éléments focaux non vides et les masses normalisées. Le logarithme est de base 2 et l'unité est le bit. On ne somme que les éléments focaux de masse positive. En considérant l'étiquette de l'élément focal elle-même comme le résultat d'un tirage, l'entropie de Shannon mesure la dispersion des étiquettes.

$$
H(m)=-\sum_A m(A)\log_2 m(A).
$$

La non-spécificité de Hartley pondérée calcule au contraire, après obtention d'un élément focal, la taille logarithmique nécessaire pour distinguer ses candidats.

$$
N(m)=\sum_A m(A)\log_2 |A|.
$$

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.stat.moment import shannon_entropy, nonspecificity, deng_entropy, rps_entropy
>>> pair = Evidence({Element({"甲", "乙"}): 1.0})
>>> split = Evidence({Element({"甲"}): 0.5, Element({"乙"}): 0.5})
>>> for item in (pair, split):
...     print([round(float(f(item)), 3) for f in (shannon_entropy, nonspecificity, deng_entropy)])
[0.0, 1.0, 1.585]
[1.0, 0.0, 1.0]

```

La première ligne n'a qu'un seul élément focal, donc $H=0$. Cet élément focal contient deux atomes, donc $N=\log_2 2=1$. À la deuxième ligne, les deux éléments focaux apparaissent avec une probabilité égale, donc $H=1$. Chaque élément focal ne contient qu'un atome, donc $N=0$. La troisième colonne est l'entropie de Deng de la section suivante. [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) · [Dubois et Prade 1987](https://doi.org/10.1016/0165-0114%2887%2990088-1)

[![L'entropie de Shannon et la non-spécificité classent la paire et les deux singletons en ordre inverse.](../../assets/entropy.png){ .lesson-figure }](../../assets/entropy.png)

## 12.2　Mettre la structure interne dans la formule {#_2}

Lorsque les deux termes sont séparés, évaluer une pièce de preuve oblige encore à choisir soi-même une expérience ; pour les écrire dans une même expression, il faut d'abord dire d'où vient le nombre d'états internes. Un ensemble de taille $k$ possède $2^k-1$ sous-ensembles non vides. L'entropie de Deng place ce nombre dans la définition de la quantité d'information. En notant $g(A)$ le nombre d'états internes choisi, le développement de l'expression ci-dessous fait apparaître le terme de Shannon et les logarithmes du nombre d'états internes pondérés par la masse : ici le terme interne $\sum_A m(A)\log_2 g(A)$ égale $N(m)$ lorsque $g(A)=|A|$ ; l'entropie de Deng prend $g(A)=2^{|A|}-1$, dont le terme interne diffère de $N(m)$.

$$
H_g(m)=-\sum_A m(A)\log_2\frac{m(A)}{g(A)}
=H(m)+\sum_A m(A)\log_2 g(A).
$$

Avec $g(A)=2^{|A|}-1$, les trois sous-ensembles non vides d'un ensemble à deux éléments sont les deux singletons 甲 et 乙 et l'ensemble lui-même. Lorsque toute la masse est concentrée sur cet ensemble, l'entropie de Deng vaut $\log_2 3\approx1.585$ bit. Pour un événement ordonné sans atomes répétés, si l'on compte toutes les permutations partielles non vides, un événement de longueur $k$ donne $\sum_{j=1}^k k!/(k-j)!$ états. 甲, 乙, 甲乙 et 乙甲 en donnent quatre au total, d'où 2 bit. Ce choix traduit la façon dont la mesure envisage la structure interne d'un élément focal. [Deng 2016](https://doi.org/10.1016/j.chaos.2016.07.014) · [Entropie d'ensemble de permutations de Chen et Deng](https://doi.org/10.1080/03610926.2023.2173975)

```pycon
>>> ordered = Evidence({Element(("甲", "乙")): 1.0})
>>> round(rps_entropy(ordered), 3)
2.0
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution, max_rps_entropy_distribution
>>> unordered_max = max_deng_entropy_distribution(2)
>>> ordered_max = max_rps_entropy_distribution(2)
>>> sorted(round(v, 3) for v in unordered_max.values())
[0.2, 0.2, 0.6]
>>> sorted(round(v, 3) for v in ordered_max.values())
[0.1, 0.1, 0.4, 0.4]

```

## 12.3　À l'entropie maximale, comment la masse des éléments focaux varie avec le nombre d'états internes {#_3}

Outre la comparaison de deux pièces de preuve, ce chapitre laisse un problème d'optimisation en suspens : une fois la famille d'éléments focaux fixée, quelle répartition de masse est la plus incertaine ? Fixons la famille finie d'éléments focaux autorisés et des nombres positifs $g(A)$. Posons $Z=\sum_A g(A)$ et $p_g(A)=g(A)/Z$. En remplaçant $g(A)=Zp_g(A)$, on obtient

$$
H_g(m)=\log_2 Z-D_{\mathrm{KL}}(m\Vert p_g).
$$

où

$$
D_{\mathrm{KL}}(m\Vert p_g)=\sum_{A:\,m(A)>0}m(A)\log_2\frac{m(A)}{p_g(A)}.
$$

Ici la divergence KL est de base 2, non négative, et nulle seulement lorsque les deux distributions coïncident. Le maximum vaut donc $\log_2 Z$, et la masse optimale est proportionnelle au nombre d'états. Pour deux atomes, les $g$ des trois éléments focaux non vides sont, dans l'ordre, $1$, $1$, $3$, d'où $Z=5$ ; les poids des permutations sont $1$, $1$, $4$, $4$, d'où $Z=10$. Le dénominateur de normalisation de la distribution sur les ensembles vaut donc 5, et celui de la distribution sur les permutations vaut 10. [Entropie maximale d'ensemble de permutations](https://arxiv.org/abs/2203.11941) · [Zhan et al. sur l'entropie généralisée de l'information et la dimension d'information](https://doi.org/10.1016/j.chaos.2024.114976)

## 12.4　L'entropie d'un élément focal et la borne supérieure de tout le cadre {#maximum}

La distribution optimale de la section précédente suppose la famille d'éléments focaux fixée ; en élargissant cette famille, la borne supérieure devient une fonction de la taille du cadre. Trois atomes forment un élément focal, de masse 1. Cet élément focal possède 7 sous-ensembles non vides, et son entropie de Deng vaut $\log_2 7$. Si l'on permet de répartir la masse entre n'importe quel sous-ensemble non vide du cadre, de combien la borne supérieure peut-elle encore augmenter ?

| Taille de l'élément focal | Nombre d'ensembles × états par ensemble | Nombre de permutations × états par permutation |
| --- | ---: | ---: |
| 1 | 3 × 1 | 3 × 1 |
| 2 | 3 × 3 | 6 × 4 |
| 3 | 1 × 7 | 6 × 15 |
| Total | 19 | 117 |

La colonne des ensembles se compte aussi autrement. Choisissons un élément focal $S$, puis choisissons un $T$ non vide à l'intérieur. Chaque atome a trois destinations possibles : hors de $S$, dans $S$ mais hors de $T$, et dans $T$. En retirant le cas où $T$ est vide, on obtient $3^n-2^n$. En notant hors de $S$ par $-1$ (faux), dans $S$ mais hors de $T$ par $1$ (vrai) et dans $T$ par $0$ (semi-vrai), on voit pourquoi le [codage ternaire de l'entropie de Deng maximale](../structure.md) a au moins un 0 par ligne. Cette restriction vient du problème de comptage présent ; pour consigner des observations quotidiennes, on peut encore conserver des jugements tout à fait vrais ou tout à fait faux.

Comparons trois façons de vérifier. D'abord prendre le logarithme des totaux du tableau, puis ne passer que le nombre d'atomes pour obtenir les bornes, et enfin engendrer des distributions qui atteignent les bornes et calculer l'entropie terme par terme.

```pycon
>>> import math
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> [round(math.log2(count), 4) for count in (19, 117)]
[4.2479, 6.8704]
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(deng_entropy(max_deng_entropy_distribution(3)), max_deng_entropy(3))
True
>>> math.isclose(rps_entropy(max_rps_entropy_distribution(3)), max_rps_entropy(3))
True
>>> round(max_deng_entropy(3) - math.log2(7), 4)
1.4406

```

Utiliser un seul ensemble ternaire donne environ 1.44 bit de moins que la borne côté ensembles. Comparez [max_deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy) et [max_rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy) pour voir lequel utilise une différence de puissances et lequel procède par récurrence sur la longueur. Si seuls certains éléments focaux du tableau peuvent apparaître réellement, il faut recalculer $Z$ sur les éléments focaux autorisés.

## 12.5　Variance de l'information et transformation de température {#temperature}

L'entropie de Deng est la moyenne des quantités d'information de chaque élément focal pondérée par la masse ; une même moyenne peut provenir de valeurs terme par terme très différentes. A et AB reçoivent chacun la moitié de la masse. En répartissant uniformément sur le nombre de sous-ensembles non vides, la masse unitaire de A est $1/2$ et celle de AB est $1/6$. En prenant le logarithme négatif des deux, les quantités d'information diffèrent de $\log_2 3$ bit. À poids égaux, la variance de l'information vaut exactement le carré de cette différence divisé par quatre.

```pycon
>>> from dstz.math.stat.moment import information_var
>>> from dstz.evpiece import temperature_transformation
>>> single, pair = Element({'A'}), Element({'A', 'B'})
>>> source = Evidence({single: 0.5, pair: 0.5})
>>> round(information_var(source), 4)
0.628
>>> for exponent in (0, 1, 2):
...     changed = temperature_transformation(source, exponent)
...     print(exponent, round(changed[single], 3), round(information_var(changed), 4))
0 0.25 0.0
1 0.5 0.628
2 0.75 1.8841

```

`temperature_transformation` élève d'abord la masse de chaque état interne à la puissance $t$, puis multiplie par le nombre d'états et normalise. Dans cet exemple, on a donc

$$
m_t(\{A\})=\frac{(1/2)^t}{(1/2)^t+3(1/6)^t}=\frac{3^t}{3^t+3}.
$$

Pour $t=2$, les masses des deux éléments focaux sont 0.75 et 0.25, et le rapport des masses unitaires vaut $0.75/(0.25/3)=9$. La variance de l'information vaut $0.75\times0.25\times(\log_2 9)^2\approx1.8841$. Pour $t=0$, les quatre choix internes ont le même poids et la variance de l'information tombe à zéro. Pour retrouver la distribution d'entropie maximale de tout le cadre binaire précédent, il faut encore ajouter l'élément focal singleton $\{B\}$. Essayez de l'ajouter à l'entrée avec une masse positive, puis de prendre la puissance zéro. [Article sur la transformation de température](https://doi.org/10.1016/j.physa.2026.131662) · [Source de la variance de l'information](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

## 12.6　Exercice　Que donne la maximisation de l'entropie suivie de l'oubli de l'ordre {#forget-order}

La façon de compter les états internes détermine $g(A)$ et aussi les bornes calculées plus haut ; projeter une distribution ordonnée sur les ensembles permet précisément de vérifier si les deux modes de comptage donnent le même nombre. Revenons aux deux atomes. Convertissons chaque permutation de `ordered_max` ci-dessus en ensemble. Lorsque deux ordres donnent le même ensemble, additionnons d'abord leurs masses, puis calculons l'entropie de Deng. Pensez-vous que le résultat égalera l'entropie de `unordered_max` ?

```pycon
>>> projected = Evidence()
>>> for order, weight in ordered_max.items():
...     key = Element(set(order.value))
...     projected[key] = projected.get(key, 0.0) + weight
>>> sorted(round(weight, 3) for weight in projected.values())
[0.1, 0.1, 0.8]
>>> round(deng_entropy(projected), 4), round(deng_entropy(unordered_max), 4)
(2.1899, 2.3219)

```

**Réponse.** Les deux ordres ont chacun quatre états internes ; après fusion, l'ensemble à deux éléments occupe $8/10$. En comptant directement par ensembles, il n'occupe que $3/5$. L'écart de 0.1320 bit est précisément la divergence KL de la distribution projetée par rapport à la distribution optimale sur les ensembles. Pour étendre cette idée aux graphes, il faut d'abord préciser si les étiquettes des sommets sont distinguées, si les arêtes sont orientées et si les graphes isomorphes sont fusionnés. Des conventions différentes modifient $g(A)$.

De l'[usage de la quantité d'information](../functions/math/stat/moment.md) à [deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy) et [rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy), comparez le comptage des états internes. Lisez ensuite [max_entropy_distribution](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution) pour voir comment le générateur d'événements détermine les poids.

L'entropie de Shannon, la non-spécificité, l'entropie de Deng et l'entropie RPS peuvent être comparées ici, mais ne peuvent pas se remplacer l'une l'autre. La question qui reste porte sur l'élément focal lui-même : le comptage côté ensembles traite encore l'élément focal comme un ensemble, dont les membres n'ont ni ordre ni relation de connexion ; le comptage par permutations ne sert qu'aux états internes et à l'entropie, et la fusion entre permutations ainsi que les éléments focaux graphes sont laissés à l'unité suivante.

## 12.7　Ressources connexes {#resources}

- **Cours ouvert**　[MIT 6.441 Information Theory lecture notes](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/pages/lecture-notes/), chapitre 1, des entropies aux divergences. Après avoir lu l'inégalité de la section 2.1, revenez à la dérivation de l'entropie maximale et trouvez la condition d'égalité.
- **Livre gratuit**　Le chapitre 2 de MacKay, [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html), part des probabilités. Considérez les deux pièces de preuve du début comme deux sources, et demandez-vous combien de bits chacune doit utiliser pour consigner l'étiquette d'élément focal obtenue par un tirage.
- **Manuel**　Lisez le chapitre 2 « Entropy, Relative Entropy, and Mutual Information » du [manuel de théorie de l'information de Cover et Thomas](https://doi.org/10.1002/047174882X.ch2). Tirez d'abord un élément focal selon la masse, puis tirez l'un de ses états internes uniformément. Refaites la dérivation avec la règle de la chaîne pour l'entropie et voyez à quel terme de $H_g$ correspond chacun des deux tirages.
- **Vérification en Python**　Utilisez [`entropy` de SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.entropy.html) pour vérifier le dernier exercice. Classez les deux distributions dans l'ordre 甲, 乙, 甲乙, en passant d'abord la distribution projetée puis la distribution d'entropie maximale. Avec `base=2`, le résultat est en bits.

```python
from scipy.stats import entropy

print(entropy([0.5, 0.5], base=2))  # 1.0
print(round(entropy([0.1, 0.1, 0.8], [0.2, 0.2, 0.6], base=2), 4))  # 0.132
```

## 12.8　Références {#references}

1. C. E. Shannon (1948). [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal*, 27(3), 379–423.
2. Didier Dubois, Henri Prade (1987). [Properties of measures of information in evidence and possibility theories](https://doi.org/10.1016/0165-0114%2887%2990088-1). *Fuzzy Sets and Systems*, 24(2), 161–182.
3. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
4. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
5. Jixiang Deng, Yong Deng (2022). [Maximum entropy of random permutation set](https://doi.org/10.1007/s00500-022-07351-x). *Soft Computing*, 26(21), 11265–11275. [arXiv:2203.11941v1](https://arxiv.org/abs/2203.11941v1).
6. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
7. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
8. Xingyuan Chen, Tianxiang Zhan, Yong Deng (2026). [Temperature-controlled power normalization of belief function](https://doi.org/10.1016/j.physa.2026.131662). *Physica A: Statistical Mechanics and its Applications*, 696, 131662.
9. David J. C. MacKay (2003). [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html). *Cambridge University Press*, 22–40.
10. Thomas M. Cover, Joy A. Thomas (2005). [Entropy, Relative Entropy, and Mutual Information](https://doi.org/10.1002/047174882X.ch2). *Wiley*, 13–55.

[Unité suivante　Des ensembles aux permutations et ensembles de graphes](graphset.md) · [Parcours d'apprentissage](index.md)
