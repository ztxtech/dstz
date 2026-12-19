# 16　Modèles d'indices, logique épistémique et audit

!!! abstract "Points clés du chapitre"
    - **Question** : La correspondance entre une lecture et l'ensemble de réponses dépend de l'état de l'appareil ; comment enregistrer comme masse cette correspondance conditionnelle ?
    - **Pistes** : Sous une certaine hypothèse sur l'appareil, à quel ensemble de réponses correspond une lecture ? Savoir qu'on est dans le secteur Nord permet-il de savoir la station précise ? Quand un justificatif de même origine est traité comme deux preuves indépendantes, le risque d'audit est-il surestimé ou sous-estimé ?
    - **Méthode** : Enregistrer des triplets (hypothèse, probabilité, ensemble de réponses compatibles) et additionner les probabilités par même ensemble de réponses ; écrire la logique épistémique sous la forme $\operatorname{Bel}(E)=P(K(E))$.
    - **Limites** : Probabilités d'état et relations de compatibilité doivent toutes deux être enregistrées séparément ; la déduplication des sources se fait par nom, un changement de nom d'une même origine n'est pas détecté.

**Structure du chapitre**

```mermaid
mindmap
  root((Modèles d'indices et audit))
    16.1 Modèle d'indices
      Hypothèse avec relation de compatibilité
      Somme par ensemble de réponses
    16.2 Logique épistémique
      Savoir A ou B
      Savoir lequel
    16.3 Risque d'audit
      Multiplier les justificatifs indépendants
      La copie ne compte qu'une fois
    Limites et coûts
      L'enregistrement est une hypothèse supplémentaire
      Déduplication seulement à nom identique
```

### Retour sur les chapitres précédents

L'unité 1 dirigeait chaque enregistrement vers un ensemble candidat par l'application multivoque $\Gamma$ et additionnait les probabilités des enregistrements dirigés vers un même ensemble pour obtenir la masse $m(B)=P\{s:\Gamma(s)=B\}$ ; additionner la masse entièrement contenue dans un événement donne la borne inférieure, additionner la masse qui coupe l'événement donne la borne supérieure ; l'enregistrement de pluie se lit ainsi 0.42 et 0.82. L'unité 4 multipliait deux à deux les deux rapports et les regroupait par intersection, puis divisait les termes non vides par $1-K$. L'unité 15 écrivait les observations de deux machines comme quatre valeurs équiprobables d'un même nombre aléatoire latent $U\in\{1,2,3,4\}$ ; après observation de A, elle ne garde que les 1, 2, 3 compatibles et les normalise à poids égal, donnant $\operatorname{Bel}(\{nouveau\})=2/3$ et $\operatorname{Pl}(\{nouveau\})=1$.

Tous ces calculs prenaient la lecture directement pour une étiquette : quel que soit l'ensemble lu, la masse y est inscrite, et la correspondance entre lecture et ensemble de réponses est donnée à l'avance. L'unité 15 supposait que la lecture donne directement la vraie destination ; lorsqu'une lecture passe par un appareil, une même lecture peut correspondre à différents ensembles de réponses selon que l'appareil fonctionne ou est bloqué, et la probabilité de la partie bloquée n'a aucune place dans le tableau. Les Bel et Pl précédents ne faisaient que cumuler des masses sans demander de combien de justificatifs vient la masse. Ce chapitre enregistre d'abord états d'appareil et relations de compatibilité dans un modèle d'indices, puis traite la répétition des sources dans l'audit.

### Limites antérieures

- **Lecture prise pour une preuve** : de l'unité 1 à l'unité 15, la masse est inscrite sur l'ensemble que désigne l'étiquette (application multivoque de l'unité 1, intersection par paires de l'unité 4), et la correspondance entre lecture et état est considérée comme connue.
- **Le 0.2 n'a pas de place** : lorsqu'on lit « secteur Nord », les probabilités des états normal et bloqué valent 0.8 et 0.2 ; en inscrivant directement la lecture comme masse 1 sur $\{A,B\}$, $\operatorname{Bel}(\text{secteur Nord})$ passe de 0.8 à 1, et le 0.2 du blocage n'a pas de place séparée.
- **Deux sortes de savoir confondues** : quand 0.8 est inscrit sur $\{A,B\}$, $\operatorname{Bel}(\{A,B\})=0.8$ alors que $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$ ; si l'on subdivise 0.8 en 0.4 pour A et 0.4 pour B, alors $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0.4$ et $\operatorname{Bel}(\{A,B\})$ reste 0.8. Regarder seulement $\operatorname{Bel}(\{A,B\})$ ne distingue pas ces deux enregistrements ; il faut $K(E)$ pour séparer « pouvoir déterminer que c'est dans $\{A,B\}$ » et « pouvoir déterminer lequel des deux ».
- **Origine non questionnée** : $\operatorname{Bel}$ et $\operatorname{Pl}$ ne font qu'additionner des masses ; si deux justificatifs ont la même origine, multiplier deux fois le même 0.2 ferait passer le risque de 0.2 à 0.04, sans justification.

### Points clés de cette unité

