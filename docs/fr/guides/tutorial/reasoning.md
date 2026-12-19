# 8　Évaluation multi-attributs et base de règles de croyance (BRB)

!!! abstract "Points clés du chapitre"
    - **Question** : une même évaluation est fournie par plusieurs attributs, chacun doté de son propre poids de préférence et de sa fiabilité de données ; les deux types de coefficients peuvent-ils entrer dans une même table de résultats ?
    - **Piste** : en 8.1, le résidu après remise de fiabilité est transféré à l'ensemble complet ; si l'on utilise plutôt la règle ER de 8.2, où la fiabilité et les poids apparaissent-ils chacun ?
    - **Méthode** : la fiabilité remet à l'échelle les sous-ensembles propres d'une seule source (8.1), tandis que les poids n'entrent dans la règle ER qu'au moment de l'agrégation entre attributs (8.2).
    - **Limites** : les poids de règle, les poids d'attribut et les coefficients de fiabilité sont donnés de l'extérieur dans les exemples chiffrés, et 8.3.3 ajuste par ailleurs les conséquents à partir de notes de commande (l'article original permet de les régler à partir des données sous contraintes) ; lorsque les attributs sont enchaînés, les combinaisons d'éléments focaux que la table de masses jointe doit énumérer croissent exponentiellement avec le nombre de variables.

**Structure du chapitre**

```mermaid
mindmap
  root((Évaluation multi-attributs et base de règles de croyance))
    8.1 Remise de fiabilité
      Sous-ensembles propres multipliés par r
      Part réduite transférée à l'ensemble complet
      Conflit et masse de l'ensemble complet
    8.2 Règle ER
      Support pondéré v
      Cas particulier entièrement fiable
    8.3 Base de règles de croyance
      Poids d'activation
      Conséquent et reliquat de poids
      Entraînement et ajout ou suppression de règles
    Limites
      Paramètres donnés de l'extérieur ou appris
      Enchaînement d'attributs renvoyé à l'unité suivante
```

L'exemple chiffré de ce chapitre figure dans le tableau ci-dessous :

| Source | Bon | Moyen | Poids $w$ | Fiabilité $r$ |
| --- | ---: | ---: | ---: | ---: |
| Rapidité | 0.8 | 0.2 | 0.6 | 0.8 |
| Service | 0.3 | 0.7 | 0.4 | 0.5 |

### Rappel des unités précédentes

Les opérations des unités 1 à 7 agissent toutes sur une table d'éléments focaux et ne présentent pas encore de structure en lignes entre attributs. Pour interroger un événement $A$, on additionne les masses des éléments focaux entièrement contenus dans $A$ pour obtenir $\operatorname{Bel}(A)$, et les masses des éléments focaux qui intersectent $A$ pour obtenir $\operatorname{Pl}(A)$ (unité 1) ; l'unité 4 apparie deux tables par intersection en multipliant leurs masses, note $K$ la partie d'intersection vide et divise les autres termes par $1-K$ ; l'unité 5 remet à l'échelle une source unique selon la fiabilité $r$, en multipliant par $r$ la masse des sous-ensembles propres et en transférant la part réduite à l'ensemble complet, par exemple 0.6 et 0.4 deviennent 0.48 et 0.52 avec $r=0.8$ (ici 0.4 est déjà la masse de l'ensemble complet, qui devient $0.4\times0.8+(1-0.8)=0.52$). L'unité 7 retrace quant à elle l'origine d'une table : elle construit une table de masses à partir d'un contour ponctuel, de vraisemblances, de descriptions floues ou de comptages d'échantillons.

Ces opérations ne modifient que les poids ou la répartition des masses à l'intérieur de la table d'éléments focaux et ne créent aucune structure entre attributs. La conjonction de l'unité 4 est symétrique entre les deux rapports, et la remise de l'unité 5 ne modifie que les masses des éléments focaux à l'intérieur d'une seule source ; ni l'une ni l'autre ne produit de poids entre attributs, et ni l'une ni l'autre ne distingue la fiabilité des données de l'importance d'un attribut. Lorsque des attributs fournissent des composantes de préférence et que chacun possède en outre sa propre fiabilité, il n'avait pas encore été défini s'il fallait d'abord intégrer la fiabilité dans chaque ligne avant de combiner, ou agréger directement en une seule fois les supports bruts, les poids et les résidus de fiabilité.

### Limites précédentes

- **Rien qu'une table d'éléments focaux** : les opérations des unités 1 à 6 se déroulent sur la table d'éléments focaux (l'unité 4 fusionne deux rapports, l'unité 5 traite une source), l'unité 7 en construit une à partir d'un contour, et ce chapitre l'étend en plusieurs lignes selon les attributs.
- **Deux opérations sans poids** : la conjonction de l'unité 4 et la remise de l'unité 5 ne produisent pas de poids et ne distinguent pas la fiabilité des données de l'importance des attributs.
- **Même valeur numérique** : la part de bonnes notes de la rapidité vaut 0.8, égale à la fiabilité 0.8 ; le poids 0.6 multiplié par le support de niveau 0.8 donne 0.48, et la masse 0.6 multipliée par la fiabilité 0.8 donne aussi 0.48 ; le produit seul ne dit pas ce qui a été multiplié, alors que le sens et l'étape d'application diffèrent.
- **Symétrie de la conjonction** : dans le cas particulier ER de cette page, les poids d'attribut ne peuvent pas être écrits directement dans la conjonction ; ils n'entrent que dans le coefficient linéaire et le produit de 8.2.

### Apports de cette unité

- **Deux voies** : 8.1 est la remise de Shafer suivie de la combinaison de Dempster, n'utilise que la fiabilité ; la formule ER de 8.2 utilise directement le $p$ brut, le poids $w$ et $(1-r)$, sans utiliser la sortie de 8.1, le poids et la fiabilité occupant des positions différentes dans une même étape.
- **8.1 n'utilise que la fiabilité** : on multiplie par $r$ la masse de chaque sous-ensemble propre et la part réduite est transférée à l'ensemble complet ; les deux tables remises à l'échelle sont ensuite combinées par Dempster, le conflit et la masse de l'ensemble complet étant fixés conjointement par les deux étapes.
- **Le poids entre en 8.2** : support pondéré $v_{ji}=w_i p_{ji}$ ; les deux premiers termes correspondent chacun au résidu de fiabilité d'une source multiplié par le support de l'autre source pour ce niveau, le troisième correspond aux deux sources qui pointent ensemble vers le même niveau.
- **Vérification du cas particulier ER** : quand les deux rapports sont entièrement fiables, les deux premiers termes sont nuls ; pour « Bon », $0.24/(0.24+0.14)\approx0.6316$ coïncide avec la conjonction normalisée des deux masses ponctuelles brutes.
- **Conséquents stockés à part** : une règle peut soutenir simultanément plusieurs conclusions, et la part non tranchée n'a pas à être comprimée en un point.

!!! important "Formule centrale"
    $$t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2},\qquad p_j=\frac{t_j}{\sum_k t_k}$$

    Le domaine de validité est donné en 8.2 : deux preuves indépendantes, les éléments focaux de chaque preuve ne contenant qu'un seul niveau (aucun ensemble composé), une même preuve pouvant soutenir plusieurs niveaux simultanément et la somme des supports de chaque ligne valant 1, avec $0\le w_i\le1$, $0\le r_i\le1$, $\sum_k t_k>0$.

### Limites et coûts

- **Paramètres donnés de l'extérieur** : en 8.3.3 de cette page, seuls les conséquents sont ajustés (l'article original permet aussi d'ajuster les poids de règle et d'attribut sous contraintes) ; lorsque les confiances de « Bon » des règles rapide et lente valent respectivement 0.7 et 0.2 (vecteurs de conséquents $(0.3,0.7)$ et $(0.8,0.2)$), l'erreur quadratique moyenne (MSE) vaut 0.006667 et la somme des erreurs au carré 0.02 ; les poids et les coefficients de remise restent donnés de l'extérieur dans les exemples.
- **Le nombre de règles atteint des centaines voire des milliers** : il est difficile de déterminer entièrement par jugement subjectif la confiance des conséquents, le poids de règle et le poids d'attribut de chaque règle (Yang et al. 2007).
- **Portée du cas particulier** : la formule de 8.2 exige que les éléments focaux de chaque preuve ne contiennent qu'un seul niveau (aucun ensemble composé) et que la somme des supports de chaque ligne vaille 1 ; si un rapport n'est rempli qu'à moitié ou présente des éléments focaux composés, il faut revenir à la formule générale et énumérer les intersections d'éléments focaux.
- **Espaces de sortie différents** : la combinaison avec remise de 8.1 comporte un terme d'ensemble complet, ses trois colonnes valant $(0.5931,0.2739,0.1330)$ ; le cas particulier ER de 8.2 ne donne que $(0.6825,0.3175)$, et ramener les deux premières colonnes de 8.1 à une somme de 1 donne $(0.6840,0.3160)$, différent du résultat ER, et forcer la normalisation à une somme de 1 efface aussi le terme d'ensemble complet. La différence ne porte pas seulement sur l'espace de sortie : ER normalise séparément poids et fiabilité avant de les écrire dans la même étape, ce n'est pas la même formule que la remise de Shafer de 8.1, et les deux voies ne s'obtiennent pas l'une de l'autre par simple mise à l'échelle.
- **Ajout et suppression de règles** : après avoir ajouté une copie de la règle rapide, « Bon » passe de 0.4370 à 0.5413 ; la difficulté d'enchaîner les attributs est laissée à l'unité 9.

