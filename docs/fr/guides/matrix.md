# La méthode matricielle de Smets et la combinaison rapide

Le radar annonce la pluie, la station au sol annonce le beau temps. Nous avons calculé un conflit de 0.18 dans le [tableau d'intersection de deux prévisions](evidence.md#forecast-conflict). Avec seulement quatre cases, remplir le tableau case par case est commode. Si les deux rapports ont chacun 1 024 éléments focaux, il faut remplir plus d'un million de cases. Peut-on calculer directement chaque terme du résultat ?

La méthode de Smets consiste à changer de question. Pour chaque ensemble $A$, on demande d'abord si l'intersection **contient** $A$, puis on retrouve la masse dont l'intersection **vaut exactement** $A$. La première question permet de calculer chaque source séparément, puis de multiplier les nombres de même position.

## Laisser d'abord une réponse que l'on peut vérifier

Supposons les deux sources indépendantes et parlant de la météo au même moment et au même endroit. Le radar donne 0.6 à la pluie, la station au sol 0.3 au beau temps, le reste de la masse allant à l'univers pour chacune. Notons $R$ la pluie, $D$ le beau temps, $\Omega=\{R,D\}$. Exécutez les blocs de code dans l'ordre avec le backend NumPy par défaut.

```pycon
>>> import numpy as np
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule, disjunctive_rule
>>> from dstz.math.matrix.transforms import mass_vector, powerset_transform, combine_vectors
>>> frame = ["雨", "晴"]
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element(set(frame))
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> left, right = mass_vector(radar, frame), mass_vector(station, frame)
>>> left.tolist(), right.tolist()
([0.0, 0.6, 0.0, 0.4], [0.0, 0.0, 0.3, 0.7])
>>> reference = mass_vector(conjunctive_rule(radar, station), frame)
>>> reference.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

Les quatre positions sont dans l'ordre : ensemble vide, pluie, beau temps, univers. `conjunctive_rule` calcule les intersections deux à deux et additionne les produits de même intersection. Seule la paire « pluie avec beau temps » n'a pas d'intersection, donc le premier terme vaut $0.6\times0.3=0.18$. Les deux vecteurs de masse doivent utiliser le même `frame`, sinon les positions de la pluie et du beau temps se décalent.

## Pourquoi passer à une fonction commune permet de multiplier directement

[![La multiplication terme à terme des communes et l'inversion donnent les masses 0.18, 0.42, 0.12 et 0.28.](../assets/vectors.png){ .lesson-figure }](../assets/vectors.png)

Notons $B,C$ les ensembles candidats donnés par les deux rapports. Pour que l'intersection contienne un ensemble donné $A$, les deux côtés doivent contenir $A$.

$$
B\cap C\supseteq A
\quad\Longleftrightarrow\quad
(B\supseteq A)\land(C\supseteq A).
$$

En additionnant la masse de tous les éléments focaux d'un rapport qui contiennent $A$, on obtient la fonction commune $q(A)$. L'indépendance fait que la masse conjointe de chaque paire d'éléments focaux vaut le produit des deux termes. On peut donc scinder la somme sur toutes les paires.

$$
\begin{aligned}
q_{\cap}(A)&=\sum_{B\cap C\supseteq A}m_1(B)m_2(C)\\
&=\left(\sum_{B\supseteq A}m_1(B)\right)
  \left(\sum_{C\supseteq A}m_2(C)\right)\\
&=q_1(A)q_2(A).
\end{aligned}
$$

Par exemple, les deux éléments focaux du radar autorisent la pluie ; pour la station au sol, seul l'univers autorise la pluie. Après conjonction, la masse qui autorise la pluie vaut $1\times0.7=0.7$. Elle inclut aussi les 0.28 qui autorisent les deux temps.

| Ensemble à contenir | Radar $q_1$ | Station au sol $q_2$ | Contenu des deux côtés $q_{\cap}$ |
| --- | ---: | ---: | ---: |
| Ensemble vide | 1 | 1 | 1 |
| Pluie | 1 | 0.7 | 0.7 |
| Beau temps | 0.4 | 1 | 0.4 |
| Univers | 0.4 | 0.7 | 0.28 |

## Écrire ce tableau sous forme de matrice

Considérons la masse $m$ comme un vecteur colonne. Les lignes de la matrice $M_q$ représentent les ensembles interrogés, les colonnes les éléments focaux qui fournissent la masse. On écrit 1 lorsque l'ensemble de la colonne contient l'ensemble de la ligne, 0 ailleurs. La deuxième ligne sélectionne la pluie et l'univers, et calcule exactement le « autorise la pluie » précédent.

$$
q=M_qm,\qquad
M_q=
\begin{pmatrix}
1&1&1&1\\
0&1&0&1\\
0&0&1&1\\
0&0&0&1
\end{pmatrix}.
$$

```pycon
>>> from dstz.math.matrix.const import get_qfrm, get_bfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> Mq = get_qfrm(len(frame))
>>> q1, q2 = Mq @ left, Mq @ right
>>> q1.tolist(), q2.tolist()
([1.0, 1.0, 0.4, 0.4], [1.0, 0.7, 1.0, 0.7])
>>> product = q1 * q2
>>> product.round(4).tolist()
[1.0, 0.7, 0.4, 0.28]
>>> round(float(q1 @ q2), 4)
2.38

```

`Mq @ left` calcule le produit scalaire de chaque ligne de la matrice avec le vecteur de masse. Pour combiner, on utilise `q1 * q2`, un **produit élément par élément** (produit de Hadamard, noté $\odot$), qui conserve une réponse par ensemble. Le produit scalaire `q1 @ q2` de deux vecteurs unidimensionnels additionne les quatre termes et donne 2.38, qui ne distingue plus la pluie du beau temps.

### Reconstruire les masses à partir de la fonction commune

On calcule de bas en haut du tableau. L'univers n'a pas de sur-ensemble strict, sa masse vaut donc 0.28. La masse qui ne soutient que la pluie vaut $0.7-0.28=0.42$, celle qui ne soutient que le beau temps $0.4-0.28=0.12$. En retranchant ces trois termes du total 1, il reste 0.18 pour l'ensemble vide. Cette étape s'appelle inversion de Möbius.

$$
m_{\cap}=M_q^{-1}\big((M_qm_1)\odot(M_qm_2)\big).
$$

Dans le code, on résout directement l'équation $M_qm_{\cap}=q_{\cap}$. `matrix_rule` regroupe transformation, multiplication et résolution en un seul appel.

```pycon
>>> raw = np.linalg.solve(Mq, product)
>>> raw.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> via_matrix = matrix_rule(radar, station, Mq, frame)
>>> np.testing.assert_allclose(raw, reference, atol=1e-12)
>>> np.testing.assert_allclose(mass_vector(via_matrix, frame), reference, atol=1e-12)
>>> normalized = raw[1:] / raw[1:].sum()
>>> normalized.round(4).tolist()
[0.5122, 0.1463, 0.3415]
>>> np.testing.assert_allclose(normalized, mass_vector(ds_rule(radar, station), frame)[1:])

```

La conjonction conserve d'abord le conflit. Pour normaliser selon la règle de Dempster, on divise ensuite les masses non vides par le total non vide 0.82 et on met l'ensemble vide à zéro. En cas de conflit total, le total non vide est nul et `ds_rule` lève `ValueError`.

Notez la première ligne du tableau. Tous les ensembles contiennent l'ensemble vide ; le $q(\varnothing)$ de la transformation de vecteurs est la **masse totale**, égale à 1 même après conjonction. Le conflit se lit dans `raw[0]`. La requête scalaire [`q`](../api/math/func.md#dstz.math.func.q) de DSTZ n'additionne que les éléments focaux non vides ; dans cet exemple, interroger l'ensemble vide donnerait 0.82.

### Comment la matrice de combinaison de Smets devient diagonale

Fixons le rapport du radar et notons $S_1$ la matrice « conjonction avec le radar ». Smets l'appelle matrice de spécialisation de Dempster (specialization matrix). Si la station au sol attribue toute la masse au $j$-ième ensemble, où va cette masse après conjonction ? La $j$-ième colonne donne la réponse. Dans la formule, $\operatorname{diag}(q_1)$ place les termes de $q_1$ sur la diagonale et met zéro ailleurs.

$$
S_1=M_q^{-1}\operatorname{diag}(q_1)M_q.
$$

```pycon
>>> S1 = np.linalg.solve(Mq, np.diag(q1) @ Mq)
>>> S1[:, 2].round(4).tolist()
[0.6, 0.0, 0.4, 0.0]
>>> np.testing.assert_allclose(S1 @ right, reference, atol=1e-12)
>>> np.testing.assert_allclose(Mq @ S1, np.diag(q1) @ Mq, atol=1e-12)

```

L'indice 2 correspond au beau temps. Le 0.6 que le radar consacre uniquement à la pluie tombe dans l'ensemble vide après intersection avec le beau temps, le 0.4 restant demeure dans le beau temps. La station au sol donne en fait 0.3 au beau temps ; cette colonne contribue donc pour $0.3\times0.6=0.18$ au conflit.

Dans les coordonnées de masse, une colonne peut répartir la masse sur plusieurs positions. Dans les coordonnées de fonction commune, $M_q S_1 M_q^{-1}$ n'a de valeurs que sur la diagonale. La $j$-ième composante ne multiplie que son propre coefficient $q_1[j]$. C'est l'explication matricielle du produit terme à terme.

## Quelle matrice changer pour prendre l'union

La règle disjonctive attribue la masse de chaque paire d'éléments focaux à l'union. Pour que l'union tombe dans $A$, les deux côtés doivent tomber dans $A$. On utilise donc la somme des sous-ensembles $b$ (implicability), qui compte aussi la masse de l'ensemble vide. Dans le même ordre de sous-ensembles, la matrice de somme des sous-ensembles $M_b$ est exactement la transposée de $M_q$.

$$
b(A)=\sum_{B\subseteq A}m(B),\qquad b_{\cup}=b_1\odot b_2.
$$

```pycon
>>> Mb = get_bfrm(len(frame))
>>> np.testing.assert_array_equal(Mb, Mq.T)
>>> b1, b2 = Mb @ left, Mb @ right
>>> b1.tolist(), b2.tolist()
([0.0, 0.6, 0.0, 1.0], [0.0, 0.0, 0.3, 1.0])
>>> union = np.linalg.solve(Mb, b1 * b2)
>>> union.round(4).tolist()
[0.0, 0.0, 0.0, 1.0]
>>> np.testing.assert_allclose(union, mass_vector(disjunctive_rule(radar, station), frame))
>>> np.testing.assert_allclose(union, combine_vectors(left, right, rule="disjunctive"))

```

Ici, les unions des quatre paires sont toutes l'univers. Avec une entrée porteuse de conflit, il faut distinguer $b(A)$ et la croyance $\operatorname{Bel}(A)$, qui diffèrent de $m(\varnothing)$. `powerset_transform(..., domain="implicability")` permet de conserver ce terme.

## Où l'accélération économise du travail

La matrice explicite permet de vérifier chaque coefficient. Pour un calcul par lots réel, `powerset_transform` exploite la structure répétée de la matrice et additionne ou soustrait bit par bit en binaire. Prenons le vecteur du radar : on traite d'abord le bit de la pluie, puis celui du beau temps. À chaque tour, on apparie seulement les deux positions qui diffèrent par ce bit.

| Étape | Ensemble vide | Pluie | Beau temps | Univers |
| --- | ---: | ---: | ---: | ---: |
| Masse initiale | 0 | 0.6 | 0 | 0.4 |
| Ajouter la composante avec pluie à la composante sans pluie correspondante | 0.6 | 0.6 | 0.4 | 0.4 |
| Ajouter la composante avec beau temps à la composante sans beau temps correspondante | 1 | 1 | 0.4 | 0.4 |

Après le deuxième tour, les quatre positions sont exactement le résultat de `Mq @ left`. L'inversion remplace l'addition de chaque paire par une soustraction. Pour traiter plusieurs rapports à la fois, placez les sous-ensembles sur la dernière dimension. Ci-dessous, chaque rapport occupe une ligne, il faut donc multiplier à droite par la transposée `Mq.T` pour vérifier la multiplication matricielle.

```pycon
>>> reports = np.stack([left, right])
>>> common = powerset_transform(reports, domain="commonality")
>>> np.testing.assert_allclose(common, reports @ Mq.T)
>>> fast = powerset_transform(common[0] * common[1], inverse=True)
>>> np.testing.assert_allclose(fast, reference, atol=1e-12)
>>> combine_vectors(left, right).round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

Avec $n$ atomes, une transformation rapide effectue $n$ tours et met à jour $2^{n-1}$ positions par tour. Deux transformations directes, une inverse et $2^n$ multiplications intermédiaires donnent au total un temps $O(n2^n)$ et un espace $O(2^n)$ par vecteur.

Prenons 10 atomes : l'énumération par paires de deux tableaux de masse complets exige de vérifier $4^{10}=1\,048\,576$ paires. Selon les étapes mathématiques, les trois transformations effectuent 15 360 additions et soustractions, et il faut seulement 1 024 multiplications de composantes correspondantes entre les deux fonctions communes. Le temps réel dépend aussi du backend, des lectures et écritures de tableaux et de la taille des lots. Par exemple, l'implémentation NumPy multiplie encore par un facteur de signe à chaque tour. Les deux prévisions du début n'ont chacune que deux éléments focaux, calculer directement les quatre intersections reste commode.

### Exercice　Quand un troisième rapport indépendant arrive

Une troisième source donne 0.5 à la pluie et 0.5 à l'univers. Prédisez d'abord le conflit. L'ancien 0.18 reste dans l'ensemble vide, et la moitié de l'ancien 0.12 qui ne soutenait que le beau temps rencontre maintenant la pluie ; le conflit doit monter à 0.24. Si seul le résultat final compte, on peut multiplier tout du long dans l'espace des fonctions communes et inverser une fois à la fin.

```pycon
>>> third = np.array([0.0, 0.5, 0.0, 0.5])
>>> all_reports = np.stack([left, right, third])
>>> joint = powerset_transform(all_reports).prod(axis=0)
>>> final = powerset_transform(joint, inverse=True)
>>> final.round(4).tolist()
[0.24, 0.56, 0.06, 0.14]
>>> np.testing.assert_allclose(final, combine_vectors(reference, third), atol=1e-12)

```

Ici `axis=0` multiplie le long des sources et conserve tous les sous-ensembles. Transmettre la même prévision poursuit la répétition du soutien de la même source ; vérifiez l'origine des messages avant d'utiliser cette méthode.

## Ce qu'on peut lire quand les fréquences valent zéro et π

Conservons l'ordre des sous-ensembles `∅, A, B, AB`. À l'origine, toutes les masses ont le même signe, donc la valeur spectrale vaut 1.
Réglons la fréquence de A à π : les deux termes contenant A changent de signe. Dans l'exemple ci-dessous, la masse contenant A est
`0.3 + 0.5 = 0.8`, et la valeur à cette fréquence vaut `0.2 - 0.8 = -0.6`.

```pycon
>>> import numpy as np
>>> from dstz import fourier_transform, inverse_fourier_transform, walsh_hadamard_transform
>>> m = [0, .3, .2, .5]
>>> corners = np.pi * np.array([[0, 0], [1, 0], [0, 1], [1, 1]])
>>> spectrum = walsh_hadamard_transform(m)
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> np.testing.assert_allclose(fourier_transform(m, corners), spectrum, atol=1e-12)
>>> np.testing.assert_allclose(walsh_hadamard_transform(spectrum, inverse=True), m, atol=1e-12)

```

Ces sommets suffisent à retrouver toutes les masses. Si l'on veut aussi voir la phase aux fréquences intermédiaires, on peut déplier une grille selon l'ordre des atomes, chaque axe partant de 0 et échantillonnant un cycle complet à pas égal, sans répéter 2π. `indexing="ij"` garantit que le premier axe correspond à A et le second à B.

```pycon
>>> axis = np.arange(4) * np.pi / 2
>>> grid = np.stack(np.meshgrid(axis, axis, indexing="ij"), axis=-1)
>>> sampled = fourier_transform(m, grid)
>>> np.testing.assert_allclose(inverse_fourier_transform(sampled, 2), m, atol=1e-12)

```

Les dérivées partielles mixtes de la transformée de Fourier à l'origine, multipliées par $i^{|S|}$, donnent exactement la somme des masses des éléments focaux contenant $S$, soit $q(S)$.
On peut donc calculer tous les moments mixtes à l'origine en une fois avec `powerset_transform(m)`. Les spectres de Walsh–Hadamard de deux preuves se multiplient puis s'inversent pour donner la différence symétrique. Si les deux côtés ne soutiennent que A, le ou exclusif place la masse dans l'ensemble vide, le ou inclusif dans l'univers.

```pycon
>>> from dstz import combine_vectors
>>> certain_a = [0, 1, 0, 0]
>>> combine_vectors(certain_a, certain_a, rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors(certain_a, certain_a, rule="xnor").tolist()
[0.0, 0.0, 0.0, 1.0]

```

Voir aussi [Fourier transform of basic probability assignment, équations (22)–(24), (28)–(37)](https://doi.org/10.1016/j.ins.2025.122818) et [Walsh-Hadamard Transform of Basic Probability Assignment, exemple 2, proposition 8](https://doi.org/10.1007/978-3-032-41960-6_30).

## Choisir l'interface et lire l'article original

| Données disponibles | Par où commencer |
| --- | --- |
| Deux dictionnaires avec peu d'éléments focaux | Utiliser [l'intersection par paires](functions/evpiece/dual.md#usage-dstz.evpiece.dual.conjunctive_rule) pour conserver le conflit |
| Vérifier la matrice ligne par ligne | Utiliser [construire la matrice de transformation](functions/math/matrix/const.md) et [`matrix_rule`](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.matrix_rule) |
| Deux lots de vecteurs déjà encodés | Utiliser [`combine_vectors`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.combine_vectors) pour la conjonction ou la disjonction |
| Plusieurs rapports indépendants, seul le résultat final compte | Transformer avec [`powerset_transform`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.powerset_transform), multiplier le long des sources, puis inverser une fois |

- P. Smets (2002), [The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). Le [manuscrit public de l'auteur](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18) traite de la transformation rapide à la section 3 ; les tableaux 11 et 12 de la section 10.1 donnent respectivement la diagonalisation des matrices de conjonction et de disjonction. `QfrM` et `BfrM` dans l'article correspondent ici à $M_q$ et $M_b$.
- R. Kennes et P. Smets (UAI 1990), [Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122). Comparez la transformation rapide et [l'implémentation de `powerset_transform`](../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform), et observez comment chaque tour apparie les sous-ensembles.