- **Enregistrement** : le modèle d'indices (16.1) écrit une preuve sous forme d'un ensemble d'hypothèses avec probabilités, chaque hypothèse étant associée à une relation de compatibilité $\Gamma$ qui la dirige vers l'ensemble de réponses autorisées.
- **La masse vient d'une somme** : la masse n'est plus la quantité brute enregistrée, mais la somme des probabilités des hypothèses correspondant à un même ensemble de réponses ; 0.8 normal correspond à $\{A,B\}$, 0.2 bloqué à $\{A,B,C\}$ ; la lecture décide d'abord quels états sont enregistrés, puis la masse est regroupée par ensemble de réponses compatibles, sans plus prendre directement pour élément focal l'ensemble correspondant à la lecture.
- **Lecture** : $K(E)=\{s:\Gamma(s)\subseteq E\}$ est l'ensemble des hypothèses qui déterminent $E$, donc $\operatorname{Bel}(E)=P(K(E))$ ; $\Gamma(\text{normal})=\{A,B\}$ est contenu dans le secteur Nord, d'où $\operatorname{Bel}(\text{secteur Nord})=0.8$, et n'est contenu ni dans $\{A\}$ ni dans $\{B\}$, d'où $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$.
- **Subdivision à l'enregistrement** : 16.2 attribue tout le 0.8 du secteur Nord à A ; `bel(a)` passe de 0 à 0.8, et cet accroissement vient entièrement de l'hypothèse supplémentaire introduite à l'enregistrement.
- **Audit** : on ne regarde que l'origine de la masse, sans passer par $\Gamma$ ; deux justificatifs indépendants laissent chacun 0.2 à l'univers, la partie encore compatible après intersection vaut $0.2\times0.2=0.04$ ; la copie coïncide en origine et ne compte qu'une fois, l'indicateur reste 0.2 (16.3).

!!! important "Formule centrale"
    $$\operatorname{Bel}(E)=P(K(E)),\qquad K(E)=\{s:\Gamma(s)\subseteq E\}$$

### Limites et coûts

- **Charge d'enregistrement** : pour obtenir 0.8, il faut connaître la proportion de chaque état et préciser quelles réponses chaque état autorise ; la probabilité d'état seule ne suffit pas (16.1).
- **Chaque ligne est une hypothèse** : si l'on remplace par une subdivision forcée du 0.8 du secteur Nord vers une station unique, $\operatorname{Bel}(\text{secteur Nord})$ vaut 0.8 dans les deux enregistrements, mais $\operatorname{Bel}(A)$ passe de 0 à 0.8 (16.2).
- **Sources** : la déduplication de 16.3 se fait par nom de source ; deux noms identiques sont considérés comme une même source ; un justificatif de nom différent mais de même origine réelle, par exemple un inventaire recopiant un bon de réception, exige encore une traçabilité manuelle.
- **Échelle** : quand les appareils augmentent un par un, états et ensembles de réponses se combinent, et les éléments focaux croissent rapidement avec le nombre de variables ; le chapitre suivant compresse cette croissance par des hypothèses hiérarchiques.

!!! warning "Pièges à éviter"
    Prendre la lecture « secteur Nord » directement comme preuve de station revient à supposer d'abord l'appareil normal ; $\operatorname{Bel}(\text{secteur Nord})$ passe de 0.8 à 1 ; la masse 0.2 du blocage doit avoir une place dans le tableau.
## 16.1　Dériver la masse d'un ensemble de stations à partir de l'état de l'appareil {#_1}

