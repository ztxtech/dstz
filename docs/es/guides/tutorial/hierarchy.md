# 17 Hipótesis jerárquicas y combinación dispersa

!!! abstract "Puntos clave del capítulo"
    - **Problema**: Cuando solo se permiten 7 elementos focales, ¿puede la conjunción evitar acumular contribuciones par a par?
    - **Motivación**: ¿Qué estructura deben tener los elementos focales permitidos para que una intersección nunca caiga fuera de la familia? ¿Cuántos nodos, además del conjunto vacío, bastan para cubrir todas las intersecciones? ¿Se pueden acumular las masas de intersección de una sola pasada a lo largo de un árbol?
    - **Enfoque**: Escribir la familia permitida como nodos de un árbol, donde todo par de nodos está anidado o es disjunto, cerrar la familia bajo intersección y acumular por cadenas de ancestros para obtener $m_{\cap}(X)$.
    - **Límites**: Todo informe debe ser en sí un nodo; un informe entre regiones invalida la fórmula de nodos; al volver a la intersección par a par, el número de pares es el cuadrado del número de nodos, mientras que la fórmula de nodos sobre un árbol es lineal.

**Estructura del capítulo**

```mermaid
mindmap
  root((Hipótesis jerárquicas y combinación dispersa))
    17.1 Comprobación de intersecciones
      Cerrado bajo intersección
      16 subconjuntos comprimidos en 7 nodos más el conjunto vacío
    17.2 Acumulación por cadenas de ancestros
      Tres multiplicaciones y dos sumas o restas
      Pasar los valores acumulados hacia abajo en el árbol
    17.3 Informes entre regiones
      Falta la relación de anidamiento
      La contribución de la fórmula es 0
    Límites y costos
      El informe debe ser un nodo
      Recalcular cuando cambia el árbol
```

### Repaso de capítulos anteriores

La unidad 16 registró lecturas y estados del equipo en un modelo de pistas: normal 0.8 corresponde al conjunto de respuestas $\{A,B\}$ y estancado 0.2 a $\{A,B,C\}$; sumar las probabilidades de los estados que corresponden al mismo conjunto de respuestas da la masa, de modo que $\operatorname{Bel}(\text{región norte})=0.8$ y $\operatorname{Bel}(A)=0$. La unidad 4 multiplicó par a par los elementos focales de dos informes y agrupó los productos por intersección: el radar daba 0.6 a lluvia y 0.4 al conjunto completo, y la estación terrestre daba 0.3 a despejado y 0.7 al conjunto completo; los cuatro productos se agrupan en 0.18 para el conjunto vacío, 0.42 para lluvia, 0.12 para despejado y 0.28 para el conjunto completo, y bajo compatibilidad se divide por $1-K=0.82$. La función común $Q(S)=\sum_{T\supseteq S}m(T)$ de la unidad 2 suma las masas de los elementos focales que contienen $S$, con lo que la conjunción sin normalizar se vuelve multiplicación término a término en $Q$.

Por definición, estas operaciones intersecan par a par los elementos focales de ambos lados; aunque la representación $Q$ de la unidad 2 convierte la conjunción en multiplicación término a término, sigue exigiendo enumerar los $2^n$ subconjuntos. El conjunto potencia de cuatro estaciones tiene $2^4=16$ subconjuntos; aun cuando solo se permiten siete —el conjunto completo, la región norte, la región sur y cuatro puntos—, emparejar directamente siete elementos focales produce 49 pares y además no comprueba si cada intersección sigue dentro de la familia permitida; el problema de escala que dejó la unidad 16 crece al añadir equipos. Qué estructura debe tener la familia permitida para que las intersecciones no salgan de ella y si, bajo esa estructura, la masa de cada intersección puede evitarse la acumulación par a par seguían sin respuesta.

### Limitaciones anteriores

