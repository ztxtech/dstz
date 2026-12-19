# Procesar vectores de masa por lotes

[`dstz.math.matrix.transforms` API](../../../../api/math/matrix/transforms.md)

## Convertir un diccionario de elementos focales en un vector apto para cálculo por lotes {#usage-dstz.math.matrix.transforms.mass_vector}

[`mass_vector` · Ver principio y parámetros](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector)

Al preparar la fusión de varios registros, fije primero la misma lista de átomos para todos. En el ejemplo, el azul va antes que el rojo, así que la masa que solo apoya al rojo aparece en el índice `2`. Aunque el siguiente registro solo contenga azul, debe usar la misma lista.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.transforms import mass_vector
>>> mass_vector(Evidence({Element('red'): 1.0}), ['blue', 'red']).tolist()
[0.0, 0.0, 1.0, 0.0]

```

## Leer los elementos focales de una muestra de una operación por lotes {#usage-dstz.math.matrix.transforms.from_mass_vector}

[`from_mass_vector` · Ver principio y parámetros](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector)

Seleccione una fila del lote y restáurela con el orden de átomos usado al codificar. La primera entrada `0.25` del ejemplo se conserva como masa del conjunto vacío. Si se ha confirmado que `1e-14` es un error de redondeo, se puede fijar `atol=1e-12` para filtrarlo. Durante el entrenamiento hay que decodificar después de completar la diferenciación.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> from_mass_vector([0.25, 0.75], ['red'])[Element(set())]
0.25
>>> len(from_mass_vector([1e-14, 1.0], ['red'], atol=1e-12))
1

```

## Calcular cotas inferior y superior de soporte para un candidato {#usage-dstz.math.matrix.transforms.belief_transform}

[`belief_transform` · Ver principio y parámetros](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform)

Use el mismo vector primero para el `belief` predeterminado y luego para `plausibility`. En el ejemplo, el índice `1` corresponde al primer átomo; su soporte directo es `0.5` y al incluir la masa que aún puede apoyarlo se obtiene `0.75`. Para recuperar masas, fije `inverse=True` y pase `total_mass` cuando la masa total no sea 1.

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> belief_transform([0.25, 0.5, 0, 0.25]).tolist()
[0.0, 0.5, 0.0, 0.75]
>>> belief_transform([0.25, 0.5, 0, 0.25], domain="plausibility").tolist()
[0.0, 0.75, 0.25, 0.75]
>>> belief_transform([0, 0.75], inverse=True).tolist()
[0.25, 0.75]

```

## Sumar por lotes sin construir una matriz grande {#usage-dstz.math.matrix.transforms.powerset_transform}

[`powerset_transform` · Ver principio y parámetros](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform)

Coloque las masas de cada muestra en la última dimensión. Elija `commonality` para los elementos focales que contienen un conjunto dado, e `implicability` para contar solo los elementos focales dentro de ese conjunto. El segundo ejemplo transforma de ida y vuelta y recupera `[0.25, 0.75]`; al invertir hay que usar el mismo `domain` que en el cálculo directo.

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform([0, 0.25, 0, 0.75]).tolist()
[1.0, 1.0, 0.75, 0.75]
>>> values = powerset_transform([0.25, 0.75], domain="implicability")
>>> powerset_transform(values, domain="implicability", inverse=True).tolist()
[0.25, 0.75]

```

## Combinar de una vez los vectores de masas de dos lotes de modelos {#usage-dstz.math.matrix.transforms.combine_vectors}

[`combine_vectors` · Ver principio y parámetros](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors)

La última dimensión de ambos lados debe usar el mismo orden de subconjuntos. En el ejemplo, los dos modelos eligen solo el primer y el segundo átomo, respectivamente. La conjunción predeterminada coloca la masa en el índice `0`, lo que representa conflicto total. Con `disjunctive`, la masa pasa a la última entrada, lo que indica que ambos átomos siguen siendo candidatos. Con entradas por lotes, lea cada fila de la misma manera.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0]).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0], rule="disjunctive").tolist()
[0.0, 0.0, 0.0, 1.0]
>>> combine_vectors([0, 1, 0, 0], [0, 1, 0, 0], rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]

```
