# 3　Après avoir appris qu'un événement s'est produit

!!! abstract "Points clés du chapitre"
    - **Problème** : Après avoir ajouté l'assertion $E=\{甲,乙\}$, comment la table de masses se met-elle à jour, et quelle condition chacune des deux lectures exige-t-elle ?
    - **Piste** : Après l'ajout de l'assertion, comment filtrer les ensembles candidats et les échantillons ? Les deux filtrages donnent-ils la même réponse pour le soutien de 甲 ?
    - **Méthode** : La lecture un intersecte les ensembles candidats avec $E$ puis normalise, donnant à 甲 une crédibilité de 0.7 ; la lecture deux filtre seulement les échantillons compatibles, la probabilité conditionnelle restant dans $[0.4,0.7]$.
    - **Frontière** : La lecture un exige $\operatorname{Pl}(E)>0$ ; la lecture deux se calcule sous forme fermée à partir de la table d'origine lorsque $\operatorname{Bel}(E)>0$ (donc à dénominateur positif) ; le message lui-même peut aussi être erroné.

**Structure du chapitre**

```mermaid
mindmap
  root((Après avoir appris qu'un événement s'est produit))
    3.1 Resserrer l'ensemble des candidats
      Intersecter avec le message
      Normaliser par Pl E
    3.2 Filtrer les échantillons
      Ne garder que les échantillons dans E
      Probabilité conditionnelle en intervalle
    3.3 Scinder d'abord les postes
      La borne du casier 1 passe de 0–0.7 à 0–1
      Ajouter un partage égal donne 0.35 et 0.5
    Frontière et conditions
      Deux lectures aux conditions différentes
      La masse écartée n'entre pas dans le résultat
```

### Revoir ce qui précède

L'unité 1 prend l'ensemble candidat désigné par chaque fiche comme l'objet porteur du soutien : additionner les masses des éléments focaux entièrement contenus dans un événement donne la borne inférieure, additionner celles des éléments focaux qui coupent l'événement donne la borne supérieure. L'unité 2 ajoute la direction inverse : par ordre croissant de taille d'ensemble, soustraire de la borne inférieure $\operatorname{Bel}$ les masses des sous-ensembles propres pour retrouver $m(A)$ ; la même page définit aussi la fonction de communalité $Q(A)=\sum_{B\supseteq A}m(B)$, qui additionne les masses des éléments focaux contenant $A$. Ces conversions s'effectuent uniquement à l'intérieur d'une même table de masses, la table elle-même ne change pas avec les messages.

Les unités 1 et 2 donnent toutes deux des lectures internes à une preuve donnée et n'expliquent pas comment recalculer la table après avoir observé qu'un événement s'est produit. Ce chapitre part de $m(\{甲\})=0.2$, $m(\{乙\})=0.3$ et $m(\{甲,丙\})=0.5$, et doit distinguer deux lectures à l'arrivée du message $E=\{甲,乙\}$ : l'une resserre l'ensemble candidat de chaque fiche, l'autre écarte les échantillons hors de l'événement. Les deux ont des prémisses différentes et donnent des réponses différentes pour le même événement.

### Limites précédentes

- **Relations statiques** : La masse, Bel/Pl et la fonction de communalité de l'unité 2 sont mutuellement inversibles, aucune ne change avec un message.
- **Supprimer seul ne suffit pas** : Pour $E=\{甲,乙\}$, les trois éléments focaux coupent le message ; supprimer sans modifier la table laisse le soutien de 甲 à 0.2 ; en intersectant un par un, $\{甲,丙\}$ se réduit à $\{甲\}$ et le soutien passe à 0.7.
- **Après l'exclusion, l'intersection reste nécessaire** : Quand le message se resserre sur 甲, le $\{乙\}$ de masse 0.3 est entièrement écarté et le 0.7 restant est normalisé à 1 ; se contenter d'exclure sans intersecter $\{甲,丙\}$ avec 甲 ne donne à 甲 qu'un soutien de $0.2/0.7\approx0.29$, alors qu'après intersection tout le bloc $\{甲,丙\}$ revient à 甲, pour un soutien de 1.
- **Lectures non distinguées** : Quand le message filtre seulement les colis déjà livrés, la part des fiches de catégorie trois livrée à 丙 sort du dénominateur, et la probabilité de 甲 vaut $[0.4,0.7]$ et non 0.7.

### L'intuition de cette unité

- **Conditionnement de Dempster** : Écrire le message comme une masse unité sur $E$, le conjuguer avec l'original puis normaliser ; le dénominateur est $\operatorname{Pl}(E)$.
- **Réécriture équivalente** : $B\cap E$ est contenu dans $A$ si et seulement si l'élément focal d'origine $B$ est contenu dans $A\cup E^c$ ; les éléments focaux entièrement contenus dans $E^c$ doivent être soustraits.
- **Cet exemple** : Les trois éléments focaux coupent $E$, donc le dénominateur vaut 1 ; $\{甲,丙\}$ se réduit à $\{甲\}$, sa masse reste 0.5 et la masse de 甲 vaut $0.2+0.5=0.7$.
- **Filtrer seulement les échantillons** : Soit $x\in[0,0.5]$ la part des fiches de catégorie trois attribuée à 甲 ; la probabilité conditionnelle $(0.2+x)/(0.5+x)$ a pour extrémités 0.4 et 0.7.
- **Croyance conditionnelle** : Fagin et Halpern prennent l'infimum de cet ensemble de probabilités conditionnelles ; lorsque $\operatorname{Bel}(E)>0$ (dénominateur positif), la borne inférieure se calcule sous forme fermée à partir de la table d'origine ; ici le dénominateur vaut $0.2+0.3$.

