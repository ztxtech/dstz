# Conjuntos, permutaciones, grafos y backends numéricos

Con los mismos tres átomos A, B y C, un conjunto puede expresar qué miembros están presentes, una permutación expresa además el orden y un grafo puede expresar bifurcaciones y convergencias. Primero determina qué significa cada elemento focal, después elige la operación entre elementos focales y, por último, decide cómo tratar un resultado vacío.

## Cada elemento focal tiene su propia tabla de verdad

Dos sensores vigilan tres interruptores, A, B y C. El primer registro solo sabe que uno de A y B está encendido; el segundo registro confirma que A y B están encendidos. Ambos registros descartan C. Si solo se anota `{A, B}` como los interruptores implicados, se pierde la diferencia entre los dos registros.

[![La fila «A o B» tiene características (0, 0, −1) y masa 0.2. La fila «A y B» tiene características (+1, +1, −1) y masa 0.8.](../assets/features.png){ .lesson-figure }](../assets/features.png)

Según la convención de ternario equilibrado de la sección 2.4 de [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913), `−1` significa falso, `0` significa semi-verdadero y `1` significa verdadero. Cuando solo se sabe que un juicio no ha alcanzado `1`, aún le quedan dos posibilidades, `0` y `−1`. El ejemplo siguiente reúne el estado por resolver de la tabla 2 y el estado de ocurrencia simultánea de la ecuación (14).

| Registro | A | B | C | Masa asignada a todo el registro |
| --- | ---: | ---: | ---: | ---: |
| A, B por resolver | 0 | 0 | −1 | 0.2 |
| A, B encendidos a la vez | 1 | 1 | −1 | 0.8 |

En un conjunto aleatorio de grafos, cada fila es un grafo. Aquí se usa el mismo conjunto de vértices, mientras que `features` registra los juicios de esa fila. Cambiar el valor de cualquier vértice permite asignar masa a ese grafo de forma individual. Los vértices sin observación pueden omitir sus características, mientras que un `0` explícito tiene su propio significado.

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, ternary_features
>>> either = Graph("ABC", features=ternary_features("ABC", {"A", "B"}))
>>> both = Graph("ABC", features={"A": 1, "B": 1, "C": -1})
>>> readings = Evidence({Element(either): 0.2, Element(both): 0.8})
>>> [(dict(k.value.features)["A"], m) for k, m in readings.items()]
[(0, 0.2), (1, 0.8)]

```

`ternary_features` convierte elementos focales de conjunto según el modelo de creencia transferible (TBM). Para un elemento focal de un solo elemento, su miembro toma `1`; para un elemento focal con varios elementos, cada miembro toma `0`; y el resto de las proposiciones del marco toman `−1`. Para expresar «ocurrencia simultánea», indica la fila directamente como `both`.

La primera fila de la ecuación (14) del artículo conserva también C como semi-verdadero, con codificación `(0, 0, 0)`. Al proyectar esa fila junto con la segunda sobre conjuntos, se ve que la masa `0.2` se reparte en `{A, B, C}`.

```pycon
>>> from dstz.evpiece import ternary_mass
>>> pending = Graph("ABC", features=ternary_features("ABC", set("ABC")))
>>> original = Evidence({Element(pending): 0.2, Element(both): 0.8})
>>> ternary_mass(original) == {Element(set("ABC")): 0.2, Element(set("AB")): 0.8}
True

```

La intersección de grafos determina qué vértices y aristas se conservan. Cómo se combinan dos juicios en un vértice común lo especifica `feature_rule`. Aquí, solo en este ejemplo, se acuerda que los dos juicios tomen el valor menor. Tras intersecar el primer registro con el segundo, A y B conservan valores intermedios. `graph_rule` acumula la masa de resultados idénticos.

```pycon
>>> from functools import partial
>>> operation = partial(Graph.intersection, feature_rule=lambda node, x, y: min(x, y))
>>> result = graph_rule(readings, Evidence({Element(either): 1.0}), operation)
>>> result == {Element(either): 1.0}
True
>>> sensor = Graph("ABC", features={"A": 0.35, "B": -0.1})
>>> dict(sensor.features)["A"]
0.35

