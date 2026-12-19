# Comparar y manejar el conflicto

[`dstz.evpiece.fusion` API](../../../api/evpiece/fusion.md)

## Comprobar si dos fuentes son completamente mutuamente excluyentes {#usage-dstz.evpiece.fusion.conflict_mass}

[`conflict_mass` · Ver principio y parámetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass)

Antes de elegir una combinación normalizada, alinea primero la codificación de las clases y calcula la masa de conflicto.
En el ejemplo, una fuente solo admite la clase 1 y la otra solo la clase 2; el 1.0 devuelto indica que no hay masa compatible.
En ese caso la conjunción normalizada no tiene denominador utilizable: se pueden revisar las observaciones o elegir explícitamente una regla que conserve el conflicto.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conflict_mass
>>> conflict_mass(Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0}))
1.0

```

## Devolver a todos los candidatos los juicios que no se pueden reconciliar {#usage-dstz.evpiece.fusion.yager_rule}

[`yager_rule` · Ver principio y parámetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule)

Si al contradecirse los informes se quiere reconsiderar todas las clases, pasa el marco completo, incluidas las clases que ninguno de los dos informes menciona.
En el ejemplo, las clases 1 y 2 están en conflicto total, así que el conjunto total que contiene 1, 2 y 3 obtiene 1.0.
Si se omite el marco, la clase 3 no aparecerá en el resultado.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import yager_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> yager_rule(a, b, {1, 2, 3})[Element({1, 2, 3})]
1.0

```

## Limitar la discrepancia a los candidatos que entran en conflicto {#usage-dstz.evpiece.fusion.dubois_prade_rule}

[`dubois_prade_rule` · Ver principio y parámetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule)

Cuando los dos informes pueden reducir el rango de candidatos pero difieren sobre la clase concreta, se pueden conservar todas las opciones propuestas por ese par de informes.
En el ejemplo, las clases 1 y 2 son mutuamente excluyentes y el conjunto que forman obtiene 1.0.
Aunque el catálogo tenga además la clase 3, este par en conflicto no la trae a los candidatos.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import dubois_prade_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> dubois_prade_rule(a, b)[Element({1, 2})]
1.0

```

## Repartir el conflicto de dos informes según su apoyo original {#usage-dstz.evpiece.fusion.pcr5_rule}

[`pcr5_rule` · Ver principio y parámetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

Cuando se quiere que la masa en disputa vuelva a los juicios originales, conserva la masa original que cada fuente da a cada elemento focal.
En el ejemplo, los dos lados apoyan con 1.0 a clases distintas y tienen el mismo peso, así que la clase 1 recibe 0.5
y la otra mitad va a la clase 2. Si participan tres o más fuentes a la vez, hay que pasarlas todas juntas a la regla multivariante.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr5_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr5_rule(a, b)[Element({1})]
0.5

```

## Tratar a la vez varios informes de clasificación que se contradicen {#usage-dstz.evpiece.fusion.pcr6_rule}

[`pcr6_rule` · Ver principio y parámetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule)

Pasa todas las fuentes que deben contar a la vez para que la fusión por pares no cambie el reparto.
En el ejemplo, dos informes solo apoyan la clase 1 y el otro solo la clase 2; por eso el primero recibe dos tercios
y la comparación es True. Pasar dos veces el mismo informe también lo cuenta una vez más, así que hay que revisar los registros duplicados antes de usarla.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr6_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr6_rule(left, left, right)[Element({1})] == 2 / 3
True

```

## Ajustar el peso de la intersección y de la unión según el grado de conflicto {#usage-dstz.evpiece.fusion.florea_rule}

[`florea_rule` · Ver principio y parámetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule)

Esta regla sirve cuando se quiere conservar el juicio común si los informes coinciden y ampliar el rango de candidatos si discrepan mucho.
En el ejemplo, los dos informes están en conflicto total: la parte de la intersección baja a peso cero y la unión de las clases 1 y 2 obtiene 1.0.
Si las etapas posteriores deben elegir una sola clase, hace falta además un criterio de decisión.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import florea_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> florea_rule(left, right)[Element({1, 2})]
1.0

```

## Establecer una línea base de promedio con igual peso para varios informes de clasificación {#usage-dstz.evpiece.fusion.mean_rule}

[`mean_rule` · Ver principio y parámetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule)

Alinea las clases de todos los informes y pasa cada fuente una vez; un elemento focal ausente en una fuente cuenta como cero.
El ejemplo solo da un informe, así que la masa de la clase 1 sigue siendo 1.0, lo que permite comprobar la forma de las claves.
Si se añade un informe que solo apoya la clase 2, las dos clases se reparten por mitad.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import mean_rule
>>> mean_rule(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```

## Medir la diferencia entre dos informes con clases compuestas {#usage-dstz.evpiece.fusion.jousselme_distance}

[`jousselme_distance` · Ver principio y parámetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance)

Al comparar la salida de dos métodos, conserva los elementos focales compuestos y unifica los identificadores de clase, de modo que los conjuntos solapados reflejen su similitud.
En el ejemplo, la distancia de un informe consigo mismo es 0.0, útil como comprobación de coherencia.
Al comparar varios informes, se pueden ordenar las distancias de menor a mayor para encontrar el resultado más cercano al informe de referencia.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import jousselme_distance
>>> a = Evidence({Element(1): 1.0})
>>> jousselme_distance(a, a)
0.0

```

## Reducir el conjunto de candidatos con una condición ya confirmada {#usage-dstz.evpiece.fusion.conditioning}

[`conditioning` · Ver principio y parámetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning)

Solo se usa como evento condicionante una información nueva que se puede tratar como hecho cierto.
En el ejemplo, el informe original admite 1 o 2; tras confirmar el evento 1, la masa del punto 1 pasa a ser 1.0.
Si la condición no se intersecta con ningún elemento focal de masa positiva, hay que revisar el origen de la condición, pues no se puede normalizar directamente.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conditioning
>>> conditioning(Evidence({Element({1, 2}): 1.0}), 1)[Element({1})]
1.0

```

## Implementación interna

Estas funciones auxiliares se incluyen para leer el código fuente y depurar.

### Comprobar el formato de una evidencia de mundo cerrado antes de fusionar {#usage-dstz.evpiece.fusion._closed}

[`_closed` · Ver principio y parámetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed)

Al importar un informe de clasificación, comprueba primero que todas las clases posibles están dentro del marco y que el conjunto vacío no tiene masa positiva.
En el ejemplo se introduce el escalar 1 y se consulta después con el conjunto de un elemento; aún se lee 1.0.
Si el informe original asigna masa al conjunto vacío, primero hay que entender qué representa esa masa antes de decidir si se aplican las reglas de mundo cerrado.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import _closed
>>> _closed(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```