!!! warning "Piège fréquent"
    Mélanger poids, support de niveau et fiabilité en un seul coefficient fait perdre l'identifiabilité : le poids 0.6 multiplié par le support de niveau 0.8 et la masse 0.6 multipliée par la fiabilité 0.8 donnent tous deux 0.48, le produit seul ne permet pas de dire si 0.8 est un support de niveau ou une fiabilité.

## 8.1　Calculer d'abord la remise de fiabilité {#_1}

On règle d'abord la colonne de fiabilité, car la remise s'effectue élément focal par élément focal, sur un objet différent de celui sur lequel agissent les poids d'attribut. La remise de fiabilité multiplie par $r$ la masse de chaque sous-ensemble propre et transfère la masse réduite à l'ensemble complet, ce qui signifie que cette part de support ne permet pas de distinguer les niveaux. Dans l'ordre « Bon, Moyen, ensemble complet », le rapport de rapidité vaut après remise $(0.64,0.16,0.20)$ et le rapport de service $(0.15,0.35,0.50)$. On suppose que les deux rapports peuvent servir de preuves indépendantes pour une même évaluation, et on les combine par la règle de Dempster.

[![La remise de fiabilité laisse 0.20 non engagé pour la rapidité et 0.50 pour le service.](../../assets/discount.png){ .lesson-figure }](../../assets/discount.png)

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import shafer_discounting
>>> good, fair, all_grades = (Element(s) for s in ({"好"}, {"一般"}, {"好", "一般"}))
>>> speed = Evidence({good: 0.8, fair: 0.2})
>>> service = Evidence({good: 0.3, fair: 0.7})
>>> first = shafer_discounting(speed, 0.8)
>>> second = shafer_discounting(service, 0.5)
>>> [round(first[key], 2) for key in (good, fair, all_grades)]
[0.64, 0.16, 0.2]
>>> round(ds_rule(first, second)[all_grades], 4)
0.133