- **Hay que emparejar par a par**: La conjunción está definida sobre el conjunto potencia y no incluye comprobaciones de la familia permitida; el conjunto potencia de cuatro estaciones tiene $2^4=16$ elementos y solo se permiten siete (el conjunto completo, la región norte, la región sur y cuatro puntos), así que seguir la definición directamente empareja siete elementos focales en 49 pares.
- **La consulta en tabla también empareja**: Comprobar el cierre bajo intersección es solo una consulta en tabla, pero el costo sigue en el emparejamiento y crece con el cuadrado del número de elementos focales; con cuatro estaciones los 49 pares aún se pueden revisar fila por fila, pero al duplicar el número de elementos focales se cuadruplica el número de pares.
- **Condiciones sin determinar**: No había criterio para saber qué estructura debe tener la familia permitida para que las intersecciones no salgan de ella; con cuatro estaciones, los siete nodos solo se podían comprobar par a par en 49 intersecciones, y tampoco estaba definido si bajo esa estructura la masa de cada intersección puede evitarse la acumulación par a par.

### Ideas clave de esta unidad

- **Nodos del árbol**: Representa cada conjunto de la familia permitida como un nodo del árbol junto con todas sus hojas; cualquier par de nodos o uno contiene al otro o es disjunto, y en el primer caso la intersección es el nodo menor y en el segundo es el conjunto vacío (17.1).
- **Cierre**: La familia es cerrada bajo intersección dentro de estos siete nodos y el conjunto vacío, de modo que 16 subconjuntos se comprimen en siete nodos más un conjunto vacío; un árbol binario completo con $n$ hojas tiene $2n-1$ nodos (un árbol general en el que todo nodo interno tiene al menos dos hijos tiene como máximo $2n-1$ nodos), lo que crece de forma lineal con el número de estaciones.
- **Agregación por cadenas**: Sea $Q_i(X)$ la masa del $i$-ésimo informe acumulada hasta la raíz a lo largo de la cadena de ancestros e incluida $X$; para que la intersección sea exactamente $X$, al menos un lado debe seleccionar $X$ y hay que restar la parte repetida en que ambos lados lo seleccionan.
- **Costo por nodo**: Un cálculo baja a tres multiplicaciones y dos sumas o restas; el valor acumulado del nodo padre se propaga hacia abajo por el árbol, cada arista se recorre una sola vez y ya no hacen falta los 49 pares.

!!! important "Fórmula central"
    $$m_{\cap}(X)=m_1(X)Q_2(X)+m_2(X)Q_1(X)-m_1(X)m_2(X)$$

### Límites y costos

- **El informe debe ser un nodo**: Un informe que dice que el paquete está en A o C da $\{A,C\}$, que se interseca con la región norte pero no la contiene ni está contenido en ella; sobre $X=\{A\}$, la fórmula de 17.2 da 0, mientras que el valor real en el ejemplo de 17.3 es $0.6\times1=0.6$. Una fórmula escrita para un árbol no puede sustituir a la intersección par a par.
- **El árbol puede cambiar**: Añadir una zona o una asociación entre zonas cambia el conjunto de nodos, así que hay que recalcular tanto el cierre como los valores acumulados.
- **Escala**: Un árbol binario completo con $n$ hojas tiene $2n-1$ nodos (un árbol general tiene como máximo $2n-1$, más el conjunto vacío); la fórmula de nodos sobre el árbol acumula una vez por arista en cada informe, con un costo lineal en el número de nodos; al volver a la intersección par a par, el número de pares es el cuadrado del número de nodos, así que solo hay que pasar al muestreo en informes entre regiones o con muchos nodos. La sección 17.3 usa un informe entre regiones para localizar el paso exacto en que falla la fórmula, y la unidad 18 pasa al muestreo para estimar intersecciones y conflicto.

!!! warning "Errores frecuentes"
    Los informes entre regiones como $\{A,C\}$ no están anidados con la región norte. Sobre $X=\{A\}$, la fórmula de 17.2 da 0, mientras que el valor real en el ejemplo de 17.3 es $0.6\times1=0.6$; si cambia la estructura del árbol, hay que recalcular tanto el cierre como los valores acumulados.
## 17.1 Comprobar primero qué intersecciones aparecen {#_1}

