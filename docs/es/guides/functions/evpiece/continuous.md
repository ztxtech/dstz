# Representar y combinar evidencia continua con intervalos

[`dstz.evpiece.continuous` API](../../../api/evpiece/continuous.md)

## Describir un rango de medición con una distribución de extremos {#usage-dstz.evpiece.continuous.IntervalEvidence}

[`IntervalEvidence` · Ver principio y parámetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence)

Si cada medición solo da un rango, determina primero los límites inferior y superior de todos los extremos posibles y luego usa una función para describir la densidad de aparición de cada par de extremos. El ejemplo restringe los extremos a `[0, 1]`; el extremo izquierdo no puede superar al derecho, así que el área de la región factible es `0.5` y la densidad uniforme debe ser `2`.
`bel(0, 0.5)` devuelve `0.25`, lo que indica que una cuarta parte de los intervalos cae por completo en la mitad izquierda.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(0, 0.5), 6)
0.25

```

## Ajustar la precisión de integración de una densidad suave {#usage-dstz.evpiece.continuous.IntervalEvidence.\_\_init\_\_}

[`IntervalEvidence.__init__` · Ver principio y parámetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__)

Calcula primero con el valor predeterminado `panels=2` y después duplica el número de paneles para comparar si los resultados de consulta que interesan son estables.
Cada panel estima el error con Gauss–Kronrod y se subdivide de forma adaptativa. En la construcción solo se comprueban los puntos muestreados y los tres vértices, así que los picos estrechos o los valores negativos locales pueden pasar inadvertidos.
El ejemplo cambia el soporte a `[0, 2]`; el área factible de los pares de extremos pasa a ser `2` y una densidad constante de `0.5` da una masa total de `1`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 2, lambda l, r: 0.5, panels=3)
>>> round(e.bel(0, 2), 8)
1.0

```

## Distinguir la densidad de la masa del intervalo {#usage-dstz.evpiece.continuous.IntervalEvidence.density}

[`IntervalEvidence.density` · Ver principio y parámetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density)

Al comprobar una función de densidad personalizada, pasa un par de extremos. El ejemplo devuelve `2.0` en `(0.2, 0.8)`.
La densidad puede ser mayor que 1, mientras que la probabilidad de un par de extremos concreto sigue siendo cero. Para calcular la masa que cae en un rango, usa `bel`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda l, r: 2).density(0.2, 0.8)
2.0

```

## Calcular la masa totalmente contenida en el rango objetivo {#usage-dstz.evpiece.continuous.IntervalEvidence.bel}

[`IntervalEvidence.bel` · Ver principio y parámetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel)

Usa `bel` cuando todo el rango de medición deba quedar dentro de un intervalo permitido. El ejemplo consulta `[-1, 0.5]`; los extremos solo pueden estar en `[0, 1]`, así que el rango efectivo es `[0, 0.5]`. El valor `0.25` devuelto solo cuenta los intervalos con ambos extremos dentro de ese rango; los intervalos que cruzan `0.5` no se cuentan.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(-1, 0.5), 6)
0.25

```

## Calcular la masa que comparte al menos un punto con la consulta {#usage-dstz.evpiece.continuous.IntervalEvidence.pl}

[`IntervalEvidence.pl` · Ver principio y parámetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl)

Si quieres saber si un rango de medición puede contener un valor, pásalo como ambos extremos de la consulta. En el ejemplo la mitad de los intervalos cubre `0.5`, así que `pl(0.5, 0.5)` devuelve `0.5`.
Para los mismos datos, `bel(0.5, 0.5)` es cero porque una densidad continua no tiene masa concentrada en ese punto.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> ranges = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(ranges.pl(0.5, 0.5), 6), ranges.bel(0.5, 0.5)
(0.5, 0.0)

```

## Consultar la masa que contiene todo el intervalo objetivo {#usage-dstz.evpiece.continuous.IntervalEvidence.q}

[`IntervalEvidence.q` · Ver principio y parámetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q)

Usa `q` cuando una sola medición deba abarcar todos los valores de `0.25` a `0.75`. El extremo izquierdo solo puede estar en `[0, 0.25]` y el derecho en `[0.75, 1]`.
En el ejemplo la densidad es `2`, así que los intervalos válidos ocupan `2 × 0.25 × 0.25 = 0.125`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).q(0.25, 0.75), 6)
0.125

```

## Comprobar la proporción de conflicto tras la fusión {#usage-dstz.evpiece.continuous.IntervalEvidence.combine}

[`IntervalEvidence.combine` · Ver principio y parámetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine)

Cuando dos fuentes independientes tienen la misma distribución de extremos, se puede usar el mismo objeto de distribución para mostrar la fusión. En el ejemplo, un tercio de los pares de intervalos no se interseca. Con `normalize=False`, la masa no vacía sobre todo el dominio de soporte es aproximadamente `0.666667`.
Tras la normalización predeterminada ese valor es `1.0`, y `conflict` sigue mostrando el conflicto anterior a la normalización. Con conflicto alto, la precisión en coma flotante puede hacer que `conflict` aparezca como `1.0`. Combina las funciones comunes y las derivadas nivel a nivel, tomando el número de paneles mayor de las dos fuentes.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> source = IntervalEvidence(0, 1, lambda left, right: 2)
>>> raw = source.combine(source, normalize=False)
>>> normalized = source.combine(source)
>>> round(raw.bel(0, 1), 6), round(normalized.bel(0, 1), 6)
(0.666667, 1.0)
>>> round(normalized.conflict, 6)
0.333333

