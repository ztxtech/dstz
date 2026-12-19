# 18　Calcul approché et échantillonnage en conflit élevé

!!! abstract "Points clés du chapitre"
    - **Question** : avec dix mille éléments focaux de chaque côté, il y a environ cent millions de paires ; peut-on estimer le résultat de la conjonction par échantillonnage dans une précision donnée ?
    - **Piste** : quand cent millions de paires ne peuvent être parcourues une à une, comment estimer la masse de chaque intersection par la fréquence des intersections ? Si cent tirages ne trouvent aucune paire compatible, peut-on conclure à un conflit total ? Quand les paires compatibles sont rares ou que seules les probabilités de sélection sont connues, comment modifier le tirage pour que les échantillons ne tombent pas dans l'ensemble vide ?
    - **Méthode** : tirer indépendamment des éléments focaux des deux côtés selon leur masse et cumuler les fréquences d'intersection ; quand le conflit est rare, tirer d'abord un côté, puis tirer du côté compatible.
    - **Limites** : la taille d'échantillon et la graine doivent être rapportées avec la conclusion ; lorsque $K$ est proche de 1, l'intersection non vide devient un événement rare.

**Structure du chapitre**

```mermaid
mindmap
  root((Calcul approché et échantillonnage en conflit élevé))
    18.1 Estimation par fréquence d'intersection
      Tirage indépendant des éléments focaux des deux côtés
      Variable indicatrice de l'ensemble vide
    18.2 Conflit élevé et tirage conditionnel
      Cent tirages tous en conflit
      Tirage conditionnel avec remise du poids
    18.3 Probabilités de sélection
      Génération par défaut d'ensembles non vides
    Limites
      Taille d'échantillon et graine rapportées avec la conclusion
      Valable seulement pour des éléments focaux énumérables
```

### Rappel des unités précédentes

L'unité 4 fusionne deux rapports par intersection : chaque paire d'éléments focaux est multipliée, les produits sont regroupés par intersection, la partie d'intersection vide est notée $K$, et sous la condition de compatibilité les termes non vides sont divisés par $1-K$ ; le radar donne 0.6 à la pluie et 0.4 à l'ensemble complet, la station au sol donne 0.3 au beau temps et 0.7 à l'ensemble complet, et les quatre produits donnent ensemble vide 0.18, pluie 0.42, beau temps 0.12, ensemble complet 0.28. L'unité 14 utilise une table à quatre cases, l'une donnant A 0.6 et l'ensemble complet 0.4, l'autre donnant B 0.5 et l'ensemble complet 0.5, pour obtenir ensemble vide 0.3, A 0.3, B 0.2, ensemble complet 0.2, et en extraire les facteurs de normalisation respectifs. L'unité 17 transforme l'appariement en accumulation nœud par nœud le long de chaînes d'ancêtres lorsque la famille autorisée forme un arbre, mais exige que les rapports tombent sur les nœuds et que la structure soit fermée ; si la structure ne convient pas ou si les éléments focaux sont trop nombreux, il faut encore échantillonner.

Ces calculs exigent tous de parcourir les éléments focaux des deux côtés par paires : dix mille éléments focaux de chaque côté donnent environ cent millions de paires, sans marge d'omission possible ; $m_{\cap}(S)$ provient de la somme des contributions de chaque paire dont l'intersection vaut $S$, et la masse de conflit $K$ ne provient elle aussi que des paires d'intersection vide, sauter une paire fait perdre un terme. Savoir si un nombre fini de tirages permet d'estimer ces masses dans une précision donnée, quelle valeur donner lorsque les paires compatibles sont si rares qu'en cent tirages on n'en trouve aucune, et comment faire en sorte que les échantillons ne tombent pas dans l'ensemble vide lorsque seules les probabilités de sélection sont connues, n'avait pas encore été défini.

### Limites précédentes

