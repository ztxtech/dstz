---
title: Conjuntos de permutaciones aleatorias (RPS) y conjuntos de grafos aleatorios (RGS) en Python
description: Compara conjuntos, permutaciones y grafos dirigidos con registros de entrega de paquetes. Mediante los ejemplos de intersección izquierda y derecha y de fusión de grafos de DSTZ, observa cómo el orden de las estaciones y las conexiones directas afectan el resultado.
image: assets/routes.png
---

# 13　De conjuntos a permutaciones y conjuntos de grafos

!!! abstract "Puntos clave del capítulo"
    - **Problema**: cuando los registros llevan orden de sucesión y conexiones directas, los elementos focales de tipo conjunto no alcanzan para contenerlos.
    - **Guía**: dos registros tienen los mismos miembros en distinto orden; ¿puede la intersección de conjuntos distinguirlos todavía? Al cambiar el elemento focal por una permutación o un grafo dirigido, ¿cómo se forma la salida a partir de los miembros comunes y de las aristas comunes? Tras quitar el grafo vacío, ¿cómo se normaliza la masa de los demás elementos focales?
    - **Método**: la masa se asigna a permutaciones y grafos dirigidos, se intersectan por pares y se agregan con la misma fórmula.
    - **Límite**: las masas suman 1; el costo está en la escala y en que la fusión no es única.

**Estructura del capítulo**

```mermaid
mindmap
  root((De conjuntos a permutaciones y conjuntos de grafos))
    13.1 Intersección de permutaciones
      Qué orden se conserva
      Intersección izquierda y derecha
    13.2-13.3 Conjuntos de grafos, grafo vacío y ejercicios de investigación
      El grafo entero como elemento focal
      Intersección por aristas directas comunes
      Grafo vacío solo si no quedan vértices
    13.4 Semántica de una arista ausente
      Una arista no revisada no se puede declarar inexistente
      La lectura de las aristas ausentes se escribe en el marco
    Límite y costo
      La escala crece con el número de aristas
      La retracción se deja para la unidad 14
```

### Repaso previo

La unidad 1 suma las masas de los elementos focales contenidos por completo en un evento para obtener el límite inferior $\operatorname{Bel}(A)$, y suma las masas de los elementos focales que intersectan el evento para obtener el límite superior $\operatorname{Pl}(A)$. En las primeras 11 unidades los elementos focales son conjuntos y los miembros no tienen orden; la unidad 4 multiplica por pares los elementos focales de dos evidencias, agrega por intersección, anota como $K$ la masa de intersección vacía y divide cada término no vacío entre $1-K$ para normalizar. La unidad 12 cuenta $2^k-1$ subconjuntos no vacíos de un conjunto de tamaño $k$; al dar toda la masa a $\{A,B\}$ se obtiene la entropía de Deng $\log_2 3\approx1.585$ bit; para eventos ordenados, el número de estados internos es en cambio la cantidad de permutaciones parciales no vacías de un evento ordenado de longitud $k$, $\sum_{j=1}^k k!/(k-j)!$; A, B, AB y BA suman 4, y el mismo par de átomos da 2 bit. La sección 12.6 proyecta la distribución ordenada de máxima entropía de vuelta a conjuntos: los dos órdenes se funden en el mismo conjunto con masas 0.1, 0.1, 0.8, entropía de Deng 2.1899 bit, una diferencia de 0.1320 bit respecto de los 2.3219 bit de la distribución de máxima entropía sobre conjuntos.

Las permutaciones solo se usaron para contar estados internos y para el cálculo de entropía correspondiente, pero no se definió cómo se fusionan dos permutaciones; la intersección de conjuntos conserva solo los miembros comunes y no puede decir nada sobre el orden ni sobre tramos directos como A→C. Tampoco se había definido la operación que toma un grafo entero como elemento focal e intersecta por pares según las aristas directas comunes.

### Limitaciones anteriores

