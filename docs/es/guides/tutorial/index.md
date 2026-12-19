---
title: Aprender teoría de la evidencia haciendo · Teoría de Dempster–Shafer y práctica en Python
description: Empieza con dos pronósticos que dan la misma probabilidad de lluvia, calcula a mano funciones de creencia y fusiona evidencia en conflicto, y luego implementa en Python la fusión multivista. El curso ofrece ejemplos, ejercicios y guías de lectura de artículos.
image: assets/two-stations.png
---

# Aprender teoría de la evidencia haciendo

Dos estaciones meteorológicas pronostican un 50 % de probabilidad de lluvia para mañana. ¿Distinguen lluvia y no lluvia con la misma capacidad? Compara primero los dos registros usados para generar los pronósticos. En la tabla, los valores de cada fila suman 1 y cada columna indica el apoyo asignado al juicio correspondiente, llamado **masa**.

| Estación meteorológica | Apoya explícitamente la lluvia | Apoya explícitamente que no llueva | Solo dice que ambas son posibles |
| --- | ---: | ---: | ---: |
| A | 0.5 | 0.5 | 0 |
| B | 0 | 0 | 1 |

Ambas estaciones reparten por igual la masa de la última columna entre lluvia y no lluvia. La estación A obtiene $0.5+0/2=0.5$ y la estación B obtiene $0+1/2=0.5$. Si solo se puede añadir una observación más, ¿en qué estación queda masa sin asignar a un estado concreto del tiempo?

[![Ambas estaciones informan una probabilidad de 0.5. Las probabilidades compatibles con lluvia son 0.5 en A y de 0 a 1 en B.](../../assets/two-stations.png){ .lesson-figure }](../../assets/two-stations.png)

Asignar toda la última columna a que no llueva da la cota inferior de la probabilidad de lluvia. Asignarla toda a la lluvia da la cota superior. El segmento bajo la banda de color de la figura muestra el rango entre esas dos cotas. En la estación A los dos extremos coinciden; en la estación B el intervalo cubre todos los valores de 0 a 1.

La diferencia entre los dos 50 % no está en el último número, sino en el registro que lo generó. El registro de la estación A escribe «lluvia» y «despejado» por separado; el de la estación B solo escribe «una de las dos». Una probabilidad puntual conserva el resultado de ese reparto equitativo, pero pierde hasta qué nivel puede distinguir el registro, es decir, la resolución de la evidencia. Una vez comprimida la resolución en un solo número, varias preguntas dejan de tener respuesta: si ambos son 50 %, ¿cuál es más fiable? (unidades 5 y 8); si los dos registros parecen coincidir, ¿se corroboran de verdad o solo se repartieron por igual hasta el mismo número? (unidades 7 y 12); en la conclusión combinada, ¿cuánto proviene de las observaciones y cuánto es solo que «algunas posibilidades quedaron excluidas»? (unidad 4); por último, ¿basta ese número para ordenar las acciones o hay que conservar los dos extremos? (unidad 6). Todas estas respuestas están escritas en la estructura del registro y dejan de conservarse tras el reparto equitativo.

Llevar la masa a conjuntos de candidatos equivale a volver a guardar la resolución en el registro: cada conjunto de candidatos registra su propio apoyo, y el último número pasa a ser el total de esos apoyos repartidos por igual entre los miembros de cada conjunto. El costo es que el registro pasa de una fila de números a una tabla de subconjuntos, los apoyos de dos fuentes ya no pueden sumarse directamente y el mismo elemento focal entra a la vez en las cotas de varias consultas (por ejemplo, $\{雨,晴\}$ cuenta tanto en $\operatorname{Bel}(\Omega)$ como en $\operatorname{Pl}(\{雨\})$), así que Bel no es aditivo y debe leerse junto con Pl en pares. Las unidades siguientes abordan uno por uno los problemas que trae ese costo.

Con una tabla de subconjuntos, lo primero es leer cuánto apoyo recibe un conjunto: la suma de las masas de los conjuntos contenidos en él da la cota inferior, y la suma de los conjuntos con intersección da la cota superior. El costo es que leer cada cota obliga a recorrer la tabla de subconjuntos: Bel recorre los subconjuntos de A y Pl recorre los elementos focales que intersecan A (unidad 1). Una vez leídas las acumulaciones no se distingue cada término; para reconstruir las masas a partir de las cotas hace falta una inversión (unidad 2). Las cotas solo valen para este registro; después de que ocurre un evento conocido, el condicionamiento combina ese mensaje con la evidencia original y recalcula toda la tabla (unidad 3).

