# 14　Décomposition canonique, conflit interne et retrait d'évidence

!!! abstract "Points clés du chapitre"
    - **Question** : Une table combinée peut-elle se décomposer en un ensemble unique de facteurs simples, et laquelle des composantes porte la masse de conflit retirée par la normalisation ?
    - **Pistes** : Une fois les fonctions communes de deux facteurs simples multipliées, comment remonter au poids de chacun à partir de la table combinée ? Si l'on sait seulement qu'au moins une source est fiable, comment le sens disjonctif s'obtient-il par complément ? Après avoir pris le logarithme pour transformer le produit en somme, comment séparer chaque poids terme par terme ?
    - **Méthode** : Prendre le logarithme de la fonction commune, puis résoudre les poids $w(S)$ terme par terme par inversion de Möbius sur les sur-ensembles ; dans le sens disjonctif, remplacer les sous-ensembles par leurs compléments.
    - **Limites** : la conjonction exige $m(\Omega)>0$, et la disjonction exige que la masse de l'ensemble vide de la table d'origine soit positive ; les poids peuvent dépasser 1 ; le retrait demande en plus de conserver la table conjonctive non normalisée et la fonction commune.

**Structure du chapitre**

```mermaid
mindmap
  root((Décomposition canonique et retrait d'évidence))
    14.1 Fonctions de soutien simples
      Les sous-ensembles portent des poids
      Les facteurs attribuent w à l'univers
    14.2-14.3 Dualité et inversion
      Remplacer un sous-ensemble par son complément
      Prendre le logarithme pour séparer les termes
    14.4 Trace de la normalisation
      Poids de l'ensemble vide 1/0.7
    14.5-14.6 Poids et retrait
      Poids d'un sous-ensemble non vide 4/3
      Diviser par la fonction commune puis inverser
    Limites
      La masse de Ω doit être positive
      Conserver la table non normalisée
```

### Retour sur les chapitres précédents

L'unité 1 additionne les masses des éléments focaux entièrement contenus dans un événement pour obtenir la borne inférieure Bel, et additionne les masses des éléments focaux qui intersectent l'événement pour obtenir la borne supérieure Pl. L'unité 2 remplace la masse par la fonction commune $Q(S)=\sum_{T\supseteq S}m(T)$, qui additionne les masses des éléments focaux contenant $S$ ; elle fait ainsi multiplier terme par terme la conjonction non normalisée dans $Q$ et donne les étapes pour inverser les bornes en masses. L'unité 4 multiplie deux rapports deux à deux puis regroupe par intersection : le radar attribue 0.6 à la pluie et 0.4 à l'univers, la station au sol attribue 0.3 au beau temps et 0.7 à l'univers ; après appariement, l'ensemble vide reçoit 0.18, la pluie 0.42, le beau temps 0.12 et l'univers 0.28 ; sous condition de compatibilité, les termes non vides sont divisés par $1-K=0.82$, et la masse de la pluie devient $0.5122$. L'unité 5 compare les destinations de la masse de l'ensemble vide et, à la section 5.6, décompose les sources répétées en facteurs de soutien simples, en prenant le poids le plus petit pour un même facteur.

Ces unités font soit des accumulations et des inversions sur une seule pièce de preuve, soit le calcul direct de la table combinée. Dans la table combinée, les produits de différentes paires d'éléments focaux sont déjà additionnés dans la même case, et la normalisation a retiré la masse de l'ensemble vide de la table ; partant de la table, on ne peut séparer la contribution de chaque rapport, ni voir de combien de rapports elle est composée ; pour résoudre chaque facteur terme par terme et en retirer un, il faut encore un système de coordonnées où la conjonction s'effectue terme par terme et où l'opération inverse est définie.

### Limites antérieures

