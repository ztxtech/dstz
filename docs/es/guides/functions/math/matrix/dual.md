# Combinar y retraer evidencia con matrices

[`dstz.math.matrix.dual` API](../../../../api/math/matrix/dual.md)

## Verificar una regla de combinación con una matriz elegida {#usage-dstz.math.matrix.dual.matrix_rule}

[`matrix_rule` · Ver principio y parámetros](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule)

Pasa a `fod` el orden de átomos de la matriz tal cual. El ejemplo usa `get_qfrm(2)` para verificar la conjunción: primero lee el conflicto `0.75` y el `0.25` que queda para `A`, luego coloca el resultado en primer lugar y fija `mul=False` para retraer la segunda evidencia. La segunda evidencia deja `0.25` para el conjunto completo, así que cada suma sobre superconjuntos es mayor que cero y tras retraer se puede recuperar la primera evidencia. Si solo soportara `B`, después de conjugar no se podría distinguir si la primera evidencia soporta `A` o el conjunto vacío. Al encontrarse `0/0` solo se obtiene una solución candidata.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.const import get_qfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> matrix, frame = get_qfrm(2), ['A', 'B']
>>> result = matrix_rule(first, second, matrix, frame)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)
>>> matrix_rule(result, second, matrix, frame, mul=False) == first
True

```

## Conservar la discrepancia entre dos dispositivos {#usage-dstz.math.matrix.dual.conjunctive_rule}

[`conjunctive_rule` · Ver principio y parámetros](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule)

Cuando dos dispositivos juzgan de forma independiente el mismo objetivo, primero se puede calcular la conjunción para ver cuánta evidencia se contradice. En el ejemplo, el primero solo soporta `A` y el segundo da `0.75` a `B`, dejando el resto permitiendo `A` o `B`. El `0.75` del conjunto vacío en el resultado es el conflicto y la masa que queda para `A` es `0.25`. Si se necesita normalizar después por la masa no vacía, considera `dstz.ds_rule`.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import conjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> result = conjunctive_rule(first, second)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)

```

## Retraer un dispositivo de un resultado conjuntivo {#usage-dstz.math.matrix.dual.de_conjunctive_rule}

[`de_conjunctive_rule` · Ver principio y parámetros](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule)

Cuando un dispositivo necesita recalibrarse, primero se puede eliminar la evidencia que contribuyó antes. Pasa a `ev1` el resultado conjuntivo que conserva el conflicto y a `ev2` la evidencia del dispositivo original. El ejemplo recupera la masa `1.0` de `A` del otro dispositivo.
Aquí `ev2` asigna `0.25` al conjunto completo, así que cada suma sobre superconjuntos es distinta de cero. Si alguna suma sobre superconjuntos es cero, aunque se conserve el conflicto puede haber varias evidencias que produzcan el mismo resultado. Si solo se guardó el resultado normalizado, la masa de conflicto original ya se perdió. En ambos casos se recomienda recalcular desde los datos originales.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> combined = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> known = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> de_conjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## Reunir los candidatos que al menos un dispositivo apoya {#usage-dstz.math.matrix.dual.disjunctive_rule}

[`disjunctive_rule` · Ver principio y parámetros](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule)

Cuando solo se puede asegurar que al menos un dispositivo es fiable y no se puede decidir cuál, se pueden conservar los candidatos que dan ambos lados. En el ejemplo, el primero elige solo `A` y el segundo elige `B` o permite ambos. Tras combinar, la masa de `{'A', 'B'}` es `1.0`, lo que indica que aún no se pueden distinguir estos dos candidatos; no se puede concluir de ello que cada uno ocupe la mitad.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import disjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> disjunctive_rule(first, second)[Element({'A', 'B'})]
1.0

```

## Restaurar la otra evidencia a partir de una unión de candidatos {#usage-dstz.math.matrix.dual.de_disjunctive_rule}

[`de_disjunctive_rule` · Ver principio y parámetros](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule)

Cuando se conocen la asignación original de una fuente y el resultado disyuntivo de ambas, se pasan en el orden «resultado, fuente conocida».
En el ejemplo la fuente conocida tiene `0.25` de masa del conjunto vacío, lo que conserva la información necesaria para distinguir la otra evidencia, por lo que se puede recuperar la masa `1.0` de `A`. Si la suma sobre subconjuntos de la fuente conocida contiene cero, es mejor conservar también el registro original.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_disjunctive_rule
>>> combined = Evidence({Element({'A'}): 0.25, Element({'A', 'B'}): 0.75})
>>> known = Evidence({Element(set()): 0.25, Element({'B'}): 0.75})
>>> de_disjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## Implementación interna

Estas funciones auxiliares se incluyen para leer el código fuente y depurar.

### Diagnosticar componentes nulos en la combinación inversa {#usage-dstz.math.matrix.dual._combine}

[`_combine` · Ver principio y parámetros](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine)

Al depurar `matrix_rule`, primero revisa los dos arreglos transformados. Coloca los valores ya combinados a la izquierda y el factor conocido a la derecha, y pasa `False`. En el ejemplo, el primer término calcula `0.5`, mientras que los dos números del segundo término son cero, así que el cero devuelto es solo un valor candidato. Si tienes la evidencia original, llama directamente a la función de combinación inversa correspondiente.

```pycon
>>> from dstz.math.backend import as_array
>>> from dstz.math.matrix.dual import _combine
>>> _combine(as_array([1, 0]), as_array([2, 0]), False).tolist()
[0.5, 0.0]

```

### Decidir si el resultado de la inversión sirve como asignación de masa {#usage-dstz.math.matrix.dual._positive_masses}

[`_positive_masses` · Ver principio y parámetros](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses)

Al comprobar el resultado de la inversión, pasa el orden original de los átomos. En el ejemplo, las dos posiciones representan el conjunto vacío y `{'A'}` respectivamente, y la distribución devuelta solo conserva la segunda, de masa `1.0`. Si un valor negativo supera la tolerancia, vuelve a revisar la matriz y el factor conocido; tomar directamente el valor absoluto cambiaría la asignación de masa.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.dual import _positive_masses
>>> _positive_masses([0, 1], ['A'])[Element({'A'})]
1.0

```

### Verificar la transformación que usa una regla de combinación {#usage-dstz.math.matrix.dual._standard_rule}

[`_standard_rule` · Ver principio y parámetros](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule)

Al depurar una regla estándar, primero usa una evidencia que solo soporte `A` como comprobación propia. La conjunción debe usar `commonality` y pasar `True`; al confirmarse dos veces `A`, el resultado debe permanecer igual. Con datos reales puedes usar directamente `conjunctive_rule` o `disjunctive_rule`, que eligen la transformación.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import _standard_rule
>>> source = Evidence({Element({'A'}): 1.0})
>>> _standard_rule(source, source, 'commonality', True) == source
True

```
