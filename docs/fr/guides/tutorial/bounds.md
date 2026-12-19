# 1　Des applications multivoques aux probabilités inférieure et supérieure

!!! abstract "Points clés du chapitre"
    - **Problème** : Un enregistrement ne fait que restreindre un ensemble candidat ; comment lire les bornes inférieure et supérieure d'un événement à partir des masses sur les ensembles ?
    - **Piste** : Que l'ensemble candidat soit entièrement contenu dans A ou qu'il ne fasse que couper A, à quelle borne de A cela correspond-il ? Si l'on ne connaît que ces bornes, peut-on déterminer si les bornes supérieures d'événements différents peuvent être atteintes simultanément ?
    - **Méthode** : La probabilité se transfère aux ensembles candidats par $\Gamma$ ; la borne inférieure somme les masses entièrement contenues dans l'événement, la borne supérieure les masses qui le coupent.
    - **Limites** : L'ensemble candidat doit contenir la vraie valeur et le cadre doit être fixé d'avance ; les deux bornes ne sont pas l'intervalle de confiance à 90 % de la section 1.5.

**Structure du chapitre**

```mermaid
mindmap
  root((Des applications multivoques aux probabilités inférieure et supérieure))
    1.1 Applications multivoques
      L'enregistrement désigne un ensemble candidat
      Éléments focaux et fonctions de masse
    1.2 Les deux bornes
      Bel somme les sous-ensembles
      Pl somme les intersections
    1.3 Atteindre les bornes supérieures ensemble
      Une même répartition de masse
    1.4 Région des probabilités compatibles
      Quatre sommets
      Fonctions linéaires
    Limites et coûts
      L'ensemble candidat doit contenir la vraie valeur
      Pas de modèle de tirage répété
```

### Retour sur les chapitres précédents

La page du parcours d'apprentissage ouvre en comparant les prévisions de pluie de deux stations météorologiques, qui annoncent toutes deux 50 %. Une probabilité ordinaire comprime chaque enregistrement en un seul nombre : les enregistrements s'écrivent en lignes, la somme de chaque ligne vaut 1, et les trois nombres désignent dans l'ordre le soutien explicite de la pluie, le soutien explicite de l'absence de pluie, puis l'affirmation que les deux sont possibles, la dernière colonne étant partagée à parts égales entre pluie et absence de pluie. Pour la station 甲, les trois nombres sont 0.5, 0.5 et 0, d'où $0.5+0/2=0.5$ ; pour la station 乙, ce sont 0, 0 et 1, d'où $0+1/2=0.5$. En attribuant toute la dernière colonne à l'absence de pluie, on obtient la borne inférieure de la probabilité de pluie, et en l'attribuant toute à la pluie, la borne supérieure : les deux extrémités de la station 甲 coïncident en $[0.5,0.5]$, celles de la station 乙 sont $[0,1]$.

Un tel nombre conserve le résultat de ce partage égal, mais perd le niveau de détail que l'enregistrement peut distinguer, autrement dit la résolution de cette preuve. Entre deux valeurs de 50 %, laquelle est plus fiable, et si leur accord est une corroboration mutuelle ou seulement la coïncidence d'un partage égal sur le même nombre, ce nombre n'offre aucune place pour l'inscrire. Ce chapitre place d'abord le soutien sur des ensembles candidats, puis répond pourquoi une observation peut soutenir un ensemble entier et comment lire les bornes inférieure et supérieure d'un événement à partir des masses sur les ensembles.

### Limites antérieures

