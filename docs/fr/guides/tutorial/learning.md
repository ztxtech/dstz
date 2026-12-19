# 10  Plus proches voisins, prototypes et regroupement

!!! abstract "Points clés du chapitre"
    - **Problème** : la table de masses n'existe pas à l'avance ; elle doit être calculée à partir de la relation entre le point de requête et les échantillons ; les étiquettes peuvent être complètes ou absentes.
    - **Piste** : plus un point d'échantillon est éloigné du point de requête, combien de soutien peut-il encore apporter ? Comment répartir le soutien d'un voisin entre sa classe et l'ensemble complet ? Sans étiquettes, en quels types d'ensembles peut-on encore regrouper les échantillons ?
    - **Méthode** : un voisin isolé n'accorde qu'une partie de son soutien à sa propre classe et laisse le solde à l'ensemble complet ; lorsque les points représentatifs deviennent des prototypes entraînables, l'entraînement peut apprendre leurs paramètres à partir des échantillons ; sans étiquettes, la sortie est une partition crédale à valeurs ensemblistes.
    - **Limites** : la forme gaussienne de l'exponentielle est un choix de conception ; le nombre de voisins et l'échelle de distance se choisissent sur l'ensemble d'entraînement et doivent être choisis à nouveau pour un autre jeu de données.

**Structure du chapitre**

```mermaid
mindmap
  root((Voisins, prototypes et regroupement))
    10.1 Tirer une évidence des voisins
      Une seule classe reçoit le soutien
      Le reste demeure sur l'ensemble complet
      Les prototypes sont entraînables
    10.1.1 Le point de requête choisit ses voisins
      Décroissance selon la distance
      Changer de voisins change la lecture
    10.2 ECM et partition crédale
      Point représentatif par sous-ensemble
      Les termes de coût nul se partagent la masse
    10.3 Variante
      Comparaison 8 colonnes et 4 colonnes
    Frontières
      Forme fonctionnelle et certains paramètres fixés à l'avance
```

### Retour sur les unités précédentes

Les calculs des huit premières unités se font tous sur une table de masses écrite sur un cadre fixé, où les masses sont réparties entre plusieurs ensembles candidats (éléments focaux). L'unité 1 additionne les masses des éléments focaux entièrement contenus dans l'événement $A$ pour obtenir la borne inférieure $\operatorname{Bel}(A)$, et les masses des éléments focaux qui rencontrent $A$ pour obtenir la borne supérieure $\operatorname{Pl}(A)$ ; le relevé d'une seule station donne 0.42 et 0.82. L'unité 4 croise deux tables paire par paire et note $K$ la masse des intersections vides, puis divise les termes non vides par $1-K$. L'unité 6 répartit également la masse de chaque élément focal non vide entre chacun des résultats élémentaires (atomes) qu'il contient, puis normalise par la masse totale non vide pour réduire toute la table en probabilités de décision par atome (ici, la probabilité de décision de la pluie vaut $0.42+0.40/2=0.62$). La table elle-même provient d'un rapport, d'une règle ou d'une construction de l'unité 7 ; l'unité 9 écrit ensuite chaque relation sous forme de lignes autorisées, relie selon les variables partagées et élimine les variables, ce qui donne $m(\{慢\})=0.8$ et $m(\{快,慢\})=0.2$.

Ces méthodes exigent d'abord un relevé indiquant quels ensembles candidats reçoivent de la masse ; la distance entre les échantillons et le point de requête n'y entre pas. Avec des échantillons seuls, il faut d'abord décider à partir de la distance combien de soutien chaque voisin fournit et laisser le solde sur l'ensemble complet avant d'obtenir une table ; sans étiquettes, on ne peut même pas écrire le degré d'appartenance $u_{ik}$ de chaque classe, pas plus que traiter comme un tout « quels clusters ce point appartient-il » comme objet de l'attribution de masse.

### Limites précédentes

