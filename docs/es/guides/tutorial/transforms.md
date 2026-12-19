# 2　Masa, comunalidad e inversión

!!! abstract "Aspectos clave del capítulo"
    - **Pregunta**: Dadas las cotas o las sumas de superconjuntos acumuladas a partir de las masas, ¿cómo se recupera la masa asignada de forma independiente a cada conjunto y cómo se convierte la conjunción de dos evidencias en una operación término a término?
    - **Preguntas guía**: Una suma de subconjuntos no se descompone término a término bajo la intersección; ¿qué sistema de cantidades convierte la conjunción en una multiplicación término a término? ¿Y cómo se convierten entre sí estas nuevas coordenadas y las masas originales?
    - **Método**: La inversión de Möbius devuelve de las cotas a las masas y la función de comunalidad de las masas a las sumas de superconjuntos; la conjunción multiplica término a término sobre $Q$ y luego se invierte.
    - **Límites**: La expansión estándar supone $m(\varnothing)=0$; la masa en el conjunto vacío se trata según la sección 2.5; la conversión sigue recorriendo $2^n$ términos.

**Estructura del capítulo**

```mermaid
mindmap
  root((Masa, comunalidad e inversión))
    2.1 De subconjuntos a superconjuntos
      La comunalidad multiplica término a término
      La conjunción se vuelve multiplicación
    2.2 Diferencia entre Pl y Q
      Intersección y contención
      Diferencia máxima de 1
    2.3 Matrices de combinación
      Comparar las dos matrices columna a columna
    2.4 Prueba de inversión
      Criterio de masa negativa
      La monotonicidad no basta
    2.5 Dos convenciones con el conjunto vacío
      Masa total y versión con conjuntos no vacíos
    Límites y costos
      Convención del conjunto vacío
      Tamaño del recorrido
```

### Repaso de lo anterior

La unidad 1 hizo que cada registro apuntara a un conjunto de estados del tiempo compatibles y sumó las probabilidades de los registros que se asignan al mismo conjunto para obtener las masas: 0.42 a $\{雨\}$, 0.18 a $\{晴\}$ y 0.40 a $\{雨,晴\}$. Al consultar un evento, la suma de las masas de los elementos focales contenidos por completo en el evento da la creencia, y la suma de las masas de los elementos focales que intersecan el evento da la plausibilidad; así, las cotas inferior y superior de lluvia se leen $\operatorname{Bel}(雨)=0.42$ y $\operatorname{Pl}(雨)=0.82$.

Ambas cotas se acumulan término a término a partir de toda la tabla de masas, de modo que leer cada cota exige recorrer los elementos focales. En las cotas acumuladas no se ve cuánta masa recibió un conjunto por sí mismo; volver de las cotas a las masas requiere otra inversión, y al combinar dos evidencias hay que tomar intersecciones por pares, con un número de pares que crece como el cuadrado del número de elementos focales. Este capítulo pregunta si es posible recuperar de estas cotas la masa asignada de forma independiente a cada conjunto y si un sistema distinto de cantidades puede convertir la conjunción de dos evidencias en una operación término a término.

### Limitaciones de lo anterior

Tómese el marco binario $\Omega=\{a,b\}$; las masas de los cuatro conjuntos, las dos cotas y la función de comunalidad forman una sola tabla:

| Evento | Masa $m$ | Creencia Bel | Plausibilidad Pl | Comunalidad $Q$ |
| --- | ---: | ---: | ---: | ---: |
| Conjunto vacío | 0 | 0 | 0 | 1 |
| {a} | 0.4 | 0.4 | 0.9 | 0.9 |
| {b} | 0.1 | 0.1 | 0.6 | 0.6 |
| {a,b} | 0.5 | 1 | 1 | 0.5 |

