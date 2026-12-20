---
title: Apprentissage profond évidentiel (Evidential Deep Learning) et estimation de l'incertitude
description: "Deux classificateurs donnent les mêmes probabilités : comment juger lequel s'appuie sur une preuve plus solide ? Avec DSTZ, construire une loi de Dirichlet à partir des sorties du réseau et comparer les fonctions de perte EDL, la fusion multi-vues et la régression évidentielle."
image: assets/dirichlet.png
---

# 11　Apprentissage profond évidentiel

!!! abstract "Points clés du chapitre"
    - **Problème** : le softmax n'est déterminé que par les différences deux à deux ; la même paire `[0.5,0.5]` peut venir d'une ignorance totale ou d'une grande quantité de preuve, et le vecteur de probabilités n'a pas de place pour la quantité totale de preuve.
    - **Piste** : pour réserver à chaque classe une masse totale, quelle activation non négative faut-il substituer au softmax dans la dernière couche ? Comment obtenir à partir d'une sortie non négative un soutien par classe, une part d'indécision et une concentration totale ? Après un entraînement avec une autre perte, une même moyenne prédite favorisera-t-elle une concentration plus grande ou plus petite ?
    - **Méthode** : donner à chaque classe une preuve non négative $e_k$, prendre $\alpha_k=e_k+1$ et $S=\sum_k\alpha_k$ ; alors $b_k=e_k/S$, $u=K/S$, où $K$ est le nombre de classes.
    - **Limites** : traiter la sortie non négative comme un paramètre de Dirichlet est un choix de modélisation ; la taille voulue de $e_k$ est sélectionnée par l'objectif d'entraînement, et changer de perte change le calibrage.

**Structure du chapitre**

```mermaid
mindmap
  root((Apprentissage profond évidentiel et incertitude))
    11.1 Loi de Dirichlet
      Sortie non négative et répartition de masse
    11.2 Perte et calibration
      Erreur quadratique
      Classement et calibration
    11.3-11.5 Fusion
      Conjonction de deux identificateurs
      Renforcement de preuve à deux vues
      Changer de règle déplace le conflit
    11.6 Éléments focaux exprimables
      Bornes des singletons et de l'ensemble complet
      Éléments focaux ensemblistes
    11.7 Les deux variances de la régression
      Bruit d'observation et variance de la moyenne
```

### Retour sur les chapitres précédents

Jusqu'à l'unité 10, la preuve est écrite sous forme de table de masses, les masses portent sur des ensembles candidats (éléments focaux), et les opérations s'appliquent sur la table. L'unité 10 convertit, par $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$, la distance entre le point de requête $x$ et le prototype (point représentatif) $v_i$ en soutien, où $\alpha_i$ est le soutien maximal et $\gamma_i$ l'intensité de décroissance avec la distance ; une classe $k$ reçoit $s_i u_{ik}$ selon le degré d'appartenance $u_{ik}$ du prototype à cette classe, et le reste $1-s_i$ va à l'ensemble complet. Lorsque le point de requête est au point 1, milieu de 0 et 2, les deux prototypes donnent chacun 0.5 à leur propre classe et laissent chacun 0.5 à l'ensemble complet ; en intersectant deux à deux selon l'unité 4 et en écartant l'ensemble vide, 甲, 乙 et l'ensemble complet reçoivent chacun $0.25/0.75=1/3$. L'unité 5 place la masse d'intersection vide respectivement sur l'ensemble vide, l'ensemble complet, l'union ou la répartit proportionnellement entre les deux côtés ; le BetP de l'unité 6 partage ensuite la masse de chaque élément focal non vide également entre chacun de ses atomes (résultats simples), puis normalise par le total non vide, comme ajouter la moitié de 0.40 à 0.42 pour obtenir 0.62.

Ces lectures supposent toutes une table de masses déjà inscrite sur un cadre fixe ; à l'unité 10, le soutien est donné directement par une fonction de distance, chaque paramètre correspondant à une quantité identifiable. La sortie de la dernière couche d'un réseau est en revanche un vecteur de probabilités softmax dont les composantes somment à 1 ; la même paire `[0.5,0.5]` peut venir d'une ignorance totale ou d'une grande quantité de preuve, et le vecteur n'a pas de place pour le volume total de preuve. Lorsque deux réseaux donnent chacun un vecteur de probabilités, il n'existe pas non plus d'opération de conjonction prête à l'emploi.