- **La table doit exister à l'avance** : Les huit premières unités écrivent d'abord la masse dans une table, fournie par un rapport, une règle ou la construction de l'unité 7 (7.3, 7.4) ; l'unité 9 écrit une table de relations qui ne déclare que les variables concernées, mais les opérations prennent encore la table comme entrée.
- **La normalisation perd deux choses** : La probabilité ponctuelle normalise à 1 les similarités des voisins, ce qui masque à la fois la force du soutien et la part de soutien encore indéterminée.
- **Deux situations donnent les mêmes nombres** : Avec des échantillons en 0 et 2, étiquetés 甲 et 乙, et un point de requête en 1, les deux côtés donnent chacun 0.5 ; après normalisation, chacun vaut 0.5, la même lecture que lorsque l'on répartit la moitié entre deux classes sans rien savoir du tout.
- **Le degré d'engagement est fourni par l'humain** : Si la décroissance selon la distance, le soutien maximal, la position des points représentatifs et les appartenances sont tous donnés par l'humain, la formule n'est qu'une formule empirique réglée à la main.
- **Sans étiquettes, il manque une couche** : La couche des prototypes doit écrire $u_{ik}$ pour chaque classe, ce qui est impossible sans étiquettes ; la couche « quels clusters ce point appartient-il » n'avait pas été construite auparavant.

### Idées clés de cette unité

- **Le soutien reste sur l'ensemble complet** : La couche des prototypes calcule $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$ ; une seule classe reçoit $s_i u_{ik}$, et le reste $1-s_i$ est inscrit sur l'ensemble complet.
- **Intersection au point médian** : Au point médian, les deux prototypes soutiennent chacun leur classe pour moitié ; l'intersection paire par paire donne 0.25 chacun à l'ensemble vide, à 甲, à 乙 et à l'ensemble complet ; après exclusion de l'ensemble vide, les trois termes valent chacun $0.25/0.75=1/3$.
- **La normalisation retire l'ensemble vide** : Ce que cette normalisation retire est le 0.25 de l'ensemble vide ; c'est la normalisation des probabilités ponctuelles qui répartit le terme de l'ensemble complet entre les classes.
- **Paramètres entraînables** : $\alpha_i$, $\gamma_i$, $v_i$ et $u_{ik}$ peuvent tous servir de paramètres de modèle appris à partir des échantillons par l'entraînement ; cette page ne montre que le calcul direct avec des paramètres donnés ; à la position 12, les soutiens des deux prototypes valent $2^{-144}$ et $2^{-100}$, et la masse de l'ensemble complet vaut 1 à quatre décimales.
- **Sans étiquettes** : ECM donne à chaque sous-ensemble non vide $A$ un point représentatif $\bar v_A$ ; au point médian, le point représentatif du cluster composite tombe exactement en 1, le coût est nul et toute la masse va à $\{甲,乙\}$.

!!! important "Formule centrale"
    $$s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$$

### Limites et coûts

- **La forme est un choix de conception** : L'exponentielle gaussienne est un choix de conception ; l'échelle de distance et le nombre de voisins se choisissent sur l'ensemble d'entraînement ; en 10.1.1, lorsque le point de requête passe à 4, les voisins deviennent 5 et 2 et la masse de la classe 乙 vaut 0.53125 (0.5312 affiché à quatre chiffres).
- **Trois autres conventions** : Les paramètres $\alpha$, $\beta$ et $\delta$ d'ECM sont fixés à l'avance ; $\beta>1$ contrôle la dispersion de la masse, et $\delta$ fixe l'ordre de grandeur du coût des points aberrants.
- **Le partage égal est une convention** : Répartir la masse également entre les termes de coût nul est une convention de l'algorithme ; le nombre et l'ordre des colonnes de sortie ne concordent pas entre les deux sections, il faut donc vérifier le nombre de classes avant de les comparer.
- **Des étiquettes connues sont nécessaires** : La couche des prototypes a besoin d'étiquettes connues pour écrire $u_{ik}$ ; sans étiquettes, utiliser ECM (10.2).

!!! warning "Piège fréquent"
    La probabilité ponctuelle normalise d'abord les similarités des voisins à 1 ; le soutien de 0.5 de chaque côté du point médian donne alors les mêmes nombres qu'une ignorance totale ; lorsqu'on exclut l'ensemble vide, ce qui est retiré est ce 0.25.

## 10.1  Obtenir une évidence à partir des voisins {#_1}