- **La masa de los no singletons hay que invertirla**: En la tabla, la columna Bel solo contiene 0, 0.4, 0.1 y 1; las masas de los singletons pueden leerse directamente de Bel en este ejemplo, pero cuánto recibe $\{a,b\}$ por sí mismo exige restar los dos singletons de $\operatorname{Bel}(\{a,b\})=1$, con lo que se obtiene 0.5.
- **Costo de la acumulación término a término**: Con tres átomos y 7 subconjuntos no vacíos hay que hacer $3^3-2^3=19$ grupos de sumas y restas.
- **Crecimiento con el número de átomos**: Cuatro átomos requieren 65 grupos, ocho átomos 6305 grupos y veinte átomos unos $3.5\times10^{9}$ grupos.
- **La monotonicidad no garantiza masa no negativa**: En la sección 2.4, con cotas inferiores de 0 para los tres singletons, 0.6 para los binarios y 1 para el conjunto completo, la masa recuperada del conjunto completo es $1-3\times0.6=-0.8$.
- **El emparejamiento persiste**: Al combinar dos evidencias se toman intersecciones por pares; con $p,q$ elementos focales hay $pq$ pares, que es cuadrático cuando ambos tamaños coinciden (unidad 4).

### Ideas clave de esta unidad

- **Inversión de Möbius**: A $\operatorname{Bel}(A)$ se le restan las masas de todos los subconjuntos propios no vacíos; el resto es $m(A)$, y se calcula en orden creciente del tamaño del conjunto.
- **La recursión se cierra**: Todo subconjunto propio de $A$ es menor que $A$, de modo que cada paso usa solo términos ya calculados y el resultado de la inversión es único.
- **Función de comunalidad**: $Q(A)=\sum_{B\supseteq A}m(B)$ cambia la suma por una suma de superconjuntos, con lo que la conjunción se vuelve una multiplicación término a término seguida de una inversión.
- **Por qué superconjuntos**: Que la intersección contenga $A$ equivale a que cada lado contenga $A$; una suma de subconjuntos no llega a la misma conclusión.

!!! important "Fórmulas clave"
    $$m(A)=\sum_{B\subseteq A}(-1)^{|A|-|B|}\operatorname{Bel}(B).$$

### Límites y costos

- **Precondición de la inversión**: La expansión estándar supone que el término del conjunto vacío es cero; para recuperar $m(\varnothing)$ hay que proporcionar la masa total como en la sección 2.5, y cuando la masa de conflicto queda en el conjunto vacío, $Q(\varnothing)$ se trata según las dos convenciones.
- **Costo del recorrido de subconjuntos**: La conversión entre las tres representaciones sigue recorriendo $2^n$ términos y requiere $O(n2^n)$ operaciones para $n$ átomos; la transformación rápida de la sección 2.5 no reduce el número de términos.
- **La entrada está dada**: La inversión supone que la tabla de masas no cambia con mensajes posteriores; en un marco finito, cotas y masas se convierten entre sí mediante inversión, pero para obtener una función de masa válida también deben ser correctos los extremos y no negativos los coeficientes de Möbius (sección 2.4).
- **Primero hay que comprobar**: El ejemplo de valores negativos de la sección 2.4 muestra que la monotonicidad es insuficiente; primero hay que comprobar que los coeficientes de Möbius no sean negativos.

!!! warning "Error frecuente"
    Las cotas inferiores de la sección 2.4 son monótonas y aun así invierten a $-0.8$; sustituir $m(\varnothing)=0$ en una tabla de masas con conflicto calcula mal $Q(\varnothing)$.

## 2.1　Cambiar subconjuntos por superconjuntos {#_1}

La inversión devuelve las masas, pero la combinación sigue tomando intersecciones por pares, y una suma de subconjuntos no se descompone término a término bajo la intersección: para que la intersección caiga dentro de $A$, ninguno de los lados necesita caer dentro de $A$ por separado. La función de comunalidad (*commonality*) pregunta «cuánta masa se dio a conjuntos candidatos que contienen por completo a $A$». Sea $B$ un elemento focal de la suma.

$$
Q(A)=\sum_{B\supseteq A}m(B).
$$

Para un singleton, «intersecar» y «contener» coinciden. Para dos átomos, Pl exige que aparezca al menos uno y $Q$ exige que aparezcan ambos. En la conjunción no normalizada de fuentes independientes, que la intersección de dos conjuntos candidatos contenga $A$ equivale exactamente a que cada lado contenga $A$. Así, las dos funciones de comunalidad pueden multiplicarse término a término y luego invertirse una vez.

