# 20　Deux spectres d'un vecteur de masse

!!! abstract "Points clés du chapitre"
    - **Question** : Peut-on trouver un jeu de coordonnées tel que des combinaisons comme la conjonction ou la différence symétrique s'appliquent indépendamment par coordonnée, avec une transformation inversible dont le résultat se restaure en vecteur de masse ?
    - **Pistes** : Quel jeu de coordonnées transforme les produits appariés de la conjonction non normalisée en produit point par point ? Si l'on multiplie point par point deux spectres puis on inverse la transformation, obtient-on la différence symétrique ou l'intersection ?
    - **Méthode** : La conjonction multiplie terme à terme dans les coordonnées de fonction commune ; la différence symétrique utilise la matrice de Walsh–Hadamard (qui est aussi un cas particulier de la transformée de Fourier aux fréquences standard).
    - **Limites** : Les deux constructions exigent une convention d'ordre des atomes pour ranger les indices ; le produit des spectres de Walsh (et le produit de Fourier aux fréquences standard) correspond à la différence symétrique et non à l'intersection.

**Structure du chapitre**

```mermaid
mindmap
  root((Deux spectres d'un vecteur de masse))
    20.1 Transformée de Walsh–Hadamard
      Indice fixe par atome
      Matrice de signes inversible
    20.2 Fréquences de Fourier
      Une fréquence, deux contraintes réelles
      Les points de la grille correspondent à quatre lignes
    20.3 Produit spectral
      Conjonction par fonction commune
      Le produit des spectres de Walsh donne la différence symétrique
    Limites
      Changer l'ordre des atomes réordonne les indices
      Éléments focaux continus non traités
```

### Retour sur les chapitres précédents

L'unité 2 remplaçait la masse par la fonction commune $Q(A)=\sum_{B\supseteq A}m(B)$, c'est-à-dire la somme des masses des éléments focaux contenant $A$ ; la conjonction non normalisée y devient un produit point par point $Q_{\cap}(S)=Q_1(S)Q_2(S)$. Avec l'exemple de l'unité 2, $Q(\varnothing)=1$, $Q(\{a\})=0.9$, $Q(\{b\})=0.6$, $Q(\{a,b\})=0.5$ ; deux preuves indépendantes de même tableau de masse multiplient terme à terme les valeurs de $Q$ puis inversent, donnant une masse $0.9^2-0.5^2=0.56$ pour $\{a\}$ et $1-0.9^2-0.6^2+0.5^2=0.08$ pour l'ensemble vide. La conjonction de l'unité 4 apparie les paires par intersection : en comptant tous les $2^n$ sous-ensembles (y compris l'ensemble vide et les termes de masse nulle), les 4 termes à deux atomes donnent 16 paires et les 8 termes à trois atomes 64 paires ; en comptant les éléments focaux non vides, on obtient respectivement 9 et 49 paires ; l'unité 17 passe aux nœuds d'un arbre, l'unité 18 à l'échantillonnage, échangeant respectivement la taille contre des hypothèses structurelles et des erreurs aléatoires.

Toutes ces méthodes s'arrêtent à des coordonnées organisées par sous-ensembles. Les transformations directe et inverse de la fonction commune coûtent chacune $O(n2^n)$ opérations et ne sont pas encore mises côte à côte avec un autre jeu de coordonnées inversibles ; attribuer à chaque élément focal un indice fixe, construire une transformation avec un jeu de coefficients de signe, et vérifier si le produit point par point dans ces coordonnées restaure l'intersection ou la différence symétrique, tout cela n'avait pas été défini.

### Limites antérieures

- **Coût de l'appariement** : en comptant tous les sous-ensembles (y compris l'ensemble vide et les termes de masse nulle), 4 termes à deux atomes donnent 16 appariements, 8 termes à trois atomes 64, et chaque atome ajouté multiplie le nombre d'appariements par quatre. En comptant les éléments focaux non vides, on obtient 9 et 49 paires.
- **Somme sur les sous-ensembles** : lire $\operatorname{Bel}(A)$ exige encore une somme sur les sous-ensembles de $A$.
- **Conjonction non décomposable** : $m_{\cap}(S)$ est déterminée par les deux tableaux entiers ; il n'existe pas de formule ne dépendant que de $m_1(S)$ et $m_2(S)$.
- **Contournements existants** : l'unité 17 change les nœuds d'un arbre, l'unité 18 échantillonne ; le prix est une hypothèse structurelle ou une erreur aléatoire.
- **Coordonnées de fonction commune non comparées au spectre** : l'unité 2 a déjà transformé la conjonction en produit point par point par la fonction commune, transformations directe et inverse en $O(n2^n)$, sans les mettre côte à côte avec la transformée spectrale.