```

Lorsque les deux rapports soutiennent des niveaux opposés, il naît un conflit de masse $K=0.64\times0.35+0.16\times0.15=0.248$. Ce n'est que si les deux côtés conservent l'ensemble complet que l'intersection est l'ensemble complet. Après normalisation, la masse de l'ensemble complet vaut donc $0.20\times0.50/(1-K)\approx0.1330$. Cette étape n'utilise que la fiabilité ; la section suivante introduit les poids d'attribut.

## 8.2　Calcul manuel de la règle ER de Yang et Xu {#yang-xu-er}

La valeur 0.133 calculée à la section précédente est indépendante des deux poids ; les 0.6 et 0.4 du tableau n'interviennent qu'entre attributs ; la règle ER décrit précisément cette action et écrit le résidu de fiabilité comme coefficient $(1-r_i)$. On se place dans le cas particulier de l'article de 2013 : deux preuves indépendantes, dont les éléments focaux ne contiennent qu'un seul niveau (aucun ensemble composé), et dont la somme des supports de chaque ligne vaut 1. ER est l'abréviation de evidential reasoning (raisonnement évidentiel). Le support donné au niveau $j$ par le $i$-ième rapport est noté $p_{ji}$, le support pondéré $v_{ji}=w_i p_{ji}$. Dans ce cas particulier, le produit des deux supports qui pointent ensemble vers le même niveau, ainsi que les deux contributions où un seul côté est conservé, constituent le score non normalisé.

$$
t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2}.
$$

$$
p_j=\frac{t_j}{\sum_k t_k}.
$$

Pour « Bon », les supports pondérés donnés par la rapidité et le service sont respectivement 0.48 et 0.12. En substituant, on obtient $0.5\times0.48+0.2\times0.12+0.48\times0.12=0.3216$. Les supports pondérés de « Moyen » sont 0.12 et 0.28, avec un score de $0.5\times0.12+0.2\times0.28+0.12\times0.28=0.1496$. Une fois ces deux scores obtenus par l'équation (40) du corollaire 3 de l'article, on divise par le total 0.4712 selon l'équation (29). Le facteur d'échelle commun aux niveaux s'annule à la division. [Règle ER à deux sources de Yang et Xu 2013](https://doi.org/10.1016/j.artint.2013.09.003)

```pycon
>>> left = [0.6 * p for p in (0.8, 0.2)]
>>> right = [0.4 * p for p in (0.3, 0.7)]
>>> scores = [(1 - 0.5) * x + (1 - 0.8) * y + x * y for x, y in zip(left, right)]
>>> [round(score, 4) for score in scores]
[0.3216, 0.1496]
>>> [round(score / sum(scores), 4) for score in scores]
[0.6825, 0.3175]