### Limites antérieures

- **Ne répond que des rapports entre classes** : la sortie softmax ne donne que des proportions relatives, sans terme de total ; elle ne distingue pas l'ignorance totale d'une grande quantité de preuve (les deux cas peuvent correspondre à $u=1$ et $u=0.1$).
- **La lecture de l'unité 10 dépend des prototypes** : la couche de prototypes donne le soutien par la position et le degré d'appartenance des prototypes, et ne s'applique pas directement à un réseau qui ne sort que des probabilités softmax.
- **Deux réseaux sans échelle commune** : chaque réseau donne un vecteur de probabilités ; `[0.5, 0.5]` ne dit pas la force de chaque soutien, et il n'y a pas d'opération de conjonction entre vecteurs de probabilités ; les sections 11.3 et 11.4 lisent chaque rapport comme une masse avant de les fusionner.

### Idées de ce chapitre

- **Point de départ** : la section 11.1 retire le softmax de la dernière couche et le remplace par une activation non négative ; chaque classe sort un nombre non négatif $e_k$, et l'on prend $\alpha_k=e_k+1$, $S=\sum_k\alpha_k$ comme paramètres de Dirichlet.
- **Trois quantités d'une même sortie** : $b_k=e_k/S$ note le soutien relatif, $u=K/S$ l'engagement non pris, $S$ le total.
- **Répartir également sur les classes** : avec un taux de base uniforme et une concentration initiale de 1, partager la masse de l'ensemble complet donne la moyenne de Dirichlet : $b_k+u/K=(e_k+1)/S$.
- **Lecture terme à terme** : $b_k$ et $u$ se réécrivent directement en Bel/Pl, la règle de conjonction s'applique comme d'habitude et la masse de conflit se calcule aussi.
- **Le changement d'échelle ne modifie pas la conversion** : le softmax perd l'échelle où réside le total, et une conversion qui ne dépend que des différences deux à deux ne la rétablit pas.

!!! important "Formules clés"
    $$b_k=\frac{e_k}{S},\qquad u=\frac{K}{S},\qquad S=\sum_k\alpha_k,\quad \alpha_k=e_k+1$$

### Limites et coûts

- **Perte des deux groupes de preuves** : la section 11.2 calcule la perte d'erreur quadratique pour les deux sorties de preuve $(0,0)$ et $(9,9)$ (probabilités prédites `[0.5,0.5]`), soit 0.6667 et 0.5238.
- **Un $u$ plus petit n'est pas déterminé** : savoir si un $u$ plus petit est plus fiable demande une vérification séparée de classement et de calibration sur un ensemble de validation (section 11.2).
- **Préférence de l'erreur quadratique** : à moyenne égale, la perte d'erreur quadratique récompense une concentration plus grande ; la régularisation d'entraînement, la fonction d'activation évidentielle et le décalage du jeu de test influencent tous le $u$ observé (section 11.2).
- **Portée et entraînement** : quand la tête de classification ne reçoit que les singletons et l'ensemble complet, elle ne peut pas donner directement de masse à $\{甲,乙\}$ ; s'il faut conserver les mêmes probabilités prédites, on ne peut que scinder la masse vers les singletons, ce qui resserre les bornes inférieure et supérieure des singletons (section 11.6) ; avec un extracteur de caractéristiques partagé, le renforcement demande une justification par les données (section 11.4).

!!! warning "Erreurs fréquentes"
    La même paire `[0.5,0.5]` peut venir de $u=1$ ou de $u=0.1$ ; avant de demander une revue en classant seulement par $u$, vérifiez d'abord que le taux d'erreur sur l'ensemble de validation varie réellement avec $u$.

## 11.1　De la sortie non négative à la loi de Dirichlet {#dirichlet}

Un vecteur de probabilités n'a pas de total ; la dernière couche retire donc le softmax et utilise à la place des activations non négatives telles que ReLU, Softplus, chaque classe sortant un nombre non négatif. Dans le modèle de classification de Sensoy et al., le réseau sort pour chacune des $K$ classes un nombre non négatif $e_k$. Ici, $K$ désigne le nombre de classes. Avec un taux de base uniforme et une concentration initiale unitaire, le paramètre de Dirichlet de chaque classe est $\alpha_k=e_k+1$, et la concentration totale est $S=\sum_k\alpha_k$. La loi de Dirichlet décrit la distribution de tout le vecteur de probabilités des classes. Sa moyenne est

