# 15　Inférer les paramètres à partir d'échantillons

!!! abstract "Points clés du chapitre"
    - **Question** : Lorsque les paramètres sont inconnus et qu'une seule observation est disponible, comment exprimer un degré de support sans introduire de prior distinct ?
    - **Piste** : Sous quels tirages aléatoires une machine produit-elle l'observation vue ? Quelles machines sont compatibles avec cette même observation ? Sans prior, comment répartir les poids entre ces possibilités compatibles ?
    - **Démarche** : Représentez le mécanisme comme une application d'une variable aléatoire latente $U$ vers les observations, ne gardez que les $U$ compatibles avec l'observation, normalisez-les à poids égal, puis regroupez sur des ensembles de paramètres.
    - **Limites** : L'équiprobabilité reste une entrée de modélisation ; la sortie est une masse sur des ensembles de paramètres, à lire comme un intervalle pour un paramètre isolé ; une couche sépare encore la lecture de l'état.

**Structure du chapitre**

```mermaid
mindmap
  root((Inférer les paramètres à partir d'échantillons))
    15.1 Ensembles de paramètres compatibles
      Filtrer ligne par ligne les lignes compatibles
      Écart entre Bel et Pl
    15.2 Changer le mécanisme de génération
      Tirages exclusifs et tirages indépendants
      Trois groupes de masses différents
    15.3 Ajouter un prior
      Le prior fixe le posterior
    Limites et coûts
      L'uniformité est une hypothèse
      Le mécanisme est aussi une entrée
      La lecture est idéalisée
```

### Rappel des chapitres précédents

L'unité 1 additionne les masses des éléments focaux entièrement contenus dans un événement pour obtenir la borne inférieure $\operatorname{Bel}(A)$, et celles des éléments focaux qui coupent l'événement pour obtenir la borne supérieure $\operatorname{Pl}(A)$ ; l'enregistrement de pluie se lit donc 0,42 et 0,82. L'unité 4 fusionne deux tables de masses par intersection, où $K$ est la masse dont l'intersection est vide et les termes non vides sont divisés par $1-K$ ; l'unité 7 construit une table à partir des seules probabilités conditionnelles d'observation $p_x$ par le produit $m(B)=\prod_{x\in B}p_x\prod_{x\notin B}(1-p_x)$, et les entrées 1, 0,6 et 0,2 donnent une vraisemblance de 0,68 pour $\{b,c\}$. L'unité 10 calcule le support $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$ à partir des positions prototypes $v_i$, du support maximal $\alpha_i$ et de l'intensité de décroissance $\gamma_i$ selon la distance, en laissant l'écart à l'ensemble complet ; l'unité 14 résout la table combinée pour obtenir le poids que chaque facteur de support simple laisse à l'ensemble complet, ce qui ne donne qu'une valeur ponctuelle.

Toutes ces étapes partent d'une table de masses déjà déterminée : la table est écrite d'avance ou calculée à partir d'un mécanisme, d'une règle ou de paramètres donnés, et l'échantillon ne détermine que les nombres de la table. Lorsqu'il ne reste que la vraisemblance, celle-ci donne la probabilité d'observer les données sous chaque paramètre candidat, mais elle ne dit pas quels paramètres peuvent produire cette observation lors du même tirage, et ne fournit aucune règle pour répartir les poids sur des ensembles de paramètres après l'observation ; le modèle produit de l'unité 7 n'est qu'une convention de génération parmi d'autres. Ce chapitre répond à la question : sans introduire de prior distinct, comment construire une masse sur des ensembles de paramètres à partir d'une observation et en lire les bornes inférieure et supérieure.

### Limites antérieures

- **Traitement limité à l'intérieur de la table** : Les opérations des unités 1 à 14 partent toutes d'une table de masses déterminée ; la table est calculée à partir de rapports, de règles, d'échantillons ou de paramètres donnés (unité 7 à partir de vraisemblances et de comptages, unité 10 à partir de distances). Le caractère inconnu des paramètres est le problème nouveau de ce chapitre.
- **Paramètres inconnus** : Pour l'inférence sur les paramètres, on ignore même si la machine allumée aujourd'hui est l'ancienne ou la nouvelle ; l'ancienne envoie un colis vers A avec une probabilité de 0,25, la nouvelle de 0,75, une seule machine tourne aujourd'hui, et l'observation est que le premier colis est allé vers A.
- **Le prior détermine la réponse** : Avec un prior de 0,8 pour l'ancienne et de 0,2 pour la nouvelle, le posterior de la nouvelle machine vaut $3/7$ ; avec un prior égal pour les deux, la même observation donne $3/4$. L'information supplémentaire ne se trouve pas dans l'observation.
- **Application manquante** : La seule vraisemblance ne détermine pas une table de masses unique ; la section 15.2 fait passer la même vraisemblance par trois mécanismes de génération et obtient trois groupes de masses distincts, le choix du mécanisme n'étant pas contenu dans la vraisemblance.