### Points clés de cette unité

- **Conjonction par produit de coordonnées** : sous conjonction non normalisée, l'intersection contient $S$ si et seulement si chaque partie contient $S$, donc $Q_{\cap}(S)=Q_1(S)Q_2(S)$.
- **Coût de la conjonction** : $Q$ et $m$ sont reliés par zeta/Möbius ; il faut deux transformations directes, une inversion (chacune $O(n2^n)$) et $2^n$ multiplications.
- **Différence symétrique par opération de groupe** : les caractères de $(\mathbb{Z}_2)^n$ valent $(-1)^{|S\cap X|}$ ; rangés selon $(S,X)$, ils forment la matrice de Walsh–Hadamard, inversible par orthogonalité, et la convolution par différence symétrique devient un produit point par point dans le spectre.
- **Les deux n'ont pas les mêmes opérandes** : le produit spectral restaure $X\triangle Y$ et non $X\cap Y$ ; lorsque les deux ne soutiennent que $A$, le produit spectral donne l'ensemble vide et la conjonction donne $A$ (20.3).

!!! important "Formules centrales"
    $$W(S)=\sum_X(-1)^{|S\cap X|}m(X),\qquad F(\omega)=\sum_X m(X)e^{-i\sum_{j\in X}\omega_j}$$

    $$Q_{\cap}(S)=Q_1(S)Q_2(S)\qquad(\text{conjonction non normalisée})$$

### Limites et coûts

- **Ordre des atomes** : les deux transformations exigent une convention d'ordre des atomes pour ranger les indices d'entrée ; changer l'ordre ne fait que réordonner indices et axes de fréquence, et le résultat se permute en conséquence.
- **Croissance de la taille** : chaque atome ajouté fait passer le nombre de fréquences de $2^n$ à $2^{n+1}$, même origine que les problèmes de taille des unités 17 et 18.
- **Nombre de fréquences** : une fréquence générale donne deux contraintes, partie réelle et partie imaginaire ; en comptant des fréquences indépendantes, inverser $2^n$ composantes exige au moins $2^{n-1}$ fréquences (pour des masses réelles, les fréquences négatives et positives sont conjuguées et ne doivent pas être comptées deux fois). C'est une borne inférieure de comptage ; l'interface de transformée inverse de cette page exige au moins deux points équidistants par axe, donc la grille standard $\{0,\pi\}^n$ utilise les $2^n$ fréquences.
- **Non traité dans ce chapitre** : la discrétisation d'éléments focaux continus n'est pas traitée ici ; ordre et structure ne sont pas dans les coordonnées d'ensemble et sont laissés aux unités 21 et 22.

!!! warning "Pièges à éviter"
    C'est le produit terme à terme des fonctions communes qui donne la conjonction ; le produit des spectres de Walsh (ainsi que le produit des spectres de Fourier aux fréquences standard $\{0,\pi\}^n$) donne la convolution par différence symétrique (ou exclusif), et le produit de Fourier à une fréquence générale n'est pas une convolution ou exclusif. Lorsque les deux ne soutiennent que $A$, le produit des spectres de Walsh place la masse $1$ dans l'ensemble vide, la conjonction la place dans $A$.

## 20.1　Ce que compte la transformée de Walsh–Hadamard {#walshhadamard}

Pour faire tomber chaque ensemble sur un indice, fixons d'abord l'ordre des atomes A, B. A occupe le bit de poids faible, B le bit suivant. On stocke dans l'ordre des indices entiers 0, 1, 2, 3 : ensemble vide, A, B, AB. Pour chaque ensemble de requête $S$, un élément focal qui partage un nombre impair d'atomes avec $S$ reçoit un signe négatif, un nombre pair un signe positif.