- **Le nombre de paires croît au carré** : quatre stations et 7 nœuds demandent déjà 49 paires ; doubler le nombre d'éléments focaux quadruple le nombre de paires, et dix mille éléments focaux donnent environ cent millions de paires ; l'unité 17 ne transforme l'appariement en accumulation le long de chaînes d'ancêtres que lorsque la famille autorisée forme un arbre, sinon il faut encore procéder par paires.
- **Les groupes d'intersection ne se fusionnent pas** : $m_{\cap}(S)$ est la somme des paires d'intersection $S$, sauter une paire fait perdre un terme.
- **Masse de conflit** : $K$ ne provient que des paires d'intersection vide, il faut encore inspecter toutes les paires pour compter les contributions.
- **Changer de coordonnées a encore un coût exponentiel** : le nombre de paires du produit terme à terme croît comme le carré du nombre d'éléments focaux ; l'unité 2 ne ramène la conjonction non normalisée à un produit terme à terme qu'en passant aux coordonnées de communalité, au prix d'un parcours de $2^n$ termes.
- **Lacune de l'approximation** : l'erreur doit être rapportée avec la taille d'échantillon ; il faut encore donner une valeur lorsque le conflit est si rare qu'aucune paire compatible n'apparaît.

### Apports de cette unité

- **La fréquence est l'estimateur** : chaque paire apparaît selon $m_1(X)m_2(Y)$, et la fréquence d'intersection $S$ estime en espérance $m_{\cap}(S)$.
- **Indicateur de conflit** : intersection vide notée 1, sinon 0 ; avec la table à quatre cases de 18.1, sur 10000 tirages (`seed=42`), 2946 conflits, $\hat K=0.2946$.
- **Écart-type** : la variance de l'indicateur d'un tirage vaut $K(1-K)$ ; avec la table à quatre cases de 18.1 et la valeur exacte $K=0.3$, l'écart-type de la moyenne empirique est estimé à $\sqrt{0.3\times0.7/10000}\approx0.00458$ (en substituant $\hat K=0.2946$ on obtient environ 0.00456) ; il faut quadrupler la taille d'échantillon pour le diviser par deux.
- **Tirage conditionnel** : tirer d'abord $X$ selon $m_1$, puis tirer le côté droit selon $m_2(Y)/\operatorname{Pl}_2(X)$ (ignorer si $\operatorname{Pl}_2(X)=0$), cumuler $\operatorname{Pl}_2(X)$ sur l'intersection, puis diviser par le poids total.
- **Probabilités de sélection** : quand les deux probabilités de sélection tombent à 0.01, le tirage indépendant donne l'ensemble vide avec probabilité $0.99^2=0.9801$ ; le tirage conditionnel donne un ensemble non vide à chaque fois (18.3).

!!! important "Conclusion clé"
    En tirant des éléments focaux indépendamment selon leur masse, l'espérance de la fréquence d'intersection vaut $m_{\cap}(S)$ ; lorsqu'on rapporte l'estimation $\hat K$, il faut rapporter en même temps la taille d'échantillon et la graine aléatoire, par exemple 10000 tirages avec `seed=42` donnent $\hat K=0.2946$.

### Limites et coûts

- **Erreur aléatoire** : changer la graine modifie 0.2946 ; la taille d'échantillon et la graine doivent être rapportées avec la conclusion, et la vérification se fait avec une tolérance.
- **Événements rares** : à taille d'échantillon égale, les événements rares sont peu nombreux et l'erreur relative est amplifiée ; quand $K$ est proche de 1, l'événement rare devient l'intersection non vide, ce qu'explique en 18.2 un exemple à cent tirages.
- **Dépendance gauche-droite et conflit élevé** : avec un tirage indépendant ordinaire dans le sens d'origine, la probabilité que les cent tirages soient tous vides vaut environ 0.9048 ; la normalisation directe lèverait alors une `ValueError` faute d'intersection non vide ; avec un tirage conditionnel, on obtient à chaque fois un AB compatible avec A, le poids cumulé valant 0.1. En échangeant gauche et droite puis en faisant un tirage conditionnel, la probabilité de tirer d'abord B vaut 0.999, la probabilité que le côté droit soit compatible avec B est alors nulle, la probabilité que les cent tirages soient tous ignorés vaut également environ 0.9048, le poids cumulé est nul et lève aussi une `ValueError` ; la masse compatible non normalisée exacte reste 0.001.
- **Coût du balayage** : le tirage indépendant ordinaire ne demande qu'un tirage de chaque côté selon la distribution ; le tirage préférentiel conditionnel doit filtrer les éléments focaux droits pour chaque élément focal gauche distinct, et pour de grands éléments focaux il faut organiser à l'avance les ensembles compatibles ou adopter une autre stratégie.
- **Éléments focaux énumérables** : dix mille éléments focaux peuvent être numérotés un à un ; un élément focal d'intervalle n'a pas de numérotation finie (voir la fin de 18.3, unité 19).