[![Bel sums over subsets of {a}. Q sums over supersets of {a}. The two sums are 0.4 and 0.9.](../../assets/subset-sums.png){ .lesson-figure }](../../assets/subset-sums.png)

```pycon
>>> from dstz.math.matrix.transforms import belief_transform, powerset_transform
>>> mass = [0.0, 0.4, 0.1, 0.5]
>>> belief = belief_transform(mass)
>>> belief.tolist()
[0.0, 0.4, 0.1, 1.0]
>>> belief_transform(belief, inverse=True).round(4).tolist()
[0.0, 0.4, 0.1, 0.5]
>>> common = powerset_transform(mass)
>>> common.round(4).tolist()
[1.0, 0.9, 0.6, 0.5]
>>> powerset_transform(common * common, inverse=True).round(4).tolist()
[0.08, 0.56, 0.11, 0.25]

```

Los índices del vector siguen el orden binario. El bit menos significativo representa a a y el segundo a b, así que el índice 3 es el conjunto completo. La última línea calcula exactamente la conjunción no normalizada de dos evidencias idénticas e independientes. Para el singleton a, la masa cuya intersección contiene a a es $0.9^2=0.81$; al restar la masa cuya intersección es el conjunto completo, $0.5^2=0.25$, se obtiene $0.56$. Los dos emparejamientos de singletons mutuamente excluyentes contribuyen $0.4\times0.1$ cada uno, por lo que la masa del conjunto vacío es 0.08. Si los dos mensajes comparten una fuente, véase [evidencia repetida](conflict.md).

## 2.2　Calentamiento: ¿cuánto pueden diferir Pl y la comunalidad de un evento? {#pl}

Bel, Pl y $Q$ se acumulan a partir de las masas, y sus condiciones de suma difieren solo un poco: Bel exige que los elementos focales estén completamente dentro de $A$, Pl exige que los elementos focales intersequen $A$ (la diferencia entre estas dos cotas proviene de los elementos focales que contienen átomos fuera de $A$), y $Q$ exige que los elementos focales contengan $A$ (su diferencia con Pl proviene de los elementos focales que solo cubren parte de $A$). Para un evento no vacío $A$, ¿cuánto puede valer como máximo la diferencia entre Pl y $Q$? Sean tres átomos ordenados como a, b, c, y dése a los dos elementos focales {a,b} y {a,c} masas 0.3 y 0.7. Sea $A=\{b,c\}$. Para cada elemento focal $B$, compruébese sucesivamente $B\subseteq A$, $B\cap A\ne\varnothing$ y $B\supseteq A$, y calcúlense Bel, Pl y $Q$ en consecuencia.

```pycon
>>> table = [0.0, 0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0]
>>> bc = 2 + 4
>>> lower_bc = belief_transform(table)[bc]
>>> upper_bc = belief_transform(table, domain="plausibility")[bc]
>>> common_bc = powerset_transform(table)[bc]
>>> [float(value) for value in (lower_bc, upper_bc, common_bc)]
[0.0, 1.0, 0.0]
>>> powerset_transform(table).round(3).tolist()
[1.0, 1.0, 0.3, 0.3, 0.7, 0.7, 0.0, 0.0]

```

**Respuesta.** Ambos elementos focales contienen a a, que está fuera del evento $A$, así que $\operatorname{Bel}(A)=0$. Intersecan $A$ mediante b y c respectivamente, así que $\operatorname{Pl}(A)=0.3+0.7=1$. A ambos elementos focales les falta un miembro de $A$, así que $Q(A)=0$. En este ejemplo $A=\{b,c\}$ no es vacío y la diferencia entre Pl y $Q$ alcanza su máximo de 1; para $A=\varnothing$ se calcula aparte según la convención de la sección 2.5.

