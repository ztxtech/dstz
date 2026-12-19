# Experimento integral  Un pronóstico reenviado

Mañana hay un reparto al aire libre. Cambiar a un vehículo con techo cuesta 7.5 unidades de coste adicionales. Un vehículo descubierto pierde 10 si llueve y 0 si no llueve. El decisor usa BetP para calcular el coste esperado. Un radar y una estación terrestre aportan cada uno una observación, y la plataforma reenvía el registro original del radar. Si los tres mensajes se tratan como observaciones independientes, ¿cómo afecta eso a la elección de vehículo?

[![Radar report R7 arrives twice, directly and through the platform. Station report S3 arrives once.](../../assets/forwarded.png){ .lesson-figure }](../../assets/forwarded.png)

Este experimento comprueba en tres partes el efecto de las observaciones repetidas sobre la decisión.

1. Calcular el conflicto, las cotas inferior y superior de la lluvia y el coste esperado a partir de dos registros independientes.
2. Si el reenvío se cuenta como una tercera fuente independiente, ¿cambia la elección de vehículo?
3. ¿Se puede detectar a partir del vector de masa final qué mensaje es la copia?

## Paso 1  Fijar primero las fuentes y el marco

Aquí se considera que el proceso de generación de las dos observaciones originales es independiente, y el marco es lluvia y despejado. Para cada mensaje se registran en orden el canal, el número de observación original y la tabla de masas. Al deduplicar por número de observación original, comprueba primero si las tablas de masas bajo el mismo número coinciden.

```pycon
>>> from functools import reduce
>>> from dstz import Element, Evidence, Graph, bel, pl, ds_rule
>>> from dstz.evpiece import conjunctive_rule, conflict_mass
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> messages = [("雷达", "R7", radar), ("地面站", "S3", station), ("平台", "R7", radar)]
>>> unique = {}
>>> for channel, origin, observation in messages:
...     if origin in unique and unique[origin] != observation:
...         raise ValueError("同一观测出现两个版本")
...     unique[origin] = observation
>>> len(messages), len(unique)
(3, 2)
>>> raw = reduce(conjunctive_rule, unique.values())
>>> valid = reduce(ds_rule, unique.values())
>>> round(raw[Element(set())], 3), round(bel(rain, valid), 4), round(pl(rain, valid), 4)
(0.18, 0.5122, 0.8537)

```

## Paso 2  Comprobar el resultado por otra vía de cálculo

La vía dispersa interseca elementos focales. La vía vectorial ordena los valores por índice binario e implementa la conjunción mediante la multiplicación de funciones comunes. Cada una de las tres funciones de combinación de aquí recibe dos entradas. `reduce` combina primero las dos primeras y luego incorpora una tras otra las observaciones restantes. En la comparación término a término deben compararse las cuatro componentes, incluida la del conjunto vacío.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors, mass_vector
>>> frame = ["雨", "晴"]
>>> arrays = [mass_vector(m, frame) for m in unique.values()]
>>> via_vector = reduce(combine_vectors, arrays)
>>> via_vector.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> float(abs(via_vector - mass_vector(raw, frame)).max()) < 1e-12
True

```

Los dos vectores tienen la misma longitud, pero además hay que comprobar qué tiempo representa cada posición. Mantén el orden lluvia, despejado del radar y cambia solo el orden de la estación terrestre a despejado, lluvia; después recalcula la conjunción.

```pycon
>>> wrong_order = mass_vector(station, ["晴", "雨"])
>>> combine_vectors(arrays[0], wrong_order).round(4).tolist()
[0.0, 0.72, 0.0, 0.28]