Antes de usar un árbol hay que confirmar que la intersección de dos elementos focales permitidos cualesquiera sigue siendo miembro de la familia. Representa cada nodo del árbol como el conjunto de todas las hojas del subárbol con raíz en ese nodo. Dos nodos cualesquiera o uno contiene al otro o son disjuntos. En el primer caso la intersección es el conjunto menor; en el segundo, la intersección es el conjunto vacío. Cuatro estaciones tienen $2^4=16$ subconjuntos en total, pero la conjunción solo necesita registrar siete nodos y el conjunto vacío que representa el conflicto.

[![La raíz cubre todas las estaciones. La rama norte contiene A y B y la rama sur, C y D.](../../assets/depots.png){ .lesson-figure }](../../assets/depots.png)

```pycon
>>> from itertools import product
>>> nodes = [frozenset(s) for s in ('ABCD', 'AB', 'CD', 'A', 'B', 'C', 'D')]
>>> intersections = {x & y for x, y in product(nodes, repeat=2)}
>>> len(intersections), intersections == set(nodes) | {frozenset()}
(8, True)

```

Esta propiedad hace que la conjunción exacta siempre caiga en la tabla original. Al comparar el [capítulo 12](https://doi.org/10.1007/978-3-540-44792-4_12) y el [capítulo 18](https://doi.org/10.1007/978-3-540-44792-4_18) de la selección, primero se puede identificar la familia de hipótesis permitida por los autores y luego ver cómo se aprovecha el árbol para acelerar. A continuación se comprueba con la conjunción dispersa general el cálculo manual sobre el árbol.

## 17.2 Acumular masas a lo largo de las cadenas de ancestros {#_2}

El cierre solo garantiza que la intersección sigue en la tabla; no dice cuánta masa debe recibir: emparejar los 7 nodos dos a dos sigue dando 49 pares. Supongamos que dos escáneres aportan evidencia de forma independiente. El primero da 0.6 a la región norte y 0.4 al nodo raíz. El segundo da 0.5 a la estación A, 0.2 a la región sur y 0.3 al nodo raíz. Se calcula la contribución de cada par de elementos focales con el producto de las masas de ambos lados.

- A pertenece a la vez a la región norte y al nodo raíz, así que la masa de A es $(0.6+0.4)\times0.5=0.5$.
- La intersección de la región sur con el nodo raíz da la región sur, con masa $0.4\times0.2=0.08$. La región sur y la región norte son disjuntas, con una masa de conflicto de $0.6\times0.2=0.12$.
- El 0.3 que el segundo escáner da al nodo raíz se interseca con la región norte y con el nodo raíz del primero, lo que da $0.6\times0.3=0.18$ para la región norte y $0.4\times0.3=0.12$ para el nodo raíz.

Al normalizar, la masa total de las intersecciones no vacías es $1-0.12=0.88$, así que la masa de A es $0.5/0.88\approx0.5682$.

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule
>>> root, north, south, a, b, c, d = [Element(set(s)) for s in nodes]
>>> first = Evidence({north: 0.6, root: 0.4})
>>> second = Evidence({a: 0.5, south: 0.2, root: 0.3})
>>> raw = conjunctive_rule(first, second)
>>> [round(raw[k], 3) for k in (a, north, south, root, Element(set()))]
[0.5, 0.18, 0.08, 0.12, 0.12]
>>> round(ds_rule(first, second)[a], 4)
0.5682

```

Para cualquier nodo no vacío $X$, escribe $Q_i(X)$ como la masa del $i$-ésimo informe acumulada hasta la raíz a lo largo de la cadena de ancestros, incluida $X$ misma. Para que la intersección sea exactamente $X$, al menos un lado debe registrar directamente la masa en $X$, mientras el otro la registra en $X$ o en uno de sus ancestros ($Q$ ya incluye esto último). Restando la parte repetida en que ambos lados lo seleccionan se obtiene

$$
m_{\cap}(X)=m_1(X)Q_2(X)+m_2(X)Q_1(X)-m_1(X)m_2(X).
$$

Aquí solo se calculan los nodos no vacíos; la masa de conflicto del conjunto vacío debe calcularse por separado. Cuando la masa total es 1, $m_{\cap}(\varnothing)=1-\sum_{X \text{ es un nodo}}m_{\cap}(X)$.

```pycon
>>> from dstz import q
>>> for x in (root, north, south, a, b, c, d):
...     u, v = first.get(x, 0.0), second.get(x, 0.0)
...     predicted = u * q(x, second) + v * q(x, first) - u * v
...     assert abs(predicted - raw.get(x, 0.0)) < 1e-12

```

Pasa el valor acumulado de cada nodo padre hacia abajo desde la raíz; cada arista solo se recorre una vez. Las consultas `q` anteriores son cómodas para comprobar la aritmética término a término; para aprovechar la velocidad del árbol, se puede guardar el resultado de cada padre. [El problema computacional del capítulo 8](https://doi.org/10.1007/978-3-540-44792-4_8) también se puede leer así: primero identifica la estructura de entrada y luego estima cuántos términos hay que calcular en la práctica.

## 17.3 Qué paso rompe un informe entre regiones {#_3}

La conclusión de 17.1 se apoya en que los nodos están anidados o son disjuntos, y la fórmula de 17.2 inscribe esa condición en cada término. Un tercer escáner informa que el paquete está en A o C y asigna toda la masa a $\{A,C\}$. Este conjunto se interseca con la región norte, pero ninguno contiene al otro. La intersección es exactamente $\{A\}$ y ninguno de los dos informes le asigna masa directamente. Al sustituir en la fórmula anterior, ambos informes tienen masa directa cero en A, así que la fórmula también devuelve cero, mientras que la contribución real es $0.6\times1=0.6$. Por lo tanto, no basta con comprobar que las intersecciones siguen dentro de la familia permitida (cierre bajo intersección): todos los elementos focales deben ser nodos del mismo árbol, es decir, cualquier par debe estar anidado o ser disjunto. Añadir $\{A,C\}$ y el conjunto vacío a los 7 nodos originales da igualmente una familia de 9 conjuntos cerrada bajo intersección, pero no tiene estructura jerárquica y la fórmula sigue fallando.

```pycon
>>> across = Evidence({Element(set('AC')): 1.0})
>>> first.get(a, 0.0), across.get(a, 0.0), conjunctive_rule(first, across)[a]
(0.0, 0.0, 0.6)

```

En ese caso se puede volver a la [intersección par a par](../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule). Si los nodos representan variables distintas como el clima y el estado de las carreteras, consulta la [eliminación local](networks.md), que aprovecha qué variables comparten los factores.

Lo que queda sin resolver es la escala y las condiciones: el cierre lo garantiza el árbol, pero en cuanto aparece un informe entre regiones hay que volver de la fórmula de nodos a la intersección par a par; además, el número de nodos puede ser tan grande que la fusión par a par no alcance a terminar. El capítulo siguiente pasa al muestreo para estimar intersecciones y conflicto.

## 17.4 Recursos relacionados {#resources}

[BFTA 2025, lección 4 · Modelos gráficos y cálculo local](https://www.bfasociety.org/BFTA2025/index.html#programme) ofrece apuntes públicos. Compara un árbol de hipótesis con un grafo de variables y escribe qué objeto representa un nodo en cada uno.

## 17.5 Referencias {#references}

1. Jean Gordon, Edward H. Shortliffe (2008). [A Method for Managing Evidential Reasoning in a Hierarchical Hypothesis Space](https://doi.org/10.1007/978-3-540-44792-4_12). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 311–344.
2. Glenn Shafer, Roger Logan (2008). [Implementing Dempster’s Rule for Hierarchical Evidence](https://doi.org/10.1007/978-3-540-44792-4_18). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 449–476.
3. Jeffrey A. Barnett (2008). [Computational Methods for A Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_8). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 197–216.

[Siguiente unidad — Cálculo aproximado y muestreo con alto conflicto](sampling.md) · [Itinerario de aprendizaje](index.md)