$$
W(S)=\sum_X(-1)^{|S\cap X|}m(X).
$$

| Requête | Ensemble vide | A | B | AB | Somme pondérée |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ensemble vide | +1 | +1 | +1 | +1 | 1 |
| A | +1 | −1 | +1 | −1 | −0.6 |
| B | +1 | +1 | −1 | −1 | −0.4 |
| AB | +1 | −1 | −1 | +1 | 0 |

```pycon
>>> import numpy as np
>>> import dstz
>>> m = [0.0, 0.3, 0.2, 0.5]
>>> spectrum = dstz.walsh_hadamard_transform(m)
>>> np.round(spectrum.tolist(), 4).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> recovered = dstz.walsh_hadamard_transform(spectrum, inverse=True)
>>> np.testing.assert_allclose(recovered.tolist(), m, rtol=0, atol=1e-12)
>>> np.round(recovered.tolist(), 4).tolist()
[0.0, 0.3, 0.2, 0.5]

```

Pour la requête A, les éléments focaux contenant A reçoivent un signe négatif, les autres un signe positif, donc $W(A)=0.2-(0.3+0.5)=-0.6$. Pour la requête AB, la masse totale des deux singletons égale la masse de AB, donc $W(AB)=0$. Les coefficients ici représentent la différence entre la masse des groupes à recouvrement pair et celle des groupes à recouvrement impair.

La matrice de signes $H$ est symétrique, chaque ligne a un produit scalaire avec elle-même égal à 4 et avec une autre ligne égal à 0, donc $H^2=4I$. La transformée inverse refait les mêmes additions et soustractions puis divise par 4 ; pour $n$ général, $H^2=2^n I$, la transformée inverse divise par $2^n$, et l'inversion de Fourier repose elle aussi sur l'orthogonalité discrète d'une grille équidistante couvrant un cycle entier par axe. Les cancellations flottantes peuvent laisser une queue d'environ $10^{-17}$ ; le code vérifie la masse restaurée par une erreur absolue avant l'arrondi. [Cheng et Deng, transformée de Walsh–Hadamard](https://doi.org/10.1007/978-3-032-41960-6_30)

[![Un recouvrement pair contribue 0.2 et un recouvrement impair contribue −0.8, donnant un coefficient de Walsh de −0.6.](../../assets/parity.png){ .lesson-figure }](../../assets/parity.png)

## 20.2　Ce qu'une fréquence de Fourier permet de restaurer {#fourier}

Le tableau de signes de la section précédente était calculé à la main requête par requête ; demandons-nous maintenant combien d'inconnues une fréquence peut fixer. Notons $u,v$ les fréquences angulaires de A et B, en radians. Chaque atome contenu dans un élément focal ajoute l'angle de phase correspondant dans l'exponentielle. AB contient les deux atomes, son angle de phase vaut $u+v$. En substituant les masses de cet exemple, on obtient

$$
F(u,v)=0.3e^{-iu}+0.2e^{-iv}+0.5e^{-i(u+v)}.
$$

```pycon
>>> value = dstz.fourier_transform(m, [0.5, 1.0])
>>> print(f'{complex(value.item()):.4f}')
0.4067-0.8109j
>>> expected = 0.3*np.exp(-0.5j) + 0.2*np.exp(-1j) + 0.5*np.exp(-1.5j)
>>> np.testing.assert_allclose(value.item(), expected, atol=1e-12)

```

Un nombre complexe ne donne que deux contraintes réelles, partie réelle et partie imaginaire. Si les quatre masses sont inconnues, même en fixant la masse totale à 1, on ne peut généralement pas les restaurer de façon unique à partir d'une seule fréquence. En prenant $u,v$ chacun dans $\{0,\pi\}$, on obtient quatre fréquences. Comme $e^{-i\pi}=-1$, chaque atome à $\pi$ présent une fois dans l'élément focal contribue un signe négatif ; ces quatre fréquences correspondent donc exactement aux quatre lignes du tableau précédent.