- **Ceguera al orden**: (A,B,C) y (A,C,B) son ambos $\{A,B,C\}$ en representación de conjuntos; la intersección por pares sigue dando solo $\{A,B,C\}$, así que no se ve que las dos rutas tienen órdenes distintos.
- **La proyección pierde estructura**: [quitar el orden](information.md#forget-order) funde los dos órdenes en un conjunto; la entropía de Deng proyectada es 2.1899 bit frente a los 2.3219 bit de la distribución de máxima entropía sobre conjuntos. La diferencia de 0.1320 bit es exactamente la divergencia KL de la distribución proyectada respecto de la distribución óptima sobre conjuntos.
- **Las aristas tampoco se expresan**: el segundo registro tiene la arista directa A→C y el primero es A→B→C; la intersección de conjuntos $\{A,C\}$ solo conserva los vértices comunes y no dice ni una palabra sobre esa arista.
- **Falta la fusión**: la unidad 12 usa el conteo de permutaciones para calcular la entropía, pero no define la fusión entre permutaciones; la intersección izquierda y derecha aparecen en Deng 2022 sobre conjuntos de permutaciones aleatorias y se adoptan en 13.1; la suma ortogonal de Wang, Li y Deng 2024 se menciona en 13.1 y se calcula en la unidad 21.

| Información que se quiere conservar | Primer registro | Segundo registro | Contenido común a ambos |
| --- | --- | --- | --- |
| Qué estaciones se visitaron | {A,B,C} | {A,C} | A, C |
| Orden en que aparecen las estaciones | (A,B,C) | (A,C) | A antes que C |
| Tramos directos observados | A → B → C | A → C | Dos vértices, cero aristas directas comunes |

[![Both routes visit A and C, but only the second has a direct edge from A to C.](../../assets/routes.png){ .lesson-figure }](../../assets/routes.png)

Las tres filas de la tabla comparan miembros, orden y tramos directos; la representación de conjuntos solo cubre la primera fila y las otras dos son preguntas que no puede responder.

### Ideas de esta unidad

- **A quién pertenece el orden**: conservar todas las permutaciones candidatas reparte la masa entre varias salidas y el resultado ya no es una sola permutación (el ejemplo de la suma ortogonal de Wang está en la unidad 21); conservar solo un lado deja una sola permutación como resultado, a cambio de que la fusión depende del orden de entrada.
- **Intersección izquierda y derecha**: con el primer registro (A,B,C) y el segundo (C,A), ambas dan (A,C) y (C,A), respectivamente.
- **Elementos focales de tipo grafo**: la cadena A→B→C y la bifurcación A→B, A→C tienen los mismos vértices pero distintas aristas; como elementos focales de tipo grafo son dos candidatos.
- **Ejemplo de intersección de grafos**: A→C aparece solo en el grafo bifurcado y aporta $0.4\times0.75=0.30$; la cadena y el grafo directo solo comparten vértices y aportan $0.6\times0.75=0.45$; sin vértices comunes se cae en el grafo vacío, $0.6\times0.25+0.4\times0.25=0.25$.
- **Normalización**: el denominador es 0.75; tras quitar el grafo vacío, el grafo con la arista directa A→C representa 0.40 y el grafo con dos vértices aislados representa 0.60; los ejemplos de 13.1 y 13.2 usan solo intersección por pares.

!!! important "Conclusión clave"
    La definición de la intersección cambia a miembros comunes ordenados según uno de los lados, o a aristas directas comunes; la fórmula de acumulación sin normalizar y la que normaliza sobre resultados no vacíos no cambian.

### Límite y costo

- **Escala**: hay $n!/(n-k)!$ permutaciones de longitud $k$ sin repetición interna; los estados internos de tres átomos pasan de 19 a 117 (criterio en la sección 12.4); sobre un conjunto fijo de vértices, si se permite cualquier combinación de presencia y ausencia de $d$ aristas, hay como máximo $2^d$ redes candidatas.
- **Fusión no única**: la intersección izquierda y la derecha dan las dos respuestas (A,C) y (C,A); antes de usarlas hay que acordar su semántica. Solo un conjunto de vértices vacío cuenta como grafo vacío; un grafo con vértices y sin aristas sigue pudiendo portar masa, y la lectura de las aristas ausentes la fija el marco, escrita como restricción en la sección 13.4.
- **Retracción**: si tras fusionar se quiere retraer un registro, hay que inferir el original a partir del resultado; esto queda a cargo de la descomposición canónica de la unidad 14.

!!! warning "Errores frecuentes"
    Un grafo con vértices y sin aristas no es el grafo vacío; si una arista ausente significa «no existe» o «no se revisó» debe fijarse en el marco (13.4), y antes de fusionar dos registros ordenados hay que acordar el orden de qué lado se conserva.
## 13.1　Qué orden conserva la intersección de permutaciones {#_1}

Cuando el orden entra en el elemento focal, la fusión debe responder según el orden de quién se ordenan los miembros comunes. El conjunto de permutaciones aleatorias (Random Permutation Set, RPS) asigna masa a eventos ordenados. Sobre un marco con $n$ átomos, hay $n!/(n-k)!$ permutaciones de longitud $k$ sin repetición interna. Tanto la intersección izquierda como la derecha conservan solo los miembros comunes: la izquierda sigue el orden del primer registro y la derecha el del segundo. Si el segundo registro se cambia a (C,A), ¿qué devuelven las dos operaciones?

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, rps_left_rule, rps_right_rule
>>> original = Evidence({Element(("A", "B", "C")): 1.0})
>>> other = Evidence({Element(("C", "A")): 1.0})
>>> next(iter(rps_left_rule(original, other))).value
('A', 'C')
>>> next(iter(rps_right_rule(original, other))).value
('C', 'A')

```

Si el primer registro fija el orden de salida y el segundo solo indica qué estaciones se deben conservar, se puede usar la intersección izquierda para obtener (A,C). Si ambos órdenes importan por igual y no se quiere que intercambiar las entradas cambie el resultado arbitrariamente, hay que examinar otras operaciones. Wang, Li y Deng estudian otra suma ortogonal; la implementación en DSTZ reparte la masa de un par de entradas entre varios órdenes candidatos. Primero decide si el problema admite varias salidas y después elige el operador. [Deng 2022](https://doi.org/10.15837/ijccc.2022.1.4542) · [Wang, Li y Deng 2024](https://doi.org/10.1016/j.fss.2024.109034)

## 13.2　El punto de partida de GraphSet: el grafo entero como elemento focal {#graphset}

Una permutación solo puede dar un orden lineal; cuando hay una bifurcación hay que cambiar de elemento focal: una clasificadora envía el paquete de A hacia B o hacia C, y el diagrama de flujo se bifurca. Escribamos el patrón como $G=(V,E)$, donde $V$ es el conjunto de estaciones y $E$ el conjunto de aristas directas dirigidas. El conjunto de grafos aleatorios (Random Graph Set, RGS) asigna masa a cada grafo candidato. Dos grafos pueden tener los mismos vértices y aun así portar distinta información en sus aristas.

```pycon
>>> chain = Graph.from_order(("A", "B", "C"))
>>> fork = Graph("ABC", [("A", "B"), ("A", "C")])
>>> chain.vertices == fork.vertices, chain.edges == fork.edges
(True, False)
>>> scan = Evidence({Element(chain): 0.6, Element(fork): 0.4})
>>> direct = Graph.from_order(("A", "C"))
>>> check = Evidence({Element(direct): 0.75, Element(Graph({"D"})): 0.25})
>>> raw = graph_rule(scan, check, normalize=False)
>>> isolated, empty = Graph("AC"), Graph(())
>>> [round(raw[Element(g)], 3) for g in (direct, isolated, empty)]
[0.3, 0.45, 0.25]

```

Supongamos que los grafos candidatos de los dos registros toman valores independientemente; la masa conjunta de cada par de grafos es el producto de las dos masas. Por defecto, la intersección de grafos conserva solo los vértices comunes y las aristas directas comunes. A→C aparece solo en el grafo bifurcado y aporta $0.4\times0.75=0.30$. La cadena y el grafo directo solo comparten vértices y aportan $0.6\times0.75=0.45$. El grafo que contiene solo D no comparte vértices con ninguno de los dos candidatos, así que el grafo vacío recibe masa $0.6\times0.25+0.4\times0.25=0.25$. El grafo que contiene solo los dos vértices aislados A y C sigue siendo no vacío. Tras quitar el grafo vacío, los grafos con la arista directa A→C representan $0.30/0.75=0.40$.

```pycon
>>> normalized = graph_rule(scan, check)
>>> round(normalized[Element(direct)], 3), round(normalized[Element(isolated)], 3)
(0.4, 0.6)
>>> chain.intersection(direct) == isolated
True
>>> Graph.from_order(("A", "C")) == isolated
False

```

Las dos últimas líneas muestran el efecto del orden de las operaciones. Si primero se convierte la permutación en cadena y luego se buscan las aristas directas comunes, A y C quedan sin conectar; si en cambio (A,B,C) y (C,A) hacen primero la intersección izquierda de permutaciones y luego se convierten en cadena, se obtiene una cadena con la arista directa A→C, distinta del grafo de vértices aislados. El significado de esta arista ha pasado a ser «adyacente tras el filtrado». El [ejemplo de NetworkX con alcanzabilidad](../structure.md) da una tercera interpretación.

## 13.3　El artículo, la implementación y las preguntas que quedan abiertas {#_2}

La intersección izquierda y derecha de 13.1 y la intersección de grafos de 13.2 solo usan los propios operadores de combinación; la definición de los operadores y las convenciones de este paquete hay que completarlas aquí. El preprint de Zhan, Li y Deng discute distintos tipos de evidencia mediante operaciones de patrones. Al leer las ecuaciones (21)–(22) y el algoritmo 1 de la sección 3.5, anota primero cómo un par de patrones produce una salida; luego lee las secciones 4.2 y 4.3 para ver cómo los grafos y las operaciones entre grafos entran en este marco. Aquí se fija la versión v2. [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2)

El [Graph](../../api/element/graph.md#dstz.element.graph.Graph) de DSTZ usa grafos dirigidos simples sin lazos. Los ejemplos anteriores usan solo vértices y aristas. Si dos registros tienen exactamente los mismos vértices y aristas pero difieren en su juicio sobre el estado de un interruptor, se puede adjuntar [su propia tabla de verdad](../structure.md) a cada elemento focal de tipo grafo. Abajo seguimos usando grafos sin características; la operación por defecto toma los vértices comunes y las aristas comunes, y solo un conjunto de vértices vacío cuenta como grafo vacío; con una $f$ personalizada, el llamador debe confirmar conmutatividad y asociatividad. Sea $f$ una operación que devuelve un grafo para cada par de entradas; la masa bruta es

$$
u(G)=\sum_{f(G_1,G_2)=G}m_1(G_1)m_2(G_2).
$$

El denominador de la normalización es la suma de las masas brutas de todos los grafos con vértices. En el ejemplo anterior, por lo tanto, el denominador es exactamente 0.75. Se puede entrar a [graph_rule](../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule) desde [el uso de combinación de grafos](../functions/evpiece/dual.md#usage-dstz.evpiece.dual.graph_rule), y luego ver [Graph.intersection](../../api/element/graph.md#dstz.element.graph.Graph.intersection) y [combine_focals](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals). Para comparar la notación del denominador original con la convención de este paquete, véase [las notas de reproducción](../../development/validation.md).

**Ejercicio de investigación 1.** Supongamos que no hay características en los vértices. ¿Es lo mismo intersectar por defecto y olvidar luego todas las aristas que olvidar primero las aristas y hacer después la intersección de conjuntos? Si escribimos la proyección como $\rho(G)=V(G)$, se tiene

$$
\rho(G_1\cap G_2)=\rho(G_1)\cap\rho(G_2).
$$

Las masas de los grafos con el mismo conjunto de vértices se suman, y el grafo vacío y el conjunto vacío también se corresponden. Así, cuando la masa total de los resultados con vértices no vacíos es positiva, los dos órdenes de cálculo dan la misma evidencia de conjuntos normalizada. El costo es que ya no se pueden responder preguntas sobre las aristas directas.

**Ejercicio de investigación 2.** ¿Basta guardar solo la probabilidad de aparición de cada arista? Sobre un conjunto fijo de vértices tomemos las dos aristas $e_1,e_2$. La distribución A da la mitad de la masa al grafo que contiene ambas aristas y la otra mitad al que no contiene ninguna de las dos. La distribución B da la mitad al grafo que contiene solo la primera arista y la mitad al que contiene solo la segunda. En las dos distribuciones, cada arista tiene probabilidad de aparición 0.5. La probabilidad de que ambos aparezcan a la vez es 0.5 en A y 0 en B.

```pycon
>>> first, second = ("A", "B"), ("B", "C")
>>> together = Evidence({Element(chain): 0.5, Element(Graph("ABC")): 0.5})
>>> apart = Evidence({Element(Graph("ABC", [edge])): 0.5 for edge in (first, second)})
>>> for source in (together, apart):
...     events = [{first}, {second}, {first, second}]
...     print([sum(w for g, w in source.items() if edges <= g.value.edges) for edges in events])
[0.5, 0.5, 0.5]
[0.5, 0.5, 0]

```

Este cálculo trata cada grafo como un candidato completo; el evento es «el grafo candidato contiene las aristas indicadas». Si los registros vienen de un escáner que solo revisó parte de los tramos, ¿cómo deberían entenderse las aristas que faltan?

## 13.4　Ejercicio de investigación 3: si una arista no se revisó, ¿se puede afirmar que no existe? {#partial-graphs}

La pregunta que dejó 13.3 al final es si una arista ausente debe leerse como inexistente o como no revisada; esta sección la escribe como una restricción dentro del marco. Seguimos fijando A, B y C y permitimos que aparezcan solo las dos aristas anteriores. Un primer escáner confirma A→B y no revisa B→C. Primero enumeremos las redes completas compatibles con su registro. Tanto el grafo que solo contiene A→B como `chain`, que contiene ambas aristas, cumplen el requisito. Si el escáner informa además explícitamente que B→C no existe, solo queda el primer grafo.

```pycon
>>> from dstz import bel, pl, ds_rule
>>> from dstz.evpiece import conflict_mass
>>> only_first = Graph("ABC", [first])
>>> only_second = Graph("ABC", [second])
>>> unchecked = Evidence({Element({only_first, chain}): 1.0})
>>> absent = Evidence({Element({only_first}): 1.0})
>>> has_second = Element({only_second, chain})
>>> [(float(bel(has_second, m)), float(pl(has_second, m))) for m in (unchecked, absent)]
[(0.0, 1.0), (0.0, 0.0)]

```

Cuando B→C no se revisó, de las dos redes candidatas solo `chain` contiene esa arista. El elemento focal intersecta `has_second` pero no está contenido por completo en ese evento, así que el límite inferior es 0 y el superior es 1. Una vez excluida explícitamente B→C, la intersección del elemento focal con el evento es vacía y ambos límites son 0.

Un segundo escáner confirma solo B→C. Es compatible con el primer tipo de registro y entra en conflicto total con el segundo. Intersectar directamente las aristas dibujadas por los dos escáneres da tres vértices aislados.

```pycon
>>> seen_second = Evidence({has_second: 1.0})
>>> ds_rule(unchecked, seen_second)[Element({chain})]
1.0
>>> conflict_mass(absent, seen_second)
1.0
>>> only_first.intersection(only_second) == Graph("ABC")
True

```

Aquí se usan dos capas de conjuntos. `Element(graph)` trata un grafo como patrón, y la intersección de grafos responde «qué se dibujó en común». Los átomos del marco exterior son redes completas; `Element({graph1, graph2})` es un elemento focal que contiene dos redes compatibles, y la intersección de conjuntos responde qué redes permiten conjuntamente las dos restricciones. Esta última es el modelo finito construido en este ejercicio. Sobre un conjunto fijo de vértices, si se permite cualquier combinación de presencia o ausencia de $d$ aristas, hay $2^d$ redes candidatas. Prueba a registrar las restricciones con dos conjuntos, «aristas confirmadas» y «aristas excluidas». Al fusionar se toma la unión de las aristas confirmadas y la unión de las excluidas; en cuanto una arista cae a la vez en el conjunto confirmado y en el excluido, no hay ninguna red compatible. Dadas restricciones adicionales de conectividad o de ausencia de ciclos, hay que comprobar además si existe algún grafo completamente especificado que las satisfaga.

**Traer el grafo de vuelta a la decisión.** Si lo que el escáner perdió es el número de la fuente del mensaje, los dos grafos pueden representar cada uno una relación de reenvío completa. Primero identifica las fuentes independientes en cada grafo y luego pondera los costos de las dos situaciones. Intenta calcular [cuándo vale la pena cambiar de tren](lab.md#uncertain-source).

Para ver cómo se guarda la misma cadena como matriz, haz la [codificación por permutaciones](ranking.md#adjacency). Para asignar valores uno por uno a los interruptores de un grafo, haz [características de grafos y razonamiento por patrones](patterns.md).

Quedan dos tipos de preguntas. La primera es la escala: en 13.4 hay como máximo $2^d$ redes candidatas, así que con muchas aristas la enumeración se vuelve incompleta; el muestreo puede aproximar el emparejamiento de elementos focales (unidad 18), pero la representación y el muestreo de redes candidatas deben especificarse aparte. La segunda es la reversibilidad de la fusión: si tras fusionar dos evidencias se quiere retraer una de ellas, hay que inferir la original a partir del resultado, y de eso se encarga la descomposición canónica de la unidad 14.

## 13.5　Recursos relacionados {#resources}

La tercera interpretación mencionada al final de 13.2 lee las aristas por alcanzabilidad en lugar de por conexión directa; aquí la verificamos con un algoritmo ya disponible. Usa el [cierre transitivo de NetworkX](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_closure.html) para comparar conexión directa y alcanzabilidad. Primero toma el cierre de A → B → C y luego borra B; después intercambia el orden de los dos pasos. ¿Cuál de los procedimientos deja A → C?

## 13.6　Referencias (References) {#references}

1. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).
2. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
3. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.

[Unidad siguiente　Descomposición canónica, conflicto interno y retracción de evidencia](decomposition.md) · [Ruta de aprendizaje](index.md)