La probabilité ponctuelle réduit d'abord la distance à un seul nombre puis la normalise à 1, ce qui perd à cette étape à la fois la force du soutien et l'ignorance qui subsiste ; pour les conserver, chaque voisin ne doit fournir qu'une partie de son soutien et le reste doit être inscrit sur l'ensemble complet. Denœux a proposé une méthode de classification par plus proches voisins en 1995. Chaque voisin étiqueté retenu accorde un soutien limité à sa propre classe, et ce soutien est généralement plus faible lorsque le voisin est plus éloigné du point de requête. La masse restante demeure sur l'ensemble complet. En combinant plusieurs soutiens de ce type, on voit combien il y a d'évidence de classe et d'ignorance conservée ; ici, chaque voisin (ou prototype) est traité comme une source indépendante et combiné par la règle de conjonction de l'unité 4, tandis que des relevés d'entraînement ou des extracteurs de caractéristiques partagés exigent de traiter séparément la dépendance. Remplacer les voisins par des points représentatifs entraînables permet de faire des positions des prototypes, de leur fiabilité et de leurs appartenances aux classes des paramètres du modèle. [Article original sur les plus proches voisins](https://doi.org/10.1109/21.376493) · [Réseau de prototypes](https://doi.org/10.1109/3468.833094)

On note $x$ les caractéristiques d'entrée, $v_i$ la position du prototype, $\alpha_i\in[0,1]$ le soutien maximal et $\gamma_i\ge0$ l'intensité de la décroissance selon la distance. La couche des prototypes de DSTZ calcule

$$
s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2).
$$

On note $u_{ik}$ le degré d'appartenance du prototype $i$ à la classe $k$, dont la somme sur les classes vaut 1. Une seule classe reçoit $s_i u_{ik}$, et l'ensemble complet reçoit $1-s_i$. On fixe le soutien maximal des deux côtés à 1 et l'intensité de décroissance à $\ln 2$. Le point médian est à distance 1 des deux côtés, de sorte que chaque prototype accorde la moitié de sa masse à sa propre classe.

[![Les deux courbes de soutien des prototypes se rencontrent à la position 1 avec un soutien de 0.5 chacune.](../../assets/prototypes.png){ .lesson-figure }](../../assets/prototypes.png)

```pycon
>>> from math import log
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.enn import prototype_masses
>>> centers = [[0], [2]]
>>> labels = [[1, 0], [0, 1]]
>>> out = prototype_masses([[1], [12]], centers, labels, [1, 1], [log(2), log(2)])
>>> out.round(4).tolist()
[[0.3333, 0.3333, 0.3333], [0.0, 0.0, 1.0]]
>>> left, right, both = Element({"甲"}), Element({"乙"}), Element({"甲", "乙"})
>>> a = Evidence({left: 0.5, both: 0.5})
>>> b = Evidence({right: 0.5, both: 0.5})
>>> merged = ds_rule(a, b)
>>> [round(merged[key], 4) for key in (left, right, both)]
[0.3333, 0.3333, 0.3333]

```

Les trois colonnes de sortie désignent dans l'ordre 甲, 乙 et l'ensemble complet. Au point médian, chacune des deux évidences possède deux éléments focaux de masse 0.5. L'intersection paire par paire donne l'ensemble vide, 甲, 乙 et l'ensemble complet, chacun avec une masse de 0.25. Après exclusion de l'ensemble vide, chaque terme a une masse de $0.25/0.75=1/3$. À la position 12, les soutiens des deux prototypes valent respectivement $2^{-144}$ et $2^{-100}$, et la masse de l'ensemble complet vaut 1 à quatre décimales. Les prototypes sont ici donnés ; pour reproduire une expérience de classification par voisins, il faut encore choisir les voisins dans l'ensemble d'entraînement, estimer l'échelle de distance et choisir le nombre de voisins.

### 10.1.1  Laisser le point de requête choisir ses voisins {#knn}

Plaçons un troisième point d'entraînement en 5, étiqueté 乙. Lorsque le point de requête est en 1, les deux points d'entraînement les plus proches restent 0 et 2. Déplaçons-le vers la droite jusqu'à 4 : les voisins deviennent 5 et 2. En reprenant la décroissance selon la distance précédente, on ne combine à chaque fois que les deux soutiens simples retenus.

```pycon
>>> samples = [(0, left), (2, right), (5, right)]
>>> for query in (1, 4):
...     neighbors = sorted(samples, key=lambda row: abs(row[0] - query))[:2]
...     result = Evidence({both: 1.0})
...     for position, label in neighbors:
...         support = 2.0 ** (-(position - query)**2)
...         result = ds_rule(result, Evidence({label: support, both: 1 - support}))
...     print([row[0] for row in neighbors], round(result[right], 4))
[0, 2] 0.3333
[5, 2] 0.5312

```