- **Coordonnées de masse** : la conjonction se fait par paires, et les contributions de différents facteurs à la même case s'additionnent ; la somme ne permet pas de séparer les termes.
- **Nombre de rapports invisible** : un rapport qui donne 0.6 à A et 0.4 à l'univers produit la même table que deux rapports de même sens qui réservent chacun $\sqrt{0.4}$ à l'univers ; partant de la table, on ne voit pas de quels rapports elle est composée, et l'on ne peut donc pas décider lequel retirer.
- **Conflit sans trace** : l'unité 4 divise la partie incompatible par une constante de normalisation et note la masse de l'ensemble vide par $K$, l'unité 5 compare quatre destinations possibles de cette masse ; le radar et la station au sol donnent ensemble vide 0.18, pluie 0.42, beau temps 0.12 et univers 0.28, et après division par 0.82 la pluie vaut 0.5122 ; la table normalisée ne contient plus de masse d'ensemble vide, et le conflit ne subsiste que dans la mise à l'échelle des trois autres cases.
- **Seul le calcul direct a été fait** : la multiplication des fonctions communes de l'unité 2 et le regroupement par intersection de l'unité 4 calculent tous deux la table combinée à partir de rapports connus ; reprendre les facteurs de chaque rapport à partir de la table combinée n'était pas défini ; retirer un rapport périmé demande d'abord de diviser par son facteur puis d'inverser (14.6), étape qui n'existait pas auparavant.

### Idées clés de cette unité

- **Fonction commune** : $Q(S)=\sum_{T\supseteq S}m(T)$ est la probabilité que l'élément focal aléatoire contienne $S$ ; une intersection contient $S$ si et seulement si les deux éléments focaux contiennent $S$, et une conjonction indépendante fait donc multiplier les fonctions communes terme par terme.
- **Raison du logarithme** : un facteur simple soutenant $T$ contribue à 1 pour $Q(S)$ lorsque $S\subseteq T$, et à $w(T)$ sinon ; le logarithme transforme le produit en somme, l'inversion de Möbius sur les sur-ensembles sépare les termes, et chaque terme ne correspond qu'à un seul sous-ensemble (14.3).
- **Disjonction** : le passage au complément échange conjonction et disjonction, et exige que la masse de l'ensemble vide de la table disjonctive d'origine soit positive ; après complément, elle devient la masse de l'univers de la table conjonctive (14.2).
- **Trace de la normalisation** : diviser par 0.7 pour les $S$ non vides ne fait que multiplier $Q(S)$ par le même facteur, laissant $Q(\Omega)/Q(S)$ inchangé ; seule $Q(\varnothing)$, toujours égale à 1, ne suit pas ce changement, et la décomposition gagne donc un poids généralisé supplémentaire, que la section 14.4 vérifie avec $K=0.3$.

!!! important "Formule clé"
    $$\log w(S)=-\sum_{T\supseteq S}(-1)^{|T|-|S|}\log Q(T),\qquad S\subsetneq\Omega$$

### Limites et coûts

- **Les logarithmes doivent être définis** : la conjonction exige $m(\Omega)>0$, et la disjonction exige que la masse de l'ensemble vide de la table d'origine soit positive ; lorsque la masse n'est répartie que sur les deux singletons A et B, $Q(\Omega)=0$, et l'algorithme à poids finis de 14.3 s'arrête là.
- **Poids supérieurs à 1** : la part $1-w$ reçue par ce sous-ensemble est négative, le facteur ne correspond plus à un rapport ; le poids de l'ensemble vide de 14.4 vaut $w(\varnothing)=1/0.7\approx1.4286$, et après ajout de la station C à 14.5, $w(A)=4/3$ ; un facteur généralisé ne porte qu'une mise à l'échelle.
- **Le retrait demande des archives** : il faut conserver la table conjonctive non normalisée et la fonction commune du rapport retiré ; chaque $Q_2(S)$ du rapport retiré doit être positif, sinon la division terme par terme donne $0/0$ (14.6). À 14.6, deux rapports de même sens réservant chacun $\sqrt{0.4}$ et un seul rapport donnent la même table ; pour repérer l'enregistrement périmé, il faut encore revenir au numéro de source.
- **Valeurs ponctuelles** : l'ensemble des poids est une valeur ponctuelle calculée à partir d'une table ; on ne dit pas à quel point il est exact lorsque les rapports viennent d'échantillons. Comment donner des bornes lorsque les paramètres sont déterminés par l'échantillon est repris par l'unité 15.