- **La masse indéterminée ne peut être partagée également** : avec 42 % de pluie certaine, 18 % d'absence de pluie certaine et 40 % limités à $\{雨,晴\}$, partager cette masse indéterminée également à 0.5 donne $0.42\times1+0.18\times0+0.40\times0.5=0.62$ (section 1.2) ; attribuer toute la masse indéterminée à la pluie donne 0.82, toute au beau temps donne 0.42, alors que la probabilité ordinaire ne garde que le nombre unique 0.62.
- **Le même 50 %** : aussi bien un partage moitié-moitié entre beau temps et pluie qu'un partage égal de l'ensemble candidat donnent 0.5, avec des intervalles compatibles $[0.5,0.5]$ et $[0,1]$ (comparaison des deux stations au début du parcours d'apprentissage).
- **La résolution n'est pas inspectable** : chaque source est comprimée en un nombre, la fusion ne peut donc opérer que sur les nombres ; la lacune apparaît à l'unité 4.
- **L'atteinte simultanée est invisible** : comparer seulement les bornes supérieure et inférieure particulières de plusieurs événements sans examiner la structure des éléments focaux ne permet pas de dire si ces bornes résultent d'une même répartition de masse ; dans la section 1.3, la borne supérieure 0.6 de 甲 et la borne supérieure 1 de 乙 ne peuvent être atteintes simultanément, et les soutiens de deux sources ne s'additionnent pas directement.

### Idées de ce chapitre

- **La masse tombe sur les ensembles candidats** : $\Gamma$ envoie les enregistrements vers des résultats compatibles, et $P$ se transfère avec chaque enregistrement vers $\Gamma(s)$, sans introduire de nouvelle masse totale.
- **Vérifier sur les ensembles candidats** : un enregistrement ne s'engage que sur un ensemble ; redistribuer la masse sur des atomes ajouterait une information que l'enregistrement ne possède pas.
- **Deux bornes d'une même table** : la borne inférieure additionne la masse contenue dans $A$, la borne supérieure additionne la masse qui coupe $A$.

!!! important "Formules clés"
    $$\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B),\qquad \operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B)$$

### Limites et coûts

- **L'ensemble candidat doit contenir la vraie valeur** : les deux bornes des sections 1.1–1.2 supposent cette condition ; si elle manque, toutes deux échouent.
- **Le cadre est fixé d'avance** : un atome manquant ne peut apparaître que comme masse sur l'ensemble vide (unité 5).
- **Ce n'est pas un intervalle de confiance** : les deux bornes ne contiennent pas de modèle de tirage répété ; la section 1.5 les compare à une couverture de 90 %.
- **Une réponse pour un seul événement** : la section 1.2 lit d'abord les bornes, la section 1.3 vérifie ensuite si elles peuvent être atteintes simultanément.

!!! warning "Erreurs fréquentes"
    Traiter 0.62 comme la seule probabilité efface l'intervalle $[0.42,0.82]$ ; si le résultat réel sort de l'ensemble candidat, les deux bornes échouent en même temps.

## 1.1　De la probabilité des enregistrements à la masse des ensembles {#_1}

Un enregistrement à résolution insuffisante donne un ensemble de temps compatibles plutôt qu'un résultat ; cette information a d'abord besoin d'un objet pour la porter. L'enregistrement dit seulement que la vraie valeur se trouve dans cet ensemble, sans favoriser tel atome ; répartir la masse sur des atomes isolés ajouterait une résolution que l'enregistrement ne possède pas. Notons $S$ l'ensemble des types d'enregistrements et $P$ la probabilité de tirer chaque type. Notons $\Omega=\{雨,晴\}$ le **cadre de discernement** pour le temps, où « 晴 » représente dans cet exemple le cas sans pluie. Un atome représente un résultat mutuellement exclusif. L'application $\Gamma$ envoie chaque enregistrement vers un ensemble de temps compatibles.

| Enregistrement $s$ | Probabilité $P(s)$ | Ensemble candidat $\Gamma(s)$ | Pluie certaine | Pluie possible |
| --- | ---: | --- | --- | --- |
| Gouttes de pluie observées | 0.42 | {雨} | oui | oui |
| Absence de pluie confirmée | 0.18 | {晴} | non | non |
| Résolution insuffisante | 0.40 | {雨, 晴} | non | oui |

Un type d'enregistrement peut correspondre à plusieurs résultats météorologiques ; on appelle donc $\Gamma$ une **application multivoque**. Lorsque l'on tire un enregistrement $s$ au hasard, $\Gamma(s)$ est un ensemble aléatoire. En additionnant les probabilités de tous les types d'enregistrements qui s'envoient vers un même ensemble $B$, on obtient une **affectation de probabilité de base** (basic probability assignment, BPA), aussi appelée fonction de masse $m$.