Añada un mensaje más que dé toda su masa a {b,c} y pruebe por separado la conjunción y la disyunción. La primera conserva la intersección y la segunda la unión. Para que la unión de dos conjuntos caiga dentro de algún conjunto, ambos lados deben caer dentro de él, así que la disyunción multiplica sumas de subconjuntos (`implicability`), es decir, $I(A)=\sum_{B\subseteq A}m(B)$. Incluye el término del conjunto vacío y coincide con Bel solo cuando $m(\varnothing)=0$.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> extra = [0.0] * 8
>>> extra[bc] = 1.0
>>> combine_vectors(table, extra).round(3).tolist()
[0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0, 0.0]
>>> combine_vectors(table, extra, rule="disjunctive").round(3).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0]

```

Las dos entradas de la primera línea van a b y c, respectivamente. En la segunda línea, la unión es el conjunto completo sin importar desde qué elemento focal se parta. Si la masa de `extra` se traslada al singleton b, ¿cuánta cae en el conjunto vacío tras la conjunción? Solo {a,c} es disjunto de él, así que el conflicto es 0.7.

## 2.3　Recalcular las dos matrices de combinación de Smets {#smets-table}

Escribir la conjunción como una multiplicación término a término sobre $Q$ requiere una comprobación externa: abajo se recalculan las dos matrices de combinación columna a columna; la diagonal de la matriz de conjunción debe ser igual a $Q$ término a término y la diagonal de la matriz de disyunción debe ser igual a la suma de subconjuntos término a término. Los datos originales provienen del [artículo de Smets sobre matrices](https://doi.org/10.1016/S0888-613X%2802%2900066-X), comparado con las dos matrices de la [tabla 10 de la sección 10 del manuscrito del autor](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18). La última columna de la matriz de conjunción $S$ coincide con la primera columna de la matriz de disyunción $G$. Guarde esta columna en `published` en orden creciente de número de fila, como el vector de masas de la primera evidencia. Las ocho posiciones son, en orden, el conjunto vacío, a, b, ab, c, ac, bc y abc, donde bc abrevia el conjunto {b,c}.

¿Por qué leer estas dos columnas? La columna $j$ de una matriz da el resultado de la combinación cuando la segunda evidencia pone toda su masa en el $j$-ésimo conjunto. Cualquier conjunto intersecado con el conjunto completo o unido con el conjunto vacío da como resultado él mismo. Usando sucesivamente las ocho filas de la matriz identidad como segunda evidencia se calculan los ocho grupos a la vez. La interfaz de arreglos devuelve un grupo por fila; al transponer se puede comparar columna a columna con el original.

```pycon
>>> import numpy as np
>>> published = [0.10, 0.05, 0.20, 0.15, 0.27, 0.08, 0.13, 0.02]
>>> basis = np.eye(8)
>>> S = combine_vectors([published] * 8, basis).T
>>> G = combine_vectors([published] * 8, basis, rule="disjunctive").T
>>> np.testing.assert_allclose(S[:, -1], published)
>>> np.testing.assert_allclose(G[:, 0], published)
>>> S[:, bc].round(2).tolist()
[0.15, 0.0, 0.35, 0.0, 0.35, 0.0, 0.15, 0.0]
>>> G[:, bc].round(2).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.7, 0.3]

```

**Cálculo a mano de la séptima columna.** El índice 6 corresponde a bc. Tras la conjunción, la masa que queda en bc proviene de bc y abc, en total $0.13+0.02=0.15$, igual a $Q(bc)$. Tras la disyunción, la masa que queda en bc proviene del conjunto vacío, b, c y bc, en total $0.10+0.20+0.27+0.13=0.70$. Al quitar el 0.10 del conjunto vacío queda $\operatorname{Bel}(bc)=0.60$. La masa que interseca bc debe contar además ab, ac y abc, así que $\operatorname{Pl}(bc)=0.85$.

```pycon
>>> round(float(belief_transform(published)[bc]), 2)
0.6
>>> round(float(belief_transform(published, domain="plausibility")[bc]), 2)
0.85
>>> np.testing.assert_allclose(np.diag(S), powerset_transform(published))
>>> np.testing.assert_allclose(np.diag(G), powerset_transform(published, domain="implicability"))

