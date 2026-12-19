# Calcular entropía, contenido de información y momentos

[`dstz.math.stat.moment` API](../../../../api/math/stat/moment.md)

## Calcular la media ponderada del cuadrado de la cantidad de información {#usage-dstz.math.stat.moment.high_order_moment}

[`high_order_moment` · Ver principio y parámetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment)

Para dar más peso en la estadística a los elementos focales con mayor cantidad de información, elige la cantidad de información como función de valores y fija el orden en 2.
En el ejemplo, las cantidades de información de los tres elementos focales son 1, 2 y 2; al elevar al cuadrado el número de bits y ponderar por la masa se obtiene 2.5.
Si interesa la fluctuación de la cantidad de información alrededor de la media, usa information_var, que resta primero la media.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import high_order_moment, information_content
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> high_order_moment(ev, information_content, 2)
2.5
>>> high_order_moment({}, information_content, 1)
0

```

## Medir la incertidumbre mientras las clases candidatas aún no se distinguen {#usage-dstz.math.stat.moment.deng_entropy}

[`deng_entropy` · Ver principio y parámetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy)

Cuando un registro solo puede establecer que la clase está entre A y B, pon toda la masa en el conjunto que contiene a ambos.
Este conjunto tiene tres subconjuntos no vacíos, así que incluso con un solo elemento focal la entropía de Deng sigue siendo de aproximadamente 1.585 bits.
Antes de pasarlo, elimina las entradas de masa cero; de lo contrario se produce un error al calcular la cantidad de información de un solo elemento focal.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import deng_entropy
>>> round(deng_entropy({Element({'A', 'B'}): 1.0}), 4)
1.585
>>> deng_entropy({})
0

```

## Calcular directamente la entropía de Deng máxima según el número de átomos {#usage-dstz.math.stat.moment.max_deng_entropy}

[`max_deng_entropy` · Ver principio y parámetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy)