$$
m(B)=P\{s:\Gamma(s)=B\}.
$$

Un ensemble de masse positive s'appelle un **élément focal**. Ici, les ensembles candidats sont tous non vides, donc $m(\varnothing)=0$ et la somme des masses vaut 1. Pour calculer $m(\Omega)$, seul l'ensemble candidat de la troisième ligne est égal à l'ensemble complet, ce qui donne 0.40. Pour calculer le soutien total de l'événement « le temps est dans l'ensemble complet », les ensembles candidats des trois lignes sont contenus dans l'ensemble complet, ce qui donne 1.

## 1.2　Lire les deux bornes dans la table {#_2}

Une fois la masse placée sur les ensembles candidats, il reste à répondre à la question « à quel degré est-ce soutenu ? ». Étant donné un événement $A\subseteq\Omega$, quels enregistrements peuvent confirmer que $A$ se produit ? Dès que l'ensemble candidat est entièrement contenu dans $A$, chacun de ses résultats fait tenir $A$. En additionnant les masses de ces éléments focaux, on obtient la **crédibilité** (belief). Si l'on exige seulement que $A$ puisse se produire, il suffit que l'ensemble candidat coupe $A$. En additionnant les masses de ces derniers éléments focaux, on obtient la **plausibilité**.

$$
\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B).
$$

$$
\operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B).
$$

Si l'on attribue tout ce 0.40 au beau temps, la probabilité de pluie vaut 0.42 ; si on l'attribue tout à la pluie, elle vaut 0.82. Notons $t\in[0,1]$ la part de cette masse indéterminée qui correspond effectivement à la pluie ; toute probabilité de pluie compatible s'écrit $0.42+0.40t$. L'intervalle décrit la liberté de choisir le temps réel, qui vient de la résolution des enregistrements. Pour tracer un intervalle de confiance sur l'erreur d'échantillonnage, il faudrait en plus un modèle de tirage répété.