$$
\mathbb{E}[p_k]=\frac{\alpha_k}{S}.
$$

Si l'on écrit la masse de chaque singleton $b_k=e_k/S$ et la masse de l'ensemble complet $u=K/S$, partager également la masse de l'ensemble complet redonne exactement la même moyenne.

$$
b_k+\frac{u}{K}=\frac{e_k+1}{S}.
$$

```pycon
>>> from dstz import Element, edl
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> opinions = edl.dirichlet([[0, 0], [9, 9]])
>>> opinions.probability.tolist(), opinions.uncertainty.tolist()
([[0.5, 0.5], [0.5, 0.5]], [[1.0], [0.1]])
>>> m = edl.to_evidence([9, 9], ["甲", "乙"])
>>> m[Element({"甲"})], m[Element({"甲", "乙"})], betp(m)[Element("甲")]
(0.45, 0.1, 0.5)

```

Les deux lignes de preuve en entrée sont $(0,0)$ et $(9,9)$ ; en ajoutant la concentration initiale unitaire on obtient $(1,1)$ et $(10,10)$. Les deux lignes ont des concentrations totales de 2 et 20, d'où des masses de l'ensemble complet de $2/2=1$ et $2/20=0.1$. La première ligne a un vecteur de probabilités uniforme sur le segment de la classification binaire, la seconde est concentrée autour du milieu. Toutes deux donnent à 甲 une probabilité prédite de 50 %. Si l'on ne dispose que d'une étiquette de classe, noter ces deux prédictions par la vraisemblance marginale $p(y\mid\alpha)=\alpha_y/S$ donne $1/2$ dans les deux cas, le même score. Interpréter un $u$ plus petit comme plus fiable demande encore une validation indépendante. [Sensoy, Kaplan et Kandemir 2018, équations (1)–(5)](https://arxiv.org/abs/1806.01768v3)

[![Beta(1, 1) est uniforme. Beta(10, 10) se concentre autour de la même moyenne de 0.5.](../../assets/dirichlet.png){ .lesson-figure }](../../assets/dirichlet.png)

L'axe horizontal représente la probabilité que le modèle donne à la classe 甲, l'axe vertical la densité de probabilité. En classification binaire, la loi marginale de la probabilité de 甲 est la loi Beta de la figure.

### 11.1.1　Le taux de base dans la logique subjective {#opinion}

Une opinion binaire écrit le soutien, l'opposition et l'indécision sous la forme $(b,d,u)$, dont la somme vaut 1. Si l'on répartit la part indécise selon le taux de base $a$ vers 甲, la probabilité projetée vaut $b+au$. Comparons deux opinions qui, après partage égal, donnent toutes deux 0.5 à 甲. Si l'on fait passer le taux de base de 甲 de 0.5 à 0.8, laquelle est la plus affectée ? [Jøsang, Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1)

```pycon
>>> for support, unknown in [(0.0, 1.0), (0.45, 0.1)]:
...     print([round(support + base * unknown, 2) for base in (0.5, 0.8)])
[0.5, 0.8]
[0.5, 0.53]

```

La variation de la probabilité projetée vaut $(0.8-0.5)u$. Les parts indécises des deux opinions valent respectivement 1 et 0.1, d'où des variations de 0.3 et 0.03. Ici, l'opinion est fixe, seule la convention de projection change. L'appel `edl.dirichlet` ci-dessus utilise une concentration initiale uniforme ajoutant 1 à chaque classe ($\alpha_k=e_k+1$).

## 11.2　Que se passe-t-il si l'on change de perte ? {#loss}

La section 11.1 lit $u$ comme un degré d'insuffisance de preuve, mais la taille voulue de $e_k$ est décidée par l'objectif d'entraînement : changer de perte change le calibrage, il faut donc comparer avec une autre fonction objectif. Supposons que la vraie classe soit 甲 et que le vecteur d'étiquettes soit $y=(1,0)$. L'espérance de l'erreur quadratique sur la probabilité prédite reçoit pour chaque classe la somme du carré de l'écart à la moyenne et de la variance de Dirichlet. Notons $\mu_k=\alpha_k/S$.

$$
\mathcal L=\sum_k (y_k-\mu_k)^2+\sum_k\frac{\mu_k(1-\mu_k)}{S+1}.
$$

Les premiers termes des deux prédictions valent tous deux 0.5, et les seconds termes valent respectivement $0.5/3$ et $0.5/21$. On utilise ici `mse` et l'on désactive la régularisation KL.

```pycon
>>> outputs = [[0, 0], [9, 9]]
>>> labels = [[1, 0], [1, 0]]
>>> edl.classification_loss(outputs, labels, kind="mse", kl_weight=0).round(4).tolist()
[0.6667, 0.5238]

```

À moyenne égale, cet objectif récompense une concentration plus grande. La régularisation ajoutée à l'entraînement, le choix de la fonction d'activation évidentielle et le décalage du jeu de test peuvent tous influencer le $u$ observé. Pour vérifier s'il sait repérer les erreurs, fixez le jeu d'entraînement et le modèle, classez par $u$ croissant, tracez sur l'ensemble de validation la proportion de cas conservés en fonction du taux d'erreur, puis comparez avec un classement par probabilité prédite maximale décroissante. La calibration des probabilités demande en plus de vérifier la justesse dans un même intervalle de probabilité. [Analyse de Shen et al. sur l'EDL](https://arxiv.org/abs/2402.06160) · [Analyse de Juergens et al. sur la perte de second ordre](https://proceedings.mlr.press/v235/juergens24a.html)

## 11.3　Comment deux identificateurs donnent une seule réponse {#classifiers}

On dispose de la preuve d'un modèle unique ; il reste à réunir deux rapports en un seul, alors qu'il n'existe pas d'opération de conjonction entre vecteurs de probabilités. Le [chapitre 27 de l'anthologie](https://doi.org/10.1007/978-3-540-44792-4_27) discute la combinaison de classificateurs en reconnaissance de caractères. Supposons que deux identificateurs lisent tous deux le caractère 甲 et représentent leurs deux rapports par des fonctions de soutien simples de soutien 0.8 et 0.6. Si les sources sont indépendantes, les deux rapports conservent chacun une masse de $0.2\times0.4=0.08$ sur l'ensemble complet. Les trois autres intersections sont toutes 甲, d'où une masse de $1-0.08=0.92$ sur 甲.

```pycon
>>> from dstz import Evidence, ds_rule
>>> character, alphabet = Element({'甲'}), Element({'甲', '乙'})
>>> reader1 = Evidence({character: 0.8, alphabet: 0.2})
>>> reader2 = Evidence({character: 0.6, alphabet: 0.4})
>>> round(ds_rule(reader1, reader2)[character], 2)
0.92

```

Si les deux identificateurs partagent le même résultat de prétraitement, une tache pourrait les faire se tromper en même temps. Comparez d'abord, sur des échantillons tachés, la fréquence de double erreur avec le produit des deux fréquences d'erreur, puis jugez si l'hypothèse d'indépendance est raisonnable. La section suivante passe à un modèle multi-vues moderne, qui construit directement la masse à partir de la quantité de preuve de chaque vue.

## 11.4　Comment fusionner deux vues {#tmc}

L'intersection terme à terme se combine aussi, mais le nombre de paires est le produit des nombres d'éléments focaux des deux côtés ; dès que les classes sont nombreuses, il faut tout énumérer. En conservant les singletons et l'ensemble complet, on peut calculer directement la preuve fusionnée dans un tenseur. Notons $e_k$ et $f_k$ les preuves de la classe $k$ pour les deux vues. La masse de singleton après conjonction vient de trois termes : « singleton avec le même singleton », « singleton avec l'ensemble complet » et « ensemble complet avec singleton ». De $b_k=e_k/S$ et $u=K/S$ on sait que la quantité de preuve se reconstruit par le rapport de masses $K b_k/u$. En divisant la somme de ces trois termes par le produit des masses des deux ensembles complets, le facteur de normalisation s'annule. En multipliant encore par le nombre de classes, on obtient

$$
e_k^{\mathrm{fused}}=e_k+f_k+\frac{e_k f_k}{K}.
$$

```pycon
>>> views, classes = [[2, 0], [0, 2]], ["甲", "乙"]
>>> fused = edl.fuse_views(views)
>>> fused.tolist()
[2.0, 2.0]
>>> first, second = (edl.to_evidence(v, classes) for v in views)
>>> edl.to_evidence(fused, classes) == ds_rule(first, second)
True
>>> edl.fuse_views([[2, 0], [2, 0]]).tolist()
[6.0, 0.0]

```

Lorsque les deux vues soutiennent respectivement 甲 et 乙, les termes croisés $e_k f_k/K$ de chaque classe sont nuls, et la preuve fusionnée vaut $(2,2)$. La dernière ligne répète la même vue en entrée, la preuve de 甲 monte à $2+2+2\times2/2=6$. Si les deux vues partagent l'extracteur de caractéristiques, il faut vérifier si ce renforcement repose sur les données. On peut prendre une vue dupliquée comme témoin et comparer le gain apporté par une vraie seconde vue. [TMC de Han et al.](https://arxiv.org/abs/2102.02051) · [données à six vues et implémentation de l'entraînement](../learning.md)

### 11.4.1　Ce que laisse échapper un entraînement sur le seul résultat fusionné {#joint-loss}

Les deux opinions précédentes soutiennent respectivement 甲 et 乙. En ajoutant 1 aux vecteurs de preuve $[2,0]$ et $[0,2]$ de la section précédente, les vecteurs de concentration des deux vues sont $\alpha=[3,1]$ et $[1,3]$ ; la preuve fusionnée $[2,2]$ plus 1 donne $\alpha=[3,3]$. Supposons que la vraie valeur soit 甲 et désactivons temporairement la régularisation KL selon [Han et al., équations (8)–(11)](https://arxiv.org/abs/2102.02051v1). La perte de chaque opinion est $\psi(S)-\psi(\alpha_{\text{甲}})$. Pour des paramètres entiers positifs, en utilisant $\psi(i+1)-\psi(i)=1/i$, il suffit d'additionner les inverses de $\alpha_{\text{甲}}$ à $S-1$.

```pycon
>>> alphas = [[3, 1], [1, 3], [3, 3]]
>>> losses = [sum(1/i for i in range(a, a+b)) for a, b in alphas]
>>> [round(value, 4) for value in losses]
[0.3333, 1.8333, 0.7833]
>>> round(sum(losses), 4)
2.95

```

En ne regardant que la perte fusionnée 0.7833, on ne peut pas distinguer quelle vue a placé de la preuve sur la mauvaise classe. L'entraînement conjoint compte les trois pertes, et la seconde vue contribue le plus. On peut remettre la régularisation KL dans l'[exemple d'entraînement multi-vues](../learning.md) avec `multiview_loss`.

## 11.5　Changer de règle de fusion modifie-t-il la probabilité de classe ? {#view-conflict}

Changer de règle de fusion change l'endroit où tombe la masse de conflit, alors que la probabilité de décision obtenue après partage égal de l'ensemble complet peut ne pas y réagir. Revenons aux deux vues d'opinions opposées. Chaque vue donne la moitié de sa masse à la classe qu'elle soutient et laisse l'autre moitié sur l'ensemble complet. Sur les quatre paires d'intersections, une est vide, la quantité de conflit vaut 0.25. Avec la règle de Yager, on transfère cette part à l'ensemble complet ; regardons ensuite les sorties des deux modèles.

```pycon
>>> from dstz.evpiece import yager_rule
>>> normalized = ds_rule(first, second)
>>> transferred = yager_rule(first, second, frame=set(classes))
>>> for result in (normalized, transferred):
...     print(betp(result)[Element("甲")], round(result[Element(set(classes))], 4))
0.5 0.3333
0.5 0.5

```

La règle de Dempster divise chacun des trois termes de masse non vide par 0.75, la masse de l'ensemble complet vaut $0.25/0.75=1/3$. La règle de Yager ajoute le conflit à l'ensemble complet, dont la masse devient $0.25+0.25=0.5$. Dans les deux résultats, les masses de 甲 et 乙 sont symétriques ; après partage égal de la masse de l'ensemble complet, la probabilité de décision de 甲 vaut 0.5 dans les deux cas. Si le système demande une revue humaine quand la masse de l'ensemble complet dépasse 0.4, seul le second résultat passe en revue. Ce seuil est une hypothèse de l'exercice. Revenez à la [règle de combinaison de l'unité 5](conflict.md) pour retrouver où sont allés les 0.25 de conflit dans chaque cas.

## 11.6　En classification à trois classes, le réseau peut-il exprimer seul « 甲 ou 乙 » ? {#power-set}

Avec une preuve par classe plus l'ensemble complet, les seuls endroits où placer la masse sont les singletons et l'ensemble complet ; pour donner une masse à « 甲 ou 乙 », il faut autoriser des éléments focaux qui ne sont pas des singletons. Une fois la troisième classe 丙 ajoutée, supposons que l'on veuille donner une masse de 0.6 à « 甲 ou 乙 » et laisser le reste 0.4 sur l'ensemble complet. Avec une tête de classification qui n'autorise que les singletons et l'ensemble complet, peut-on conserver les probabilités prédites tout en conservant les bornes d'origine ?

```pycon
>>> from dstz import Evidence, bel, pl
>>> pair = Element({"甲", "乙"})
>>> group = Evidence({pair: 0.6, Element({"甲", "乙", "丙"}): 0.4})
>>> restricted = edl.to_evidence([2.25, 2.25, 0], ["甲", "乙", "丙"])
>>> class_a = Element({"甲"})
>>> for result in (group, restricted):
...     print([round(betp(result)[Element(k)], 4) for k in "甲乙丙"])
...     print(round(float(bel(class_a, result)), 2), round(float(pl(class_a, result)), 2))
[0.4333, 0.4333, 0.1333]
0.0 1.0
[0.4333, 0.4333, 0.1333]
0.3 0.7

```

Le second résultat partage le 0.6 également entre 甲 et 乙, tout en gardant la masse de l'ensemble complet à 0.4. En inversant par $e_k=K b_k/u$, les quantités de preuve des deux classes valent toutes deux $3\times0.3/0.4=2.25$. La probabilité de décision de 甲 reste $0.3+0.4/3\approx0.4333$, mais sa borne inférieure monte à 0.3 et sa borne supérieure descend à $0.3+0.4=0.7$. Si l'on conserve les trois bornes inférieures des singletons du premier résultat, les trois masses de singleton du second doivent être toutes nulles, ce qui force à donner 1 à l'ensemble complet et pousse la probabilité prédite de 丙 au tiers. Cette contradiction vient des éléments focaux que l'on autorise en sortie. Avec cet exemple, lisez le Power-Set Network proposé par Zhou et al. à BELIEF 2026, examinez comment le canal de classification correspond à des éléments focaux qui peuvent se recouper, et comment les auteurs évaluent le dépistage de l'incertitude. [Résumé et original de l'article](https://doi.org/10.1007/978-3-032-41960-6_9)

## 11.7　Variante de régression : une même loi de prédiction peut-elle se décomposer en deux variances ? {#regression}

Une sortie continue n'a pas de classes auxquelles attribuer de la preuve, et la variance prédite mêle le bruit d'observation et l'incertitude sur la moyenne. Dans le modèle normal-inverse-gamma, les paramètres sont dans l'ordre la position $\gamma$, le poids de précision de la moyenne $\nu$, la forme $\alpha$ et l'échelle $\beta$. La loi de prédiction est une loi de Student à $2\alpha$ degrés de liberté, de position $\gamma$, dont le carré de l'échelle vaut $\beta(1+\nu)/(\nu\alpha)$. Posons $\gamma=0,\alpha=2$ et essayons deux jeux de $\nu,\beta$ différents.

```pycon
>>> for params in ([0, 1, 2, 1], [0, 3, 2, 1.5]):
...     prediction = edl.regression_prediction(params)
...     print(float(prediction.aleatoric), float(prediction.epistemic))
1.0 1.0
1.5 0.5

```

**Réponse.** Les deux jeux ont 4 degrés de liberté et un carré d'échelle de 1. Pour $d>2$ degrés de liberté, la variance d'une loi de Student vaut le carré de l'échelle multiplié par $d/(d-2)$ ; la variance totale vaut donc 2 dans les deux cas. La décomposition entre variance du bruit des données $\beta/(\alpha-1)$ et variance de la moyenne $\beta/[\nu(\alpha-1)]$ diffère pourtant. Les deux jeux de paramètres donnent exactement la même loi de prédiction avec une décomposition différente, ce qui montre que la loi de prédiction seule ou la vraisemblance d'une même observation ne déterminent pas uniquement la décomposition des variances : il faut des mesures répétées, une variation de la taille de l'échantillon d'entraînement ou une hypothèse supplémentaire ; pour tester la décomposition, on peut faire des mesures répétées sur une entrée fixe, puis changer le nombre d'échantillons d'entraînement et observer la réponse des deux termes. [Amini et al. 2020](https://arxiv.org/abs/1910.02600)

### 11.7.1　Loi de prédiction identique, perte de régression identique ? {#der-loss}

Reprenons les deux jeux de paramètres ci-dessus. Les densités prédites sont identiques, donc la vraisemblance logarithmique négative pour une même observation l'est aussi. [Amini et al., équations (8)–(10)](https://arxiv.org/abs/1910.02600v2) ajoutent en plus $\lambda |y-\gamma|(2\nu+\alpha)$. Prenons $\lambda=1$ et voyons si le terme de régularisation peut les distinguer.

```pycon
>>> for y in (0, 1):
...     print([abs(y - gamma)*(2*nu + alpha)
...            for gamma, nu, alpha, beta in ([0, 1, 2, 1], [0, 3, 2, 1.5])])
[0, 0]
[4, 8]

```

Quand la prédiction tombe exactement juste, les deux jeux de paramètres donnent la même perte. Avec un écart absolu de 1, les termes de régularisation valent respectivement 4 et 8, et la perte totale du second jeu dépasse de 4. On peut comparer dans l'[exemple d'entraînement en régression](../learning.md) la perte totale avec `regression_loss` pour des coefficients de régularisation de 0 et 1.

Depuis [l'usage des sorties de classification](../functions/edl.md#usage-dstz.edl.dirichlet), accédez à [dirichlet](../../api/edl.md#dstz.edl.dirichlet), [classification_loss](../../api/edl.md#dstz.edl.classification_loss) et [fuse_views](../../api/edl.md#dstz.edl.fuse_views). Pendant l'entraînement, conservez les tenseurs du backend. `to_evidence` convertit un échantillon unique en flottants Python, adapté aux requêtes après inférence. Les deux variances correspondant aux paramètres de régression se vérifient dans [regression_prediction](../../api/edl.md#dstz.edl.regression_prediction).

Deux coûts : l'échelle de la preuve est fixée par la perte, et $u$ doit être vérifié sur l'ensemble de validation par classement et calibration ; quand la tête de classification ne reçoit que les singletons et l'ensemble complet, elle ne peut pas représenter directement « 甲 ou 乙 », et à probabilité prédite égale les bornes des singletons se resserrent. Le chapitre suivant traite la mesure : comment la dispersion de la masse sur les étiquettes des éléments focaux et le nombre de candidats à l'intérieur d'un élément focal se combinent en un nombre d'incertitude.

## 11.8　Ressources associées {#resources}

Faites une comparaison avec la [loi de Dirichlet de PyTorch](https://docs.pytorch.org/docs/stable/distributions.html#dirichlet). Passez le vecteur de concentration puis son décuple à `Dirichlet` et comparez `mean` et `variance` des deux objets. Les moyennes sont égales ; quel jeu d'échantillons est le plus concentré ?

## 11.9　Références {#references}

1. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
2. Audun Jøsang (2016). [Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1). *Springer*.
3. Maohao Shen et al. (2024). [Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160). *arXiv*, 2402.06160.
4. Mira Juergens et al. (2024). [Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html). *Proceedings of Machine Learning Research*, 235, 22624–22642.
5. Galina Rogova (2008). [Combining the Results of Several Neural Network Classifiers](https://doi.org/10.1007/978-3-540-44792-4_27). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 683–692.
6. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
7. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
8. Alexander Amini et al. (2020). [Deep Evidential Regression](https://arxiv.org/abs/1910.02600v2). *arXiv*, 1910.02600v2.
9. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
10. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.

[Unité suivante : incertitude et quantité d'information](information.md) · [Parcours d'apprentissage](index.md)