```

La operación recibe el vértice, el valor izquierdo y el valor derecho, por lo que cada vértice puede tener su propia regla. Para elegir la regla por elemento focal, se pueden leer los `features` de ambos grafos dentro de la `operation` de `graph_rule` y luego llamar a la intersección o a la unión de grafos. Si ambas partes dieron valores distintos y no se especificó una regla, se lanza `ValueError`. Cuando solo se da el valor de un lado, el resultado conserva ese valor si mantiene el vértice.

Las características de punto flotante pueden registrar mediciones continuas. Si la observación es en sí un rango y ambos extremos tienen incertidumbre, se puede usar la [integración de densidades de elementos focales intervalares](evidence.md#interval-evidence).

### Calcular la verosimilitud con registros ternarios

En la tabla 5 del artículo, A y B indican respectivamente detección de grietas y defectos de recubrimiento. Los cinco tipos de registros de inspección representan detección, exclusión y resultado pendiente con `1`, `−1` y `0` en sus dos campos. Cada fila tiene su propia probabilidad. Para calcular la verosimilitud de una grieta, se pueden reunir en un conjunto los campos de cada fila con valor `0` o `1` y luego acumular las probabilidades de los conjuntos iguales.

```pycon
>>> from dstz import Element, Evidence, Graph, pl
>>> from dstz.evpiece import ternary_mass
>>> rows = {(1, -1): 0.10, (-1, 1): 0.05, (1, 1): 0.20, (1, 0): 0.25, (0, 0): 0.40}
>>> records = Evidence({Element(Graph("AB", features={"A": x, "B": y})): p
...                     for (x, y), p in rows.items()})
>>> masses = ternary_mass(records)
>>> round(masses[Element({"A", "B"})], 2), round(pl(Element("A"), masses), 2)
(0.85, 0.95)

```

Las tres últimas filas conservan tanto A como B, con una masa total de `0.85`. Sumando los `0.10` de la fila que solo conserva A se obtiene `Pl(A) = 0.95`. Este paso reúne los tres tipos de registro en un solo conjunto; si todavía se necesita distinguir entre detectado y pendiente, se puede consultar el `records` original.

Con el mismo lote de registros también se puede comprobar el código prefijo ternario de la tabla 6. A partir de la probabilidad de aparición de cada fila se calcula la longitud media de código, expresada en dígitos ternarios por registro. Dividir la entropía de Shannon en bits por `log₂ 3` da la entropía en la misma unidad.

```pycon
>>> import math
>>> from dstz.math.stat.moment import shannon_entropy
>>> words = {(0, 0): "0", (1, 0): "1", (1, 1): "20", (1, -1): "21", (-1, 1): "22"}
>>> round(sum(p * len(words[row]) for row, p in rows.items()), 2)
1.35
>>> round(shannon_entropy(records) / math.log2(3), 3)
1.288

```

## Dejar que el elemento focal decida cómo intersecar

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, rps_left_rule, rps_right_rule
>>> left = Evidence({Element(("A", "B", "C")): 1.0})
>>> right = Evidence({Element(("C", "A")): 1.0})
>>> next(iter(rps_left_rule(left, right))).value
('A', 'C')
>>> next(iter(rps_right_rule(left, right))).value
('C', 'A')
>>> chain = Graph.from_order(("A", "B", "C"))
>>> shortcut = Graph.from_order(("A", "C"))
>>> chain.intersection(shortcut) == Graph({"A", "C"})
True

```

La intersección de grafos conserva los vértices y las aristas comunes. El primer grafo no tiene la arista `A → C`, así que tras la intersección solo quedan dos puntos aislados. En cambio, la intersección por la izquierda de permutaciones descarta B y deja A y C adyacentes en el resultado. Esta diferencia hace que las dos intersecciones no sean intercambiables.