```

Tras intercambiar el orden, el 0.3 que la estación terrestre asignaba a despejado se interpreta como soporte de la lluvia. Los dos términos que antes eran mutuamente excluyentes apuntan ahora al mismo resultado, y el conflicto baja de 0.18 a 0. En ese caso la masa de la lluvia es $1-0.4\times0.7=0.72$. Esto muestra que las operaciones vectoriales exigen que todas las fuentes usen el mismo orden de átomos.

## Paso 3  Rastrear el mensaje que cambia la decisión

```pycon
>>> counted_twice = ds_rule(valid, radar)
>>> for fused in (valid, counted_twice):
...     probability = betp(fused)[Element("雨")]
...     cost = probability * 10
...     print(round(probability, 4), round(cost, 2), "带顶棚" if cost > 7.5 else "敞篷")
0.6829 6.83 敞篷
0.861 8.61 带顶棚
>>> duplicate_pair = ds_rule(radar, radar)
>>> round(duplicate_pair[rain], 2), round(conflict_mass(duplicate_pair, station), 3)
(0.84, 0.252)

```

Cuando el mismo registro del radar se combina como dos evidencias independientes, la masa de la lluvia sube de 0.6 a $1-0.4^2=0.84$. Al combinar además la observación de la estación terrestre, el conflicto pasa de 0.18 a 0.252. La masa sin normalizar de la lluvia es $0.84\times0.7=0.588$, y la del conjunto completo es $0.16\times0.7=0.112$. BetP es $(0.588+0.112/2)/0.748$. Contar una vez de más el mismo registro hace que el coste esperado cruce 7.5.

## Paso 4  Leer la evidencia junto con el registro de procedencia

```pycon
>>> provenance = Graph({"R7", "S3", "雷达", "地面站", "平台"},
...                    [(origin, channel) for channel, origin, _ in messages])
>>> sorted(target for origin, target in provenance.edges if origin == "R7")
['平台', '雷达']

```

La arista del grafo registra aquí «qué registro original produjo qué mensaje». Dos instrumentos realmente independientes también podrían informar casualmente exactamente los mismos números, y el vector final no distingue esos dos casos. La deduplicación se basa en el identificador de la observación. Si incluso la relación de procedencia es incierta, se puede asignar masa a grafos de procedencia candidatos como en el [experimento de conjuntos de grafos](graphset.md), pero también hay que explicar aparte cómo se tratan las dependencias bajo cada grafo.

## Variante  Otro radar da casualmente los mismos valores

Ahora la plataforma transmite una observación independiente de otro radar, R8. Sus masas coinciden casualmente con las de R7. Reutilizando las variables de los cuatro pasos anteriores, predice las cuatro componentes y la elección de vehículo en este caso.

```pycon
>>> independent = {**unique, "R8": Evidence({rain: 0.6, sky: 0.4})}
>>> raw_three = reduce(conjunctive_rule, independent.values())
>>> vectors = [mass_vector(m, frame) for m in independent.values()]
>>> vector_three = reduce(combine_vectors, vectors)
>>> len(independent), vector_three.round(4).tolist()
(3, [0.252, 0.588, 0.048, 0.112])
>>> float(abs(vector_three - mass_vector(raw_three, frame)).max()) < 1e-12
True
>>> fused_three = reduce(ds_rule, independent.values())
>>> cost_three = 10 * betp(fused_three)[Element("雨")]
>>> round(cost_three, 2), "带顶棚" if cost_three > 7.5 else "敞篷"
(8.61, '带顶棚')

