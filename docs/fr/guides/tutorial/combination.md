---
title: Règles de fusion d'évidences de Dempster–Shafer et exemple Python
description: Calculez à la main la masse de conflit 0.18 à partir des prévisions du radar et de la station au sol, puis comparez avec DSTZ les règles conjonctive, normalisée de Dempster et disjonctive, et observez comment un conflit élevé modifie le résultat de la fusion.
image: assets/intersection.png
---

# 4　Comment combiner deux messages

!!! abstract "Points clés du chapitre"
    - **Question** : Comment deux rapports se combinent-ils en une seule fonction de masse, et à quelles conditions changer l'ordre ou fusionner étape par étape donne-t-il le même résultat ?
    - **Pistes** : Quand les deux rapports sont vrais en même temps, dans quel ensemble le candidat doit-il se trouver ? D'où vient la probabilité que chaque paire de candidats apparaisse ensemble ? Comment traiter la partie dont l'intersection est vide sous la condition de compatibilité ?
    - **Méthode** : Multiplication des paires → regroupement par intersection → traitement séparé de la masse de conflit $K$ ; division par $1-K$ sous compatibilité.
    - **Limites** : L'indépendance est une condition préalable ; la règle n'est pas définie lorsque $K=1$ ; il faut rapporter $1-K$ avec le résultat.

**Structure du chapitre**

```mermaid
mindmap
  root((Comment combiner deux messages))
    4.1 Construction en trois étapes
      Multiplication des paires
      Regroupement par intersection
      Terme de conflit K
    4.2 Masse compatible minuscule
      Rapporter 1-K avec le résultat
    4.3 Variantes
      Supprimer c puis normaliser
      Non défini lorsque K=1
    Limites et coûts
      L'indépendance est requise
      La normalisation exige K inférieur à 1
```

### Retour sur les chapitres précédents

L'unité 1 ajoute la probabilité de chaque enregistrement à l'ensemble candidat qu'il désigne pour obtenir des masses, puis additionne les masses des éléments focaux entièrement contenus dans un événement pour obtenir une borne inférieure, et les masses des éléments focaux qui intersectent l'événement pour obtenir une borne supérieure ; l'enregistrement de pluie donne ainsi la borne inférieure 0.42 et la borne supérieure 0.82. L'unité 2 remplace la condition de sommation par « l'élément focal $B$ contient $A$ » et définit la fonction commune $Q(A)=\sum_{B\supseteq A}m(B)$, ce qui transforme la conjonction non normalisée en multiplication terme à terme sur $Q$ ; en multipliant puis en inversant deux tableaux de masses identiques et mutuellement indépendants, la conjonction non normalisée donne 0.08 pour l'ensemble vide et 0.56 pour le singleton a. L'unité 3 écrit un nouveau message comme une masse unité $m_E(E)=1$ sur l'événement $E$, le conjointe avec la preuve d'origine puis normalise par $\operatorname{Pl}(E)$.

La conjonction de l'unité 3 n'avait qu'une masse unité d'un seul côté ; elle ne faisait qu'ajouter une assertion, et après normalisation la masse de l'ensemble vide était éliminée sans autre explication. Lorsque deux rapports portant chacun plusieurs éléments focaux se rencontrent, la manière dont les ensembles candidats s'apparient, dont les produits se regroupent par intersection et où peut aller la masse d'intersection vide en dehors du dénominateur n'avaient pas été définies ; la construction en trois étapes de ce chapitre répond à ce besoin.

### Limites antérieures

