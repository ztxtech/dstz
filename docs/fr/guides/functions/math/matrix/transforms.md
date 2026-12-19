# Traiter les vecteurs de masse par lots

[`dstz.math.matrix.transforms` API](../../../../api/math/matrix/transforms.md)

## Convertir un dictionnaire d'éléments focaux en vecteur calculable par lots {#usage-dstz.math.matrix.transforms.mass_vector}

[`mass_vector` · Voir le principe et les paramètres](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector)

Lorsqu'on prépare la fusion de plusieurs enregistrements, fixer d'abord la même liste d'atomes pour tous. L'exemple place le bleu avant le rouge, donc la masse qui ne soutient que le rouge apparaît à l'indice `2`. L'enregistrement suivant, même s'il ne contient que du bleu, doit réutiliser cette liste.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.transforms import mass_vector
>>> mass_vector(Evidence({Element('red'): 1.0}), ['blue', 'red']).tolist()
[0.0, 0.0, 1.0, 0.0]

```

## Lire les éléments focaux d'un échantillon dans un calcul par lots {#usage-dstz.math.matrix.transforms.from_mass_vector}

[`from_mass_vector` · Voir le principe et les paramètres](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector)

Sélectionner une ligne du lot et la restaurer avec l'ordre d'atomes utilisé à l'encodage. Le premier terme `0.25` de l'exemple est conservé comme masse de l'ensemble vide. Si l'on a confirmé que `1e-14` est une erreur d'arrondi, on peut fixer `atol=1e-12` pour l'écarter. À l'entraînement, décoder après avoir terminé la dérivation.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> from_mass_vector([0.25, 0.75], ['red'])[Element(set())]
0.25
>>> len(from_mass_vector([1e-14, 1.0], ['red'], atol=1e-12))
1

```

## Calculer les bornes inférieure et supérieure du support d'un candidat {#usage-dstz.math.matrix.transforms.belief_transform}

[`belief_transform` · Voir le principe et les paramètres](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform)

Calculer d'abord la valeur par défaut `belief` sur le même vecteur, puis choisir `plausibility`. Dans l'exemple, l'indice `1` correspond au premier atome, il reçoit un support explicite de `0.5`, et en comptant la masse qui pourrait encore le soutenir on obtient `0.75`. Pour restaurer les masses, fixer `inverse=True`, et passer `total_mass` lorsque la masse totale diffère de 1.

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> belief_transform([0.25, 0.5, 0, 0.25]).tolist()
[0.0, 0.5, 0.0, 0.75]
>>> belief_transform([0.25, 0.5, 0, 0.25], domain="plausibility").tolist()
[0.0, 0.75, 0.25, 0.75]
>>> belief_transform([0, 0.75], inverse=True).tolist()
[0.25, 0.75]

```

## Additionner par lots sans construire de grande matrice {#usage-dstz.math.matrix.transforms.powerset_transform}

[`powerset_transform` · Voir le principe et les paramètres](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform)

Placer la masse de chaque échantillon sur le dernier axe. Choisir `commonality` pour savoir quels éléments focaux contiennent un ensemble donné, et `implicability` pour ne compter que les éléments focaux qui tombent dans cet ensemble. Le deuxième exemple effectue l'aller-retour et restaure `[0.25, 0.75]` ; en sens inverse, il faut reprendre le `domain` du calcul direct.

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform([0, 0.25, 0, 0.75]).tolist()
[1.0, 1.0, 0.75, 0.75]
>>> values = powerset_transform([0.25, 0.75], domain="implicability")
>>> powerset_transform(values, domain="implicability", inverse=True).tolist()
[0.25, 0.75]

```

## Fusionner en une fois les vecteurs de masses produits par deux lots de modèles {#usage-dstz.math.matrix.transforms.combine_vectors}

[`combine_vectors` · Voir le principe et les paramètres](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors)

Le dernier axe des deux côtés doit utiliser le même ordre de sous-ensembles. Dans l'exemple, les deux modèles choisissent respectivement le premier et le second atome. La conjonction par défaut place la masse à l'indice `0`, signifiant un conflit total. Avec `disjunctive`, la masse passe au dernier terme, signifiant que les deux atomes sont conservés comme candidats. En entrée par lots, on lit de la même façon le résultat de chaque ligne.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0]).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0], rule="disjunctive").tolist()
[0.0, 0.0, 0.0, 1.0]
>>> combine_vectors([0, 1, 0, 0], [0, 1, 0, 0], rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]

```