### Idée directrice de cette unité

- **Consignez le mécanisme** : Supposez que la variable aléatoire latente $U$ prenne quatre valeurs équiprobables, le mécanisme spécifiant vers quel site chaque machine envoie le colis sous chaque $U$. Après l'observation A, listez pour chaque $U$ l'ensemble des paramètres qui peuvent produire A sous ce $U$ ; l'ensemble de chaque ligne est l'ensemble compatible de ce $U$, et les lignes non vides sont regroupées par poids en masses.
- **Répartir la masse par ensemble compatible** : Lorsque $U=4$, les deux machines envoient vers B ; cette ligne est exclue. Les trois autres tirages étaient équiprobables au départ ; conditionnellement à un ensemble compatible non vide, chaque tirage a pour poids $(1/4)/(3/4)=1/3$.
- **Deux entrées** : L'équiprobabilité propre au mécanisme, et le filtrage fourni par l'observation. Le filtrage supprime seulement les lignes incompatibles ; les poids restants sont renormalisés par l'équiprobabilité.
- **Lecture** : 2 et 3 n'autorisent que la nouvelle machine, donc $\operatorname{Bel}(\{新\})=2/3$ ; les trois tirages autorisent la nouvelle machine, donc $\operatorname{Pl}(\{新\})=1$. Leur écart est la masse des paramètres encore indéterminés, ici égale à $m(\{旧,新\})=1/3$.
- **Changer le mécanisme** : Le modèle à $U$ partagé de 15.1, le modèle exclusif de 15.2 et le modèle à tirages indépendants conservent tous les vraisemblances par machine 0,25 et 0,75, mais donnent trois groupes de masses différents ; dans le modèle indépendant, sur 16 paires équiprobables, les 3 paires où les deux machines envoient vers B sont exclues, et les masses des trois ensembles non vides $\{旧\}$, $\{新\}$, $\{旧,新\}$ valent respectivement $1/13$, $9/13$ et $3/13$.

!!! important "Conclusion clé"
    Ne conservez que les tirages latents compatibles avec l'observation, normalisez-les à poids égal, puis regroupez sur des ensembles de paramètres : $\operatorname{Bel}(\{新\})=2/3$, $\operatorname{Pl}(\{新\})=1$ ; changer de mécanisme donne trois groupes de masses différents pour une même vraisemblance.

### Limites et coûts

- **L'uniformité est une hypothèse** : Que $U$ prenne quatre valeurs équiprobables est une entrée extérieure à l'observation, comme un prior ; modifier les poids relatifs entre les lignes compatibles restantes laisse les ensembles compatibles inchangés, par exemple $\operatorname{Bel}(\{新\})$ et $\operatorname{Pl}(\{旧\})$ changent, tandis que $\operatorname{Bel}(\{旧\})=0$ et $\operatorname{Pl}(\{新\})=1$ ne changent pas.
- **Le mécanisme est aussi une entrée** : Les trois mécanismes de 15.1–15.2 prennent tous des atomes équiprobables et ne diffèrent que par la structure conjointe, ce qui donne aussi trois groupes de masses ; ce qui est omis est l'étape du prior, pas celle du mécanisme.
- **À l'intérieur et à l'extérieur de l'intervalle** : Avec le prior ajouté en 15.3, le posterior $3/7$ de la nouvelle machine tombe hors de $[\operatorname{Bel}(\{新\}),\operatorname{Pl}(\{新\})]=[2/3,1]$ de 15.1, tandis que $3/4$ avec prior égal tombe dans cet intervalle ; la multiplication du prior par l'observation ne sert que de comparaison, la construction de ce chapitre ne contient elle-même aucun prior.
- **Lecture idéalisée** : Ce chapitre suppose que la lecture est la destination réelle ; en pratique, la lecture passe par un instrument, l'écran peut se figer ou ne répéter que la valeur précédente, ce qui fait l'entrée de l'unité 16.