- **Moyenne arithmétique** : en faisant la moyenne position par position du radar (pluie 0.6, univers 0.4) et de la station au sol (beau temps 0.3, univers 0.7), on obtient 0.3, 0.15 et 0.55, sans comparer les ensembles candidats.
- **Valeur conservatrice** : prendre le minimum terme à terme des vraisemblances des deux sources donne pour la pluie $\min(1,0.7)=0.7$, identique à l'usage de la seule station au sol ; le 0.6 du radar ne laisse aucune trace dans le résultat combiné.
- **Addition terme à terme** : le total devient 2, ce qui n'est plus une fonction de masse.
- **Intersection terme par terme** : le conditionnement de l'unité 3 n'absorbe qu'une seule contrainte ; il n'existe pas d'opération correspondante à l'arrivée d'un second rapport.
- **Condition préalable manquante** : $m_1(B)m_2(C)$ n'est valable que pour des tirages indépendants ; une fois la masse de l'ensemble vide calculée, elle n'a nulle part où aller.

### Points clés de cette unité

- **Construction en trois étapes** : ① apparier les candidats pour définir la probabilité $m_1(B)m_2(C)$ (même lieu et même temps, indépendants l'un de l'autre) ; ② regrouper par intersection pour obtenir $m_{\cap}(A)$ ; ③ traiter séparément les termes d'ensemble vide, et sous compatibilité diviser les termes non vides par $1-K$.
- **Pourquoi diviser par $1-K$** : sous compatibilité, la masse totale vaut exactement $1-K$, les poids relatifs des termes non vides restent inchangés, et la pluie et le beau temps restent dans le rapport $0.42:0.12$.
- **Intersection ou union** : l'intersection correspond au cas où les deux rapports sont vrais, l'union au cas où au moins un rapport a un ensemble candidat contenant la valeur vraie ; l'union des quatre cases est l'univers complet.
- **Trois sorties** : la conjonction répond « ce que les deux permettent en commun », la normalisation « ce qui reste sous compatibilité », la disjonction « ce que l'on peut exclure lorsqu'au moins un rapport est vrai » ; la disjonction remplace seulement l'intersection de la deuxième étape par une union.

!!! important "Formule centrale"
    $$m_D(A)=\frac{\sum_{B\cap C=A}m_1(B)m_2(C)}{1-K},\qquad K=\sum_{B\cap C=\varnothing}m_1(B)m_2(C)$$

### Limites et coûts

- **Indépendance** : elle ne figure ni dans le tableau ni dans la définition ; deux rapports du même capteur comptent deux fois la même source.
- **La normalisation exige $K<1$** : si en 4.3 on supprime le c commun et renormalise la masse restante, on obtient $1-K=0$, et la règle de Dempster ne peut pas normaliser ; si a et b peuvent être vrais simultanément, il faut redéfinir le cadre.
- **$1-K$ n'apparaît pas dans le résultat** : en 4.2, la masse compatible vaut $0.01^2=0.0001$, et après normalisation $m_D(\{c\})=1$ ; il faut donc rapporter aussi $1-K=0.0001$.
- **Suite** : la destination de la masse de conflit, les sources répétées et la fiabilité sont laissées à l'unité 5.

!!! warning "Pièges à éviter"
    Considérer le $1-K$ de 4.2 comme un facteur de normalisation déplaçable à volonté est une erreur : si l'on supprime le c commun en 4.3, normalise, puis apparie, on obtient $1-K=0$, et la règle n'est pas définie.

## 4.1　Décomposer une combinaison en trois étapes {#_1}

Chacun des deux rapports répartit sa masse entre plusieurs ensembles candidats ; un appariement associe un ensemble candidat d'un appareil à un ensemble candidat de l'autre. Pour donner une valeur numérique à « les deux sont vrais », il faut d'abord attribuer une probabilité à chaque appariement, puis décider quels appariements entrent dans le résultat et ce que l'on fait de la masse restante. Un appariement suppose aussi une condition préalable : les deux rapports portent sur le même temps, le même lieu et la même définition du temps météorologique.

**Première étape : calculer la probabilité d'apparition de chaque paire d'ensembles candidats.** Supposons que le radar fournisse l'ensemble candidat $B$ et la station au sol l'ensemble candidat $C$. Sous l'hypothèse d'indépendance, la probabilité que cette paire d'ensembles candidats apparaisse vaut $m_1(B)m_2(C)$.

