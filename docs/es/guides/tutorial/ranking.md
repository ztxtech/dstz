# 21　Codificación por permutaciones y decisiones de ordenamiento

!!! abstract "Puntos clave del capítulo"
    - **Problema**: el orden de visita de tres estaciones es B → C → A y el marco está fijo en A, B, C; cómo codificar juntos el orden y la pertenencia con soporte para borrar una estación y restaurar el orden, y sobre qué entradas se deben hacer la fusión de conflictos de orden y el ordenamiento.
    - **Guía**: con el marco fijo, ¿pueden ocupar cada uno una casilla tanto la presencia de cada estación como la conexión directa de una estación a otra? Tras borrar una estación, ¿de dónde se lee la nueva relación de adyacencia? ¿Cómo se comparan dos informes con órdenes distintos?
    - **Método**: escribir la ruta como matriz de adyacencia según el orden del marco; los 1 en la diagonal anotan las estaciones que aparecieron, los demás 1 anotan las aristas directas, y la decodificación lee la permutación siguiendo el sucesor único.
    - **Límite**: la matriz ocupa siempre $n^2$ casillas, 9 con tres estaciones; cambiar el orden del marco es cambiar la base; solo se aceptan rutas dirigidas sin repetición.

**Estructura del capítulo**

```mermaid
mindmap
  root((Codificación por permutaciones y decisiones de ordenamiento))
    21.1 Fijar primero las coordenadas y luego llenar la adyacencia
      El marco fija filas y columnas
      Diagonal y fuera de diagonal separadas
    21.2 Borrar una estación
      Decodificar primero y re-codificar después
      La adyacencia se vuelve a evaluar
    21.3 Informes con órdenes distintos
      Intersección izquierda y derecha
    21.4 De las puntuaciones al ordenamiento
      Media muestral y error estándar
      Fiabilidad e intersección izquierda
    Límite
      El almacenamiento crece con el cuadrado del número de estaciones
      La matriz no puede anotar el estado de los vértices
```

### Repaso previo

La unidad 13 cambia los elementos focales de conjuntos a permutaciones y grafos dirigidos: hay $n!/(n-k)!$ permutaciones de longitud $k$ sin repetición interna; al fusionar dos permutaciones, la intersección izquierda conserva el orden del primer registro y la derecha el del segundo; por ejemplo, la intersección izquierda de (A,B,C) y (C,A) da (A,C) y la derecha da (C,A). La unidad 20 asigna a cada elemento focal de tipo conjunto un índice binario fijo, con A en el bit más bajo, guarda en orden el conjunto vacío, A, B y AB, y para cada conjunto de consulta $S$ toma con signo negativo las masas de los elementos focales que comparten con $S$ un número impar de átomos y con signo positivo las de los que comparten un número par, obteniendo $W(S)=\sum_X(-1)^{|S\cap X|}m(X)$; por ejemplo, el vector de masas [0.0, 0.3, 0.2, 0.5] tiene espectro [1.0, −0.6, −0.4, 0.0].

Tanto los elementos focales de tipo permutación como los índices de conjunto de la unidad 20 carecen de un bloque de coordenadas de ancho fijo: la longitud de una permutación puede variar, de modo que el AB de dos estaciones y el BCA de tres no caben en una misma tabla de ancho fijo; el índice de conjunto es fijo pero solo reconoce miembros, y B → C → A y C → B → A caen ambos en {A,B,C}, sin lugar para el orden. Escribir a la vez las estaciones que aparecieron y las relaciones directas entre estaciones en una tabla cuyas filas y columnas fija el marco permite restaurar el orden y borrar estaciones; la fusión de conflictos de orden y el ordenamiento por puntuaciones se organizan en procedimientos calculables, que antes no estaban definidos.

### Limitaciones anteriores

- **Los conjuntos de permutaciones carecen de índice de ancho fijo**: la unidad 13 cambia los elementos focales a permutaciones, de modo que AB y BA se separan, pero la longitud de las permutaciones puede variar (por ejemplo AB y BCA), y falta un índice común de ancho fijo que asigne posiciones según el marco.
- **El espectro solo reconoce conjuntos**: la unidad 20 asigna a cada elemento focal un índice binario, de modo que {A,B,C} ocupa una sola casilla; el orden no tiene lugar.
- **Se pierde el orden**: B → C → A y C → B → A caen ambos en {A,B,C}, el conflicto es 0 y los dos coinciden.
- **No es falta de precisión**: la representación no tiene dónde guardar «B va antes que C», así que esta condición conocida no se puede usar.
- **Límites de las codificaciones existentes**: Cheng et al. señalan que las codificaciones que registran elemento por posición (por ejemplo, guardar una permutación como lista de elementos en cada posición) no contienen la relación estructural local entre elementos consecutivos.