!!! warning "Pièges fréquents"
    La même vraisemblance donne trois groupes de masses sous les trois mécanismes de 15.1–15.2 ; si le mécanisme ne peut être spécifié, il n'y a pas de réponse unique. Les atomes équiprobables sont eux aussi une entrée qui n'a pas été omise.
## 15.1　Inférer les machines compatibles à partir d'une observation {#_1}

Pour répondre, remplaçons « combien de support » par une forme vérifiable ligne par ligne : quelles valeurs de paramètre peuvent produire l'observation déjà vue lors du même tirage ? Utilisez un même nombre aléatoire uniforme $U\in\{1,2,3,4\}$ pour décrire les sorties possibles des deux machines. L'ancienne machine n'envoie vers A que si $U=1$, la nouvelle y envoie pour $U=1,2,3$. Après avoir observé A, listez pour chaque valeur de $U$ quelles machines peuvent produire cette observation.

| Tirage | Ancienne machine | Nouvelle machine | Paramètres compatibles avec l'observation |
| --- | --- | --- | --- |
| 1 | A | A | ancienne, nouvelle |
| 2, 3 | B | A | nouvelle |
| 4 | B | B | ensemble vide |

[![Le tirage 1 autorise les deux machines, les tirages 2 et 3 seulement la nouvelle machine, et le tirage 4 est incompatible avec A.](../../assets/machines.png){ .lesson-figure }](../../assets/machines.png)

Lorsque $U=4$, les deux machines envoient vers B ; cette ligne est donc exclue. Les trois autres tirages étaient équiprobables au départ ; conditionnellement à un ensemble compatible non vide, chaque tirage a pour poids $(1/4)/(3/4)=1/3$. Comme 2 et 3 n'autorisent que la nouvelle machine, $\operatorname{Bel}(\{新\})=2/3$. Les trois tirages autorisent la nouvelle machine, donc $\operatorname{Pl}(\{新\})=1$. Les [chapitres 2](https://doi.org/10.1007/978-3-540-44792-4_2), [10](https://doi.org/10.1007/978-3-540-44792-4_10) et [30](https://doi.org/10.1007/978-3-540-44792-4_30) du recueil sélectionné traitent de l'inférence de paramètres à partir d'échantillons.

```pycon
>>> from collections import Counter
>>> from dstz import Element, Evidence, bel, pl, ds_rule
>>> hits = {'旧': {1}, '新': {1, 2, 3}}
>>> worlds = [Element({k for k in hits if u in hits[k]}) for u in range(1, 5)]
>>> counts = Counter(w for w in worlds if w.value)
>>> model = Evidence({w: n / sum(counts.values()) for w, n in counts.items()})
>>> new = Element({'新'})
>>> round(bel(new, model), 4), pl(new, model)
(0.6667, 1.0)

```

## 15.2　Une même vraisemblance, un autre mécanisme de génération {#coupling}

Les valeurs de Bel et Pl ci-dessus découlent toutes deux de la convention selon laquelle un seul tirage gouverne les deux machines ; partager $U$ est seulement un couplage qui place les deux vraisemblances par machine sous le même tirage. Comme une seule machine tourne aujourd'hui, cette structure conjointe n'a pas de sens observationnel en elle-même, et la modifier change les masses. Si l'ancienne machine n'envoie vers A que lorsqu'on tire 4, alors après l'observation A chaque tirage ne correspond plus qu'à une seule machine. Considérons maintenant un modèle où les deux machines utilisent des tirages indépendants. Sur 16 paires équiprobables, celles où seule l'ancienne machine envoie vers A sont au nombre de $1\times1=1$ (l'unique valeur où l'ancienne envoie vers A × l'unique valeur où la nouvelle n'y envoie pas) ; celles où seule la nouvelle machine envoie vers A sont au nombre de $3\times3=9$ (les 3 valeurs où l'ancienne n'y envoie pas × les 3 valeurs où la nouvelle y envoie) ; et celles où les deux envoient vers A sont au nombre de $1\times3=3$. Après exclusion des 3 paires où les deux envoient vers B, les masses des trois ensembles non vides valent respectivement $1/13$, $9/13$ et $3/13$. `generalized_bayes` utilise ce modèle de sélection indépendante.

```pycon
>>> from dstz.evpiece import generalized_bayes
>>> old, both = Element({'旧'}), Element({'旧', '新'})
>>> exclusive = Evidence({old: 0.25, new: 0.75})
>>> independent = generalized_bayes({'旧': 0.25, '新': 0.75})
>>> for source in (model, exclusive, independent):
...     print([round(source.get(k, 0.0), 4) for k in (old, new, both)])
[0.0, 0.6667, 0.3333]
[0.25, 0.75, 0.0]
[0.0769, 0.6923, 0.2308]

```