```

Las dos últimas comprobaciones aplican el razonamiento anterior sobre bc a todos los conjuntos. Continúe con las tablas 11 y 12 del original, o consulte [Métodos de matriz y combinación rápida](../matrix.md) y el [código fuente de combine_vectors](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors) para encontrar la línea en la que la conjunción y la disyunción eligen direcciones de transformación distintas.

## 2.4　Comprobar una tabla al revés {#_2}

La inversión tiene otro uso: dada una colección de cotas inferiores, si las masas recuperadas contienen un valor negativo, esos números no pueden provenir de ninguna asignación no negativa. Sean las cotas inferiores de los tres singletons A, B y C iguales a cero, la cota inferior de cualquier par igual a 0.6 y la del conjunto completo igual a 1. Estas cotas inferiores son monótonas al crecer el conjunto; ¿pueden ser generadas por masas no negativas?

```pycon
>>> lower = [0.0, 0.0, 0.0, 0.6, 0.0, 0.6, 0.6, 1.0]
>>> recovered = belief_transform(lower, inverse=True)
>>> round(float(recovered[-1]), 2)
-0.8

```

**Respuesta.** Cada uno de los tres conjuntos binarios necesita 0.6, así que al conjunto completo solo le queda $1-3\times0.6=-0.8$. La monotonicidad no basta para garantizar que una tabla pueda representarse mediante una función de masa. En un marco finito, extremos correctos y coeficientes de Möbius no negativos producen una función de creencia normalizada. Se puede ir más lejos y subir las cotas inferiores de los singletons a 0.2; entonces cada conjunto binario sigue necesitando 0.2 exclusivos y al conjunto completo le siguen faltando 0.2.

## 2.5　Dos convenciones cuando se incluye el conjunto vacío {#_3}

La expansión de la inversión supone $m(\varnothing)=0$, pero en los datos reales el conjunto vacío suele llevar masa de conflicto, así que primero hay que aclarar qué convención rige la entrada del conjunto vacío. La interfaz vectorial `powerset_transform` conserva todas las entradas, por lo que $Q(\varnothing)$ iguala la masa total. La [q](../../api/math/func.md#dstz.math.func.q) dispersa de DSTZ acumula solo elementos focales no vacíos. En el ejemplo siguiente, la diferencia entre ambas es exactamente el conflicto. `belief_transform` recupera la entrada del conjunto vacío usando la masa total dada, que por defecto es 1; cuando la masa total no es 1 hay que pasarla con `total_mass=`.

```pycon
>>> from dstz import Element, q
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> raw = [0.25, 0.5, 0.0, 0.25]
>>> q(Element(set()), from_mass_vector(raw, ["a", "b"])), float(powerset_transform(raw)[0])
(0.75, 1.0)
>>> belief_transform(belief_transform(raw), inverse=True).tolist()
[0.25, 0.5, 0.0, 0.25]

```

Siga [belief_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform) hasta [powerset_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform). Cada ronda procesa un bit, sumando en sentido directo y restando en sentido inverso. $n$ átomos requieren $O(n2^n)$ operaciones y siguen almacenando $2^n$ números. Cuando hay pocos elementos focales se puede recorrer directamente la tabla dispersa. [Chateauneuf y Jaffray, capítulo 19 de la colección](https://doi.org/10.1007/978-3-540-44792-4_19) · [Artículo original de la transformación rápida](https://arxiv.org/abs/1304.1122)

Lo que queda sin resolver es la escala y las precondiciones: la conversión entre las tres representaciones sigue haciéndose término a término sobre $2^n$ entradas, y la entrada del conjunto vacío sigue tratándose aparte según su convención. Todas estas conclusiones suponen que la evidencia ya está dada; cómo se actualizan las masas al llegar un mensaje nuevo es el problema que asume el capítulo siguiente.

## 2.6　Recursos relacionados {#resources}

El [directorio de software de BFAS](https://www.bfasociety.org/#software) enumera varias implementaciones de funciones de creencia. Antes de usar su caja de herramientas TBM para recalcular la tabla 10, alinee la posición del conjunto vacío, el orden de los subconjuntos y la orientación de filas y columnas.

## 2.7　Referencias {#references}

1. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
2. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
3. Robert Kennes, Philippe Smets (1990). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1122, 2013.

[Unidad siguiente　Después de conocer un evento](conditioning.md) · [Ruta de aprendizaje](index.md)