[![La masse non résolue couvre l'intervalle de 0.42 à 0.82. Un partage égal donne 0.62.](../../assets/rain-bounds.png){ .lesson-figure }](../../assets/rain-bounds.png)

Le BetP de la figure correspond à $t=0.5$, c'est-à-dire au partage égal entre jours de pluie et jours sans pluie des enregistrements à résolution insuffisante.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> records = [(rain, 0.42), (dry, 0.18), (sky, 0.25), (sky, 0.15)]
>>> m = Evidence()
>>> for candidates, probability in records:
...     m[candidates] = m.get(candidates, 0.0) + probability
>>> round(m[sky], 2), round(bel(sky, m), 2)
(0.4, 1.0)
>>> round(bel(rain, m), 2), round(pl(rain, m), 2)
(0.42, 0.82)
>>> round(1 - bel(dry, m), 2)
0.82

```

Le code scinde l'enregistrement à résolution insuffisante en deux entrées de 0.25 et 0.15. Elles désignent le même ensemble, on les additionne donc d'abord. Écrire directement deux fois la même clé ne laisserait que la dernière affectation dans un dictionnaire Python.

## 1.3　Différents événements peuvent-ils atteindre leur borne supérieure simultanément ? {#_3}

Lire chaque borne séparément ne signifie pas qu'elles peuvent être atteintes en même temps. Considérons trois lieux candidats. On sait seulement que la masse pour que le colis soit en 甲 ou en 乙 vaut 0.6, et pour qu'il soit en 乙 ou en 丙 vaut 0.4. La borne supérieure de 甲 est 0.6, celle de 乙 est 1. Peuvent-elles atteindre leur borne supérieure simultanément ?

```pycon
>>> shipment = Evidence({Element({"甲", "乙"}): 0.6, Element({"乙", "丙"}): 0.4})
>>> [pl(Element({x}), shipment) for x in "甲乙丙"]
[0.6, 1.0, 0.4]
>>> bel(Element({"甲", "乙"}), shipment)
0.6

```

**Solution.** Si la probabilité de 甲 atteint 0.6, toute la masse de l'élément focal {甲, 乙} revient à 甲. Alors 乙 ne peut recevoir au plus que 0.4 de {乙, 丙}. Les deux bornes supérieures dépendent de répartitions différentes de la même masse et ne peuvent être atteintes simultanément. Toutes les distributions de probabilité satisfaisant $P(A)\geq\operatorname{Bel}(A)$ (pour tout événement $A$) forment l'**ensemble crédal** (credal set).

## 1.4　Représenter les probabilités compatibles par une région {#credal-set}

Le fait que les bornes supérieures ne puissent être atteintes simultanément montre que plus d'une distribution compatible se cache derrière ces bornes. Notons $x$ la part de la première masse attribuée à 甲, et $z$ la part de la seconde attribuée à 丙. Dans l'ordre 甲, 乙, 丙, la répartition donne

$$
p=(x,1-x-z,z),\qquad 0\le x\le0.6,\quad 0\le z\le0.4.
$$

En portant seulement $x$ en abscisse et $z$ en ordonnée, on obtient un rectangle. En écrivant aussi la probabilité de 乙, les quatre sommets se trouvent tous sur le plan où la somme des trois probabilités vaut 1. Essayez d'attribuer toute la masse de chaque élément focal à l'un des lieux pour lister ces quatre répartitions extrêmes.

[![Les quatre coins montrent les répartitions extrêmes vers 甲, 乙 et 丙. En haut à droite, 乙 reçoit zéro.](../../assets/corners.png){ .lesson-figure }](../../assets/corners.png)

```pycon
>>> corners = [(x, round(1 - x - z, 2), z) for x in (0.0, 0.6) for z in (0.0, 0.4)]
>>> corners
[(0.0, 1.0, 0.0), (0.0, 0.6, 0.4), (0.6, 0.4, 0.0), (0.6, 0.0, 0.4)]
>>> event = Element({"甲", "丙"})
>>> totals = [x + z for x, y, z in corners]
>>> (min(totals), max(totals)) == (bel(event, shipment), pl(event, shipment))
True

```

Pourquoi suffit-il de regarder les quatre sommets ? La probabilité d'un événement est une fonction linéaire des coordonnées, et tout point intérieur s'écrit comme une moyenne pondérée des quatre sommets. Essayez encore : fixons les coûts d'envoi vers 甲, 乙 et 丙 à 2, 5 et 1 respectivement. Le coût espéré vaut $5-3x-4z$, avec un minimum de 1.6 et un maximum de 5. En ne calculant que les bornes particulières de chaque lieu, on risque facilement de substituer les trois bornes inférieures en même temps, ce qui donne une répartition de probabilité totale nulle. [Cuzzolin, The Geometry of Belief Functions](https://doi.org/10.1007/978-3-030-63153-6_7)

## 1.5　Lecture facultative : quand peut-on parler de couverture à 90 % ? {#calibration}

Revenons aux enregistrements de pluie. 0.42 et 0.82 sont deux bornes de probabilité du même événement. Elles donnent une plage de valeurs compatibles et ne contiennent aucun modèle de tirage répété. Pour tracer un intervalle autour d'un paramètre inconnu, il faut aussi préciser comment les données varient lors de mesures répétées. Lisons l'exemple gaussien de Martin et Liu. Supposons que la mesure $X$ suive une loi normale de moyenne $\theta$ et de variance 1, et que l'on observe $x=5$. Notons $\Phi$ la fonction de répartition de la loi normale standard.

Au paramètre vrai, $U=\Phi(X-\theta)$ est uniforme sur 0 à 1. Tirons un autre nombre uniforme indépendant $V$ et couvrons le $U$ inconnu par un intervalle aléatoire centré en 0.5 de rayon $|V-0.5|$. En substituant une valeur candidate $t$, la probabilité que l'intervalle contienne $\Phi(x-t)$ est son Pl ponctuel. [équations (2.7), (2.12), (3.4) de l'original](https://arxiv.org/abs/1206.4091)

$$
\operatorname{Pl}_x(t)=1-|2\Phi(x-t)-1|.
$$

```pycon
>>> from statistics import NormalDist
>>> normal = NormalDist()
>>> observed = 5.0
>>> [round(1 - abs(2 * normal.cdf(observed - t) - 1), 4) for t in (3, 5, 7)]
[0.0455, 1.0, 0.0455]
>>> radius = normal.inv_cdf(0.95)
>>> round(observed - radius, 4), round(observed + radius, 4)
(3.3551, 6.6449)

```

En gardant les candidats dont le Pl est supérieur à 0.1, on obtient l'intervalle ouvert entre les deux extrémités ci-dessus. Pourquoi la couverture vaut-elle exactement 90 % ? Au paramètre vrai, la condition se simplifie en $0.05<U<0.95$, et la probabilité qu'une mesure répétée tombe dans ce segment vaut 0.9. Les deux extrémités sont ici dans l'unité des mesures, et 90 % décrit la fréquence à laquelle des intervalles reconstruits à chaque répétition couvrent le paramètre fixe.

## 1.6　Sources originales et implémentation {#_4}

Les deux bornes viennent en fait de la même construction. Dempster déduit les probabilités supérieure et inférieure d'un espace de probabilité existant et d'une application multivoque. Shafer décrit directement le soutien évidentiel par des masses sur des ensembles et discute comment combiner des preuves de sources différentes. Nguyen étudie à part la relation entre ensembles aléatoires et fonctions de croyance. En les lisant côte à côte, entourez d'abord dans chaque article les objets qui portent la probabilité, puis cherchez d'où viennent les ensembles. [Dempster 1967](https://doi.org/10.1214/aoms/1177698950) · [Shafer 1976](https://doi.org/10.1515/9780691214696) · [Nguyen, chapitre 5 de l'anthologie](https://doi.org/10.1007/978-3-540-44792-4_5)

Ouvrez [l'implémentation de bel](../../api/math/func.md#dstz.math.func.bel) et repérez `focal.issubset(hypothesis)`. Lisez ensuite [l'implémentation de pl](../../api/math/func.md#dstz.math.func.pl) pour voir comment `isdisjoint` écarte les ensembles disjoints. Vérifiez les deux extrémités avec le [diagramme météorologique](../evidence.md).

Bel et Pl sont tous deux des sommes cumulées sur les sous-ensembles, et leur lecture est unidirectionnelle : connaissant la masse on calcule les deux bornes, mais pour extraire des bornes la part que reçoit un ensemble particulier, il faut inverser l'accumulation. L'unité suivante inverse cette accumulation et résout la masse de chaque élément focal à partir de Bel et Pl.

## 1.7　Ressources associées {#resources}

Le calcul à la main des quatre sommets n'est faisable qu'avec deux variables ; dès qu'il y en a davantage, il faut le confier à un solveur. Utilisez le [solveur de programmation linéaire de SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html) pour vérifier les bornes inférieure et supérieure du coût d'envoi. Prenez les variables $(x,z)$, posez `bounds=[(0, 0.6), (0, 0.4)]` et des coefficients objectifs `[-3, -4]`, puis ajoutez la constante 5 au minimum. Pour le maximum, prenez l'opposé des coefficients objectifs, puis retranchez de 5 le minimum obtenu.

## 1.8　Références {#references}

1. Fabio Cuzzolin (2021). [The geometry of belief functions](https://doi.org/10.1007/978-3-030-63153-6_7). *The Geometry of Uncertainty*, 323–349.
2. Ryan Martin, Chuanhai Liu (2012). [Inferential models: A framework for prior-free posterior probabilistic inference](https://arxiv.org/abs/1206.4091). *arXiv*, 1206.4091.
3. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
4. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
5. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.

[Unité suivante : reconstituer la masse à partir de la crédibilité](transforms.md) · [Parcours d'apprentissage](index.md)