### Ideas de esta unidad

- **Dos tipos de información por separado**: las filas y columnas las fija el orden del marco; los 1 de la diagonal solo anotan que la estación de esa posición apareció, y los demás 1 solo anotan relaciones directas.
- **El tamaño lo dan las coordenadas**: las coordenadas $n \times n$ traen su propio tamaño, de modo que rutas de longitud 2 y 3 comparten la misma tabla sin reservar espacio según la longitud.
- **La restauración viene del sucesor único**: la diagonal da los nodos activos; una ruta no vacía tiene exactamente un inicio de grado de entrada cero, y siguiendo el sucesor único se lee la permutación.
- **Conteo en diagonal y fuera de diagonal**: una ruta de longitud $k$ ocupa $k$ unos en la diagonal y $k-1$ unos directos; con tres estaciones, 3 y 2.
- **Tras borrar una estación todavía se puede volver a codificar**: `restrict_adjacency` en 21.2 decodifica, borra la estación y vuelve a codificar; la fusión y los cálculos marginales de 21.3 y 21.4 también se hacen sobre tuplas de permutaciones y puntuaciones.

!!! important "Conclusión clave"
    La diagonal y la parte fuera de diagonal almacenan por separado dos tipos de información; la decodificación sigue el sucesor único para leer la permutación; el tamaño lo dan las propias coordenadas $n \times n$.

### Límite y costo

- **El marco debe guardarse**: el orden del marco es parte de las coordenadas; la misma matriz leída bajo BAC da A → C → B, así que hay que alinear el marco antes de cambiarlo.
- **El almacenamiento crece de forma cuadrática**: la matriz ocupa siempre $n^2$ casillas; con tres estaciones, 4 de las 9 casillas anotan «sin arista directa» y no se aprovecha la dispersión.
- **Restricción de rutas**: solo se aceptan rutas dirigidas sin repetición; los registros en los que una estación aparece dos veces o la ruta se bifurca no pueden participar en las operaciones como permutaciones no vacías.
- **Borrar una estación no conserva las aristas directas**: en el ejemplo de 21.2, BA es adyacente en la matriz reducida pero no es una arista directa del conjunto de aristas del grafo original.
- **Los juicios y los ciclos quedan fuera de la codificación**: la matriz no puede anotar el estado de una estación; una matriz de adyacencia con ciclos, bifurcaciones o nodos repetidos no se puede decodificar a una permutación no vacía; en la unidad 22, `ranking_pattern` trata aristas inversas y ciclos al fusionar patrones de grafos ordenados; los estados de los vértices y los empates o órdenes parciales que una sola permutación lineal no puede expresar quedan para la unidad 22; las coordenadas de permutación solo representan rutas lineales sin repetición.

!!! warning "Errores frecuentes"
    La misma matriz leída bajo el marco BAC da A → C → B; la matriz debe guardarse junto con el marco, y antes de comparar entre marcos hay que alinearlos.

## 21.1　Fijar primero las coordenadas y luego llenar la adyacencia {#adjacency}

Un conjunto no tiene filas ni columnas. Para que B → C → A entre en un arreglo de tamaño fijo, primero hay que asignar a cada estación una posición de fila y columna. Tanto las filas como las columnas se ordenan según el marco `ABC`. Un 1 en la diagonal significa que esa estación apareció. Un 1 en otra posición significa ir directamente de la estación correspondiente a la fila a la estación correspondiente a la columna. C va después de B, así que se escribe 1 en la fila 2, columna 3. A va después de C, así que se escribe 1 en la fila 3, columna 1.

[![The route B to C to A has two off-diagonal entries at row B column C and row C column A.](../../assets/adjacency.png){ .lesson-figure }](../../assets/adjacency.png)

```pycon
>>> import dstz
>>> frame = ('A', 'B', 'C')
>>> matrix = dstz.encode_adjacency('BCA', frame)
>>> matrix.tolist()
[[1.0, 0.0, 0.0], [0.0, 1.0, 1.0], [1.0, 0.0, 1.0]]
>>> event = dstz.decode_adjacency(matrix, frame)
>>> isinstance(event, dstz.Element), event.value
(True, ('B', 'C', 'A'))
>>> ''.join(event.value)
'BCA'
>>> dstz.decode_adjacency(matrix, 'BAC').value
('A', 'C', 'B')

```

Al decodificar se buscan primero en la diagonal las estaciones que aparecieron y luego, ignorando la diagonal, se busca una estación sin arista entrante. En este ejemplo solo B no tiene arista entrante; siguiendo el único sucesor se obtienen C y luego A. Una permutación no vacía exige que todas las estaciones que aparecen formen una ruta dirigida sin repetición. Al cambiar el marco a `BAC`, las posiciones 2, 3 y 1 representan A, C y B, respectivamente, así que la misma matriz se decodifica como A → C → B. Al guardar la matriz hay que guardar también el orden del marco.