Dans les trois modèles, les probabilités que l'ancienne et la nouvelle machine envoient vers A restent 0,25 et 0,75. En revanche, la probabilité que les deux machines satisfassent l'observation varie avec la loi conjointe des sorties latentes : elle vaut $1/4$ quand $U$ est partagé (événements emboîtés), 0 quand les machines sont exclusives et $3/16$ quand elles sont indépendantes. Le troisième nombre de chaque ligne ci-dessus est la probabilité que les deux machines satisfassent l'observation divisée par la probabilité qu'au moins une la satisfasse. [Théorème bayésien généralisé](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 15.3　Ajouter un prior et examiner un second colis {#_2}

Le raisonnement ci-dessus évite délibérément le prior ; il ne peut donc exprimer que la plage permise par l'observation elle-même. Pour le comparer à un posterior, ajoutons d'abord le prior. Le journal de démarrage donne des priors de 0,8 pour l'ancienne machine et de 0,2 pour la nouvelle. Tous les éléments focaux du prior sont des singletons ; l'intersection d'un tel singleton avec un élément focal de l'observation ne le conserve que si cet élément focal contient la machine, de sorte qu'avant normalisation la masse de chaque singleton vaut sa probabilité a priori multipliée par son Pl. Dans le modèle à $U$ partagé de 15.1, les Pl de l'ancienne et de la nouvelle machine valent respectivement $1/3$ et 1, soit exactement leurs vraisemblances divisées par la probabilité commune de compatibilité $3/4$. Ce facteur commun s'annule à la normalisation, et la probabilité a posteriori de la nouvelle machine vaut

$$
\frac{0.2\times0.75}{0.8\times0.25+0.2\times0.75}=\frac{3}{7}.
$$

Si le prior attribue la moitié à chaque machine, en remplaçant les vraisemblances de la formule par les Pl (le facteur commun s'annule), la même expression donne $0.5\times1/(0.5\times1+0.5\times1/3)=3/4$.

Si les deux colis sont traités par la même machine et que, une fois la machine fixée, les deux tirages sont indépendants, le fait que le second colis aille encore vers A fait passer la cote a posteriori de la nouvelle machine contre l'ancienne de $3:4$ à $9:4$. La probabilité a posteriori de la nouvelle machine monte alors à $9/13$.

```pycon
>>> prior = Evidence({old: 0.8, new: 0.2})
>>> once = ds_rule(prior, model)
>>> twice = ds_rule(once, model)
>>> round(once[new], 4), round(twice[new], 4)
(0.4286, 0.6923)

```

**Exercice.** Si le second colis est allé vers B, quels tirages du premier tableau sont compatibles avec cette observation ? Les tirages 2 et 3 n'autorisent que l'ancienne machine et le tirage 4 autorise les deux, de sorte que la deuxième preuve donne $2/3$ à l'ancienne machine et $1/3$ à l'ensemble complet. Les deux machines produisent A puis B avec la même probabilité $3/16$, aussi le posterior doit-il revenir au prior.

```pycon
>>> observed_b = Evidence({old: 2 / 3, both: 1 / 3})
>>> round(ds_rule(once, observed_b)[new], 4)
0.2

```

Si la question devient « où ira le prochain colis ? », les réponses candidates deviennent des sites. Comparez la [prédiction par comptage](possibility.md) et l'[implémentation des échantillons vers les masses](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes), en vérifiant de quelle sorte d'objet sont constituées les clés de la sortie.

Reste sans réponse le côté de l'observation : ici, la lecture est supposée donner la destination réelle, mais en pratique elle passe par un instrument, l'écran peut se figer ou ne répéter que la valeur précédente, et une couche de plus sépare la lecture de l'état, ce qui introduit le chapitre suivant.

## 15.4　Ressources associées {#resources}

[Cours BFTA 2025 n° 5 · Inférence statistique et fonctions de croyance](https://www.bfasociety.org/BFTA2025/index.html#programme) met à disposition des notes de cours publiques. À partir de l'exemple des deux machines de ce chapitre, écrivez l'ensemble des paramètres encore possibles après l'observation.

## 15.5　Références {#references}

1. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
2. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
3. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.
4. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.

[Unité suivante　Modèles d'indices, logique épistémique et audit](hints.md) · [Parcours d'apprentissage](index.md)