Le premier axe de la grille est A, le second B. En dépliant par lignes, on lit $(0,\pi)$ juste après la fréquence nulle, c'est-à-dire le coefficient de B, puis seulement les coefficients de A. C'est après transposition que l'ordre de dépliage devient ensemble vide, A, B, AB. `inverse_fourier_transform` reçoit directement la grille d'origine.

```pycon
>>> grid = [[[0, 0], [0, np.pi]], [[np.pi, 0], [np.pi, np.pi]]]
>>> samples = dstz.fourier_transform(m, grid)
>>> samples.real.round(4).tolist()
[[1.0, -0.4], [-0.6, 0.0]]
>>> np.testing.assert_allclose(samples.T.reshape(-1), spectrum, atol=1e-12)
>>> back = dstz.inverse_fourier_transform(samples, 2)
>>> np.testing.assert_allclose(back, m, rtol=0, atol=1e-12)

```

## 20.3　Quelle combinaison obtient-on après produit des spectres {#_1}

Le produit point par point dans le spectre n'est pas forcément la conjonction ; il faut d'abord vérifier quelle combinaison obtient la transformée inverse. Pour des éléments focaux $X,Y$ tirés indépendamment, pour que l'intersection contienne un ensemble non vide $S$, les deux doivent contenir $S$. Donc la fonction commune de la conjonction non normalisée satisfait $Q_{\cap}(S)=Q_1(S)Q_2(S)$. Lors du produit des spectres de Walsh, le produit des deux signes vaut

$$
(-1)^{|S\cap X|+|S\cap Y|}=(-1)^{|S\cap(X\triangle Y)|}.
$$

Les atomes appartenant à la fois à $X$ et à $Y$ contribuent 0 ou 2 à l'exposant, sans changer la parité. La transformée inverse du produit des spectres de Walsh redonne donc la répartition de masse de la différence symétrique $X\triangle Y$. Si les deux preuves ne soutiennent que A, l'intersection est A et la différence symétrique est l'ensemble vide.

```pycon
>>> certain = [0.0, 1.0, 0.0, 0.0]
>>> w = dstz.walsh_hadamard_transform(certain)
>>> dstz.walsh_hadamard_transform(w*w, inverse=True).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> dstz.combine_vectors(certain, certain).tolist()
[0.0, 1.0, 0.0, 0.0]

```

Le premier résultat a une masse 1 sur l'ensemble vide, car la différence symétrique de deux ensembles identiques est vide. `combine_vectors` calcule par défaut la conjonction non normalisée ; le second résultat met toute la masse dans A. Si la seconde ne soutient que B, à quel ensemble la différence symétrique et l'intersection attribuent-elles chacune la masse 1 ? Lire aussi [l'article original sur la transformée de Fourier](https://doi.org/10.1016/j.ins.2025.122818), [le code source du spectre](../../api/math/matrix/spectral.md) et [l'exemple à grille plus dense](../matrix.md).

Le prix est que le spectre ne reconnaît que les ensembles, pas leur forme interne. Les permutations $(A,B)$ et $(B,A)$ se projettent toutes deux sur l'ensemble de support $\{A,B\}$ comme une seule masse ; les chemins « B puis A » et « A puis B » donnent la même masse, et ni le conflit ni la fusion ne peuvent lire l'ordre. L'unité 21 écrit l'ordre dans le codage, l'unité 22 fait porter à une même structure de graphe des jugements distincts, reprenant précisément les composantes perdues ici.

## 20.4　Ressources associées {#resources}

Utilisez [le `hadamard` de SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.hadamard.html) pour générer la matrice de signes d'ordre quatre `H = hadamard(4)`. Rangez les masses de ce chapitre en vecteur `m` dans l'ordre ensemble vide, A, B, AB, comparez `H @ m` au calcul manuel, puis restaurez le vecteur d'origine avec `H @ (H @ m) / 4`.

## 20.5　Références {#references}

1. Ruolan Cheng, Yong Deng (2026). [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30). *BELIEF 2026*, 291–299.
2. Ruolan Cheng, Yong Deng (2026). [Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818). *Information Sciences*, 728, 122818.

[Unité suivante　Codage des permutations et décision de classement](ranking.md) · [Parcours d'apprentissage](index.md)
