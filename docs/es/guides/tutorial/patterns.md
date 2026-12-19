# 22　Características de grafos y razonamiento por patrones

!!! abstract "Puntos clave del capítulo"
    - **Problema**: dos inspecciones tienen los mismos vértices y aristas pero juicios distintos; si el focal solo guarda vértices y aristas, ambas caen en el mismo grafo y no se puede leer qué está confirmado y qué está pendiente.
    - **Guía**: ¿pueden dos valores, verdadero y falso, representar lo aún no resuelto? ¿Cómo poner el juicio junto con el grafo en el focal para que un mismo grafo lleve juicios distintos? Al fusionar dos grafos, ¿con qué regla se combinan los juicios de los vértices?
    - **Método**: el grafo entero se toma como focal y cada vértice lleva un rasgo ternario: $-1$ falso, 0 medio verdadero, $+1$ verdadero; la intersección de grafos toma los vértices y aristas comunes, y los rasgos se combinan con una regla dada por la tarea (por ejemplo mínimo o máximo).
    - **Límites**: el espacio de codificación tiene $3^n$ filas y, con $n=3$, 27 filas; al calcular la máxima entropía de Deng se excluyen las 8 filas que solo toman $\pm1$ y quedan 19 filas.

**Estructura del capítulo**

```mermaid
mindmap
  root((Características de grafos y razonamiento por patrones))
    22.1 Un mismo grafo, dos tablas de verdad
      Vértices con rasgo ternario
      El juicio se escribe en el rasgo de vértice
    22.2 Cuándo se exige al menos un 0
      Restricción de la máxima entropía de Deng
      27 filas y 19 filas
    22.3 Cómo participan los rasgos en la fusión
      Intersección de aristas comunes
      Reglas de mínimo o máximo
    22.4 Inferir el grafo de ordenación desde intervalos de puntuación
      Conteo y estratificación
      Denominador cero no definido
    Límites
      La regla de rasgos no es única
```

### Repaso previo

La unidad 13 toma el grafo dirigido completo como focal e interseca dos registros por pares, conservando solo los vértices y aristas directas comunes: el primer registro asigna masa 0.6 a la cadena A → B → C y 0.4 a la bifurcación A → B, A → C; el segundo asigna 0.75 al grafo directo que solo tiene A → C y 0.25 al grafo que solo contiene D. Tras la conjunción no normalizada, el grafo directo obtiene $0.4\times0.75=0.30$, el grafo con solo los vértices aislados A y C obtiene $0.6\times0.75=0.45$ y el grafo vacío 0.25; quitado el grafo vacío y normalizado, quedan 0.40 y 0.60. La unidad 21 escribe después los caminos como una matriz de adyacencia en el marco ABC, con 1 en la diagonal para las estaciones que aparecieron y 1 en el resto para las aristas directas; el camino B → C → A solo ocupa esta tabla fija.

Estas dos representaciones tratan vértices y aristas como toda la información: la intersección de grafos lee qué se dibujó en común y la diagonal de la matriz de adyacencia solo registra si una estación apareció. Si dos inspecciones tienen los mismos vértices y aristas y solo difieren en el juicio sobre los vértices (una confirma que ambos están abiertos y la otra lo deja pendiente), sin rasgos de vértice las dos caen en el mismo focal de grafo: las masas 0.2 y 0.8 suman 1.0 y el juicio no tiene lugar en la tabla. Con la proyección ternaria que solo conserva vértices con valor 0 o $+1$, los dos registros caen en el conjunto $\{A,B\}$ y C queda excluido por valer $-1$. Poner el juicio junto con el grafo en el focal, definir cómo expresa el valor de un vértice un estado intermedio y fijar cómo se combinan al fusionar son las preguntas que responde este capítulo.

### Limitaciones anteriores

- **Representación sin juicio**: la unidad 13 mete el grafo en el focal y la intersección toma vértices y aristas comunes; la unidad 21 guarda el camino como matriz de adyacencia; ninguna deja lugar para el juicio en los vértices.
- **El juicio no tiene lugar**: dos inspecciones con vértices y aristas idénticos caen, sin rasgos, en el mismo focal de grafo y las masas 0.2 y 0.8 suman 1.0; al proyectar con el rasgo ternario, C queda excluido por valer $-1$ y ambas caen en $\{A,B\}$ (masas en 22.1).
- **El juicio no se recupera**: 22.1 cambia 0.8 por 0.3 y la otra masa por 0.7; las masas del conjunto proyectado no cambian y la diferencia no puede recuperarse.
- **Un registro binario no basta**: el estado intermedio solo puede elegir entre falso y verdadero y comparte la misma codificación con el falso o el verdadero auténticos.