```

Esta vez el coste coincide exactamente con el 8.61 calculado en el paso 3 cuando se contó mal la copia. La diferencia hay que buscarla en los registros de adquisición. R8 tiene su propio proceso de medición, mientras que el reenvío de R7 por la plataforma solo añade un canal de transmisión. En la práctica, aunque los identificadores sean distintos, hay que comprobar si dos dispositivos comparten datos anteriores.

## Avanzado  Cuando el grafo de procedencia también es incierto, cuándo cambiar de vehículo {#uncertain-source}

La plataforma perdió el número de observación. El registro solo admite dos interpretaciones: reenviar R7 o una observación independiente de R8. Para decidir, hay que estimar la probabilidad de que el mensaje de la plataforma provenga de R8 y encontrar la probabilidad crítica en la que cambia la elección de vehículo.

Estimar la probabilidad de la fuente requiere registros de adquisición o un modelo adicionales. Primero se calcula la probabilidad crítica. Usa `provenance` de arriba para el caso de reenvío y construye otro grafo para R8. Toma estos dos grafos como casos completos mutuamente excluyentes y exhaustivos, y la masa de cada uno es la probabilidad asignada a ese caso tras leer los registros. Bajo cada grafo se usan los costes esperados condicionales ya calculados.

```pycon
>>> independent_graph = Graph({"R7", "S3", "R8", "雷达", "地面站", "平台"},
...                           [("R7", "雷达"), ("S3", "地面站"), ("R8", "平台")])
>>> copy_case, new_case = Element(provenance), Element(independent_graph)
>>> cost_two = 10 * betp(valid)[Element("雨")]
>>> costs = {copy_case: cost_two, new_case: cost_three}
>>> for p in (0.3, 0.4):
...     scenarios = Evidence({copy_case: 1 - p, new_case: p})
...     expected = sum(weight * costs[case] for case, weight in scenarios.items())
...     print(p, round(expected, 2), "带顶棚" if expected > 7.5 else "敞篷")
0.3 7.36 敞篷
0.4 7.54 带顶棚

```

Sea $p$ la probabilidad del caso R8. El coste esperado del vehículo descubierto es $(1-p)C_2+pC_3$, donde $C_2$ y $C_3$ provienen de dos y tres observaciones independientes, respectivamente. Igualándolo a 7.5 y usando los costes sin redondear se obtiene el punto crítico.

[![The expected costs cross at a probability of 0.3767 that the platform has an independent observation.](../../assets/vehicle-cost.png){ .lesson-figure }](../../assets/vehicle-cost.png)

```pycon
>>> threshold = (7.5 - cost_two) / (cost_three - cost_two)
>>> round(threshold, 4)
0.3767

```

Cuando $p$ es exactamente igual al valor crítico sin redondear, los dos vehículos tienen el mismo coste esperado. El código anterior mantiene el vehículo descubierto cuando empatan.

**Decisión por intervalos.** Si el registro solo puede acotar $p$ a $[0.3,0.4]$, este intervalo cruza el punto crítico. Cada vehículo es más barato para una parte de las probabilidades compatibles. Si se adopta el criterio de [minimizar la pérdida esperada en el peor caso](decisions.md), el peor coste del vehículo descubierto es aproximadamente 7.54 mientras que el del vehículo con techo es siempre 7.5, así que se elige el vehículo con techo. Si después se confirma que $p$ es como mucho 0.3, el vehículo descubierto es más barato en todo el intervalo.

Aquí se ponderan y promedian los costes bajo los dos grafos. Si en cambio se tomara directamente la [intersección de los dos grafos](graphset.md#partial-graphs), desaparecerían las dos aristas que apuntan a la plataforma y solo quedarían los registros comunes, sin poder leer de ahí qué coste debe usarse.

**Tres cosas que comprobar al leer el código fuente.** [Cómo se acumula la conjunción](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals), [cómo se multiplican e invierten los vectores](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors) y [cómo trata BetP el conjunto vacío](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation). Para revisar implementaciones de otras investigaciones, continúa con [artículos originales y experimentos de reproducción](../../development/validation.md).

## Recursos relacionados {#resources}

La [lección 2 de BFTA 2025 · Medir inconsistencia](https://www.bfasociety.org/BFTA2025/index.html#programme) ofrece apuntes públicos. Cuenta una vez el informe reenviado por la plataforma y luego dos veces. Compara cómo cambian la masa del conjunto vacío y la acción final.

## Referencias (References) {#references}

1. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
2. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
3. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.

[Leer el linaje de investigación según los debates](traditions.md) · [Guía de lectura capítulo por capítulo de la colección clásica](classics.md) · [Ruta de aprendizaje](index.md)