```

Ce cas particulier ER n'attribue de support final qu'aux niveaux d'évaluation. La combinaison avec remise de l'étape précédente produisait aussi l'ensemble complet : les espaces de sortie diffèrent. Si le rapport comporte lui-même l'entrée « Bon ou Moyen », il faut énumérer les intersections d'éléments focaux dans la formule générale et distinguer la part sans évaluation de celle du résidu de fiabilité. Forcer les deux premières colonnes à une somme de 1 efface cette information.

**Variante.** Rendons les deux rapports entièrement fiables tout en gardant des poids positifs. Les deux premiers termes de la formule s'annulent, et le produit commun de poids s'annule au numérateur et au dénominateur. Le résultat pour « Bon » est $0.24/(0.24+0.14)\approx0.6316$. Il coïncide alors avec la conjonction normalisée des deux masses ponctuelles brutes. Si, pour chaque niveau, la somme des scores des deux côtés est nulle (par exemple avec des preuves entièrement fiables dont les niveaux soutenus sont disjoints), le dénominateur est nul lui aussi.

```pycon
>>> round(ds_rule(speed, service)[good], 4)
0.6316

```

## 8.3　Comment une base de règles de croyance produit une évaluation {#brb}

La formule de 8.2 exige que les éléments focaux de chaque preuve ne contiennent qu'un seul niveau et que la somme des supports de chaque ligne vaille 1 (aucun ensemble composé) ; lorsque le rapport n'est rempli qu'à moitié ou présente des éléments focaux composés, il faut revenir à la formule générale pour énumérer les intersections d'éléments focaux. La base de règles de croyance (Belief Rule Base, BRB) écrit ce type d'agrégation sous forme de table de règles, où les conséquents sont stockés séparément et où une règle peut soutenir simultanément plusieurs conclusions. Par exemple, un expert estime que lorsque la livraison est rapide, la confiance de l'évaluation « Bon » est 0.8 et celle de « Moyen » 0.2. En réunissant de telles règles et en saisissant un enregistrement concret de rapidité, on peut inférer l'évaluation finale par RIMER. Commençons par ces deux règles.

| Antécédent de la règle | Poids de la règle | Conséquent Bon | Conséquent Moyen |
| --- | ---: | ---: | ---: |
| Rapide | 1 | 0.8 | 0.2 |
| Lent | 0.5 | 0.1 | 0.9 |

On convertit la rapidité en une note de 0 à 100, plus la valeur est élevée plus c'est rapide. On prend 0 et 100 comme valeurs de référence du lent et du rapide. 60 se situe entre les deux ; l'interpolation linéaire donne 0.4 pour lent et 0.6 pour rapide. À noter que les valeurs de référence sont fournies en ordre croissant, alors que la table de règles place la règle rapide en première ligne.

```pycon
>>> from dstz.evpiece import reference_matching, rule_activation, brb_inference
>>> slow, fast = reference_matching(60, [0, 100]).tolist()
>>> matches = [[fast], [slow]]
>>> matches
[[0.6], [0.4]]

```

### 8.3.1　Comment deux règles se partagent les poids d'activation {#activation}

En fixant un antécédent « rapidité », les deux règles correspondent respectivement à rapide et lent. Les degrés d'appariement de l'entrée valent 0.6 et 0.4, les poids de règle 1 et 0.5. Avec un seul attribut et un poids d'attribut relatif égal à 1, on divise chaque produit par la somme des produits pour obtenir le poids d'activation.

```pycon
>>> matching, weights = [0.6, 0.4], [1.0, 0.5]
>>> products = [degree * weight for degree, weight in zip(matching, weights)]
>>> activation = [value / sum(products) for value in products]
>>> [round(value, 3) for value in activation]
[0.75, 0.25]