Una sola evidencia solo da cotas; para usar dos fuentes juntas hay que combinarlas: la combinación agrega por intersección las masas de ambos lados, y la parte que no encaja se normaliza metiéndola en el denominador (unidad 4). Esa parte que entra en el denominador no puede simplemente descartarse, y las fuentes repetidas tampoco pueden contarse dos veces: el destino de la masa de conflicto, la fiabilidad de las fuentes y la masa del conjunto vacío en el mundo abierto deben explicarse por separado (unidad 5). Las cotas tampoco permiten ordenar acciones; hay que comprimirlas en una capa de probabilidad comparable, y los criterios de decisión hacen ese paso (unidad 6).

Hasta aquí, las masas las han dado personas o reglas. Cuando solo hay verosimilitudes, reglas de expertos, muestras o salidas de red, construir las masas se vuelve un problema en sí mismo: consonancia y posibilidad, bases de reglas multi-atributo, tablas de relaciones multivariadas, vecinos cercanos y prototipos, y aprendizaje profundo evidencial ofrecen cada uno una construcción (unidades 7 a 11); además, tras construir las masas hay que medir por separado el conflicto y la no especificidad (unidad 12).

El conjunto como portador no contiene orden ni estructura, así que los elementos focales deben ampliarse a conjuntos de permutaciones y conjuntos de grafos (unidad 13); tras combinar no se recuperan los factores individuales, los propios parámetros son inciertos y las lecturas se acoplan a los estados mediante relaciones de pista (unidades 14 a 16). El número de elementos focales crece de forma exponencial con el número de átomos, así que la combinación exacta no puede completarse y toman el relevo los supuestos jerárquicos y el muestreo (unidades 17 y 18). Cuando los elementos focales son intervalos, el emparejamiento pasa de finito a no numerable (unidad 19); en el caso finito, el emparejamiento por intersección ya crece con el cuadrado del número de elementos focales, y llevar la conjunción al lado de la función común permite cambiarlo por una multiplicación término a término (unidades 2 y 20). Por último se vuelve a la estructura misma: las rutas deben poder guardarse y recuperarse término a término, y los distintos juicios sobre un mismo grafo deben guardarse por separado (unidades 21 y 22).

Para leer las unidades posteriores solo hacen falta dos cosas: conceptos básicos de probabilidad, como probabilidad condicional, independencia y esperanza, y cortar y sumar arreglos de NumPy. No hace falta haber estudiado antes análisis funcional ni teoría de la medida; donde aparece una integral se indican la variable de integración y el dominio de soporte, de modo que pueda recalcularse por definición.

## Comprobar las cotas de probabilidad con Python

Ejecuta `python -m pip install -e .` en la raíz del repositorio y abre Python. Escribe en orden el código situado tras `>>>`; el indicador de continuación `...` también puede omitirse. Empieza cada página en una sesión nueva y ejecuta el código de la página sección por sección. Los ejercicios básicos solo usan NumPy y DSTZ. Las [instrucciones de instalación](../index.md) enumeran las extensiones necesarias para trazado, entrenamiento y otros backends.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> rain, dry = Element({"雨"}), Element({"晴"})
>>> sky = Element({"雨", "晴"})
>>> first = Evidence({rain: 0.5, dry: 0.5})
>>> second = Evidence({sky: 1.0})
>>> [(float(bel(rain, m)), float(pl(rain, m))) for m in (first, second)]
[(0.5, 0.5), (0.0, 1.0)]

