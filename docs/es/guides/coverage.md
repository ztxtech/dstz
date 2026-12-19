# Migrar desde otras bibliotecas de evidencia

Alinea primero el marco de discernimiento, el significado del conjunto vacío y el modo de normalización, y después compara las dos salidas. Si una biblioteca devuelve un vector, confirma también en qué orden dispone los átomos.

## Elegir la función correspondiente

| Proyecto y versión comprobada | Qué se puede hacer en DSTZ | Qué sigue requiriendo tratamiento aparte al migrar |
| --- | --- | --- |
| [reineking/pyds 0.7, confirmación 30d669c](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py) | Bel, Pl, Q e inversión, conjunción, disyunción y conjunción cautelosa, condicionamiento, descomposición canónica, bayesiana generalizada y muestreo directo, muestreo independiente y por número de veces, muestreo de importancia condicional, BetP e inversa de BetP, estimación de conteos IDM, [predicción exacta de Markov](network.md) | Devoluciones de llamada de transición aleatoria, estimación de histogramas basada en intervalos de confianza y muestreo de distribuciones de probabilidad compatibles |
| [pybelief 0.1.0](https://pypi.org/project/pybelief/0.1.0/) | Masa dispersa, vectores de máscara de bits, consultas, conjunción, Dempster, Yager, conflicto, descuento, condicionamiento, BetP, Pl normalizada, inespecificidad y entropía de Deng | Métodos de objeto y umbrales de poda. El JSON externo debe convertirse al [formato DSTZ](serialization.md) |
| [R ibelief 1.3.1](https://cran.r-project.org/web/packages/ibelief/ibelief.pdf) | Conversión entre masas, Bel, Pl, Q, sumas de subconjuntos y pesos conjuntivos, PCR6, media aritmética, descuento y seis criterios de decisión | Pesos de descomposición disyuntiva `v`, la asignación completa de índices de combinación y la generación aleatoria de masas. La selección de pesos de Florea aparece en la tabla siguiente |
| [R dst 1.8.0](https://cran.r-project.org/package=dst) | Extensión vacua y marginación en marcos producto binarios, refinamiento, engrosamiento, función común e inversión de Möbius, [eliminación local multivariada](network.md) | Las tablas de relación y los nombres de columna deben convertirse a tuplas de nombres de variable y elementos focales de conjunto. La eliminación actual sigue el orden de primera aparición |
| [R evclust 2.0.3](https://cran.r-project.org/src/contrib/Archive/evclust/evclust_2.0.3.tar.gz) y [Python evclust 0.2.1](https://pypi.org/project/evclust/0.2.1/) | [ECM sobre el conjunto potencia completo](learning.md) con centros iniciales dados, que devuelve las masas de subconjuntos de clústeres y el valor objetivo de cada muestra | RECM, agrupamiento con restricciones, KEVCLUS, BPEC, evaluación de agrupamientos y predicción del modelo requieren una comparación separada para cada versión |

## Convertir masas de máscara de bits en elementos focales

Sobre `["雨", "晴"]`, la máscara de bits 1 denota lluvia, 2 denota despejado y 3 denota el conjunto completo formado por ambos. Los índices ausentes se rellenan con cero. Cambiar el orden de los átomos cambia el significado de cada índice.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector, mass_vector
>>> frame = ["雨", "晴"]
>>> weights = {1: 0.6, 3: 0.4}
>>> vector = [weights.get(mask, 0.0) for mask in range(2 ** len(frame))]
>>> source = from_mass_vector(vector, frame)
>>> source[Element({"雨"})], source[Element({"雨", "晴"})]
(0.6, 0.4)
>>> mass_vector(source, frame).tolist()
[0.0, 0.6, 0.0, 0.4]

```

## Distintas convenciones bajo el mismo nombre

| Caso | Cómo alinearlas |
| --- | --- |
| Conjunción | `conjunctive_rule` conserva el conflicto. `ds_rule` normaliza los términos no vacíos por su suma real, lo que corresponde al comportamiento predeterminado de `pyds.combine_conjunctive`. Ante un conflicto completo, `ds_rule` lanza `ValueError` |
| Conflicto | `conflict_mass` devuelve la masa del conjunto vacío K para dos fuentes en el mundo cerrado. `pyds.conflict` devuelve el peso de conflicto `−ln(1−K)`, que es infinito positivo ante un conflicto completo |
| Descuento | `shafer_discounting(ev, 0.8)` conserva el 80 % del soporte y corresponde a `discount(0.2)` de `pybelief` |
| Función común | La consulta dispersa `q(∅)` excluye la masa del conjunto vacío. La suma rápida de superconjuntos incluye el conjunto vacío y su entrada cero es la masa total. Para la descomposición canónica se usa esta última |
| Reglas de combinación | `florea_rule` usa pesos simétricos y recurre a la disyunción ante un conflicto completo. La regla 7 de `ibelief` usa pesos logarítmicos |
| Decisiones | BetP rechaza por omisión los elementos focales vacíos. `normalize_conflict=True` elimina primero el conflicto. `decide` conserva todos los resultados empatados y `bel_reject` puede devolver un conjunto vacío para indicar rechazo |
| Contenido de información | `pybelief.specificity()` corresponde a `nonspecificity`. El contenido de información se mide en bits, mientras que la pérdida EDL usa el logaritmo natural |

Las comparaciones numéricas, las diferencias conocidas y las fuentes bibliográficas de cada versión aparecen en [Validación y reproducción de algoritmos](../development/validation.md).