```pycon
>>> first = Evidence({Element(chain): 1.0})
>>> second = Evidence({Element(shortcut): 1.0})
>>> graph_rule(first, second, Graph.union)[Element(chain.union(shortcut))]
1.0
>>> from dstz.evpiece import combine_focals
>>> combined = combine_focals(first, second, Graph.intersection)
>>> combined[Element(Graph({"A", "C"}))]
1.0

```

1. **¿Cómo se opera con dos elementos focales?** `combine_focals` entrega los valores originales de dos elementos focales a `operation`, y cada par obtiene un resultado. El ejemplo anterior usa `Graph.intersection` para la intersección de grafos.
2. **¿Cómo se combinan dos masas?** [`combine_focals`](../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) multiplica las masas de cada par de elementos focales y luego suma los productos de resultados iguales. Para cambiar la forma de combinar masas, hay que escribir otra función de cálculo de masa.

Un par de permutaciones puede producir varios órdenes candidatos; `wang_orthogonal_rule` reparte por igual el producto de masas de ese par entre los candidatos. `graph_rule` normaliza por omisión con la suma de masas de los grafos no vacíos; con `normalize=False` conserva el conflicto. Un grafo no es vacío mientras tenga vértices.

## Representar permutaciones con matrices de adyacencia

La diagonal registra qué elementos aparecieron; fuera de la diagonal solo se conectan dos elementos adyacentes. En `A → B → C`, si se quita B, la permutación aún puede afirmar que A va antes que C, por lo que al restringir a A y C hay que volver a unir el camino.

```pycon
>>> from dstz import Element, Evidence, encode_adjacency, decode_adjacency, rps_measures
>>> from dstz.element.adjacency import adjacency_intersection
>>> abc = encode_adjacency("ABC", "ABC")
>>> ca = encode_adjacency("CA", "ABC")
>>> decode_adjacency(adjacency_intersection(abc, ca), "ABC").value
('A', 'C')
>>> decode_adjacency(adjacency_intersection(abc, ca, side="right"), "ABC").value
('C', 'A')
>>> rankings = Evidence({Element(("A", "C")): .7, Element(("C", "A")): .3})
>>> scores = rps_measures("AC", rankings)
>>> scores["pl_sup"], scores["pl_oc"]
(1.0, 0.7)

```

