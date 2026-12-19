# Descuento y conversión a probabilidad

[`dstz.evpiece.single` API](../../../api/evpiece/single.md)

## Repartir entre las clases individuales el soporte de eventos compuestos {#usage-dstz.evpiece.single.pignistic_probability_transformation}

[`pignistic_probability_transformation` · Ver principio y parámetros](../../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation)

Cuando necesites calcular el beneficio esperado de cada clase, puedes repartir primero por igual la masa de cada elemento focal compuesto entre sus miembros.
En el primer ejemplo, A ya tiene 0.4 y recibe además 0.3, por lo que A y B obtienen 0.7 y 0.3, respectivamente.
El segundo ejemplo elimina primero 0.8 de conflicto; A representa 1.0 del resto, y al informar el resultado debe indicarse cuánto conflicto se eliminó.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import pignistic_probability_transformation
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> {str(k): round(v, 2) for k, v in pignistic_probability_transformation(ev).items()}
{'A': 0.7, 'B': 0.3}
>>> source = Evidence({Element(set()): 0.8, Element('A'): 0.2})
>>> pignistic_probability_transformation(source, normalize_conflict=True)[Element('A')]
1.0

```

## Organizar las categorías que han aparecido en los informes existentes {#usage-dstz.evpiece.single.get_fod}

[`get_fod` · Ver principio y parámetros](../../../api/evpiece/single.md#dstz.evpiece.single.get_fod)

Al importar datos, comprueba primero si las categorías compuestas se representan como conjuntos. En el ejemplo, el conjunto da dos categorías, A y B, mientras que la cadena AB da una sola categoría. Si el catálogo de negocio tiene además categorías que nunca han aparecido, las operaciones que más adelante necesiten el marco completo deben usar directamente el catálogo de negocio.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import get_fod
>>> sorted(get_fod(Evidence({Element({'A', 'B'}): 1.0})))
['A', 'B']
>>> sorted(get_fod(Evidence({Element('AB'): 1.0})))
['AB']

```

## Reducir el soporte puntual según la confiabilidad de la fuente {#usage-dstz.evpiece.single.shafer_discounting}

[`shafer_discounting` · Ver principio y parámetros](../../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting)

Si decides conservar el ochenta por ciento del soporte de una fuente, fija la fiabilidad en 0.8 y comprueba que el conjunto completo contenga todas las categorías posibles.
En el ejemplo, A baja de 0.6 a 0.48; la masa original del conjunto completo se escala y luego se suma 0.2, de modo que queda en 0.52.
La parte añadida representa que aún no puede determinarse la categoría y no debe atribuirse por completo a B.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import shafer_discounting
>>> ev = Evidence({Element({'A'}): 0.6, Element({'A', 'B'}): 0.4})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in shafer_discounting(ev, 0.8).items())
[(['A'], 0.48), (['A', 'B'], 0.52)]

```

## Ver cuánto soporte compatible recibe cada categoría {#usage-dstz.evpiece.single.contour_transformation}

[`contour_transformation` · Ver principio y parámetros](../../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation)

Para filtrar las categorías ya excluidas por los informes, revisa una a una la plausibilidad puntual.
En el ejemplo, el informe solo apoya el rojo; al consultar con el conjunto unitario que contiene red se obtiene 1.0.
Si varias categorías aparecen juntas en un mismo elemento focal, las lecturas pueden ser altas a la vez; no deben sumarse directamente como probabilidad total.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import contour_transformation
>>> contour_transformation(Evidence({Element('red'): 1.0}))[Element({'red'})]
1.0

```

## Asignar probabilidad proporcional al soporte compatible de cada categoría {#usage-dstz.evpiece.single.plausibility_transformation}

[`plausibility_transformation` · Ver principio y parámetros](../../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation)

Cuando quieras que cada miembro de un elemento focal compuesto aporte primero todo su soporte, calcula las plausibilidades puntuales y normalízalas después en conjunto.
En el ejemplo, A tiene plausibilidad 1 y B tiene 0.5, por lo que la probabilidad de A es aproximadamente 0.667.
Al consultar el valor se usa una clave que envuelve el escalar A, distinta de la clave de conjunto que se usa al consultar la función de contorno.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import plausibility_transformation
>>> source = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> round(plausibility_transformation(source)[Element('A')], 3)
0.667

```

## Comparar los pesos transformados de elementos focales de distinto tamaño {#usage-dstz.evpiece.single.temperature_transformation}

[`temperature_transformation` · Ver principio y parámetros](../../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation)

Cuando un elemento puntual y uno compuesto tienen la misma masa y quieres destacar el elemento focal cuyo soporte queda más concentrado tras repartirlo entre el número de subconjuntos, elige un exponente mayor que 1.
En el ejemplo, los dos elementos focales ocupan al principio la mitad cada uno; con exponente 2, el punto A ocupa 0.75 y el elemento compuesto 0.25.
Aquí 0.75 sigue siendo masa de elemento focal; para obtener probabilidades de clase aún hace falta una transformación de probabilidad.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import temperature_transformation
>>> ev = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in temperature_transformation(ev, 2.0).items())
[(['A'], 0.75), (['A', 'B'], 0.25)]

```

## Calcular la plausibilidad de una proposición a partir de registros ternarios {#usage-dstz.evpiece.single.ternary_mass}

[`ternary_mass` · Ver principio y parámetros](../../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass)

Cada registro usa el mismo conjunto de vértices y asigna a cada uno verdadero, falso o semiverdadero. Proyecta primero estos registros a conjuntos y luego usa `pl` para acumular la masa que interseca el objetivo. Ninguna de las dos filas siguientes excluye A.

```pycon
>>> from dstz import Element, Evidence, Graph, pl
>>> from dstz.evpiece import ternary_mass
>>> both = Graph('AB', features={'A': 1, 'B': 1})
>>> missing = Graph('AB', features={'A': 0, 'B': 1})
>>> projected = ternary_mass(Evidence({Element(both): 0.4, Element(missing): 0.6}))
>>> pl(Element('A'), projected)
1.0

```
