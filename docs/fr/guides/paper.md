# Demander la reproduction d'un algorithme d'article

Ouvrez le [formulaire de reproduction d'article](https://github.com/ztxtech/dstz/issues/new?template=paper.yml), puis saisissez un titre et un DOI. Plus l'algorithme à reproduire est précis, plus il est facile de trouver la formule correspondante. Par exemple, pour calculer l'incertitude à partir du vecteur d'évidences d'un classifieur, remplissez le formulaire ainsi.

| Champ | Exemple |
| --- | --- |
| Titre de l'article | Evidential Deep Learning to Quantify Classification Uncertainty |
| DOI | `10.48550/arXiv.1806.01768` |
| Formule ou algorithme cible | `Equation (1) uncertainty mass u. One list[float] evidence vector as input, return just u. Compare a nonzero example [2,0] and the zero-evidence boundary [0,0].` |

La [formule (1)](https://arxiv.org/pdf/1806.01768#page=3) de cet article divise le nombre de classes par la force totale. Avec l'entrée `[2, 0]`, les forces des deux classes valent 3 et 1, et l'incertitude vaut `2 / 4 = 0.5`. Avec l'entrée `[0, 0]`, l'incertitude vaut 1. Cet exemple peut être vérifié directement avec l'[interface EDL](../api/edl.md) existante.

Le champ cible peut ne contenir qu'un numéro de formule et un nom de méthode. Pour vérifier une frontière particulière, il est conseillé d'indiquer clairement les paramètres et la valeur de retour. Dans l'exemple ci-dessus, `list[float]` signifie que la fonction reçoit un vecteur d'évidences dont chaque composante correspond à une classe. Lors de la recherche de formules, les nombres d'exemple entre crochets sont ignorés.

```pycon
>>> from dstz import edl
>>> edl.dirichlet([2, 0]).uncertainty.item()
0.5
>>> edl.dirichlet([0, 0]).uncertainty.item()
1.0

```

Ces deux exemples sont des classifications binaires. Reprenons avec `[1, 1, 1]` en trois classes : la force totale vaut `2 + 2 + 2 = 6`, donc `u = 3 / 6 = 0.5`. Si le code fixe en dur le nombre de classes à 2, il calcule `2 / (3 + 2) = 0.4`.

```pycon
>>> edl.dirichlet([1, 1, 1]).uncertainty.item()
0.5

```

## Consulter les résultats

1. Après la soumission, trouvez l'`Issue #<numéro>` correspondant dans la [liste des reproductions d'articles dans Actions](https://github.com/ztxtech/dstz/actions/workflows/paper.yml) et ouvrez le résumé d'exécution.
2. Après vous être connecté à GitHub, téléchargez `paper-<numéro>-<tentative>` dans **Artifacts**. L'archive est conservée 14 jours. `report.json` consigne le DOI, le site source, l'empreinte du fichier et la progression. Après une génération réussie, il y a aussi `candidate.patch` et `pytest.txt`, qui contiennent respectivement le patch de la fonction et des tests, et la sortie mesurée.
3. Vérifiez la formule, l'ordre des entrées et l'exemple de calcul par rapport à l'article. Par exemple, dans le cas ci-dessus, le numérateur est le nombre de classes `K`. Si la fonction générée et son exemple de calcul omettent tous deux `K`, les deux tests peuvent tout de même passer. Remplacer l'évidence par zéro révèle le problème : en classification binaire, `1 / S` ne donne que `0.5`, alors que la formule d'origine `K / S` devrait donner `1`. Les mainteneurs vérifient les interfaces existantes et les conditions d'application avant de décider de fusionner.

## Quand aucun patch n'est produit

- **Texte intégral manquant**. Le système recherche un PDF public à partir du DOI. Vous pouvez remplacer le DOI par celui d'une préimpression publique. Il est inutile de téléverser le texte intégral ou de fournir un compte ; le processus n'ouvrira aucune pièce jointe ni aucun lien de téléchargement présent dans l'issue.
- **Formule introuvable**. Les numérisations, les formules en image et les mises en page sur deux colonnes peuvent gêner la reconnaissance. Il est conseillé d'indiquer le nom de l'algorithme et le numéro de formule du texte original ; le champ cible lit au maximum 160 caractères. Concentrez-vous chaque fois sur une seule fonction vérifiable par un scalaire ou une liste numérique unidimensionnelle.
- **Échec de l'exemple de calcul**. Ouvrez `pytest.txt` pour voir la valeur attendue et la valeur réelle, et ajoutez le calcul à la main dans l'issue. Les mainteneurs peuvent consulter le [processus de révision](../development/paper.md) pour dépanner.

Une issue ordinaire peut aussi être déclenchée par un DOI ou un lien `doi.org` apparaissant seul dans le titre ou le corps. Modifier le DOI ou la cible du formulaire relance l'exécution. Seule la modification d'un autre texte ou la publication d'un commentaire ne relance pas le processus.