!!! warning "Piège fréquent"
    Ne pas rapporter la graine et la taille d'échantillon rend des lectures comme 0.2946 impossibles à refaire ; quand $K$ est proche de 1, cent tirages peuvent ne trouver aucune intersection compatible.

## 18.1　Estimer le conflit à partir des fréquences d'intersection {#_1}

Cent millions de paires ne pouvant être parcourues une à une, on les remplace ici par un nombre fini de tirages indépendants ; on suppose les deux preuves mutuellement indépendantes et chaque tirage indépendant, chaque tirage choisissant un élément focal de chaque côté selon sa masse, et on vérifie cette méthode de tirage avec la table à quatre cases de l'[unité 14](decomposition.md). Le vecteur enregistre dans l'ordre les masses de l'ensemble vide, de A, de B et de AB. Seul le cas où le côté gauche tire A et le côté droit tire B crée un conflit, avec probabilité $0.6\times0.5=0.3$. L'intersection de A et de l'ensemble complet donne A, avec probabilité 0.3 également. Quand le côté gauche tire l'ensemble complet, l'intersection est décidée par le côté droit, B et AB obtiennent chacun $0.4\times0.5=0.2$.

```pycon
>>> from dstz import Element, Evidence, mass_vector
>>> from dstz.evpiece import conjunctive_rule, monte_carlo_conjunctive
>>> empty, a, b, both = [Element(set(s)) for s in ('', 'A', 'B', 'AB')]
>>> left = Evidence({a: 0.6, both: 0.4})
>>> right = Evidence({b: 0.5, both: 0.5})
>>> exact = conjunctive_rule(left, right)
>>> estimate = monte_carlo_conjunctive(left, right, 10000, seed=42)
>>> for source in (exact, estimate):
...     print(mass_vector(source, 'AB').round(4).tolist())
[0.3, 0.3, 0.2, 0.2]
[0.2946, 0.3011, 0.1995, 0.2048]

```

Chaque intersection vide est notée 1, sinon 0. Sur 10000 tirages indépendants, 2946 sont en conflit, la moyenne empirique vaut $\hat K=0.2946$. La variance de l'indicateur d'un tirage vaut $K(1-K)$, donc l'écart-type de la moyenne empirique vaut $\sqrt{K(1-K)/10000}\approx0.00458$. Cette estimation est inférieure de 0.0054 à la valeur exacte, soit environ 1.18 écart-type. Pour diviser l'écart-type par deux, il faut quadrupler la taille d'échantillon. Ce code utilise `seed=42`, une graine fixée permet de reproduire cette estimation. Pour tout ensemble $S$, l'estimation de $m_{\cap}(S)$ est également une estimation de fréquence sans biais, de variance $m_{\cap}(S)(1-m_{\cap}(S))/N$, on peut rapporter l'erreur par approximation normale ou en déduire la taille d'échantillon ; les variances des deux types d'estimation prennent la forme $p(1-p)/N$, seul le paramètre de probabilité diffère.

## 18.2　Cent tirages tous en conflit permettent-ils de conclure au conflit total {#_2}

Pour le tirage indépendant ordinaire, la normalisation a pour dénominateur le nombre d'échantillons d'intersection non vide ; pour le tirage conditionnel, le dénominateur devient le poids cumulé, et dès qu'aucun n'est tiré, la fréquence conditionnelle ou la normalisation ne peut se calculer. Calculons d'abord à quel point ce cas est fréquent. Le côté gauche ne soutient que A, le côté droit donne 0.999 à B et 0.001 à l'ensemble complet. L'intersection n'est non vide que si le côté droit tire l'ensemble complet. Ainsi, même s'il existe des paires d'éléments focaux compatibles, la probabilité que 100 tirages indépendants donnent tous une intersection vide reste $0.999^{100}\approx0.9048$.