Las dos permutaciones incluyen A y C, así que la verosimilitud del conjunto de apoyo es 1. Si además se exige que coincida la relación de precedencia, solo queda 0.7.
Cuando hay varios grupos de puntuaciones, se puede usar [sample_rankings, fuse_rankings y rps_marginal](functions/evpiece/rps.md) para generar evidencia de permutaciones a partir de observaciones, fusionar según la fiabilidad y luego asignar masa por posición. Aquí la puntuación más alta va primero. [Cheng et al., definiciones 9–12 y sección 6.2](https://doi.org/10.1016/j.cja.2026.104569)

## Inferir el orden en un grafo a partir de intervalos de puntuación

En el primer grupo, los rangos de A y B se tocan en 2; el segundo grupo los separa. `score_evidence` genera evidencia de grafos según el solapamiento de intervalos. Aquí las flechas apuntan de la puntuación baja a la alta y `ranking_decision` devuelve el camino de menor a mayor.

```pycon
>>> from dstz import eprm, pattern_fusion
>>> from dstz.evpiece import score_evidence, ranking_pattern, ranking_decision
>>> group1 = score_evidence({"A": [1, 2], "B": [2, 3], "C": [4]})
>>> group2 = score_evidence({"A": [1], "B": [2], "C": [3]})
>>> sorted(eprm([group1, group2], ranking_pattern, ranking_decision))
[('A', 'B', 'C')]

```

Para ver los grafos previos a la decisión y sus masas, llama a `pattern_fusion([group1, group2], ranking_pattern)`.
Fusiona par a par en el orden dado y en cada paso divide por la masa total de los eventos no vacíos. En conflicto total lanza `ValueError`.
Las convenciones concretas están en [Fusión de patrones y decisión](functions/evpiece/eprm.md) y [Zhan et al., sección 3.5 y algoritmos 1–5](https://arxiv.org/abs/2402.13058v2).

## Extender el conjunto aleatorio de grafos con NetworkX

En un conjunto aleatorio de grafos (Random Graph Set, RGS), un grafo es un elemento focal y la masa se asigna a todo el grafo. Tanto `A → B → C` como `A → C` permiten llegar de A a C. Para que la fusión conserve esa relación de alcanzabilidad común, basta con pasar a la `operation` de `graph_rule` una función que reciba dos grafos y devuelva uno.

Se puede instalar la dependencia opcional NetworkX de este ejemplo con `python -m pip install networkx`. Primero añade todos los vértices al grafo dirigido y después las aristas, para conservar los puntos aislados y la dirección de las aristas. Usa [`transitive_closure`](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_closure.html) para añadir aristas a los pares alcanzables; `reflexive=None` evita generar bucles propios.

```pycon
>>> import networkx as nx
>>> from dstz import Element, Evidence, Graph, graph_rule
>>> def reachability(graph: Graph) -> Graph:
...     network = nx.DiGraph()
...     network.add_nodes_from(graph.vertices)
...     network.add_edges_from(graph.edges)
...     paths = nx.transitive_closure(network, reflexive=None)
...     return Graph(paths.nodes, paths.edges, features=graph.features)
...
>>> def common_reachability(left: Graph, right: Graph) -> Graph:
...     return reachability(left).intersection(reachability(right))
...
>>> chain = Graph.from_order(("A", "B", "C"))
>>> shortcut = Graph.from_order(("A", "C"))
>>> first = Evidence({Element(chain): 0.6, Element(shortcut): 0.4})
>>> second = Evidence({Element(shortcut): 0.75, Element(Graph({"D"})): 0.25})
>>> direct = graph_rule(first, second, normalize=False)
>>> reachable = graph_rule(first, second, operation=common_reachability, normalize=False)
>>> target = Element(shortcut)
>>> isolated = Element(Graph({"A", "C"}))
>>> empty = Element(Graph(()))
>>> for result in (direct, reachable):
...     print(f"{result.get(target, 0.0):.2f}",
...           f"{result.get(isolated, 0.0):.2f}",
...           f"{result.get(empty, 0.0):.2f}")
0.30 0.45 0.25
0.75 0.00 0.25

```

Las tres columnas dan, en orden, la masa sin normalizar del grafo con una sola arista `A → C`, del grafo con solo los dos puntos aislados A y C, y del grafo vacío.

La flecha de la primera fila representa conexión directa. La arista se conserva solo si se cruzan las dos rutas directas, con masa `0.4 × 0.75 = 0.30`. La intersección de la cadena con la ruta directa deja solo dos puntos aislados, lo que da `0.6 × 0.75 = 0.45`. La flecha de la segunda fila representa alcanzabilidad, que también cuenta si pasa por B, así que la masa de `A → C` es `0.30 + 0.45 = 0.75`.

El grafo con solo D no tiene vértices comunes con ninguno de los dos grafos de la primera evidencia, así que los dos conflictos valen `0.25`. Prueba a cambiar D por A y vuelve a ejecutar el ejemplo. Entonces los conflictos de ambas filas son cero, y con `reachable.get(Element(Graph({"A"})), 0.0)` se lee el `0.25` que recibe el grafo con solo el vértice A.

Si se quiere conservar la alcanzabilidad que apoya cualquiera de las fuentes, primero cambia la A de la segunda evidencia por la D del ejemplo original y luego cambia `intersection` por `union` en `common_reachability`.

## Dibujar las relaciones de conexión

`plot_focals` acepta evidencia de permutaciones o evidencia de grafos. Cada elemento focal tiene su propio subgráfico, ordenados por masa. En la primera figura siguiente, entre A y B hay aristas en ambos sentidos y D es un punto aislado. El último elemento focal no tiene vértices y conserva 0.1 de conflicto.

```pycon
>>> from dstz import plot_focals
>>> network = Graph("ABCD", [("A", "B"), ("B", "A"), ("B", "C")])
>>> graphs = Evidence({Element(network): 0.55, Element(shortcut): 0.35, Element(Graph(())): 0.1})
>>> drawing = plot_focals(graphs)
>>> len(drawing.axes), len(plot_focals(left).axes)
(3, 1)

```

![Tres elementos focales de grafo con masas 0.55, 0.35 y 0.1, que representan respectivamente un grafo de cuatro vértices, una cadena y el grafo vacío.](structured.png)

Guarda con `drawing.savefig("graphs.svg")`. Aquí se usan etiquetas cortas para mostrar grafos pequeños; las redes complejas conviene mostrarlas por grupos.

## Cuándo conviene usar arreglos

Si cada evidencia tiene pocos elementos focales, prefiere `Evidence` disperso. Si ya se dispone de un lote completo de vectores con la última dimensión ordenada por subconjuntos binarios, se puede usar la transformada de Möbius rápida. En el marco `["A", "B"]`, los índices 0, 1, 2 y 3 representan, en ese orden, el conjunto vacío, A, B y el conjunto completo. Los dos vectores deben usar el mismo orden de átomos.

```pycon
>>> from dstz import get_backend, use_backend
>>> from dstz.math.matrix.transforms import mass_vector, combine_vectors, from_mass_vector
>>> frame = ["A", "B"]
>>> source = Evidence({Element({"A"}): 0.6, Element(set(frame)): 0.4})
>>> with use_backend("numpy"):
...     vector = mass_vector(source, frame)
...     fused = combine_vectors(vector, [0, 0, 0.3, 0.7])
...     print([round(value, 2) for value in fused.tolist()])
[0.18, 0.42, 0.12, 0.28]
>>> result = from_mass_vector(fused, frame, atol=1e-12)
>>> round(result[Element(set())], 2)
0.18
>>> get_backend()
'numpy'

```

Basta con cambiar el nombre de `use_backend("numpy")` por `torch` o `jax` para cambiar de backend. Se pueden anidar; al salir del bloque de código se restaura la configuración anterior. Las dimensiones iniciales de `combine_vectors` se pueden difundir; la longitud del último eje debe coincidir. La interfaz de arreglos conserva el grafo de cómputo; al volver a `Evidence` disperso se usan flotantes de Python.

En `powerset_transform`, `commonality` calcula sumas sobre superconjuntos y `implicability` sumas sobre subconjuntos. Ambos conservan el término del conjunto vacío, así que el término cero del primero es la masa total y el término cero del segundo es el conflicto. La consulta escalar heredada `dstz.q` excluye la masa del conjunto vacío; `q(∅)` es la suma de las masas no vacías. Si se mezclan estas dos definiciones, la transformada inversa pierde el conflicto.

`belief_transform` calcula Bel o Pl por lotes. Ninguno registra directamente la masa del conjunto vacío; al invertir se recupera el conflicto restando al total conocido el valor del conjunto completo. La masa total por omisión es 1; al tratar datos sin normalizar se pasa `total_mass`.

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> bounds = belief_transform(fused, domain="plausibility")
>>> [round(value, 2) for value in bounds.tolist()]
[0.0, 0.7, 0.4, 0.82]
>>> restored = belief_transform(bounds, domain="plausibility", inverse=True)
>>> [round(value, 2) for value in restored.tolist()]
[0.18, 0.42, 0.12, 0.28]

```

La transformada rápida procesa cada bit binario una vez; cada vector requiere `O(n 2ⁿ)` operaciones y `O(2ⁿ)` de almacenamiento. Un vector de doble precisión con 20 átomos ocupa 8 MiB, mientras que una matriz cuadrada explícita requiere 8 TiB. El cálculo real también genera arreglos intermedios y gradientes. Con muchos átomos se puede usar `monte_carlo_conjunctive` para estimar la frecuencia de intersecciones; con conflicto muy alto, un muestreo finito puede no encontrar ningún par compatible.

## La misma masa, distinto número de estados internos

```pycon
>>> from dstz.math.stat.moment import deng_entropy, rps_entropy, shannon_entropy, nonspecificity
>>> pair = Evidence({Element(("A", "B")): 1.0})
>>> [round(measure(pair), 3) for measure in (shannon_entropy, nonspecificity, deng_entropy, rps_entropy)]
[0.0, 1.0, 1.585, 2.0]

```

La masa se concentra en un solo elemento focal; la entropía de Shannon calculada por categorías de masa es 0. Este elemento focal tiene dos átomos y la no especificidad es 1 bit. La entropía de Deng cuenta los tres subconjuntos no vacíos y la entropía RPS cuenta las cuatro permutaciones no vacías. Ambas dan `log₂ 3` y `log₂ 4`, respectivamente.

`ternary_codes` da el espacio ternario completo de la ecuación (18), incluidos todo falso y todo verdadero. Al calcular la entropía máxima de Deng, las tablas 3 y 4 del artículo solo enumeran las codificaciones con al menos un bit semi-verdadero. Para $n$ proposiciones hay en total $3^n-2^n$ codificaciones de ese tipo, cada una con la misma masa.

```pycon
>>> from dstz import max_deng_codes, ternary_codes
>>> len(list(ternary_codes(2))), len(list(ternary_codes(3)))
(9, 27)
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]
>>> len(list(max_deng_codes(3)))
19

```

Reúne en un conjunto los átomos con valor `0` o `1` de cada fila. Con dos átomos, las tres últimas filas corresponden a `{A, B}`, así que ese conjunto recibe `3/5` y los dos conjuntos de un elemento reciben `1/5` cada uno. Para comprobar la ecuación (15) del artículo a partir de las codificaciones, se puede proyectar sobre conjuntos la masa equidistribuida de cada fila y luego calcular la entropía de Deng.

```pycon
>>> frame = "ABC"
>>> codes = list(max_deng_codes(len(frame)))
>>> uniform = Evidence({Element(Graph(frame, features=dict(zip(frame, code)))): 1 / len(codes)
...                     for code in codes})
>>> math.isclose(deng_entropy(ternary_mass(uniform)), math.log2(19))
True

```

### Cómo calcular la cota superior de la entropía cuando solo se conoce el número de átomos

Si solo se necesita la cota superior, basta con pasar el número de átomos del marco de discernimiento. `max_deng_entropy` calcula el número de estados con $3^n-2^n$ de la ecuación (15). `max_rps_entropy` cuenta por longitud de permutación; ambas funciones evitan la sobrecarga de enumerar los elementos focales.

Antes de comparar la entropía medida con la cota superior, unifica la representación de los elementos focales y combina la masa de elementos focales iguales. Por ejemplo, si `Element("A")` y `Element({"A"})` representan ambos el conjunto unitario A y cada uno tiene masa `0.5`, pasar las dos claves directamente a `deng_entropy` calcula 1 bit. Tras combinarlas, la masa de A es `1.0` y la entropía es 0 bit. Los elementos unitarios dentro de permutaciones también deben escribirse de forma unificada como `Element(("A",))`.

Por ejemplo, cuando A, B y C pueden aparecer en cualquier orden, las tres permutaciones de un elemento tienen 1 estado interno cada una, las seis de dos elementos tienen 4 cada una y las seis de tres elementos tienen 15 cada una. En total, $3\times1+6\times4+6\times15=117$, y la entropía máxima RPS correspondiente es $\log_2 117$ bit. [Maximum Entropy of Random Permutation Set, ecuación (19) y tabla 1](https://arxiv.org/abs/2203.11941v1)

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(max_deng_entropy(3), deng_entropy(ternary_mass(uniform)))
True

```

Para ver cuánta masa recibe cada elemento focal, se pueden llamar `max_deng_entropy_distribution` o `max_rps_entropy_distribution` de `dstz.math.stat.distribution` en un marco pequeño.

La siguiente página explica [cómo entrenar modelos de evidencia](learning.md).