```

Les forces des deux règles valent respectivement $1\times0.6=0.6$ et $0.5\times0.4=0.2$. Le poids d'activation de la première vaut $0.6/0.8=0.75$, elle attribue donc à « Bon » une masse de $0.75\times0.8=0.6$. Si les degrés d'appariement des deux règles sont simultanément nuls, il faut ajouter une règle couvrant cette entrée, car la division directe rencontre un dénominateur nul.

Si chaque règle exige que plusieurs conditions soient simultanément satisfaites, on élève chaque degré d'appariement $\alpha_{ki}$ de la $k$-ième règle à l'exposant normalisé $\delta_i/\max_j\delta_j$, puis on multiplie par le poids de règle $\theta_k$. On calcule d'abord la force relative $s_k$, puis on normalise par la somme des forces de toutes les règles. [Yang et al. 2006, RIMER](https://doi.org/10.1109/TSMCA.2005.851270) · [Yang et al. 2007, équation (5)](https://doi.org/10.1109/TSMCA.2007.897606)

$$
s_k=\theta_k\prod_{i:\,\delta_i>0} \alpha_{ki}^{\delta_i/\max_j \delta_j},\qquad
w_k=\frac{s_k}{\sum_l s_l}.
$$

Ici, la portée de $\delta_i/\max_j\delta_j$ est calculée sur les attributs antécédents utilisés par cette règle ; DSTZ adopte des poids d'attribut partagés, toutes les règles utilisant le même ensemble de $\delta_i$.

Les poids d'attribut doivent être non négatifs et au moins l'un positif. Un attribut de poids nul ne participe pas au produit ; même si son degré d'appariement est nul, la règle peut donc s'activer. Pour un attribut de poids positif, il suffit qu'un degré d'appariement soit nul pour que la force de toute la règle devienne nulle. La normalisation exige en outre qu'au moins une règle ait une force positive.

```pycon
>>> rule_activation(matches, rule_weights=weights).round(4).tolist()
[0.75, 0.25]
>>> beliefs = [[0.8, 0.2], [0.1, 0.9]]
>>> result = brb_inference(matches, beliefs, rule_weights=weights)
>>> result.round(4).tolist()
[0.6994, 0.3006, 0.0]

```

Pourquoi « Bon » obtient-il 0.6994 ? Les masses attribuées par les deux règles à « Bon », « Moyen » et au reliquat de poids sont respectivement $(0.6,0.15,0.25)$ et $(0.025,0.225,0.75)$. Lorsque les deux règles soutiennent « Bon », ou que l'une soutient « Bon » et l'autre ne conserve que le reliquat de poids, l'intersection est « Bon ». La somme de ces trois termes donne 0.47125. De même, « Moyen » obtient 0.2025. Les conséquents des deux règles sont complets, la quantité non tranchée est nulle. Lors de la normalisation, on exclut le conflit et la part où les deux côtés retiennent à cause du poids, le dénominateur valant $0.47125+0.2025=0.67375$.

```pycon
>>> good_mass = 0.6 * 0.025 + 0.6 * 0.75 + 0.25 * 0.025
>>> fair_mass = 0.15 * 0.225 + 0.15 * 0.75 + 0.25 * 0.225
>>> round(good_mass / (good_mass + fair_mass), 4)
0.6994

```

### 8.3.2　Un conséquent rempli à moitié, où va le support restant {#incomplete}

Remplaçons la rapidité par 50 et donnons aux deux règles un poids égal. La première n'attribue que 0.5 à « Bon », l'autre moitié restant non tranchée. La seconde soutient entièrement « Moyen ». Il faut alors distinguer deux quantités qui restent sur l'ensemble complet.

| Règle | Bon | Moyen | Conséquent non tranché | Retenu pour le poids |
| --- | ---: | ---: | ---: | ---: |
| Rapide | 0.25 | 0 | 0.25 | 0.5 |
| Lent | 0 | 0.5 | 0 | 0.5 |

La masse d'intersection vide vaut $0.25\times0.5=0.125$, et la masse retenue par les deux règles pour cause de poids vaut $0.5^2=0.25$. Après avoir retiré ces deux termes, le dénominateur vaut 0.625. La masse non tranchée de la première règle multipliée par le reliquat de poids de la seconde laisse encore $0.25\times0.5=0.125$ dont le niveau ne peut être déterminé. Le dernier terme du vecteur renvoyé vaut donc $0.125/0.625=0.2$.

```pycon
>>> uncertain = brb_inference([[0.5], [0.5]], [[0.5, 0], [0, 1]])
>>> uncertain.round(4).tolist()
[0.2, 0.6, 0.2]