```

## Implementación interna

Estas funciones auxiliares se incluyen para leer el código fuente y depurar.

### Comprobar los tipos de los datos del intervalo {#usage-dstz.evpiece.continuous._finite}

[`_finite` · Ver principio y parámetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite)

Al investigar errores de extremos o de densidad, comprueba primero por separado los valores leídos. El ejemplo convierte el entero `2` en `2.0`.
Si la entrada es un indicador booleano o infinito, vuelve al registro original para averiguar la causa.

```pycon
>>> from dstz.evpiece.continuous import _finite
>>> _finite(2)
2.0

```

### Integrar sobre un solo extremo {#usage-dstz.evpiece.continuous.IntervalEvidence._integrate}

[`IntervalEvidence._integrate` · Ver principio y parámetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate)

Al depurar la integración de un extremo, comprueba primero las cotas con una función univariada que puedas calcular a mano. El ejemplo integra `x` de 0 a 1; el valor devuelto `0.5` es el área del triángulo que forman la recta y el eje horizontal.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda l, r: 2)
>>> round(e._integrate(lambda x: x, 0, 1), 8)
0.5

```

### Comprobar la densidad en los nodos de integración {#usage-dstz.evpiece.continuous.IntervalEvidence._value}

[`IntervalEvidence._value` · Ver principio y parámetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value)

El integrador ya ha determinado el orden de los extremos izquierdo y derecho, así que solo hay que comprobar el valor que devuelve la función de retorno.

```pycon
>>> from dstz import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda x, y: 6 * x)._value(0.5, 0.8)
3.0

```

### Tratar intervalos pequeños alejados de cero {#usage-dstz.evpiece.continuous.IntervalEvidence._sample}

[`IntervalEvidence._sample` · Ver principio y parámetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample)

Supongamos que el origen es una marca de tiempo muy grande. Si al sumar el desplazamiento de la medición se redondean los bits de orden inferior, recupera la variación lineal con las densidades en coordenadas adyacentes. Divide la retícula a lo largo de la diagonal de abajo a la izquierda hacia arriba a la derecha para que las muestras cumplan siempre extremo izquierdo menor o igual que extremo derecho. Para densidades con gran curvatura conviene convertir primero las marcas de tiempo a segundos relativos al punto de partida.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(1e9, 1e9 + 1, lambda x, y: 6 * (x - 1e9))
>>> round(e._sample(1e9, 0.1, 1e9, 0.2), 10)
0.6

```

### Integrar sobre el extremo izquierdo de la intersección {#usage-dstz.evpiece.continuous.IntervalEvidence._left_mass}

[`IntervalEvidence._left_mass` · Ver principio y parámetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass)

Toma `a` como origen local. La longitud del intervalo de integración viene dada directamente por la diferencia de extremos; el origen solo se suma de vuelta al pasar el intervalo a la función de densidad. Así se conservan las distancias entre nodos de los paneles incluso cuando `a` es grande.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._left_mass(0, 0.5, None), 6)
0.75

```

### Comprobar la masa de un intervalo de consulta estrecho {#usage-dstz.evpiece.continuous.IntervalEvidence._slice}

[`IntervalEvidence._slice` · Ver principio y parámetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice)

Integra directamente el primer grupo para evitar restar dos funciones comunes casi iguales. En el ejemplo se fija el extremo izquierdo en `0.25` y se integra el derecho de `0.25` a `0.75`, con lo que se obtiene la densidad frontera `1`.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._slice(0, 0.25, 0.75)[1], 6)
1.0

```

### Comprobar la densidad local tras fusiones repetidas {#usage-dstz.evpiece.continuous.IntervalEvidence._terms}

[`IntervalEvidence._terms` · Ver principio y parámetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms)

Elige extremos dentro del dominio de soporte de la intersección y usa `density` para leer el último término. La densidad sin normalizar de dos fuentes uniformes es $16x(1-y)$, que vale 1 en $(0.25,0.75)$.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(e.combine(e, False).density(0.25, 0.75), 6)
1.0

```

### Comprobar una consulta de un solo punto {#usage-dstz.evpiece.continuous._interval}

[`_interval` · Ver principio y parámetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval)

Al comprobar una consulta de un solo punto, pasa el mismo valor a ambos extremos. En el ejemplo los dos `1` se convierten en `1.0` y el intervalo sigue siendo válido. Solo se produce un error de orden cuando el extremo izquierdo supera al derecho.

```pycon
>>> from dstz.evpiece.continuous import _interval
>>> _interval(1, 1)
(1.0, 1.0)

```