[![Avec une probabilité de conflit de 0.999 par tirage, les 100 tirages sont tous en conflit avec probabilité 0.9048.](../../assets/rare-events.png){ .lesson-figure }](../../assets/rare-events.png)

```pycon
>>> certain = Evidence({a: 1.0})
>>> rare = Evidence({b: 0.999, both: 0.001})
>>> round(0.999 ** 100, 4), conjunctive_rule(certain, rare)[a]
(0.9048, 0.001)
>>> sampled = monte_carlo_conjunctive(certain, rare, 100, seed=4)
>>> sampled[empty]
1.0

```

La normalisation exige pour condition une intersection non vide. Le nombre de tirages non vides de cet échantillon est nul, la fréquence conditionnelle ne peut se calculer. On peut d'abord tirer l'élément focal gauche $X$ selon $m_1$, puis tirer $Y$ parmi les éléments focaux du côté droit qui intersectent $X$. La masse totale des candidats vaut $\operatorname{Pl}_2(X)$, la probabilité de tirage de chaque candidat devient donc $m_2(Y)/\operatorname{Pl}_2(X)$.

Pour restaurer le poids relatif d'origine de chaque paire, on cumule $\operatorname{Pl}_2(X)$ sur l'intersection à chaque tirage, puis on divise par le poids cumulé total. Si $\operatorname{Pl}_2(X)=0$, on ignore ce tirage. De façon générale, $X$ étant donné, on tire $Y$ selon $m_2(Y)/\operatorname{Pl}_2(X)$ et on prend $\operatorname{Pl}_2(X)\mathbf 1\{X\cap Y=C\}$ comme contribution à $C$ non vide ; en prenant l'espérance sur le $X$ de ce tirage et sur le $Y$ tiré conditionnellement, on obtient $m_\cap(C)$ ; dans un seul tirage, la somme des poids des contributions des intersections non vides vaut $\operatorname{Pl}_2(X)$ et a pour espérance $1-K$, le poids cumulé sur $N$ tirages a pour espérance $N(1-K)$, et la normalisation se fait selon le poids cumulé réel. Le $H(C)/N$ non normalisé est sans biais ; le rapport normalisé $\hat m(C)=H(C)/\sum_D H(D)$ est une estimation de proportion, biaisée à échantillon fini, mais qui converge quand $N$ croît. `importance_sampling=True` exige de mettre aussi `normalize=True`, sinon l'interface lève une `ValueError`. Dans cet exemple, $X$ vaut constamment A, le côté droit n'a que l'ensemble complet comme choix. Les 100 tirages cumulent $100\times0.001=0.1$ pour A, soit tout le poids cumulé, après normalisation A vaut 1.0.

```pycon
>>> conditional = monte_carlo_conjunctive(certain, rare, 100, seed=4,
...                                        normalize=True, importance_sampling=True)
>>> conditional[a]
1.0

```

**Pourquoi multiplier à nouveau par la masse compatible ?** Supposons que le côté gauche attribue 0.5 à chacun des points A et B, et le côté droit 0.9 et 0.1 respectivement. Une fois le point gauche donné, le côté droit ne peut tirer que le même point. Si l'on ne comptait que les occurrences, les fréquences de A et de B tendraient toutes deux vers 0.5. En multipliant à nouveau par la masse compatible, les contributions espérées de chaque tirage valent respectivement $0.5\times0.9=0.45$ et $0.5\times0.1=0.05$. Après normalisation on obtient 0.9 et 0.1, conformes au calcul exact : la conjonction non normalisée exacte vaut A 0.45, B 0.05, $K=0.5$, et c'est après normalisation qu'on obtient 0.9 et 0.1.