!!! important "Formule centrale"
    $$\operatorname{Bel}_D(A\mid E)=\frac{\operatorname{Bel}(A\cup E^c)-\operatorname{Bel}(E^c)}{\operatorname{Pl}(E)}$$

### Frontière et coûts

- **Conditions séparées** : La lecture un exige $\operatorname{Pl}(E)>0$ ; pour la lecture deux, la borne inférieure sous forme fermée à partir de la table d'origine vaut lorsque $\operatorname{Bel}(E)>0$ (donc à dénominateur positif) ; le code de cette page traite une preuve en monde fermé et exige $m(\varnothing)=0$ et une masse totale de 1.
- **Le message peut aussi être erroné** : Les deux voies héritent des exigences de fiabilité de la règle de combinaison ; l'assertion elle-même provient d'une observation.
- **Destination de la masse écartée** : La masse écartée vaut $1-\operatorname{Pl}(E)$ ; la lecture un n'en laisse l'effet que par le dénominateur, de sorte que le résultat seul ne dit pas combien a été écarté.
- **Le raffinement ajoute une hypothèse** : La section 3.3 scinde la station 甲 en deux casiers ; la borne du casier 1 passe de $[0,0.7]$ à $[0,1]$, et seule l'hypothèse supplémentaire de partage égal donne 0.35 et 0.5.

!!! warning "Pièges fréquents"
    La lecture un exige $\operatorname{Pl}(E)>0$ et donne 0.7 ; la lecture deux filtre les échantillons et donne l'intervalle de probabilités conditionnelles $[0.4,0.7]$, dont l'infimum (croyance conditionnelle) vaut 0.4, calculé sous forme fermée à partir de la table d'origine lorsque $\operatorname{Bel}(E)>0$ (dénominateur positif). Les conditions diffèrent, on ne peut pas substituer l'une à l'autre.

## 3.1　Première lecture　Resserrer l'ensemble candidat de chaque fiche {#_1}

La première lecture traite le message comme une restriction sur les ensembles candidats : il borne le champ que chaque fiche peut encore engager. Écrivons la nouvelle preuve $m_E(E)=1$, où $E=\{甲,乙\}$. On intersecte chaque ensemble candidat d'origine avec $E$. Les fiches compatibles sont conservées, les fiches entièrement incompatibles sont écartées, et le reste des masses est normalisé proportionnellement. C'est ce qu'on appelle le conditionnement de Dempster. Pour un événement requête $A$, il faut $\operatorname{Pl}(E)>0$.

$$
\operatorname{Bel}_D(A\mid E)=
\frac{\operatorname{Bel}(A\cup E^c)-\operatorname{Bel}(E^c)}
{\operatorname{Pl}(E)}.
$$

Ici $E^c$ est le complémentaire de $E$ dans le cadre. Comment obtient-on le numérateur ? L'intersection $B\cap E$ est contenue dans $A$ si et seulement si l'élément focal d'origine $B$ est contenu dans $A\cup E^c$. Les éléments focaux entièrement contenus dans $E^c$ deviennent vides après intersection avec $E$, il faut donc les soustraire. Le dénominateur est la masse totale de tous les éléments focaux qui coupent $E$.

Dans cet exemple, les trois éléments focaux d'origine coupent $E$, le dénominateur est 1. L'ensemble candidat des fiches de catégorie trois se réduit de {甲, 丙} à {甲}, sa masse reste 0.5. La masse de 甲 vaut donc $0.2+0.5=0.7$.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> from dstz.evpiece import conditioning
>>> a, b = Element({"甲"}), Element({"乙"})
>>> prior = Evidence({a: 0.2, b: 0.3, Element({"甲", "丙"}): 0.5})
>>> posterior = conditioning(prior, {"甲", "乙"})
>>> round(bel(a, posterior), 2), round(pl(a, posterior), 2)
(0.7, 0.7)

```

## 3.2　Deuxième lecture　Filtrer les colis déjà livrés {#_2}

La première lecture inscrit d'un bloc le 0.5 au compte de 甲 ; selon la lecture qui filtre les échantillons, la part de ce bloc livrée à 丙 sort du dénominateur, et la probabilité de 甲 n'est plus une valeur unique. Si le colis est livré, le système logistique filtre seulement les échantillons « réellement en 甲 ou en 乙 » ; la part des fiches de catégorie trois initialement livrée à 丙 disparaît. Soit $x$ la masse attribuée à 甲 par les fiches de catégorie trois, qui peut prendre une valeur entre 0 et 0.5. La masse totale déjà en 甲 ou en 乙 vaut $0.5+x$.

$$
P(甲\mid E)=\frac{0.2+x}{0.5+x}.
$$

```pycon
>>> [round((0.2 + x) / (0.5 + x), 3) for x in (0.0, 0.25, 0.5)]
[0.4, 0.6, 0.7]

