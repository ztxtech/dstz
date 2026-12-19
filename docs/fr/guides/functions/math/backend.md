# Changer de backend de tableaux

[`dstz.math.backend` API](../../../api/math/backend.md)

## Confirmer quelle bibliothèque utiliseront les calculs suivants {#usage-dstz.math.backend.get_backend}

[`get_backend` · Voir le principe et les paramètres](../../../api/math/backend.md#dstz.math.backend.get_backend)

Si le type du tableau diffère de l'attendu, interrogez d'abord le backend dans le bloc de code où le calcul s'exécute.
L'exemple renvoie `'numpy'`, ce qui montre que NumPy est actuellement utilisé. Si l'entraînement doit conserver les gradients PyTorch,
passez à `use_backend('torch')` avant d'appeler les fonctions numériques.

```pycon
>>> from dstz import get_backend
>>> get_backend()
'numpy'

```

## Changer de backend uniquement pour un calcul {#usage-dstz.math.backend.use_backend}

[`use_backend` · Voir le principe et les paramètres](../../../api/math/backend.md#dstz.math.backend.use_backend)

Placez la conversion de tableaux, le calcul du modèle et le calcul de la perte dans le même bloc `with`. L'exemple imprime `numpy`,
ce qui montre que NumPy est utilisé dans le bloc. Passez `'torch'` pour les tenseurs PyTorch, ou `'jax'` pour les tableaux JAX.
Quitter le bloc restaure le réglage précédent ; les tableaux déjà créés gardent leur type d'origine.

```pycon
>>> from dstz import get_backend, use_backend
>>> with use_backend("numpy"):
...     print(get_backend())
numpy

```

## Écrire le même calcul de tableaux pour plusieurs backends {#usage-dstz.math.backend.array_namespace}

[`array_namespace` · Voir le principe et les paramètres](../../../api/math/backend.md#dstz.math.backend.array_namespace)

Lors de l'extension d'algorithmes numériques, appelez les fonctions du backend courant via `arrays` dans un bloc `with`.
Dans l'exemple, `(1,)` crée un vecteur à un seul élément, qui devient `[1.0]` après conversion en liste.
Avec JAX, placez aussi dans le bloc les calculs ultérieurs qui exigent la double précision.

```pycon
>>> from dstz.math.backend import array_namespace
>>> with array_namespace() as arrays:
...     print(arrays.ones((1,)).tolist())
[1.0]

```

## Placer les données d'entrée sur l'appareil du modèle {#usage-dstz.math.backend.as_array}

[`as_array` · Voir le principe et les paramètres](../../../api/math/backend.md#dstz.math.backend.as_array)

Les entiers lus dans une liste peuvent être passés directement ; `[0, 1]` dans l'exemple devient `[0.0, 1.0]` en double précision.
Si le modèle est sur un appareil PyTorch non par défaut, passez à `'torch'` puis transmettez `like=features`
pour que le nouveau tableau soit placé sur le même appareil que le tenseur de caractéristiques.

```pycon
>>> from dstz.math.backend import as_array
>>> as_array([0, 1]).tolist()
[0.0, 1.0]
>>> as_array([1j], complex_values=True).tolist()
[1j]

```

## Préparer une matrice de base fixe pour les règles de transformation {#usage-dstz.math.backend.constant}

[`constant` · Voir le principe et les paramètres](../../../api/math/backend.md#dstz.math.backend.constant)

Passez par ligne des listes de nombres de même longueur. L'exemple n'a qu'une ligne extérieure avec deux entrées, d'où la forme `(1, 2)`.
Le résultat est toujours un tableau NumPy. Pour calculer avec des tenseurs de modèle, convertissez-le vers le backend courant avec `as_array`.

```pycon
>>> from dstz.math.backend import constant
>>> constant([[1, 0]]).shape
(1, 2)
>>> constant([[1, 0]]).tolist()
[[1, 0]]

```

## Calculer la fonction log-gamma dans les pertes évidentielles {#usage-dstz.math.backend.special_functions}

[`special_functions` · Voir le principe et les paramètres](../../../api/math/backend.md#dstz.math.backend.special_functions)

Lors de l'écriture d'une perte de classification ou de régression, choisissez d'abord le backend cohérent avec le modèle, puis prenez `gammaln` ou `digamma` dans ce module.
L'exemple fait un auto-contrôle avec `1.0` : la fonction gamma vaut 1, donc son logarithme vaut `0.0`.
Si le backend par défaut signale SciPy manquant, installez `dstz[edl]`.

```pycon
>>> from dstz.math.backend import as_array, special_functions
>>> special_functions().gammaln(as_array([1.0])).tolist()
[0.0]

```

## Repérer les nombres non positifs avant de prendre le logarithme {#usage-dstz.math.backend.checked}

[`checked` · Voir le principe et les paramètres](../../../api/math/backend.md#dstz.math.backend.checked)

Générez un tableau de conditions à partir de l'entrée elle-même, puis remettez la valeur renvoyée aux calculs suivants. Dans l'exemple, l'unique valeur `1.0` est supérieure à zéro,
donc la valeur d'origine est conservée. En exécution immédiate, un zéro lève le message d'erreur fourni ; sous traçabilité JAX, il faut vérifier le `NaN` dans le résultat.

```pycon
>>> from dstz.math.backend import as_array, checked
>>> data = as_array([1])
>>> checked(data, data > 0, '需要正数').tolist()
[1.0]

```