```

**Exercice.** Ajoutons un antécédent « réactivité du service », exigé par les deux règles. Supposons que son degré d'appariement vaille 1 et que son poids d'attribut soit le double de celui de la rapidité. Les degrés d'appariement rapide et lent de la rapidité deviennent 0.2 et 0.8, les deux règles gardant un poids égal. Le degré d'appariement du service valant 1, il contribue de la même façon à la force des deux règles. L'exposant correspondant à la rapidité vaut 0.5 : sans tenir compte du poids d'attribut, le rapport rapide sur lent est de 1 à 4, et devient 1 à 2 après pondération (rapport $\sqrt{0.2}/\sqrt{0.8}=1/2$). Pour calculer l'évaluation finale, on revient au conséquent complet `beliefs` de 8.3.1.

```pycon
>>> two_inputs = [[0.2, 1.0], [0.8, 1.0]]
>>> rule_activation(two_inputs, attribute_weights=[1, 2]).round(4).tolist()
[0.3333, 0.6667]
>>> brb_inference(two_inputs, beliefs, attribute_weights=[1, 2]).round(4).tolist()
[0.2464, 0.7536, 0.0]

```

### 8.3.3　Retrouver les conséquents à partir des notes de commande {#training}

On dispose des notes réelles de trois commandes : deux commandes rapides ont obtenu 0.6 et 0.8, une commande lente 0.2. En prenant successivement 0 et 1 comme utilités de « Moyen » et « Bon », le conséquent s'écrit $[1-p,p]$ et la note prédite vaut $p$. Lorsque chaque commande n'active qu'une règle, les deux règles peuvent être ajustées séparément.

La somme des erreurs au carré de la commande rapide vaut $(p-0.6)^2+(p-0.8)^2=2(p-0.7)^2+0.02$, minimale en $p=0.7$. La commande lente n'a qu'une observation, sa valeur optimale est 0.2. Vérifions ces deux conséquents par l'inférence directe ; noter que l'ordre des niveaux est ici « Moyen, Bon ».

```pycon
>>> from statistics import mean
>>> scores = [0.6, 0.8, 0.2]
>>> fitted = [[1-p, p] for p in (mean(scores[:2]), scores[2])]
>>> inputs = [[[1], [0]], [[1], [0]], [[0], [1]]]
>>> predictions = brb_inference(inputs, fitted)[:, 1].tolist()
>>> predictions
[0.7, 0.7, 0.2]
>>> round(mean((y - p)**2 for y, p in zip(scores, predictions)), 6)
0.006667

```

Ceci est un cas particulier du modèle d'entraînement numérique de [Yang et al. 2007, §III-B](https://doi.org/10.1109/TSMCA.2007.897606). Lorsque les deux règles s'activent simultanément, l'erreur d'une commande est influencée par les deux conséquents. L'article original permet aussi d'ajuster les poids de règle et d'attribut sous contraintes.

### 8.3.4　À note égale, les erreurs par niveau le sont-elles aussi {#distribution-training}

Remplaçons les niveaux par mauvais, moyen, bon, avec des utilités successives 0, 0.5, 1. Un premier client ne donne qu'une note moyenne, tandis qu'un autre groupe se partage à parts égales entre mauvaise et bonne notes. Si la règle prédit une note moyenne pour les deux, quelle rétroaction donnent la note moyenne et l'erreur par niveau ?

```pycon
>>> utility = [0, 0.5, 1]
>>> predicted = [0, 1, 0]
>>> for observed in ([0, 1, 0], [0.5, 0, 0.5]):
...     score = sum(u*b for u, b in zip(utility, observed))
...     print(score, [(p-b)**2 for p, b in zip(predicted, observed)])
0.5 [0, 0, 0]
0.5 [0.25, 1, 0.25]