**Deuxième étape : regrouper les masses par intersection.** Le temps qui satisfait les deux rapports appartient nécessairement à $B\cap C$. Plusieurs paires d'ensembles candidats peuvent produire la même intersection $A$ ; il faut donc additionner les masses de ces appariements.

$$
m_{\cap}(A)=\sum_{B\cap C=A}m_1(B)m_2(C).
$$

Ici, « beau temps » désigne tous les cas sans pluie, et l'univers complet est $\Omega$.

| Radar et station au sol | Beau temps, 0.3 | Univers, 0.7 |
| --- | --- | --- |
| Pluie, 0.6 | Ensemble vide, 0.18 | Pluie, 0.42 |
| Univers, 0.4 | Beau temps, 0.12 | Univers, 0.28 |

[![Les quatre intersections ont pour masses 0.18, 0.42, 0.12 et 0.28.](../../assets/intersection.png){ .lesson-figure }](../../assets/intersection.png)

La hauteur des lignes représente la masse donnée par le radar, la largeur des colonnes celle donnée par la station au sol. L'aire en haut à gauche est la masse de conflit $0.6\times0.3=0.18$.

**Troisième étape : décider comment traiter le conflit.** Notons $K=m_{\cap}(\varnothing)$. Si l'on conditionne par la compatibilité des deux côtés, on conserve la masse totale $1-K$ et on la ramène à 1. C'est la règle de Dempster normalisée, qui exige $K<1$.

$$
m_D(A)=\frac{m_{\cap}(A)}{1-K},\qquad A\ne\varnothing.
$$

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule, disjunctive_rule
>>> empty = Element(set())
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> for rule in (conjunctive_rule, ds_rule, disjunctive_rule):
...     out = rule(radar, station)
...     print([round(out.get(key, 0.0), 4) for key in (empty, rain, dry, sky)])
[0.18, 0.42, 0.12, 0.28]
[0.0, 0.5122, 0.1463, 0.3415]
[0.0, 0.0, 0.0, 1.0]

```

Les quatre colonnes de la sortie correspondent dans l'ordre à l'ensemble vide, à la pluie, au beau temps et à l'univers complet. La première ligne conserve le conflit 0.18. La deuxième divise les termes non vides par $0.82$, et la masse de la pluie passe de $0.42$ à $0.42/0.82\approx0.5122$. Le rapport des masses de la pluie et du beau temps reste $0.42:0.12$, si bien que la normalisation conserve les poids relatifs entre termes non vides.

Échanger les deux rapports ne change que l'ordre de la somme des appariements ; la conjonction et la normalisation restent inchangées. Une fusion de trois rapports ou plus, étape par étape, donne le même tableau que l'appariement de toutes les paires suivi d'une normalisation, dès que $1-K>0$ à chaque étape.

La troisième ligne applique la règle disjonctive. Lorsqu'on sait seulement qu'au moins un ensemble candidat contient la valeur vraie, l'union des deux la couvre. L'union des quatre cases donne ici exactement l'univers complet. Les trois questions auxquelles répondent la conjonction, la normalisation et la disjonction sont respectivement : ce que les deux côtés permettent en commun, ce qui reste sous compatibilité, et ce que l'on peut exclure lorsqu'au moins un rapport est vrai. [Dempster 1967](https://doi.org/10.1214/aoms/1177698950) · [Smets 1993](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 4.2　Interpréter le résultat normalisé lorsque la masse compatible est minuscule {#_2}

La troisième étape divise tous les termes non vides par $1-K$ ; que la masse compatible vaille 0.82 ou 0.0001, le résultat redevient une fonction de masse, et l'ordre de grandeur de $1-K$ n'est pas visible dans le résultat. Cette section examine le cas où $1-K$ est extrêmement petit, en reprenant la structure du contre-exemple de Zadeh. Le premier rapport attribue 0.99 à a et 0.01 à c, le second attribue 0.99 à b et 0.01 à c. Seuls c et c sont compatibles. Prédisez d'abord le résultat normalisé, puis exécutez le code ci-dessous ; les deux dernières requêtes consultent successivement le résultat non normalisé et le résultat normalisé.

```pycon
>>> a, b, c = (Element({key}) for key in "abc")
>>> first = Evidence({a: 0.99, c: 0.01})
>>> second = Evidence({b: 0.99, c: 0.01})
>>> raw = conjunctive_rule(first, second)
>>> round(raw[empty], 4), round(raw[c], 4)
(0.9999, 0.0001)
>>> ds_rule(first, second)[c]
1.0