```

Cada par da, en ese orden, la cota inferior y la superior de la probabilidad de lluvia. En la estación A el intervalo tiene anchura 0 y en la estación B, anchura 1. Si el objetivo es distinguir mejor los dos estados del tiempo, conviene dar primero más observaciones a la estación B. La regla del reparto equitativo da un número utilizable para decidir, pero también hace desaparecer de ese número la diferencia de capacidad de distinción entre los dos registros.

Para explicar los dos extremos de la estación B a partir del código, lee primero [cómo consultar el apoyo](../functions/math/func.md) y después abre el código fuente de [bel](../../api/math/func.md#dstz.math.func.bel) y [pl](../../api/math/func.md#dstz.math.func.pl). En el ejemplo, «晴» representa todos los casos sin lluvia. El único conjunto de candidatos de la estación B, `{雨, 晴}`, contiene los dos estados del tiempo y no permite determinar si llueve, por eso `bel` suma 0. Este conjunto tiene intersección con `{雨}`, así que la lluvia sigue siendo posible y `pl` suma toda la masa, 1.

Al leer directamente el Markdown del repositorio, también puedes escribir `import inspect` en la sesión de Python anterior y luego ejecutar `print(inspect.getsource(bel))` para ver la función que realmente se llama en tu máquina. Para comprobar uno por uno todas las entradas y salidas esperadas de una página, ejecuta el comando siguiente en la raíz del repositorio, cambiando `lab.md` por cualquier archivo de unidad que contenga ejemplos de Python.

```bash
python -m doctest -v docs/guides/tutorial/lab.md
```

La secuencia de unidades ordenada por dependencias al principio es una línea recta; las tres tablas siguientes no cambian esa línea, solo cambian el punto de entrada: elegir un camino según el objetivo da un punto de partida para obtener cuanto antes un resultado comprobable, buscar experimentos según la rama de investigación reagrupa las unidades por dirección, y el autoestudio en orden devuelve la línea a los números de unidad y enumera la pregunta que responde cada unidad y su implementación correspondiente. Salvo la fila «escribir una revisión o preparar un seminario», que apunta a tres páginas guía fuera de la secuencia de unidades, todos los demás puntos de partida caen sobre esta línea.

## Elegir un camino según el objetivo

| Desde dónde empezar | Orden sugerido | Resultado que puedes comprobar por tu cuenta al terminar |
| --- | --- | --- |
| Nuevo en teoría de la evidencia | [Cotas inferior y superior](bounds.md) → [Fusión de dos fuentes](combination.md) → [Decisión](decisions.md) → [Experimento integral](lab.md) | Calcular a mano el conflicto y dos decisiones, y explicar por qué difieren |
| Ya has estudiado probabilidad | [Cotas inferior y superior](bounds.md) → [Inversión](transforms.md) → [Condicionamiento](conditioning.md) → [Posibilidad y verosimilitud](possibility.md) | Construir respuestas distintas para la misma evidencia bajo dos semánticas de actualización |
| Trabajas en fusión de información y razonamiento | [Fusión de dos fuentes](combination.md) → [Conflicto y dependencia](conflict.md) → [Evaluación multi-atributo](reasoning.md) → [Propagación local](networks.md) | Identificar fuentes duplicadas, distinguir fiabilidad e importancia y rastrear distribuciones marginales |
| Trabajas en aprendizaje automático | [Decisión](decisions.md) → [Vecinos cercanos, prototipos y agrupamiento](learning.md) → [Aprendizaje profundo](deep.md) → [Entrenamiento práctico](../learning.md) | Recalcular las masas a partir de la salida de la red y diseñar pruebas independientes de calibración |
| Investigas nuevas representaciones de eventos | [Contenido de información](information.md) → [Permutaciones y conjuntos de grafos](graphset.md) → [Experimento integral](lab.md) | Explicar cómo cambia la distribución de máxima entropía al quitar el orden y calcular cómo afectan a la decisión las probabilidades del grafo de fuentes |
| Escribir una revisión o preparar un seminario | [Linaje de investigación](traditions.md) → [Guía de lectura capítulo por capítulo de la antología clásica](classics.md) → [Elegir artículos según la pregunta](papers.md) | Comparar dos trabajos originales e indicar en qué supuesto se separan |

## Buscar experimentos según la rama de investigación {#branches}

| Dirección | Dos preguntas que puedes comparar prácticamente |
| --- | --- |
| Conjuntos aleatorios, asignación básica de creencia y probabilidad imprecisa | [Obtener cotas inferior y superior de las observaciones](bounds.md) · [Actualizar una a una las probabilidades compatibles](conditioning.md) |
| Inferencia estadística y modelos paramétricos | [Inferir máquinas a partir de muestras](inference.md) · [Predecir la próxima observación a partir de recuentos](possibility.md) |
| Representación del conocimiento y auditoría | [Modelos de pistas y lógica epistémica](hints.md#knowledge) · [Rastrear credenciales compartidas](hints.md#audit) |
| Representación y descomposición de funciones de creencia | [Invertir masas de la comunalidad](transforms.md) · [Descomposición canónica y retracción](decomposition.md) |
| Distancia entre evidencias, conflicto y fusión de múltiples fuentes | [Conflicto cuando la distancia es cero](conflict.md) · [Reglas mixtas y PCR5](conflict.md#_1) · [Redistribución del conflicto entre fuentes](conflict.md#redistribution) |
| Teoría generalizada de la evidencia y masas de creencia complejas | [Masa fuera del marco](conflict.md#open-world) · [Fase y magnitud](conflict.md#complex) |
| Números D y asignaciones incompletas | [Comparar el valor integrado con el reparto equitativo de la parte asignada](conflict.md#d-numbers) |
| Dependencia y fiabilidad de las fuentes | [Conjunción prudente y descuento](conflict.md) · [Pesos de conflicto interno](decomposition.md#internal) |
| Modelo de creencia transferible y decisión | [BetP y la peor pérdida](decisions.md) · [Tasas base en la lógica subjetiva](deep.md#opinion) |
| Posibilidad, conjuntos difusos y evidencia continua | [Grados de pertenencia de conjuntos difusos aleatorios](possibility.md#random-fuzzy) · [Densidad de intervalos en la recta real](continuous.md) |
| Razonamiento evidencial y bases de reglas de creencia (BRB) | [De las entradas a la síntesis de consecuentes](reasoning.md#brb) · [Bases de reglas de creencia extendidas](reasoning.md#extended) |
| Aprendizaje de bases de reglas de creencia | [Ajustar consecuentes a partir de muestras](reasoning.md#training) · [Salidas distribucionales y mixtas](reasoning.md#distribution-training) · [Propagación de reglas jerárquicas](reasoning.md#hierarchical) · [Añadir reglas en línea](reasoning.md#online) |
| Supuestos jerárquicos, redes de evidencia y modelos dinámicos | [Fusión en árboles](hierarchy.md) · [Eliminación de variables y predicción de Markov](networks.md) |
| Cálculo numérico y razonamiento aproximado | [Matriz de combinación](transforms.md#smets-table) · [Muestreo de importancia condicional](sampling.md) |
| Análisis espectral | [Tabla de signos de Walsh–Hadamard](spectral.md) · [Muestreo e inversión de Fourier](spectral.md#fourier) |
| Medidas de información y entropía | [Entropía de Shannon, no especificidad y entropía de Deng](information.md) · [Transformación de temperatura y varianza del contenido de información](information.md#temperature) |
| Clasificación evidencial, redes neuronales y agrupamiento | [Elegir vecinos y prototipos](learning.md#knn) · [Grupos compuestos y valores atípicos](learning.md) |
| Aprendizaje profundo evidencial | [Clasificación de Dirichlet y regresión evidencial](deep.md) · [Fusión multivista](deep.md#view-conflict) |
| Conjuntos de permutaciones aleatorias | [Matrices de adyacencia y decisiones de ordenación](ranking.md) · [Entropía al olvidar el orden](information.md#forget-order) |
| Conjuntos de grafos aleatorios y razonamiento por patrones evidenciales | [Intersección de grafos y aristas no observadas](graphset.md#partial-graphs) · [Rasgos ternarios y grafos de puntuación](patterns.md) |

## Autoestudio en orden

| Unidad | Pregunta que responde | Implementación correspondiente |
| --- | --- | --- |
| [1　De las aplicaciones multivaluadas a las probabilidades superior e inferior](bounds.md) | ¿Por qué una observación puede apoyar a todo un conjunto? | `bel`, `pl` |
| [2　Masa, comunalidad e inversión](transforms.md) | ¿Se puede recuperar la masa original a partir de una tabla de cotas? | `q`, `belief_transform` |
| [3　Cuando se conoce un evento](conditioning.md) | ¿Filtrar primero los mundos imposibles o actualizar las probabilidades una a una? | `conditioning`, `refinement` |
| [4　Cómo se combinan dos mensajes](combination.md) | ¿Qué supuesto introduce cada uno: el producto, la intersección y la normalización? | `conjunctive_rule`, `ds_rule` |
| [5　Conflictos, fiabilidad y fuentes duplicadas](conflict.md) | ¿Dos opiniones idénticas también pueden producir conflicto? | `conflict_mass`, `cautious_rule` |
| [6　De la creencia a la acción](decisions.md) | Una vez conservada la masa del conjunto vacío, ¿cómo decidir si llevar paraguas? | `pignistic_probability_transformation`, `decide` |
| [7　Posibilidad, verosimilitud y conteo](possibility.md) | ¿A cuántas evidencias puede corresponder el mismo apoyo puntual? | `inverse_pignistic`, `generalized_bayes`, `from_histogram` |
| [8　Evaluación multi-atributo y bases de reglas de creencia (BRB)](reasoning.md) | ¿Qué representan números con el mismo peso y la misma fiabilidad? | `shafer_discounting`, `rule_activation`, `brb_inference` |
| [9　Propagación multivariada y predicción de estados](networks.md) | De la lluvia al estado de la carretera, ¿cuándo se elimina el tiempo? | `infer_marginal`, `markov_predict` |
| [10　Vecinos más cercanos, prototipos y agrupamiento](learning.md) | Si una muestra cae entre dos grupos, ¿cómo se expresa la duda? | `prototype_masses`, `evidential_cmeans` |
| [11　Aprendizaje profundo evidencial](deep.md) | Con las mismas probabilidades de clasificación, ¿cuánta información más puede dar el modelo? | `dirichlet`, `fuse_views`, `regression_prediction` |
| [12　Incertidumbre y cantidad de información](information.md) | ¿Cuánto aportan el número, el tamaño y la estructura interna de los elementos focales? | `nonspecificity`, `deng_entropy`, `rps_entropy` |
| [13　De conjuntos a permutaciones y conjuntos de grafos](graphset.md) | ¿Quitar un nodo intermedio crea una arista nueva? | `rps_left_rule`, `Graph.intersection`, `graph_rule` |
| [14　Descomposición canónica, conflicto interno y retracción de evidencia](decomposition.md) | Tras combinar dos apoyos simples, ¿se pueden recuperar los factores originales? | `canonical_weights`, `from_canonical_weights` |
| [15　Inferir parámetros a partir de muestras](inference.md) | Si se conocen las verosimilitudes de dos máquinas, ¿por qué se pueden construir tres tablas de masas distintas? | `generalized_bayes`, `ds_rule` |
| [16　Modelos de indicios, lógica epistémica y auditoría](hints.md) | Si sabes que el paquete está en el distrito norte, ¿puedes decir en qué estación está? | `Evidence`, `bel`, `pl` |
| [17　Hipótesis jerárquicas y combinación dispersa](hierarchy.md) | ¿Qué operación sobre el árbol deja de valer cuando un informe cruza distritos? | `conjunctive_rule`, `q` |
| [18　Cálculo aproximado y muestreo de alto conflicto](sampling.md) | Si se extraen cien muestras conflictivas, ¿se puede afirmar que los dos informes se contradicen por completo? | `monte_carlo_conjunctive`, `monte_carlo_bayes` |
| [19　Evidencia continua y solapamiento de intervalos](continuous.md) | ¿Cuánto difiere la probabilidad de que un intervalo aleatorio sea igual a un punto y de que lo cubra? | `IntervalEvidence` |
| [20　Dos espectros del vector de masa](spectral.md) | ¿De dónde vienen los valores negativos del espectro y qué frecuencias bastan para recuperar la masa? | `walsh_hadamard_transform`, `fourier_transform` |
| [21　Codificación por permutaciones y decisiones de ordenamiento](ranking.md) | ¿Cómo se combinan dos ordenaciones con los mismos miembros y orden inverso? | `encode_adjacency`, `wang_orthogonal_rule` |
| [22　Características de grafos y razonamiento por patrones](patterns.md) | ¿Dos grafos con la misma estructura pueden expresar juicios distintos? | `ternary_mass`, `pattern_fusion`, `eprm` |
| [Experimento integral  Un pronóstico reenviado](lab.md) | ¿Se puede rastrear desde el resultado de la decisión hasta la fuente original? | Comparar las tres representaciones: dispersa, vectorial y de grafos |

Al estudiar cada unidad, calcula primero a mano una cantidad intermedia a partir del enunciado y luego ejecuta el código para comprobarla. En las variantes, cambia solo una condición e indica qué término de la fórmula afecta. Por ejemplo, en la unidad 4, elimina el único candidato común de los dos informes y observa cómo cambia el denominador de la normalización.

Las [referencias](#references) al final de cada página enumeran los trabajos originales; haz clic en el título para consultarlos. Para más material complementario, consulta [cursos públicos, colecciones de artículos y software](papers.md#resources). Cuando llegues a una dirección de investigación que el curso todavía no trata, puedes empezar a ampliar el tutorial desde [un artículo y un ejemplo resuelto](papers.md#extend). Para añadir un método a DSTZ, envíalo según el [flujo de reproducción de artículos](../paper.md). Las comparaciones numéricas con el código existente están en [validación y reproducción de algoritmos](../../development/validation.md).

## Recursos relacionados {#resources}

La Lección 1 del [curso público BFTA 2025](https://www.bfasociety.org/BFTA2025/index.html#programme) presenta las funciones de creencia, y las Lecciones 2 y 3 tratan el conflicto y la combinación. Cuando llegues a la unidad 12, puedes seguir las [notas de teoría de la información y ejemplos en Python](information.md#resources) para recalcular la entropía y la divergencia KL.

## Referencias (References) {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
3. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