`event` se puede usar directamente como clave de `Evidence`, y `.value` extrae la tupla de la permutación. Si los nombres de las estaciones tienen varios caracteres, pasa como entrada una secuencia como `('Estación Norte', 'Estación Oeste', 'Estación Este')`. [Código de codificación y decodificación](../../api/element/adjacency.md) · [Cheng et al., representación por matriz de adyacencia](https://doi.org/10.1016/j.cja.2026.104569)

## 21.2　Si se borra C, ¿siguen siendo adyacentes B y A? {#cb-a}

Borrar una estación del marco no afecta a las demás etiquetas, pero la ruta original pasaba por ella, así que hay que volver a evaluar si las dos estaciones restantes siguen siendo adyacentes. Elige la matriz `diag([1, 1, 0])` para conservar A y B en el orden del marco. `restrict_adjacency` decodifica primero, luego borra C de la permutación BCA y por último vuelve a codificar la subsecuencia BA en una matriz del mismo orden que la entrada, con todas las filas y columnas de la C no seleccionada en 0. El B → A de esta nueva matriz expresa la relación de orden entre las estaciones conservadas. Para preguntar si la ruta original tenía la arista directa B → A, hay que consultar el conjunto de aristas del grafo original.

```pycon
>>> from dstz.element.adjacency import restrict_adjacency
>>> import numpy as np
>>> reduced = restrict_adjacency(matrix, np.diag([1, 1, 0]))
>>> reduced.tolist()
[[1.0, 0.0, 0.0], [1.0, 1.0, 0.0], [0.0, 0.0, 0.0]]
>>> dstz.decode_adjacency(reduced, frame).value
('B', 'A')
>>> ('B', 'A') in dstz.Graph.from_order(event.value).edges
False

```

## 21.3　Acuerdan los miembros, pero no el orden {#_1}

Abajo, la fusión se hace sobre tuplas de permutaciones ya decodificadas. `adjacency_rule` también acepta `Evidence` distribuida sobre permutaciones: primero las codifica como matrices de adyacencia, hace la intersección izquierda o derecha, y luego decodifica de vuelta a permutaciones y combina las masas; si la evidencia ya está guardada como matrices de adyacencia, primero hay que decodificarla a tuplas de permutaciones. Con dos informes de los mismos miembros en orden opuesto hay que decidir antes de fusionar según el orden de cuál de ellos ordenar. Los dos informes dan toda la masa a AB y BA, respectivamente. La intersección izquierda ordena los miembros comunes según el orden izquierdo y la derecha según el orden derecho. La suma ortogonal de Wang calcula primero un código de posición para los miembros comunes. Los índices empiezan en 0: el código de posición combinado de A es $\max(0,1)=1$ y el de B es $\max(1,0)=1$. La regla exige elegir un miembro de cada grupo de códigos de posición. Aquí hay un solo grupo, así que elegir A o elegir B produce dos permutaciones unitarias, que reparten en partes iguales la masa $1\times1$ de este par de informes. [Wang, Li y Deng 2024](https://doi.org/10.1016/j.fss.2024.109034)

```pycon
>>> from dstz import Element, Evidence, rps_left_rule, rps_right_rule
>>> from dstz.evpiece import wang_orthogonal_rule, rps_marginal
>>> ab, ba = Element(('A', 'B')), Element(('B', 'A'))
>>> left, right = Evidence({ab: 1.0}), Evidence({ba: 1.0})
>>> for rule in (rps_left_rule, rps_right_rule, wang_orthogonal_rule):
...     print(sorted((''.join(k.value), p) for k, p in rule(left, right).items()))
[('AB', 1.0)]
[('BA', 1.0)]
[('A', 0.5), ('B', 0.5)]

```

Ahora usemos una sola distribución de masa para representar un lote de informes, de los cuales el 70% ordena AB y el 30% ordena BA. Al consultar AB, `pl_sup` suma las masas de las permutaciones que comparten al menos un miembro con la consulta, así que da $0.7+0.3=1$. `pl_oc` exige además que coincida el orden relativo de los miembros comunes; solo AB lo cumple, así que da 0.7.

¿Cómo se reparte la masa de una permutación entre los candidatos individuales? Para una permutación de longitud 2, `orness` es el peso del primer lugar. Con 0.5 los dos lugares reparten la masa por igual. Con 0.7, A queda primero en AB y segundo en BA, así que su puntuación es $0.7\times0.7+0.3\times0.3=0.58$. Aquí la proporción de informes y el peso de posición coinciden por casualidad, pero la primera viene de los datos y el segundo lo especifica quien decide.

```pycon
>>> reports = Evidence({ab: 0.7, ba: 0.3})
>>> scores = dstz.rps_measures('AB', reports)
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.7)
>>> [round(rps_marginal(reports, orness=t)[Element('A')], 2) for t in (0.5, 0.7)]
[0.5, 0.58]

```

## 21.4　De puntuaciones repetidas al ordenamiento {#scores}

Las entradas de las secciones anteriores son permutaciones ya ordenadas; esta sección recibe una lista de puntuaciones, así que el orden debe generarse primero a partir de los datos, y cada candidato recibe un número distinto de valoraciones. Para cada candidato valorado al menos dos veces, `sample_rankings` calcula la media muestral y el error estándar $s/\sqrt n$, donde $s$ es la desviación estándar muestral y $n$ el número de valoraciones. Con la media como centro y el error estándar como desviación, extrae puntuaciones normales independientes para cada candidato, ordena los candidatos de mayor a menor puntuación y estima la masa con la frecuencia de aparición de cada permutación; en los empates se conserva el orden de iteración del diccionario de puntuaciones. Por defecto `samples=1000`; distintos `seed` producen secuencias de muestreo distintas que pueden cambiar la estimación de frecuencias cuando los errores estándar son distintos de cero, mientras que un `seed` dado es reproducible. Devuelve la tupla `(evidencia de permutaciones, diccionario de errores estándar)`. En este ejemplo las valoraciones repetidas son idénticas, los errores estándar son cero y el primer juez da siempre AB. El segundo juez valoró B una sola vez, así que no se puede estimar el error estándar de B y solo se genera la permutación unitaria A.

```pycon
>>> from dstz.evpiece import sample_rankings, fuse_rankings
>>> one = sample_rankings({'A': [9, 9], 'B': [6, 6]}, seed=1)
>>> two = sample_rankings({'A': [8, 8], 'B': [10]}, seed=2)
>>> combined, reliability = fuse_rankings([one, two], 'AB')
>>> reliability, next(iter(combined)).value
({0: 1.0, 1: 0.75}, ('A',))

```

`fuse_rankings` asigna por defecto la mitad del peso a la cobertura y la mitad a la precisión: la cobertura es el número de candidatos válidos dividido entre el número de candidatos del marco, donde un candidato válido es el que se ha valorado al menos dos veces. Primero, para cada fuente se toma la media aritmética de los errores estándar de sus candidatos válidos, denotada $\bar e_i$; luego, entre fuentes se toman $e_{\max}=\max_i\bar e_i$ y $e_{\min}=\min_i\bar e_i$. Cuando $e_{\max}=e_{\min}$, todas las fuentes reciben precisión 1; en caso contrario $p_i=(e_{\max}-\bar e_i)/(e_{\max}-e_{\min})$ (el menor error estándar medio recibe precisión 1 y el mayor recibe 0). Los dos jueces tienen el mismo error estándar medio, así que ambos reciben precisión 1. El primero cubre dos candidatos, con fiabilidad 1. El segundo solo cubre uno, con fiabilidad $(1/2+1)/2=0.75$. Al hacer la intersección izquierda de mayor a menor fiabilidad, AB y A solo comparten el miembro A, así que el resultado es A.

**Ejercicio.** Añade otra valoración de 10 a la B del segundo juez. Ahora los dos ordenamientos son AB y BA, con fiabilidad 1 en ambos. Vuelve a ejecutar tras intercambiar el orden de las entradas y comprueba cómo, cuando las fiabilidades empatan, la intersección izquierda conserva el orden dado por el juez colocado primero en la entrada. [Código de fusión de puntuaciones](../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

Lo que queda sin resolver es el juicio mismo: la matriz anota qué dos estaciones están conectadas, no en qué estado está una estación; dos registros sobre el mismo grafo pueden tener vértices y aristas idénticos y aun así juicios distintos, y de eso se encarga la unidad 22.

## 21.5　Recursos relacionados {#resources}

Usa [Python `itertools.permutations`](https://docs.python.org/3/library/itertools.html#itertools.permutations) para enumerar `permutations("ABC", 2)`. Codifica y luego decodifica cada uno de los seis resultados, y comprueba cómo difieren AB y BA en la matriz.

## 21.6　Referencias (References) {#references}

1. Ruolan Cheng et al. (2026). [Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569). *Chinese Journal of Aeronautics*, 104569.
2. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
3. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).

[Unidad siguiente　Características de grafos y razonamiento por patrones](patterns.md) · [Ruta de aprendizaje](index.md)