**Revenons à l'exemple à conflit élevé : que se passe-t-il si l'on échange gauche et droite ?** La probabilité de tirer d'abord B vaut 0.999, or l'autre côté n'a que A, la probabilité de compatibilité est nulle. La probabilité que les 100 tirages soient tous ignorés reste d'environ 0.9048. Le poids cumulé est alors nul, la normalisation n'est pas définie et la fonction lève une `ValueError`. La masse compatible non normalisée exacte de cet exemple reste 0.001. La conjonction exacte est commutative, mais l'efficacité du tirage conditionnel dépend du côté tiré en premier. On peut consulter dans le [code source du tirage conditionnel](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive) la fonction `_conditional_hits` appelée par `monte_carlo_conjunctive` pour repérer l'endroit où les éléments focaux gauches incompatibles sont ignorés.

## 18.3　Quand seules les probabilités de sélection de chaque hypothèse sont connues {#_3}

L'ensemble vide peut aussi consommer des échantillons d'une autre manière : lorsque les probabilités de sélection sont toutes petites, les tirages indépendants donnent le plus souvent l'ensemble vide. En mode de normalisation par défaut, pour estimer la masse des points à partir des probabilités de sélection, il faut conditionner l'échantillon aux ensembles non vides ; sinon les tirages indépendants tombent le plus souvent dans l'ensemble vide (`normalize=False` permet aussi de conserver l'ensemble vide pour estimer la masse non normalisée). La [construction bayésienne généralisée](possibility.md) suppose que A et B sont sélectionnés indépendamment dans un même ensemble aléatoire avec des probabilités 0.6 et 0.3. La probabilité qu'au moins un soit sélectionné vaut $1-0.4\times0.7=0.72$. La probabilité que A seul soit sélectionné vaut $0.6\times0.7=0.42$ ; en conditionnant à un ensemble non vide, la masse du point A vaut $0.42/0.72\approx0.5833$.

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> chances = {'A': 0.6, 'B': 0.3}
>>> truth = generalized_bayes(chances)[a]
>>> sampled_a = monte_carlo_bayes(chances, 10000, seed=42)[a]
>>> round(truth, 4), abs(sampled_a - truth) < 0.02
(0.5833, True)

```

`monte_carlo_bayes` génère directement par défaut des ensembles non vides. Dans cet exemple, A est d'abord sélectionné avec probabilité $0.6/0.72$. Si A est sélectionné, B l'est encore avec probabilité 0.3. Si A n'est pas sélectionné, B doit l'être. C'est le cas à deux hypothèses ; pour plusieurs hypothèses, on calcule par récurrence inverse $q_i=p_i+(1-p_i)q_{i+1}$ la probabilité de tirage conditionnelle de chaque terme, en utilisant $p_i/q_i$ avant la première occurrence. Lorsque les deux probabilités de sélection tombent à 0.01, le tirage indépendant donne l'ensemble vide avec probabilité $0.99^2=0.9801$, tandis que le tirage conditionnel direct donne encore un ensemble non vide à chaque fois. [Théorème bayésien généralisé de Smets](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [utilisation de l'échantillonnage](../functions/evpiece/sampling.md)

Le prix à payer est l'erreur aléatoire : il faut quadrupler la taille d'échantillon pour diviser l'écart-type par deux, et la graine comme la taille d'échantillon doivent être écrites dans la conclusion. Le problème du nombre d'éléments focaux reste posé : dix mille éléments focaux peuvent être numérotés un à un et tirés selon leur masse, mais un élément focal d'intervalle n'a pas de numérotation finie, et la distribution d'échantillonnage elle-même doit d'abord être définie. L'unité suivante traite des preuves continues et des chevauchements d'intervalles.

## 18.4　Ressources associées {#resources}

[BFTA 2025, leçon 10 · Calcul approché des fonctions de croyance](https://www.bfasociety.org/BFTA2025/index.html#programme) fournit un cours public. À budget de tirages fixé, notez combien d'échantillons valides subsistent lorsque le conflit augmente.

## 18.5　Références {#references}

1. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
2. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.

[Unité suivante　Preuves continues et chevauchement d'intervalles](continuous.md) · [Parcours d'apprentissage](index.md)