!!! warning "Pièges à éviter"
    Tronquer $w(\varnothing)=1.4286$ ou l'écrire séparément comme un rapport ordinaire produit une erreur : l'ensemble vide reçoit alors une masse négative. Ce poids assure la mise à l'échelle lors de la reconstruction, et le tronquer ramène le conflit d'origine (14.4).

## 14.1　Deux soutiens simples réunis {#_1}

Ce que le retrait doit éliminer, c'est un seul rapport ; regardons d'abord la table obtenue en réunissant deux tels rapports. Le colis se trouve à l'une des deux stations A ou B, et l'univers est noté $\Omega$. Le premier trieur attribue un soutien de 0.6 à A et laisse le reste à l'univers. Le second attribue un soutien de 0.5 à B et laisse lui aussi le reste à l'univers. Un rapport qui ne répartit de masse que sur un sous-ensemble propre non vide et sur l'univers s'appelle une **fonction de soutien simple**. En notant $w$ la masse laissée à l'univers, les $w$ des deux facteurs valent respectivement 0.4 et 0.5.

[![Les deux soutiens attribuent 0.30 au conflit, 0.30 à A, 0.20 à B et 0.20 à l'univers.](../../assets/factors.png){ .lesson-figure }](../../assets/factors.png)

```pycon
>>> import numpy as np
>>> from dstz import Element, Evidence, ds_rule, mass_vector
>>> from dstz.evpiece import conjunctive_rule, canonical_weights, from_canonical_weights
>>> empty, a, b, whole = [Element(set(s)) for s in ('', 'A', 'B', 'AB')]
>>> first = Evidence({a: 0.6, whole: 0.4})
>>> second = Evidence({b: 0.5, whole: 0.5})
>>> raw = conjunctive_rule(first, second)
>>> m = mass_vector(raw, 'AB')
>>> m.round(4).tolist()
[0.3, 0.3, 0.2, 0.2]

```

Les quatre cases sont, dans l'ordre, l'ensemble vide, A, B et l'univers. En supposant les deux rapports indépendants, on prend les intersections deux à deux et l'on multiplie les masses correspondantes. A provient du premier rapport qui soutient A tandis que le second conserve l'univers, de masse $0.6\times0.5=0.3$. Lorsque les deux rapports soutiennent respectivement A et B, l'intersection est vide, et la masse de conflit vaut aussi $0.6\times0.5=0.3$.

## 14.2　Sens de décomposition pour la conjonction et la disjonction {#dual}

La décomposition conjonctive suppose que les deux rapports sont valables ; si l'on sait seulement qu'au moins l'un des deux est fiable, la combinaison passe à la règle disjonctive et les facteurs doivent être recalculés dans le sens disjonctif. La règle disjonctive prend l'union de chaque paire d'éléments focaux, et les deux sens s'échangent par complément. Pour vérifier la dualité entre disjonction et conjonction, prenons d'abord le complément des éléments focaux des deux soutiens simples de l'exemple précédent ; l'univers devient l'ensemble vide. Les nouveaux facteurs n'attribuent de masse qu'à un sous-ensemble propre et à l'ensemble vide. Par la loi de De Morgan, prendre la conjonction puis le complément équivaut à prendre les compléments puis la disjonction. C'est en conservant le terme de l'ensemble vide qu'on peut vérifier ce fait.

```pycon
>>> from dstz.evpiece import disjunctive_rule
>>> dual_first = Evidence({b: 0.6, empty: 0.4})
>>> dual_second = Evidence({a: 0.5, empty: 0.5})
>>> union = disjunctive_rule(dual_first, dual_second)
>>> mass_vector(union, 'AB').round(4).tolist()
[0.2, 0.2, 0.3, 0.3]
>>> np.testing.assert_allclose(mass_vector(union, 'AB'), m[::-1], atol=1e-12)

```

Dans un cadre binaire, le complément échange les indices 0 et 3, ainsi que 1 et 2. Pour trouver les facteurs de cette table disjonctive, on peut d'abord remplacer chaque élément focal par son complément, effectuer la décomposition conjonctive de la section suivante, puis prendre le complément des ensembles de facteurs. On exige ici que la masse de l'ensemble vide de la table disjonctive d'origine soit positive ; elle devient précisément la masse de l'univers de la table conjonctive. [Règle disjonctive de Smets](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 14.3　Retrouver les facteurs canoniques à partir d'un résultat conjonctif {#_2}

La section précédente n'a montré que l'échange possible des deux sens ; elle n'a pas encore donné d'algorithme pour résoudre les poids à partir d'une table. Passons aux coordonnées de la [fonction commune](transforms.md). L'univers est noté $\Omega$. On utilise ici la somme sur les sur-ensembles incluant la masse de l'ensemble vide, avec $Q(\varnothing)=1$. La fonction commune $Q(S)=\sum_{T\supseteq S}m(T)$ est la probabilité que l'élément focal aléatoire contienne $S$. Une intersection contient $S$ si et seulement si les deux éléments focaux contiennent $S$, donc une conjonction indépendante fait multiplier les fonctions communes terme par terme. Dans cet exemple, $Q(A)=m(A)+m(AB)=0.5$, et de même $Q(B)=0.4$.

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform(m).round(4).tolist()
[1.0, 0.5, 0.4, 0.2]
>>> weights = canonical_weights(raw, 'AB')
>>> [round(weights.get(key, 1.0), 4) for key in (empty, a, b)]
[1.0, 0.4, 0.5]
>>> restored = from_canonical_weights(weights, 'AB')
>>> np.testing.assert_allclose(mass_vector(restored, 'AB'), m, atol=1e-12)

```

Pourquoi le facteur de A utilise-t-il $Q(A)$ comme dénominateur ? Sur les deux coordonnées univers et A, le facteur soutenant B contribue toutes deux fois 0.5 ; la division l'élimine. Le facteur soutenant A contribue respectivement 0.4 et 1 aux deux endroits, d'où $w(A)=Q(\Omega)/Q(A)=0.2/0.5$. De même $w(B)=0.2/0.4$. Un facteur de poids 1 laisse toute la masse à l'univers ; la table renvoyée peut l'omettre.

En général, un facteur simple soutenant $T$ contribue à 1 pour $Q(S)$ lorsque $S\subseteq T$, et à $w(T)$ sinon. Ainsi $Q(S)$ est le produit des poids de tous les facteurs dont l'ensemble de soutien $T$ ne contient pas $S$ (c'est-à-dire $S\not\subseteq T$). Le logarithme transforme le produit en somme, puis l'inversion de Möbius sur les sur-ensembles sépare les termes. Pour chaque sous-ensemble propre $S$ (y compris l'ensemble vide ; en prenant $S=\varnothing$ on obtient $w(\varnothing)$), on a

$$
\log w(S)=-\sum_{T\supseteq S}(-1)^{|T|-|S|}\log Q(T).
$$

Une fois le cadre fixé, $m(\Omega)>0$ garantit que chaque logarithme est défini. La base du logarithme peut être choisie arbitrairement et fixée ; changer de base ne modifie que les quantités intermédiaires, pas $w$ ; le code et la suite emploient le logarithme naturel $\ln$. Les poids sont déterminés de façon unique par $Q(S)$ (en ignorant les facteurs neutres de poids 1) ; les facteurs canoniques sont donc uniques, mais le nombre de rapports d'origine ne peut toujours pas être déterminé à partir de la table (14.6). Si l'on n'attribue de masse qu'aux deux singletons A et B, $Q(\Omega)=0$, et cet algorithme à poids finis atteint sa limite. Comparez `log` et `inverse=True` dans le [code source de canonical_weights](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights). [Denœux, Combinaison d'évidences non indépendantes](https://doi.org/10.1016/j.artint.2007.05.008)

## 14.4　Après normalisation, où passe le conflit interne {#internal}

L'inversion de 14.3 utilise la table conjonctive de 14.1 qui contient encore l'ensemble vide 0.3, mais le système enregistre la version normalisée : la case de l'ensemble vide est supprimée et les trois autres cases sont divisées par 0.7. Après cette division, les poids résolus changent-ils ?

```pycon
>>> import math
>>> normalized = ds_rule(first, second)
>>> mass_vector(normalized, 'AB').round(4).tolist()
[0.0, 0.4286, 0.2857, 0.2857]
>>> factors = canonical_weights(normalized, 'AB')
>>> [round(factors[key], 4) for key in (empty, a, b)]
[1.4286, 0.4, 0.5]
>>> round(math.log(factors[empty]), 6), round(-math.log1p(-raw[empty]), 6)
(0.356675, 0.356675)

```

Pour les $S$ non vides, $Q(S)$ est simultanément multiplié par $1/0.7$, donc $Q(\Omega)/Q(A)$ et $Q(\Omega)/Q(B)$ restent inchangés. $Q(\varnothing)$ reste égale à 1, et la décomposition gagne donc un facteur généralisé $w(\varnothing)=1/0.7$. Si on l'écrit séparément comme un rapport ordinaire, l'ensemble vide recevrait une masse négative. Ce poids supérieur à 1 assure la mise à l'échelle lors de la reconstruction ; le tronquer ramène le conflit d'origine.

Pour la fonction de soutien séparable construite ici par conjonction (normalisée par la règle de Dempster) de deux fonctions de soutien simples ordinaires (une fonction de soutien composée de plusieurs facteurs de soutien simples), le poids logarithmique du facteur de l'ensemble vide vaut $\ln w(\varnothing)=-\ln(1-K)$ (souvent appelé poids de conflit dans la littérature), où $K=0.3$ provient des deux facteurs qui l'ont construite. Si l'on traite deux copies du résultat normalisé comme des rapports indépendants, seuls les deux appariements croisés de A et B produisent du conflit, et la masse de l'ensemble vide vaut $2\times(3/7)\times(2/7)=12/49\approx0.244898$. En lisant le [chapitre 15 de Zhang dans le recueil](https://doi.org/10.1007/978-3-540-44792-4_15), remarquez quelles conditions sont nécessaires pour étendre cette définition à une fonction de soutien générale.

```pycon
>>> from dstz.evpiece import conflict_mass
>>> round(conflict_mass(normalized, normalized), 6)
0.244898
>>> rebuilt = from_canonical_weights(factors, 'AB')
>>> np.testing.assert_allclose(mass_vector(rebuilt, 'AB'), mass_vector(normalized, 'AB'), atol=1e-12)

```

## 14.5　Sans masse sur l'ensemble vide, les poids peuvent-ils encore dépasser 1 {#1}

À la section précédente, le poids supérieur à 1 tombait sur l'ensemble vide et pouvait encore se lire comme la destination du conflit. Lorsque la table ne contient pas de masse sur l'ensemble vide, les poids peuvent-ils encore dépasser 1 ? Ajoutons la station C et répartissons la masse en trois parts égales entre AB, AC et ABC. Tous les éléments focaux contiennent A et s'intersectent entre eux. Essayons de les expliquer uniquement par des facteurs ordinaires soutenant AB et AC. Dès que deux facteurs soutiennent respectivement AB et AC, une masse tombe sur le singleton A, mais la masse de l'élément focal singleton $\{A\}$ dans la table d'origine est $m(\{A\})=0$ (bien que les trois éléments focaux contiennent A, $\operatorname{Pl}(\{A\})=1$ et $\operatorname{Bel}(\{A\})=0$).

```pycon
>>> crossing = Evidence({Element(set(s)): 1 / 3 for s in ('AB', 'AC', 'ABC')})
>>> parts = canonical_weights(crossing, 'ABC')
>>> [round(parts[Element(set(s))], 4) for s in ('AB', 'AC', 'A')]
[0.5, 0.5, 1.3333]
>>> original = from_canonical_weights(parts, 'ABC')
>>> np.testing.assert_allclose(mass_vector(original, 'ABC'), mass_vector(crossing, 'ABC'), atol=1e-12)

```

En substituant dans la formule d'inversion on obtient $w(A)=Q(AB)Q(AC)/(Q(A)Q(ABC))=4/3$. Si l'on prend les deux facteurs ordinaires de 14.5, de poids respectifs $1/2$ et soutenant respectivement AB et AC, leur conjonction laisse $1/4$ à A ; si l'on multiplie dans la fonction commune un facteur généralisé soutenant A de poids $w(A)=4/3$, tous les $Q(S)$ avec $S\not\subseteq A$ sont multipliés par $4/3$ (y compris $Q(B)$, $Q(C)$, $Q(BC)$, ainsi que $Q(AB)$, $Q(AC)$, $Q(ABC)$ effectivement utilisés dans l'inversion). Après inversion, les masses de $AB$, $AC$ et $ABC$ passent chacune de $1/4$ à $1/3$, celle de $A$ descend de $1/4$ à 0, et $B$, $C$, $BC$ ainsi que l'ensemble vide restent à 0. Dans cet exemple, un poids supérieur à 1 apparaît directement sur un sous-ensemble non vide.

## 14.6　Retirer un rapport connu, puis essayer une copie {#_3}

Retirer un rapport périmé revient à diviser ses facteurs hors du résultat combiné, ce qui exige de conserver la table conjonctive non normalisée. En conservant la conjonction d'origine, on peut diviser terme par terme par la fonction commune du rapport connu, puis inverser. La masse de l'univers du second trieur vaut 0.5, tous les diviseurs sont positifs. Par exemple, après retrait du second rapport, $Q_1(A)=0.5/0.5=1$, $Q_1(AB)=0.2/0.5=0.4$, d'où $m_1(A)=1-0.4=0.6$. Si l'on change le second rapport pour qu'il attribue toute la masse à B, alors $Q_2(A)=Q_2(AB)=0$ : le A du premier rapport et le B du second ont une intersection vide, tandis que l'AB du premier et le B du second s'intersectent en B ; si le premier rapport contient aussi une masse soutenant B, elle tombe elle aussi dans la case B, et l'on ne peut donc pas distinguer, à partir de la seule table conjonctive, la part d'origine de B et d'AB. Dans cet exemple extrême, on rencontre $0/0$ aux deux endroits, et le code, qui prend 0, ne renvoie pas le premier rapport. Le code ci-dessous utilise encore la table d'origine `raw` de 14.1 et le second rapport `second` (masse de l'univers 0.5), ce qui permet de retirer normalement le second rapport et de retrouver le premier.

```pycon
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> from dstz.evpiece import cautious_rule
>>> remaining = de_conjunctive_rule(raw, second)
>>> mass_vector(remaining, 'AB').round(4).tolist()
[0.0, 0.6, 0.0, 0.4]
>>> repeated = cautious_rule(raw, first)
>>> np.testing.assert_allclose(mass_vector(repeated, 'AB'), m, atol=1e-12)
>>> round(conjunctive_rule(raw, first)[empty], 4)
0.42

```

La conjonction prudente prend le poids le plus petit pour un même facteur ; le 0.4 déjà présent, rencontré à nouveau avec 0.4, reste 0.4. Si l'on compte deux fois le premier rapport par conjonction indépendante, une part $0.2\times0.6=0.12$ de la masse qui soutenait B passe dans l'ensemble vide, et la masse de conflit augmente jusqu'à $0.3+0.12=0.42$. **Peut-on déterminer par la décomposition quel enregistrement est en double ?** Deux rapports de même sens qui réservent chacun $\sqrt{0.4}$ à l'univers laissent eux aussi 0.4 après conjonction. Pour repérer quel enregistrement est périmé, il faut encore consulter le numéro de source.

Il reste deux lacunes : on ne reconnaît pas quels rapports ont été réunis, et il faut revenir au numéro de source ; les poids sont une valeur ponctuelle calculée à partir d'une table, et si les rapports viennent d'échantillons, on ne dit pas à quel point ils sont exacts. Comment donner des bornes lorsque les paramètres sont déterminés par l'échantillon, le chapitre suivant s'en charge.

## 14.7　Ressources connexes {#resources}

[BFTA 2025 leçon 3 · Combiner des fonctions de croyance](https://www.bfasociety.org/BFTA2025/index.html#programme) propose un cours public. Comparez la conjonction prudente et la conjonction indépendante sur deux copies d'un même rapport.

## 14.8　Références {#references}

1. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
2. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
3. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
4. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.

[Implémentation matricielle du retrait](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule) · [Unité suivante　Inférer des paramètres à partir d'échantillons](inference.md) · [Parcours d'apprentissage](index.md)