Para comparar la entropía de una evidencia de conjuntos con la cota teórica, pasa el número de átomos de todo el marco.
Tres átomos corresponden a 19 estados de igual masa. Si también se necesita la masa óptima de cada conjunto,
se puede llamar a `max_deng_entropy_distribution` en un marco pequeño.

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy
>>> [round(max_deng_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 2.3219, 4.2479]

```

## Comparar cuán dispersa está la masa entre distintos elementos focales {#usage-dstz.math.stat.moment.shannon_entropy}

[`shannon_entropy` · Ver principio y parámetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy)

Si solo interesan cuántas opciones distintas reciben masa y si el reparto es uniforme, trata cada opción como una clave.
En el ejemplo siguiente, dos clases únicas ocupan la mitad cada una y la entropía es de 1 bit.
Si se pone toda la masa en el mismo conjunto que contiene las dos clases, aquí queda una sola opción y la entropía baja a cero.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import shannon_entropy
>>> shannon_entropy({Element('A'): 0.5, Element('B'): 0.5})
1.0

```

## Cuantificar cuántas opciones deja todavía cada elemento de evidencia {#usage-dstz.math.stat.moment.nonspecificity}

[`nonspecificity` · Ver principio y parámetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity)

Cuando un anotador solo puede dar un conjunto de etiquetas alternativas, pon esas etiquetas en el mismo conjunto y conserva la masa total de este grupo de etiquetas.
En el ejemplo, toda la masa apunta a un conjunto de dos opciones y la no especificidad es de 1 bit.
Si se divide en dos clases únicas con la mitad cada una, cada evidencia deja una sola opción y este indicador pasa a cero.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import nonspecificity
>>> nonspecificity({Element({'A', 'B'}): 1.0})
1.0

```

## Evaluar la incertidumbre de la evidencia de ordenación {#usage-dstz.math.stat.moment.rps_entropy}

[`rps_entropy` · Ver principio y parámetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy)

Al registrar un resultado de ordenación, guarda el orden en una tupla y asigna masas a órdenes distintos.
En el ejemplo, toda la masa recae en la tupla en que A va antes que B; estos dos átomos forman dos permutaciones de un elemento y dos permutaciones completas.
Los cuatro estados internos corresponden a 2 bits, y no hace falta dividir a mano este registro en cuatro.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import rps_entropy
>>> rps_entropy({Element(('A', 'B')): 1.0})
2.0

```

## Calcular la cota superior de entropía cuando se conserva el orden de las permutaciones {#usage-dstz.math.stat.moment.max_rps_entropy}

[`max_rps_entropy` · Ver principio y parámetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy)

Pasa el número total de átomos que pueden participar en la ordenación. Con tres átomos, el número de estados internos agrupados por longitud suma
`3 × 1 + 6 × 4 + 6 × 15 = 117`. Para ver la masa óptima de cada orden,
se puede llamar a `max_rps_entropy_distribution` en un marco pequeño.

```pycon
>>> from dstz.math.stat.moment import max_rps_entropy
>>> [round(max_rps_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 3.3219, 6.8704]

```

## Comprobar cuánto difieren las cantidades de información de distintos elementos focales {#usage-dstz.math.stat.moment.information_var}

[`information_var` · Ver principio y parámetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

Al comparar dos distribuciones de cantidad media de información parecida, comprueba primero que cada masa total sume 1 y luego compara la varianza de la información.
En el ejemplo, las cantidades de información de las tres clases únicas son 1, 2 y 2 bits, y las tres difieren en medio bit de la media ponderada 1.5, así que la varianza es 0.25 bits al cuadrado.
Un mapeo vacío también devuelve cero, así que al ver una varianza cero hay que confirmar primero que la entrada contiene datos.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_var
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> information_var(ev)
0.25
>>> information_var({})
0

```

## Comparar la cantidad de información de un evento de una sola clase y de un evento ordenado {#usage-dstz.math.stat.moment.information_content}

[`information_content` · Ver principio y parámetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_content)

Primero determina qué estados internos hay que contar y luego pasa la masa de ese elemento focal en la distribución original.
Con la misma masa 0.5, la clase única A solo tiene un estado interno y su cantidad de información es de 1 bit.
Si para A y B ordenados se elige un generador de permutaciones, los cuatro estados internos elevan la cantidad de información a 3 bits; usar el conjunto de partes predeterminado omitiría un orden.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_content
>>> information_content(Element('A'), 0.5)
1.0
>>> from dstz.element.permutation import permutation_set
>>> information_content(Element(('A', 'B')), 0.5, event_generator=permutation_set)
3.0

```

## Encontrar los elementos focales cuya cantidad de información supera la media de la distribución {#usage-dstz.math.stat.moment.central_information_content}

[`central_information_content` · Ver principio y parámetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content)

Toma el elemento focal y su masa de la misma asignación de masas y conserva la distribución completa para calcular la media.
Con una sola clase única, la desviación es cero. En el segundo ejemplo, la cantidad de información de A es de 1 bit, inferior a la media de 1.5, así que el resultado es menos 0.5 bits.
Para elegir las entradas con cantidad de información superior a la media, basta con conservar los elementos focales con desviación positiva.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import central_information_content
>>> central_information_content(Element('A'), 1, {Element('A'): 1})
0.0
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> central_information_content(Element('A'), 0.5, ev)
-0.5

```

## Implementación interna

Estas funciones auxiliares se incluyen para leer el código fuente y depurar.

### Comprobar el rango de entrada de la entropía máxima {#usage-dstz.math.stat.moment._check_frame_size}

[`_check_frame_size` · Ver principio y parámetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size)

Cuenta los átomos distintos de los datos antes de calcular la cota superior. Con un solo átomo todavía hay un estado factible;
un marco vacío no tiene ningún elemento focal no vacío al que asignar masa positiva.

```pycon
>>> from dstz.math.stat.moment import _check_frame_size
>>> _check_frame_size(1) is None
True

```

### Revisar las entradas de masa cero omitidas al calcular entropías {#usage-dstz.math.stat.moment._positive_items}

[`_positive_items` · Ver principio y parámetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items)

Al depurar funciones estadísticas, recorre este generador interno para ver qué entradas participan realmente en la suma.
En el ejemplo, A tiene masa cero y en la salida solo queda B con masa 1; un mapeo vacío no produce ninguna entrada.
Para revisar todos los datos hay que recorrerlo hasta el final: los valores ilegales de entradas posteriores solo se informan cuando se leen.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import _positive_items
>>> ev = {Element('A'): 0.0, Element('B'): 1.0}
>>> [(key.value, mass) for key, mass in _positive_items(ev)]
[('B', 1.0)]
>>> list(_positive_items({}))
[]

```

### Comprobar el número de estados internos de un elemento focal de permutación {#usage-dstz.math.stat.moment._rps_state_count}

[`_rps_state_count` · Ver principio y parámetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count)

Pasa el número de átomos distintos del elemento focal. Tres átomos pueden formar 3 permutaciones de un elemento,
6 permutaciones de dos elementos y 6 permutaciones completas, 15 en total.

```pycon
>>> from dstz.math.stat.moment import _rps_state_count
>>> [_rps_state_count(k) for k in range(4)]
[0, 1, 4, 15]

```
