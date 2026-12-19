# Inferir distribuciones marginales a partir de relaciones multivariantes

[`dstz.evpiece.network` API](../../../api/evpiece/network.md)

## Inferir el estado de la carretera a partir de la relación entre clima y carretera {#usage-dstz.evpiece.network.infer_marginal}

[`infer_marginal` · Ver principio y parámetros](../../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal)

Empareja clima y carretera en filas según el orden de columnas, colocando en el mismo elemento focal las filas que no se pueden distinguir. En el ejemplo, tanto con lluvia como con nieve la carretera está mojada, así que al consultar solo la carretera, mojada obtiene 1.0. Si tras añadir otros informes quieres ver las proporciones contradictorias, puedes desactivar la normalización y consultar la masa del conjunto vacío.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import infer_marginal
>>> source = Evidence({Element({('雨', '湿'), ('雪', '湿')}): 1.0})
>>> infer_marginal([(('天气', '路面'), source)], ('路面',))[Element({'湿'})]
1.0

```

## Implementación interna

Estas funciones auxiliares se incluyen para leer el código fuente y depurar.

### Verificar los nombres de las columnas de variables antes de conectar tablas {#usage-dstz.evpiece.network._check_scope}

[`_check_scope` · Ver principio y parámetros](../../../api/evpiece/network.md#dstz.evpiece.network._check_scope)

Al importar una tabla de relaciones, coloca los nombres de columna en una tupla en su orden original y comprueba primero nombres duplicados y columnas en blanco. En el ejemplo, el clima y el estado de la carretera son dos nombres válidos, así que el valor devuelto es None y la comprobación es True. A continuación también hay que revisar el número y el orden de columnas de las filas de datos reales.

```pycon
>>> from dstz.evpiece.network import _check_scope
>>> _check_scope(('天气', '路况')) is None
True

```

### Combinar varios caminos que conducen a la misma relación {#usage-dstz.evpiece.network._accumulate}

[`_accumulate` · Ver principio y parámetros](../../../api/evpiece/network.md#dstz.evpiece.network._accumulate)

Al revisar la masa total de un resultado de inferencia, primero confirma si la tabla guarda masa ordinaria o masa logarítmica natural. El ejemplo escribe un camino ordinario en una tabla vacía y luego lee 0.5 de la tabla. En modo logarítmico, todos los caminos deben convertirse primero a logaritmos; sumar directamente los valores de la tabla ya no representa la masa total.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _accumulate
>>> result = Evidence()
>>> _accumulate(result, Element({(1,)}), 0.5, False)
>>> sum(result.values())
0.5

```

### Alinear las columnas comunes de dos informes de sensores {#usage-dstz.evpiece.network._join}

[`_join` · Ver principio y parámetros](../../../api/evpiece/network.md#dstz.evpiece.network._join)

La misma magnitud física en dos tablas debe usar el mismo nombre de columna y la misma unidad para poder emparejarse por valor. En el ejemplo, ambos lados solo soportan la temperatura 30; tras conectar siguen siendo la misma columna, la misma fila y masa unitaria, por lo que la comparación es True. Si los nombres de las dos columnas no coinciden, la conexión las tratará como variables distintas.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> factor = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _join(factor, factor) == factor
True

```

### Averiguar por qué una columna del mismo nombre no tiene filas coincidentes {#usage-dstz.evpiece.network._join.connect}

[`_join.connect` · Ver principio y parámetros](../../../api/evpiece/network.md#dstz.evpiece.network._join.connect)

Pasa dos informes que solo contienen la columna de temperatura a través de la función de conexión externa, conservando la masa bruta para ver el conflicto. En el ejemplo, un lado solo tiene 30 y el otro solo 31; ninguna fila satisface ambos registros, así que se obtiene el conjunto vacío. Primero revisa las unidades y la precisión de medida, y luego decide si las dos observaciones son realmente mutuamente excluyentes.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()

```

### Comprobar la masa compatible tras eliminar la última columna {#usage-dstz.evpiece.network._project}

[`_project` · Ver principio y parámetros](../../../api/evpiece/network.md#dstz.evpiece.network._project)

Cuando un grupo de variables no tiene relación con la consulta, se puede usar la tupla vacía como columnas objetivo y comprobar cuánta masa compatible queda en esta parte. En el ejemplo, la fila de temperatura 30 se convierte en la tupla vacía tras la proyección, y el conjunto que la contiene sigue teniendo masa 1.0. Distingue una relación de cero columnas con una fila de una relación vacía sin ninguna fila; esta última representa conflicto.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _project
>>> source = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _project(source, ())[1][Element({()})]
1.0

```