Lorsque le point de requête est en 4, les deux voisins de classe 乙 sont à distance 1 et 2, avec des soutiens respectifs de $2^{-1}=0.5$ et $2^{-4}=1/16$. Les deux ne sont pas en conflit ; la masse de l'ensemble complet vaut $(1-0.5)(1-1/16)=0.46875$, donc la masse de 乙 vaut 0.53125. Le vote majoritaire ne retient que deux voix appartenant toutes deux à 乙, alors que la décroissance selon la distance reflète aussi l'éloignement des deux voisins par rapport au point de requête. [Chapitre 29 de l'anthologie](https://doi.org/10.1007/978-3-540-44792-4_29)

## 10.2  Traiter aussi les ensembles de clusters comme candidats {#_2}

Dans la section précédente, la couche des prototypes a besoin d'une étiquette connue pour écrire $u_{ik}$ ; sans étiquette, cette étape est impossible et il faut traiter comme un tout « quels clusters ce point appartient-il » comme un ensemble à déterminer. L'evidential c-means (ECM) de Masson et Denœux attribue à chaque échantillon une masse sur des sous-ensembles de clusters, ce que l'on appelle la **partition crédale** (credal partition). Le point représentatif $\bar v_A$ de chaque sous-ensemble non vide $A$ est la moyenne des centres des clusters qui le composent. On pénalise les ensembles trop grands par $\alpha$, on contrôle la dispersion de la masse par $\beta>1$, et $\delta$ est la distance associée au coût des points aberrants. Pour un échantillon, la contribution à la fonction objectif vaut

$$
J_x=\sum_{A\ne\varnothing}|A|^\alpha m_x(A)^\beta\lVert x-\bar v_A\rVert^2
+\delta^2 m_x(\varnothing)^\beta.
$$

ECM met à jour alternativement les masses des échantillons et les centres des clusters. Lorsque les centres sont fixés, la masse de chaque échantillon sur chaque sous-ensemble de l'ensemble des parties (y compris l'ensemble vide) est non négative et de somme 1 ; la masse de l'ensemble vide représente le degré d'atypicité. Si tous les coefficients de coût $c_A$ sont strictement positifs, la minimisation de $\sum_A c_A m_x(A)^\beta$ impose que $c_A m_x(A)^{\beta-1}$ soit égal pour tout $A$, donc la masse est proportionnelle à $c_A^{-1/(\beta-1)}$. S'il existe des termes de coût nul, le programme répartit la masse également entre ces termes.

Prenons les échantillons 0, 1 et 2, avec des centres initiaux en 0 et 2. Les paramètres par défaut sont $\alpha=1,\beta=2,\delta=10$. Pour le point médian 1, dans l'ordre ensemble vide, 甲, 乙, 甲乙, les quatre coefficients de coût valent 100, 1, 1 et 0 ; le centre du cluster composite est $(0+2)/2=1$, son coefficient de coût vaut $|A|^\alpha\lVert x-\bar v_A\rVert^2=2\times0=0$, et c'est le seul dont le coût est nul.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> result = evidential_cmeans([[0], [1], [2]], centers)
>>> result.converged, result.masses[1].tolist()
(True, [0.0, 0.0, 0.0, 1.0])
>>> from_mass_vector(result.masses[1], ["甲", "乙"])[both]
1.0