```

La masse avec laquelle les deux rapports soutiennent c vaut $0.01^2=0.0001$. Après normalisation, $m_D(\{c\})=1$, car c est le seul candidat sous la condition de compatibilité. En rapportant ce résultat, il faut aussi donner $1-K=0.0001$. Le lecteur peut ainsi juger de la petitesse de la masse compatible dont dépend la conclusion, et vérifier en conséquence si le cadre de discernement est complet et si les deux sources décrivent le même objet. [Discussion de Zadeh](https://doi.org/10.1142/9789814261302_0033) · [Analyse du conflit par Smets](https://doi.org/10.1016/j.inffus.2006.04.003)

## 4.3　Variante : et si les deux côtés suppriment c puis normalisent {#c}

En 4.2, la normalisation intervient après l'appariement : la masse de conflit est d'abord calculée puis éliminée. Si, avant la fusion, on traite la petite masse c commune aux deux rapports comme du bruit et qu'on la supprime, puis que l'on renormalise à 1 la masse restante de chaque côté, les deux rapports deviennent $m_1'(\{a\})=1$ et $m_2'(\{b\})=1$. Il ne reste alors que l'appariement de a avec b, d'intersection vide : le conflit devient toute la masse, $K=1$ et $1-K=0$, et la règle de Dempster ne peut pas normaliser. Cette variante montre que le fait de conserver ou de supprimer une petite masse, ainsi que le moment où intervient la normalisation, influencent tous deux la conclusion.

```pycon
>>> left, right = Evidence({a: 1.0}), Evidence({b: 1.0})
>>> conjunctive_rule(left, right)[empty]
1.0
>>> try:
...     ds_rule(left, right)
... except ValueError:
...     print("相容质量为零")
相容质量为零

```

**Explication.** En conflit total, le dénominateur est nul. Si l'on ajoute seulement un nombre positif au dénominateur, les numérateurs de tous les termes non vides restent nuls et la masse totale après normalisation est elle aussi nulle. Si a et b peuvent être vrais simultanément dans le problème réel, il faut redéfinir le cadre pour qu'il contienne l'état où les deux sont vrais en même temps.

À partir de [l'usage conjonctif](../functions/evpiece/dual.md#usage-dstz.evpiece.dual.conjunctive_rule), entrez dans [combine_focals](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) pour identifier les deux étapes de multiplication par paires et d'accumulation par clé identique. Regardez ensuite [ds_rule](../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule). DSTZ additionne directement la masse non vide, ce qui peut réduire la perte de précision due à la soustraction lorsque le conflit est proche de 1.

Où est passée $K$, que faire lorsqu'un même capteur compte deux fois la même source, et comment traiter des sources dont la fiabilité n'est pas absolument garantie : tout cela est laissé à l'unité suivante.

## 4.4　Ressources associées {#resources}

La [3e conférence BFTA 2025 · Combiner des fonctions de croyance](https://www.bfasociety.org/BFTA2025/index.html#programme) propose des notes de cours publiques. Utilisez le même tableau d'appariement pour comparer conjonction et disjonction et trouver les cases où les deux règles commencent à diverger.

## 4.5　Références {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
3. Lotfi A. Zadeh (1996). [A Simple View of the Dempster-Shafer Theory of Evidence and its Implication for the Rule of Combination](https://doi.org/10.1142/9789814261302_0033). *Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems*, 674–679.
4. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.

[Unité suivante　Conflit, fiabilité et sources redondantes](conflict.md) · [Parcours d'apprentissage](index.md)