### Ideas de esta unidad

- **El juicio se registra con el focal**: el focal queda determinado por el grafo y un conjunto de rasgos de vértice; los dos registros son dos focales distintos y cada uno ocupa su masa.
- **El ternario acoge el estado intermedio**: $-1$ falso, 0 medio verdadero, $+1$ verdadero; en el orden A, B, C, $(0,0,-1)$ y $(1,1,-1)$ se separan en la codificación.
- **Reparto de la fusión**: la intersección de grafos fija los vértices y aristas comunes, y los rasgos de los vértices comunes los decide otra regla dada.
- **El umbral se lee**: 22.3 usa mínimo o máximo cuando se exige que ambas máquinas cumplan o basta una; el umbral $t$ se lee directamente en el valor del rasgo.
- **Estructura de conteo interna**: un focal no vacío $S$ tiene $2^{|S|}-1$ elecciones internas; sumándolas se obtienen las 19 filas de 22.2, resultado de $3^3-2^3$.

!!! important "Conclusión clave"
    El rasgo ternario convierte $(0,0,-1)$ y $(1,1,-1)$ en dos focales, cada uno con su masa; al fusionar, la intersección de grafos toma los vértices y aristas comunes y los rasgos de vértice toman el valor que marque la regla dada por la tarea.

### Límites y costos

- **La regla no es única**: con lecturas 0 y 0.6, el mínimo da 0 y el máximo 0.6; con umbral 0.5 se juzga no cumplido y cumplido, respectivamente.
- **La puntuación numérica y el modelo de intervalos son distintos**: aquí el valor del rasgo se toma como puntuación real y la regla debe darla la tarea; para representar un rango con extremos aleatorios hay que construir otro modelo de evidencia con intervalos.
- **La ordenación por intervalos se basa en conteos**: cuando la puntuación solo es un intervalo, el orden se infiere por conteo y estratificación, y la masa del grafo de ordenación proviene de la proporción del conteo del grupo sobre el total (22.4).
- **Conteo cero no definido**: en 22.4 los intervalos de dos candidatos son ambos $[2,2]$, todas las observaciones se omiten, el denominador de normalización es cero y el código lanza `ValueError`.

!!! warning "Trampa frecuente"
    La regla de fusión no la determinan los datos por sí solos: tomar el mínimo o el máximo cambia la conclusión y primero debe acordarla la tarea.

## 22.1　Un mismo grafo, dos tablas de verdad {#truth}

Para separar «pendiente» y «confirmado» en dos focales, primero hay que dar a cada vértice una coordenada capaz de guardar valores intermedios. En el orden A, B, C, use $-1$ para falso, 0 para medio verdadero y $+1$ para verdadero. En el primer registro está pendiente resolver si A y B están abiertos; cada miembro del focal multi-elemento se anota como medio verdadero 0 y lo que está fuera del focal como $-1$, con codificación $(0,0,-1)$. El segundo registro confirma que ambos están abiertos y se codifica como $(1,1,-1)$. Los dos grafos tienen los mismos vértices y aristas y rasgos de vértice distintos, así que pueden guardarse como dos focales separados. 0.2 y 0.8 son las masas de esos dos focales.

[![Los mismos tres vértices sustentan dos vectores de rasgos, (0, 0, −1) y (+1, +1, −1).](../../assets/features.png){ .lesson-figure }](../../assets/features.png)

```pycon
>>> from dstz import Element, Evidence, Graph, ternary_features, graph_rule
>>> from dstz.evpiece import ternary_mass
>>> pending = Graph('ABC', features=ternary_features('ABC', {'A', 'B'}))
>>> confirmed = Graph('ABC', features={'A': 1, 'B': 1, 'C': -1})
>>> reports = Evidence({Element(pending): 0.2, Element(confirmed): 0.8})
>>> for key, mass in reports.items():
...     print(tuple(dict(key.value.features)[x] for x in 'ABC'), mass)
(0, 0, -1) 0.2
(1, 1, -1) 0.8
>>> ternary_mass(reports) == {Element(set('AB')): 1.0}
True

```

`ternary_mass` conserva los vértices con valor 0 o $+1$ y luego suma las masas que se proyectan al mismo conjunto. Los dos registros se proyectan a AB y la masa total es $0.2+0.8=1$. Antes de proyectar se puede leer que la masa que confirma ambos abiertos es 0.8. Si se cambia por 0.3 y la otra por 0.7, la proyección sigue siendo la misma, de modo que esa información no puede recuperarse de la masa del conjunto.