```

En ne conservant que la note, l'erreur des deux prédictions est nulle. En conservant la distribution des niveaux, l'erreur au carré de la composante « moyen » passe de 0 à 1. [Yang et al. 2007, §III-C, D](https://doi.org/10.1109/TSMCA.2007.897606) discutent respectivement l'entraînement à sortie de distribution et à sortie mixte. Si la première commande n'a que sa note et la seconde sa distribution, on peut calculer séparément l'erreur de note de la première et les trois erreurs par niveau de la seconde. Cet exercice fait apparaître les composantes de l'objectif d'optimisation ; la façon de pondérer différents objectifs est donnée par les équations (13)–(22) de l'article original.

### 8.3.5　Comment deux niveaux de règles se transmettent le jugement {#hierarchical}

Le premier niveau donne une distribution « Moyen, Bon » selon la rapidité, le second prédit à partir d'elle si le client passera une nouvelle commande. Faisons correspondre les deux règles du second niveau à « Moyen » et « Bon », avec des confiances de nouvelle commande respectives de 0.1 et 0.9. Comparons deux façons d'alimenter l'entrée : conserver d'abord le jugement complet du premier niveau, puis ne garder que le niveau le plus soutenu.

```pycon
>>> repeat = [[0.9, 0.1], [0.1, 0.9]]
>>> lower = brb_inference([[1], [0]], fitted)
>>> for degrees in (lower[:2], [0, 1]):
...     upper = brb_inference([[d] for d in degrees], repeat)
...     print(round(float(upper[1]), 4))
0.759
0.9

```

Le premier niveau donne $(0.3,0.7)$, les deux règles supérieures de poids égal l'utilisent comme poids d'activation ; dans `repeat`, les deux colonnes de chaque ligne sont dans l'ordre « pas de nouvelle commande, nouvelle commande ». La masse non normalisée de la nouvelle commande s'obtient par la méthode de 8.3.2 : $0.03\times0.63+0.03\times0.3+0.7\times0.63=0.4689$, celle du pas de nouvelle commande vaut 0.1489, et la confiance de nouvelle commande après normalisation est d'environ 0.759. Le second calcul ne conserve que « Bon », la règle correspondant à « Moyen » perd donc son poids d'activation initial de 0.3. Si les données d'entraînement ne contiennent que le résultat de nouvelle commande, on peut ajuster ensemble les paramètres des deux niveaux d'après l'erreur de prédiction du niveau supérieur. [Yang et al. 2007, §IV équations (30)–(34)](https://doi.org/10.1109/TSMCA.2007.897606) discutent cet entraînement conjoint. L'exemple ci-dessus fixe les paramètres et illustre la transmission niveau par niveau.

### 8.3.6　Quand une nouvelle commande arrive, faut-il ajouter une règle {#online}

Si un nouvel enregistrement a exactement le même antécédent qu'une règle existante, que se passe-t-il si l'on ajoute une règle en double ? En reprenant les conséquents appris plus haut et en ajoutant une copie de la règle rapide, comparons une commande située entre rapide et lent.

```pycon
>>> middle = [[0.5], [0.5]]
>>> rule_activation(middle).tolist()
[0.5, 0.5]
>>> copied = middle + [middle[0]]
>>> round(float(sum(rule_activation(copied)[::2])), 4)
0.6667
>>> round(float(brb_inference(middle, fitted)[1]), 4)
0.437
>>> round(float(brb_inference(copied, fitted + [fitted[0]])[1]), 4)
0.5413

```

Après duplication, les trois règles prennent chacune un tiers, et le poids d'activation total de la règle rapide passe de la moitié aux deux tiers. La confiance de « Bon » passe alors de 0.4370 à 0.5413, bien que la copie n'apporte aucune information d'évaluation nouvelle. [Zhou et al. 2010](https://doi.org/10.1016/j.eswa.2009.07.067) utilise en §4 l'utilité statistique pour décider de l'ajout ou de la suppression de règles, et met à jour les paramètres commande par commande. Prenons l'équation (9) : supposons que les sommes des forces d'appariement non normalisées des deux règles sur les commandes passées valent respectivement 8 et 2, et que les notes moyennes des conséquents valent 0.7 et 0.2. En multipliant la note de chaque règle par sa part de force cumulée, on obtient sa contribution.

```pycon
>>> strengths = [8, 2]
>>> [round(row[1]*s/sum(strengths), 2) for row, s in zip(fitted, strengths)]
[0.56, 0.04]