```

En écrivant la fraction $1-0.3/(0.5+x)$, on voit qu'elle croît avec $x$. Si tous les colis de catégorie trois sont livrés à 丙, il ne reste après filtrage que les deux premières catégories, et 甲 compte pour $0.2/0.5=0.4$. Si tous sont livrés à 甲, les trois catégories sont conservées et 甲 compte pour 0.7. On obtient ainsi l'intervalle $[0.4,0.7]$. La croyance conditionnelle étudiée par Fagin et Halpern prend l'infimum de cet ensemble de probabilités conditionnelles. Si $\operatorname{Bel}(E)>0$, le dénominateur est garanti positif et la borne inférieure se calcule directement sur la table d'origine.

[![Le conditionnement de chaque probabilité donne une courbe croissante de 0.4 à 0.7. L'intersection de chaque fiche donne 0.7.](../../assets/conditioning.png){ .lesson-figure }](../../assets/conditioning.png)

$$
\operatorname{Bel}_{FH}(A\mid E)=
\frac{\operatorname{Bel}(A\cap E)}
{\operatorname{Bel}(A\cap E)+\operatorname{Pl}(A^c\cap E)}.
$$

Dans cet exemple, le dénominateur vaut $0.2+0.3$. La première approche fait agir la nouvelle contrainte sur les ensembles candidats et conserve les poids relatifs entre fiches compatibles. La seconde conditionne chaque distribution compatible par $E$, et la proportion de 甲 dans les échantillons restants varie avec $x$. La façon dont les fiches ont été produites détermine l'interprétation à retenir. [Fagin et Halpern, théorème 2.2](https://arxiv.org/abs/1304.1119) · [Jaffray, chapitre 22 de l'anthologie](https://doi.org/10.1007/978-3-540-44792-4_22)

## 3.3　Variante　Scinder d'abord les postes {#_3}

La première lecture donne un seul nombre pour la station 甲 entière ; quand on descend au niveau des casiers, il faut préciser séparément comment les bornes suivent. Scindons la station 甲 en deux casiers, la station 乙 n'ayant qu'un casier. En reprenant le résultat de la première lecture, on sait seulement que le colis est arrivé en 甲 ou en 乙. Peut-on alors attribuer 0.35 à chaque casier de la station 甲 ? Et si l'on reçoit en plus un message texte confirmant que le colis est arrivé à la station 甲, que devient la réponse ?

```pycon
>>> from dstz.evpiece import refinement, coarsening
>>> shelves = {"甲": {"甲1", "甲2"}, "乙": {"乙1"}}
>>> detailed = refinement(posterior, shelves)
>>> drawer = Element({"甲1"})
>>> float(bel(drawer, detailed)), round(pl(drawer, detailed), 2)
(0.0, 0.7)
>>> coarsening(detailed, shelves) == posterior
True
>>> at_a = conditioning(detailed, {"甲1", "甲2"})
>>> float(bel(drawer, at_a)), float(pl(drawer, at_a))
(0.0, 1.0)

```

**Réponse.** Avant le message texte, les 0.7 de 甲 sont donnés à l'union des deux casiers ; la borne du casier 1 est $[0,0.7]$. Après le message texte, 乙 est exclu, l'union des deux casiers reçoit 1, et la borne du casier 1 devient $[0,1]$. En ajoutant une hypothèse de partage égal, les valeurs attribuées au casier 1 aux deux étapes sont respectivement 0.35 et 0.5. Le message qui fixe la station autorise encore l'un ou l'autre des deux casiers.

Regardez d'abord [l'usage de la mise à jour par événement](../functions/evpiece/fusion.md#usage-dstz.evpiece.fusion.conditioning), puis comment [conditioning](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning) construit la masse unité et appelle `ds_rule`. La seconde approche énumère directement les extrémités sur cette page. Pour les transformations de cadre, voir [refinement](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement).

Ce qui reste, c'est précisément ce message : on le traite ici comme une preuve absolument vraie, alors qu'en pratique il vient lui aussi d'une observation et peut se tromper. Le chapitre suivant combine justement deux sources qui peuvent toutes deux se tromper.

## 3.4　Ressources connexes {#resources}

La [leçon 6 de BFTA 2025 · Probabilités imprécises](https://www.bfasociety.org/BFTA2025/index.html#programme) offre un support public. Conditionnez d'abord chaque probabilité compatible, puis trouvez le minimum et le maximum de la probabilité conditionnelle.

## 3.5　Références {#references}

1. Ronald Fagin, Joseph Y. Halpern (1990). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1119, 2013.
2. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.

[Unité suivante　Comment combiner deux messages](combination.md) · [Parcours d'apprentissage](index.md)
