# Entraîner des modèles de classification et de régression

[`dstz.edl` API](../../api/edl.md)

## Distinguer les probabilités de classification de l'évidence qui soutient directement chaque classe {#usage-dstz.edl.Opinion}

[`Opinion` · Voir le principe et les paramètres](../../api/edl.md#dstz.edl.Opinion)

Dans un rapport de classification, on peut présenter ensemble les probabilités prédites et la masse non attribuée à une classe précise.
Dans l'exemple, la première classe reçoit directement une masse de 0.5, tandis que 0.5 reste sur l'univers complet.
Après partage de cette masse entre les deux classes, la probabilité prédite de la première classe devient 0.75.

```pycon
>>> from dstz.edl import Opinion, dirichlet
>>> opinion: Opinion = dirichlet([2, 0])
>>> opinion.belief.tolist(), opinion.uncertainty.tolist()
([0.5, 0.0], [0.5])
>>> opinion.probability.tolist()
[0.75, 0.25]

```

## Calculer l'écart type de prédiction pour une observation unique {#usage-dstz.edl.Prediction}

[`Prediction` · Voir le principe et les paramètres](../../api/edl.md#dstz.edl.Prediction)

Pour rapporter la plage de fluctuation de la prochaine observation, additionner d'abord les deux variances puis prendre la racine carrée.
Dans l'exemple, la moyenne prédite vaut 5, la variance de bruit 2 et la variance a posteriori de la moyenne 1 ; l'écart type de prédiction est donc d'environ 1.732.
Si seule l'incertitude de la moyenne importe, ne prendre la racine carrée que du second terme.

```pycon
>>> from math import sqrt
>>> from dstz.edl import Prediction, regression_prediction
>>> prediction: Prediction = regression_prediction([5, 2, 3, 4])
>>> float(prediction.mean), float(prediction.aleatoric), float(prediction.epistemic)
(5.0, 2.0, 1.0)
>>> round(sqrt(float(prediction.aleatoric + prediction.epistemic)), 3)
1.732

```

## Convertir l'évidence d'une tête de classification en probabilités prédites {#usage-dstz.edl.dirichlet}

[`dirichlet` · Voir le principe et les paramètres](../../api/edl.md#dstz.edl.dirichlet)

Placer l'évidence non négative dans l'ordre des classes utilisé à l'entraînement et conserver son ordre de grandeur, sans d'abord ramener la somme à 1.
Dans l'exemple, seule la première classe reçoit 2 unités d'évidence, mais la seconde classe garde une probabilité prédite de 0.25 car les deux classes partagent le a priori uniforme.
Pour choisir une classe, prendre la colonne de probabilité maximale puis retrouver l'étiquette dans le même ordre.

```pycon
>>> from dstz.edl import dirichlet
>>> dirichlet([2, 0]).probability.tolist()
[0.75, 0.25]

```

## Confier un résultat de classification météorologique aux règles de fusion d'évidences {#usage-dstz.edl.to_evidence}

[`to_evidence` · Voir le principe et les paramètres](../../api/edl.md#dstz.edl.to_evidence)

Extraire une prédiction du lot et affecter les colonnes de sortie aux deux étiquettes pluie et beau temps dans l'ordre.
Dans l'exemple, le 0.5 renvoyé appartient à l'univers complet formé des deux étiquettes, ce qui signifie que la moitié de la masse ne permet pas de distinguer les deux temps.
Avant de fusionner avec le résultat d'une autre station météorologique, vérifier que les deux côtés utilisent le même jeu d'étiquettes.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.edl import to_evidence
>>> to_evidence([2, 0], ['rain', 'dry'])[Element({'rain', 'dry'})]
0.5

```

## Fusionner l'évidence du même échantillon obtenue sous différentes vues {#usage-dstz.edl.fuse_views}

[`fuse_views` · Voir le principe et les paramètres](../../api/edl.md#dstz.edl.fuse_views)

Disposer les vues du même échantillon en lignes et s'assurer qu'une même colonne correspond toujours à la même classe.
Les deux vues donnent 2 unités d'évidence à la première classe, soit 6 après fusion ; l'autre classe, soutenue par la seconde vue seule, reçoit 1.
Ces deux nombres peuvent dépasser 1 ; pour obtenir des probabilités, passer le résultat fusionné à dirichlet.

```pycon
>>> from dstz.edl import fuse_views
>>> fuse_views([[2, 0], [2, 1]]).tolist()
[6.0, 1.0]

```

## Vérifier la perte de classification avec un échantillon d'évidence nulle {#usage-dstz.edl.classification_loss}

[`classification_loss` · Voir le principe et les paramètres](../../api/edl.md#dstz.edl.classification_loss)

Pour déboguer un entraînement binaire, partir d'une évidence nulle et de l'étiquette one-hot de la première classe, avec un poids de régularisation nul.
L'erreur quadratique par défaut inclut la variance des probabilités et donne 0.6667. Avec la perte logarithmique, la probabilité de la classe réelle vaut la moitié, soit 0.6931.
Quand on compare les pertes de plusieurs époques, fixer le mode de calcul. Pour essayer `kind="digamma"` ou un `kl_weight` non nul avec NumPy,
installer d'abord SciPy en exécutant `python -m pip install -e '.[edl]'` à la racine du dépôt.

```pycon
>>> from dstz.edl import classification_loss
>>> round(float(classification_loss([0, 0], [1, 0])), 4)
0.6667
>>> round(float(classification_loss([0, 0], [1, 0], kind="log")), 4)
0.6931

```

## Vérifier la somme des termes de perte dans un entraînement multi-vues {#usage-dstz.edl.multiview_loss}

[`multiview_loss` · Voir le principe et les paramètres](../../api/edl.md#dstz.edl.multiview_loss)

L'exemple calcule la fonction digamma avec NumPy ; installer d'abord SciPy en exécutant `python -m pip install -e '.[edl]'` à la racine du dépôt.
Les vues d'un même échantillon partagent une étiquette one-hot, qui n'a pas besoin d'une dimension de vue supplémentaire.
Dans l'exemple, les deux vues n'ont aucune évidence et produisent chacune 1 unité de perte, la fusion en apporte 1 de plus, soit 3 au total.
Si l'entraînement exige une moyenne par lot, il suffit de moyenner le résultat par échantillon.

```pycon
>>> from dstz.edl import multiview_loss
>>> round(float(multiview_loss([[0, 0], [0, 0]], [1, 0])), 5)
3.0

```

## Transformer les scores bruts d'une tête de régression en paramètres valides {#usage-dstz.edl.nig_parameters}

[`nig_parameters` · Voir le principe et les paramètres](../../api/edl.md#dstz.edl.nig_parameters)

La dernière couche du réseau produit quatre réels pour chaque cible ; transmettre ensemble ces quatre colonnes à la conversion.
L'exemple conserve la moyenne 2 de la première colonne. Les trois autres colonnes reçoivent zéro ; après conversion, le paramètre de forme vaut environ 1.6931, le poids de précision et l'échelle environ 0.6931.
Le calcul de la variance prédite et la perte d'entraînement partagent ces paramètres, ce qui évite de convertir deux fois.

```pycon
>>> from dstz.edl import nig_parameters
>>> bool(nig_parameters([0, 0, 0, 0])[2] > 1)
True
>>> [round(float(value), 4) for value in nig_parameters([2, 0, 0, 0])]
[2.0, 0.6931, 1.6931, 0.6931]

```

## Examiner séparément l'incertitude du bruit d'observation et celle de la moyenne {#usage-dstz.edl.regression_prediction}

[`regression_prediction` · Voir le principe et les paramètres](../../api/edl.md#dstz.edl.regression_prediction)

Pour comparer deux modèles de régression, utiliser des cibles dans la même unité et les mêmes quatre colonnes de paramètres convertis, et examiner les deux variances.
Dans l'exemple, le 1.0 ne décrit que la variance a posteriori de la moyenne ; le bruit des données contribue en plus 2.0.
Pour évaluer la plage d'erreur de prédiction d'une observation unique, utiliser la variance prédite totale de 3.0.

```pycon
>>> from dstz.edl import regression_prediction
>>> float(regression_prediction([0, 2, 3, 4]).epistemic)
1.0

```

## Vérifier la perte lorsque la prédiction de régression atteint la cible {#usage-dstz.edl.regression_loss}

[`regression_loss` · Voir le principe et les paramètres](../../api/edl.md#dstz.edl.regression_loss)

L'exemple calcule la fonction log-gamma avec NumPy ; installer d'abord SciPy en exécutant `python -m pip install -e '.[edl]'` à la racine du dépôt.
Préparer une valeur cible pour chaque jeu de paramètres, en commençant par aligner la cible sur la moyenne prédite.
Dans l'exemple, l'écart est nul, la pénalité d'évidence disparaît et la loi prédite garde une certaine largeur ; le logarithme négatif de la vraisemblance vaut 0.9808.
Pour observer l'effet du coefficient de régularisation, remplacer la cible par 1 puis comparer les résultats avec un coefficient nul et sa valeur par défaut.

```pycon
>>> from dstz.edl import regression_loss
>>> round(float(regression_loss([0, 1, 2, 1], 0)), 4)
0.9808

```

## Implémentation interne

Ces fonctions auxiliaires sont fournies pour la lecture du code source et le débogage.

### Diagnostiquer l'ordre des colonnes et les valeurs des paramètres de régression {#usage-dstz.edl._nig_components}

[`_nig_components` · Voir le principe et les paramètres](../../api/edl.md#dstz.edl._nig_components)

Lors de l'intégration d'un modèle externe, prendre d'abord une ligne de paramètres déjà convertis et vérifier que la troisième colonne contient bien le paramètre de forme.
La troisième composante extraite dans l'exemple vaut 2, ce qui satisfait l'exigence de dépasser 1 pour le calcul de variance.
Si cette colonne contient encore les scores bruts du réseau, convertir d'abord toute la ligne avec nig_parameters.

```pycon
>>> from dstz.edl import _nig_components
>>> float(_nig_components([0, 1, 2, 1])[2])
2.0

```