```

Si la part des commandes lentes augmente à l'avenir, la contribution de la seconde règle augmentera aussi. Essayez de remplacer les forces par `[2, 8]` et observez l'ordre des contributions des deux règles. La mise à jour en ligne complète doit encore vérifier les conditions d'ajout de règle et les seuils d'élagage.

### 8.3.7　Quand faut-il étendre la base de règles de croyance {#extended}

La BRB classique ci-dessus attribue un niveau de référence à chaque antécédent. Si l'enregistrement d'une commande passée vaut « rapide 0.7, lent 0.3 », ne conserver que « rapide », le plus apparié, perd les 0.3 de « lent ». La BRB étendue (EBRB) permet de conserver une distribution dans l'antécédent de la règle. Les deux enregistrements passés ci-dessous choisissent le même terme maximal ; il faut conserver la ligne entière pour voir leur différence. [Liu et al. 2013, représentation et génération des règles étendues](https://doi.org/10.1016/j.knosys.2013.08.019)

```pycon
>>> history = [[0.7, 0.3], [1.0, 0.0]]
>>> [row.index(max(row)) for row in history]
[0, 0]
>>> [row[1] for row in history]
[0.3, 0.0]

```

Cette étape ne compare que la représentation de l'antécédent. L'actuelle [interface BRB](../functions/evpiece/brb.md) traite les entrées complètes, les règles conjonctives à poids d'attribut partagés et l'appariement d'antécédent à un seul niveau de référence (une règle donne un degré d'appariement par attribut) ; le conséquent peut être une distribution sur plusieurs niveaux et peut aussi conserver une quantité non tranchée. Suivez le [code source de brb_inference](../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference) pour voir comment `unknown` et `unused` se propagent respectivement. Pour apprendre les poids à partir d'exemples ou générer des règles à distribution, lire ensuite les [articles sur l'entraînement des paramètres et les règles étendues](papers.md#rule-papers).

Les exemples chiffrés de ce chapitre et l'ajustement de 8.3.3 ne prennent que les poids de règle, les poids d'attribut et les coefficients de fiabilité (remise) comme donnés de l'extérieur ; l'article original et les travaux ultérieurs permettent d'ajuster ou d'estimer ces paramètres à partir des données sous contraintes, voir les articles sur l'entraînement des paramètres et les règles étendues. Un point reste non traité : les attributs sont ici parallèles, alors que dans une évaluation réelle la sortie d'un attribut est souvent l'entrée du suivant ; avec beaucoup de variables, les combinaisons d'éléments focaux que la table de masses jointe doit énumérer croissent exponentiellement avec le nombre de variables. L'unité 9 traite cet enchaînement.

## 8.4　Ressources associées {#resources}

Les exemples chiffrés de ce chapitre ne comportent que deux ou trois attributs et quelques règles ; à plus grande échelle, il faut changer d'implémentation et recouper avec une référence externe. [BFTA 2025, leçon 3](https://www.bfasociety.org/BFTA2025/index.html#programme) présente la combinaison des fonctions de croyance. Prenez les deux évaluations complètes de ce chapitre comme comparaison : fixez d'abord poids et fiabilités à 1, puis abaissez un seul poids.

## 8.5　Références {#references}

1. Jian-Bo Yang, Dong-Ling Xu (2013). [Evidential reasoning rule for evidence combination](https://doi.org/10.1016/j.artint.2013.09.003). *Artificial Intelligence*, 205, 1–29.
2. Jian-Bo Yang et al. (2006). [Belief rule-base inference methodology using the evidential reasoning approach—RIMER](https://doi.org/10.1109/TSMCA.2005.851270). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 36(2), 266–285.
3. Jian-Bo Yang et al. (2007). [Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 37(4), 569–585.
4. Zhi-Jie Zhou et al. (2010). [A sequential learning algorithm for online constructing belief-rule-based systems](https://doi.org/10.1016/j.eswa.2009.07.067). *Expert Systems with Applications*, 37(2), 1790–1799.
5. Jun Liu et al. (2013). [A novel belief rule base representation, generation and its inference methodology](https://doi.org/10.1016/j.knosys.2013.08.019). *Knowledge-Based Systems*, 53, 129–141.
6. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
7. Leilei Chang et al. (2013). [Structure learning for belief rule base expert system: A comparative study](https://doi.org/10.1016/j.knosys.2012.10.016). *Knowledge-Based Systems*, 39, 159–172.

[Unité suivante　Propagation multivariée et prédiction d'état](networks.md) · [Parcours d'apprentissage](index.md)