Les deux états de l'appareil donnent chacun un ensemble de réponses ; il reste à décider combien de masse revient à chaque relation de compatibilité et sur quel ensemble la masse est finalement inscrite. Le modèle d'indices de Kohlas et Monney décrit une preuve par un ensemble d'hypothèses probabilisées et des relations de compatibilité. Ici, à l'état normal il ne reste que A et B, à l'état bloqué les trois stations sont possibles. En additionnant les probabilités d'état correspondant à un même ensemble de réponses, on obtient l'affectation de croyance de base. [Chapitre 26 de l'anthologie](https://doi.org/10.1007/978-3-540-44792-4_26)

[![Un scanner qui fonctionne permet A ou B. Un scanner bloqué permet aussi C.](../../assets/scanner.png){ .lesson-figure }](../../assets/scanner.png)

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> states = [('正常', 0.8, set('AB')), ('停滞', 0.2, set('ABC'))]
>>> report = Evidence()
>>> for name, probability, answers in states:
...     key = Element(answers)
...     report[key] = report.get(key, 0.0) + probability
>>> north, a, b = (Element(set(s)) for s in ('AB', 'A', 'B'))
>>> bel(north, report), pl(north, report), bel(a, report), bel(b, report)
(0.8, 1.0, 0, 0)

```

## 16.2　Savoir A ou B permet-il de déduire qu'on sait lequel des deux {#knowledge}

Les 0.8 de masse sur $\{A,B\}$ ne disent pas encore si A ou B est déterminé ; il faut convertir la masse en états pour le voir. Notons $\Gamma(s)$ l'ensemble de réponses autorisées par l'état $s$. Dans ce modèle fini, $K(E)=\{s:\Gamma(s)\subseteq E\}$ désigne tous les états pour lesquels on peut déterminer que l'événement $E$ est vrai, d'où $\operatorname{Bel}(E)=P(K(E))$. À l'état normal, $\{A,B\}$ est entièrement dans le secteur Nord, mais n'est contenu ni dans le singleton $\{A\}$ ni dans $\{B\}$. À l'état bloqué, C est aussi autorisé, donc aucun des deux états ne détermine une station précise. [Chapitre 17 de l'anthologie](https://doi.org/10.1007/978-3-540-44792-4_17)

```pycon
>>> known = {s for s, p, choices in states if choices <= set('AB')}
>>> specific = {s for s, p, choices in states if choices <= {'A'} or choices <= {'B'}}
>>> sorted(known), sorted(specific)
(['正常'], [])
>>> sum(p for s, p, choices in states if s in known)
0.8

```

Ainsi, la probabilité des états qui déterminent « dans le secteur Nord » vaut 0.8, et celle des états qui déterminent « en A » ou « en B » vaut 0 pour l'un comme pour l'autre. Si, à l'enregistrement, on force la seule entrée « secteur Nord » à se subdiviser vers une station unique, par exemple en attribuant tout le 0.8 du secteur Nord à A et en gardant 0.2 sur l'univers, le `bel(a, report)` recalculé passe de 0 à 0.8 ; on peut aussi décomposer 0.8 en 0.4 pour A et 0.4 pour B, alors `bel(a)` et `bel(b)` montent tous deux à 0.4, et ce changement vient aussi de l'hypothèse de subdivision ajoutée à l'enregistrement. Cet accroissement provient entièrement de l'hypothèse supplémentaire introduite à l'enregistrement. [Chapitre 6 de l'anthologie](https://doi.org/10.1007/978-3-540-44792-4_6) · [Chapitre 13](https://doi.org/10.1007/978-3-540-44792-4_13)

## 16.3　Risque d'audit de deux justificatifs {#audit}

$\operatorname{Bel}$ et $\operatorname{Pl}$ ne font qu'additionner des masses et ne demandent pas de combien de documents vient la masse ; si deux justificatifs ont la même origine, la fusion multiplie deux fois le même 0.2 et abaisse au contraire le risque. Pour vérifier que « les marchandises sont bien entrées en stock », cet exemple mesure le risque d'audit par $\operatorname{Pl}(\text{non reçu})$, c'est-à-dire la masse totale encore compatible avec la non-réception. Un bon de réception donne 0.8 à « reçu » et laisse les 0.2 restants à l'univers. Le second justificatif peut être une copie du bon de réception ou un inventaire sur place obtenu indépendamment et donnant la même répartition de masse. Le code déduplique par nom de source.

```pycon
>>> from dstz import ds_rule
>>> stored, missing, either = (Element(set(s)) for s in ('有', '无', '有无'))
>>> receipt = Evidence({stored: 0.8, either: 0.2})
>>> for origins in [('签收', '签收'), ('签收', '盘点')]:
...     records = dict.fromkeys(origins, receipt)
...     result = Evidence({either: 1.0})
...     for source in records.values():
...         result = ds_rule(result, source)
...     print(len(records), round(pl(missing, result), 2), bel(missing, result))
1 0.2 0
2 0.04 0

```

Tant que l'élément focal d'un justificatif vaut « reçu », l'intersection exclut « non reçu ». L'univers des deux justificatifs indépendants prend la masse $0.2\times0.2=0.04$, qui est l'indicateur de risque après fusion. La copie ne compte qu'une fois, l'indicateur de risque reste 0.2. Dans les deux cas aucun élément focal ne soutient seul « non reçu », donc son Bel vaut 0 dans les deux cas. Si l'inventaire recopie le bon de réception, même avec un numéro de formulaire différent, il faut le rattacher à la même source. Cet exemple n'examine qu'une seule attestation ; pour plusieurs comptes partageant une procédure de contrôle, on peut lire le [système de raisonnement du chapitre 16](https://doi.org/10.1007/978-3-540-44792-4_16), le [risque d'audit du chapitre 23](https://doi.org/10.1007/978-3-540-44792-4_23) et [l'expérience de livraison à source incertaine](lab.md#uncertain-source).

Il reste l'échelle : dans cet exemple, deux états et trois stations ne donnent que deux éléments focaux ; quand les appareils augmentent un par un, états et ensembles de réponses se combinent, et les éléments focaux croissent rapidement avec le nombre de variables. Le chapitre suivant compresse cette croissance par des hypothèses hiérarchiques.

## 16.4　Ressources associées {#resources}

La [1re conférence BFTA 2025](https://www.bfasociety.org/BFTA2025/index.html#programme) présente les fonctions de croyance. Listez en ensembles les réponses possibles de chaque état d'appareil, puis calculez le degré de soutien avec la définition des notes.

## 16.5　Références {#references}

1. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
2. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
3. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
4. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
5. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
6. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.

[Unité suivante　Hypothèses hiérarchiques et combinaison creuse](hierarchy.md) · [Parcours d'apprentissage](index.md)