```

Au même point médian, la couche des prototypes laisse un tiers de masse sur l'ensemble complet, tandis qu'ECM attribue la masse 1 à $\{甲,乙\}$ ; avec deux clusters, cet ensemble est en même temps l'ensemble complet du cadre des clusters. La couche des prototypes combine les soutiens fournis par deux points représentatifs étiquetés, tandis qu'ECM compare les distances de chaque point représentatif de sous-ensemble à l'échantillon. L'ensemble vide d'ECM supporte aussi le coût des points aberrants, ce qui diffère de l'origine d'une intersection vide entre deux capteurs. [Article original d'ECM](https://doi.org/10.1016/j.patcog.2007.08.014)

## 10.3  Variante : ajouter un cluster éloigné {#_3}

Les deux sections précédentes ordonnent chacune leurs colonnes de sortie selon leur propre cadre de discernement : la couche des prototypes ne liste que les classes simples et l'ensemble complet, tandis qu'ECM liste l'ensemble vide et tous les sous-ensembles non vides ; lorsqu'on compare les mêmes données entre les deux sorties, le nombre et l'ordre des colonnes ne concordent pas. Si le troisième cluster 丙 est très éloigné du point médian, le modèle peut-il n'attribuer de masse qu'à l'ensemble formé de 甲 et 乙 ?

**Réponse.** Avec trois clusters, l'ECM sur l'ensemble des parties a 8 colonnes et peut encore attribuer expressément la masse à {甲,乙}, en excluant 丙. À ce stade, la couche des prototypes n'a que 4 colonnes de sortie, dont la dernière contient à la fois 甲, 乙 et 丙. Ces 4 colonnes représentent dans l'ordre 甲, 乙, 丙 et l'ensemble complet. Le vecteur sur l'ensemble des parties d'un cadre binaire comporte aussi 4 colonnes, mais sa première colonne est l'ensemble vide. Il faut vérifier le nombre de classes et l'ordre des colonnes avant de lire.

Suivez [l'utilisation de la couche des prototypes](../functions/enn.md#usage-dstz.enn.prototype_masses) jusqu'au code source de l'API de [prototype_masses](../../api/enn.md#dstz.enn.prototype_masses) pour examiner les deux variables internes `single` et `whole`. Regardez ensuite dans le code source de l'API de [evidential_cmeans](../../api/clustering.md#dstz.clustering.evidential_cmeans) le coût des sous-ensembles et la branche de distance nulle. Si vous ne disposez que de distances par paires, vous pouvez découvrir une autre construction avec [EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) et [NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011).

L'entraînement peut fixer des paramètres tels que le soutien maximal, la décroissance, la position des prototypes et les appartenances ; l'exponentielle gaussienne et la fonction de coût d'ECM sont des choix de conception, tandis que l'échelle de distance, le nombre de voisins et les paramètres $\alpha$, $\beta$, $\delta$ d'ECM doivent être choisis à nouveau selon les données. Chaque paramètre de la couche des prototypes correspond à une grandeur identifiable, alors que l'entrée du chapitre suivant provient d'un réseau ; savoir si les valeurs qu'il produit peuvent être traitées comme des évidences, et jusqu'à quel point elles peuvent soutenir, demande d'autres moyens de vérification.

## 10.4  Ressources associées {#resources}

[BFTA 2025 exposé 11 · Apprentissage automatique évidentiel](https://www.bfasociety.org/BFTA2025/index.html#programme) propose des notes de cours publiques. Comparez la méthode des plus proches voisins et la méthode des prototypes, et identifiez la masse transférée à l'ensemble complet lorsque la distance augmente.

## 10.5  Références {#references}

1. T. Denœux (1995). [A k-nearest neighbor classification rule based on Dempster-Shafer theory](https://doi.org/10.1109/21.376493). *IEEE Transactions on Systems, Man, and Cybernetics*, 25(5), 804–813.
2. T. Denœux (2000). [A neural network classifier based on Dempster-Shafer theory](https://doi.org/10.1109/3468.833094). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 30(2), 131–150.
3. Thierry Denœux (2008). [A k-Nearest Neighbor Classification Rule Based on Dempster-Shafer Theory](https://doi.org/10.1007/978-3-540-44792-4_29). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 737–760.
4. Marie-Hélène Masson, T. Denœux (2008). [ECM: An evidential version of the fuzzy c-means algorithm](https://doi.org/10.1016/j.patcog.2007.08.014). *Pattern Recognition*, 41(4), 1384–1397.
5. T. Denœux, M.-H. Masson (2004). [EVCLUS: Evidential Clustering of Proximity Data](https://doi.org/10.1109/TSMCB.2002.806496). *IEEE Transactions on Systems, Man and Cybernetics, Part B (Cybernetics)*, 34(1), 95–109.
6. Thierry Denœux (2021). [NN-EVCLUS: Neural network-based evidential clustering](https://doi.org/10.1016/j.ins.2021.05.011). *Information Sciences*, 572, 297–330.
7. Zheng Tong, Philippe Xu, Thierry Denœux (2021). [An evidential classifier based on Dempster-Shafer theory and deep learning](https://arxiv.org/abs/2103.13549). *arXiv*, 2103.13549.

[Unité suivante : Apprentissage profond évidentiel](deep.md) · [Parcours d'apprentissage](index.md)