## 22.2　Cuándo se exige al menos un 0 {#0}

```pycon
>>> from dstz import ternary_codes, max_deng_codes
>>> all_rows = set(ternary_codes(3))
>>> entropy_rows = set(max_deng_codes(3))
>>> len(all_rows), len(entropy_rows), (1, 1, -1) in entropy_rows
(27, 19, False)
>>> entropy_rows == {row for row in all_rows if 0 in row}
True

```

Al registrar estados de interruptores se pueden usar todas las filas de codificación; al calcular la máxima entropía de Deng solo participa una parte en el conteo, y primero hay que contar bien dónde está la diferencia. En el espacio de codificación para calcular la máxima entropía de Deng, cada focal no vacío $S$ corresponde a $2^{|S|}-1$ elecciones internas. Fijado $S$, para cada $T\subseteq S$ no vacío se pone $+1$ en las posiciones de $S\setminus T$, 0 en las de $T$ y $-1$ fuera de $S$, lo que da exactamente $2^{|S|}-1$ filas; cuando $T=\varnothing$, todas las posiciones dentro de $S$ son $+1$ y las de fuera siguen siendo $-1$, y esas filas, junto con la fila de todo $-1$ ($S=\varnothing$), forman exactamente las $2^n$ filas que solo contienen $-1$ y $+1$, así que se excluyen. Con $S=\{A,B\}$, por ejemplo, se conservan $(0,0,-1)$, $(0,1,-1)$ y $(1,0,-1)$. En el marco completo de tres elementos, de las $3^3$ filas se restan las $2^3$ filas con solo $-1$ y $+1$, y quedan 19 filas. Al registrar estados de interruptores se pueden usar las 27 filas, incluida $(1,1,-1)$. Véase [el artículo de codificación ternaria y los ejemplos de tabla](../structure.md) y [la derivación de la entropía máxima](information.md#maximum).

## 22.3　Cómo participan los rasgos en la fusión {#_1}

Una vez fijada la intersección de la estructura del grafo (vértices y aristas comunes), los rasgos de los vértices comunes aún necesitan una regla de combinación acordada aparte. Aquí se usan puntuaciones de coma flotante: 0.0 es una lectura real de 0, no la codificación de medio verdadero de 22.1. Dos instrumentos dan a A puntuaciones de 0 y 0.6 en la misma escala. Supóngase que la condición de aceptación es que la puntuación alcance al menos el umbral $t$. Si se exige que ambos instrumentos cumplan, la condición equivalente es $\min(x,y)\ge t$. Si basta que uno cumpla, la condición equivalente es $\max(x,y)\ge t$. Abajo se fija la intersección de grafos y solo se cambia la regla de rasgos de los vértices comunes.

```pycon
>>> from functools import partial
>>> first = Evidence({Element(Graph('A', features={'A': 0.0})): 1.0})
>>> second = Evidence({Element(Graph('A', features={'A': 0.6})): 1.0})
>>> for rule in (min, max):
...     operation = partial(Graph.intersection, feature_rule=lambda node, x, y: rule(x, y))
...     fused = graph_rule(first, second, operation)
...     key = next(iter(fused))
...     print(dict(key.value.features)['A'], fused[key])
0.0 1.0
0.6 1.0

```

Por ejemplo, con $t=0.5$, según el mínimo A no cumple y según el máximo A cumple. Las dos fusiones tienen solo un par de focales de grafo con masa 1, y los grafos intersecados contienen A, así que la masa del grafo resultante es 1 en ambos casos. El valor de rasgo 0 aquí es una puntuación real. Para representar un rango de medición con extremos aleatorios hay que construir un [modelo de evidencia con intervalos](continuous.md).

## 22.4　Inferir el grafo de ordenación desde intervalos de puntuación {#eprm}

Cuando la puntuación es un solo número, el orden lo da directamente su magnitud; cuando cada candidato solo tiene un rango, el orden se lee mediante conteo y estratificación. El modelo de razonamiento por patrones de evidencia (EPRM) especifica por separado la regla de fusión de los focales y la regla de decisión basada en el resultado de la fusión. Primero se construyen intervalos cerrados con el mínimo y el máximo de cada puntuación, lo que da $[1,2]$ para A, $[2,3]$ para B y $[4,4]$ para C.

Para cada observación, se buscan todos los intervalos que contienen esa puntuación y se cuenta una vez cada subconjunto no vacío de los candidatos correspondientes. Si la puntuación cae dentro de los intervalos de todos los candidatos, la observación se omite. La puntuación 2 está en el borde común de A y B y sus dos apariciones aportan una cuenta a A, B y AB, respectivamente. Las puntuaciones 1, 3 y 4 aportan una cuenta a A, B y C, respectivamente, de modo que las cinco observaciones producen nueve cuentas.

```pycon
>>> from dstz import pattern_fusion, eprm
>>> from dstz.evpiece import score_interval_counts, score_evidence, ranking_pattern, ranking_decision
>>> scores = {'A': [1, 2], 'B': [2, 3], 'C': [4]}
>>> counts = score_interval_counts(scores)
>>> sorted((''.join(sorted(k)), v) for k, v in counts.items())
[('A', 3), ('AB', 2), ('B', 3), ('C', 1)]
>>> group = score_evidence(scores)
>>> sorted((round(p, 4), sorted(k.value.edges)) for k, p in group.items())
[(0.2222, [('A', 'C'), ('B', 'C')]), (0.7778, [('A', 'B'), ('B', 'C')])]

```

Los candidatos de cada grupo comparten el promedio de todas las observaciones del grupo y los candidatos fuera del grupo conservan su propio promedio. Se estratifica por promedio de menor a mayor y solo se trazan aristas entre capas adyacentes, de la puntuación menor a la mayor.

- Los grupos de un solo elemento A, B y C conservan sus promedios originales 1.5, 2.5 y 4, generan la misma cadena A → B → C y suman una masa de $(3+3+1)/9=7/9$.
- El promedio combinado del grupo AB es $(1+2+2+3)/4=2$. A y B empatan y apuntan cada uno a C; la masa de este grafo es $2/9$.

La premisa para obtener masa a partir de las cuentas es que el conteo total sea mayor que cero. Si solo hay dos candidatos A y B y cada uno recibe una única puntuación 2, los dos intervalos cerrados son $[2,2]$. Las dos observaciones caen en todos los intervalos y, según la regla, se omiten ambas. En ese caso `score_evidence` lanza `ValueError`, porque el denominador de la normalización es cero.

Añada después una evidencia que asigna toda su masa a A → B → C y compruebe la masa de los grafos y el camino de decisión tras la fusión.

```pycon
>>> clear = score_evidence({'A': [1], 'B': [2], 'C': [3]})
>>> result = pattern_fusion([group, clear], ranking_pattern)
>>> list(result.values())
[1.0]
>>> sorted(eprm([group, clear], ranking_pattern, ranking_decision))
[('A', 'B', 'C')]

```

`ranking_pattern` compara primero el número de apariciones de cada arista con el de su arista inversa y conserva la dirección que domina estrictamente. Al emparejar dos cadenas se obtiene la cadena original. Al emparejar el grafo de empates con la cadena, A → B, B → C y A → C no tienen arista inversa. En este grafo sin ciclos, el camino más largo del inicio A al final C es A → B → C, por lo que el operador de ordenación descarta la arista directa A → C. Los dos emparejamientos dan el mismo grafo, con masa $(7/9)\times1+(2/9)\times1=1$. `ranking_decision` lee en este único grafo de máxima masa el camino de la puntuación menor a la mayor. Si en lugar de esto se toma la intersección de grafos ordinaria entre el grafo de empates y la cadena, ¿qué aristas desaparecen? Lea [el preprint v2, algoritmos 1–5](https://arxiv.org/abs/2402.13058v2), el [código del operador de ordenación](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern) y el [ejercicio de intersección de grafos](graphset.md).

Los problemas que quedan están del lado del conteo y del significado: $3^n$ crece exponencialmente con el número de vértices, y el criterio de registro (27 filas) y el criterio de conteo de la entropía (19 filas) deben acordarse por separado; al tomar mínimo o máximo, las lecturas en los vértices comunes son 0 y 0.6, y la regla no tiene una respuesta única. Los métodos del texto principal se cierran aquí; la página siguiente de experimentos integrales solo combina las representaciones ya disponibles y aplica las masas, conflictos y decisiones existentes al pronóstico reenviado.

## 22.5　Recursos relacionados {#resources}

Use la [reducción transitiva de NetworkX](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_reduction.html) para revisar el grafo acíclico dirigido de tres puntos de este capítulo. Añada A → B, B → C y A → C, y observe qué arista se puede eliminar manteniendo la alcanzabilidad entre cualquier par de puntos.

## 22.6　Referencias (References) {#references}

1. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
2. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.

[Experimento integral　Un pronóstico reenviado](lab.md) · [Ruta de aprendizaje](index.md)
