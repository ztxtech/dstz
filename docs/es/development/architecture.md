# Arquitectura y extensión

## Qué módulos atraviesa una evidencia

Tomemos dos pronósticos del tiempo como ejemplo: `Element({"雨"})` determina el significado de un evento y `Evidence` registra la masa que recibe. `ds_rule` interseca los elementos focales, acumula los productos de las masas y normaliza por la suma de las masas no vacías. Si se usan permutaciones en su lugar, qué lado conserva su orden lo decide la intersección de permutaciones. Los pasos que combinan masas se pueden seguir reutilizando.

| Responsabilidad | Módulo | Convención que hay que conservar al extender |
| --- | --- | --- |
| Eventos y distribuciones | [atom](../api/core/atom.md), [distribution](../api/core/distribution.md) | El valor de la clave determina la igualdad. No modifique una clave después de insertarla en un diccionario. Los pesos usan números de punto flotante y cada algoritmo comprueba sus propios requisitos de normalización |
| Estructuras de elementos focales | [combination](../api/element/combination.md), [permutation](../api/element/permutation.md), [graph](../api/element/graph.md) | Conjuntos, permutaciones y grafos tienen valores vacíos y operaciones de intersección distintos. Las tuplas de átomos del marco producto se colocan dentro de un conjunto |
| Operaciones con evidencia | [evpiece](../api/evpiece/index.md) | Las operaciones unarias y binarias reutilizan `combine_focals`. La regla decide si el conflicto se conserva, se normaliza o se redistribuye |
| Representación numérica | [transforms](../api/math/matrix/transforms.md), [backend](../api/math/backend.md) | El último eje de un arreglo codifica los subconjuntos en un mismo orden de átomos, y las dimensiones iniciales se usan para lotes. Las diferencias entre bibliotecas numéricas se concentran en el backend |
| Aprendizaje | [EDL](../api/edl.md), [ENN](../api/enn.md), [ECM](../api/clustering.md) | Distinga tres salidas: evidencia categórica, masa sobre una sola clase más el conjunto completo, y masa completa del conjunto potencia |
| Serialización y gráficos | [serialization](../api/serialization.md), [visualization](../api/visualization.md) | JSON registra el tipo de los elementos focales y los pesos. Los gráficos cargan Matplotlib cuando se necesitan |

## Cómo añadir un backend numérico

Los algoritmos de arreglos obtienen el espacio de nombres de arreglos, la conversión a doble precisión y las funciones especiales a través de `dstz.math.backend`. El backend actual se guarda en un `ContextVar`, y `use_backend` restaura la elección anterior al salir. Aunque se lance una excepción dentro del bloque de código, la configuración externa sigue siendo válida.

```pycon
>>> from dstz import get_backend, use_backend
>>> from dstz.math.matrix.transforms import combine_vectors
>>> with use_backend("numpy"):
...     result = combine_vectors([0.0, 0.6, 0.0, 0.4], [0.0, 0.0, 0.3, 0.7])
...     print([round(value, 2) for value in result.tolist()])
[0.18, 0.42, 0.12, 0.28]
>>> get_backend()
'numpy'

```

Al añadir un backend, registre el nombre en `dstz/math/backend.py` y trate en el mismo módulo las diferencias de dispositivo, precisión, difusión (broadcasting) y funciones especiales. Los algoritmos superiores que usan los operadores comunes no necesitan cambios. `tests/test_backend.py` comprueba dónde se importan las bibliotecas numéricas dentro del paquete, la restauración del contexto y la consistencia entre resultados dispersos y de arreglos. Los backends nuevos deben añadir además las pruebas correspondientes de gradientes y lotes.

`Evidence` disperso guarda números de punto flotante de Python. `mass_vector` lo codifica en un arreglo, y `from_mass_vector` y `edl.to_evidence` convierten un solo resultado de vuelta a objeto. La pérdida de entrenamiento debe usar directamente tensores; después de convertir a objeto ya no se puede propagar hacia atrás por esa ruta.

## Cómo la eliminación local conserva el conflicto

La [inferencia de redes](../api/evpiece/network.md) representa un elemento focal multivariable como un conjunto de asignaciones permitidas. Al eliminar una variable, primero se unen los factores que contienen esa variable, se exige que todas las columnas con el mismo nombre sean iguales, y luego se elimina esa columna y se fusionan los elementos focales con la misma proyección. Las variables se procesan en orden de primera aparición y los valores devueltos se ordenan según la consulta.

Un componente independiente sin columnas todavía tiene dos resultados. `{()}` indica que existe una asignación compatible y el conjunto vacío indica que no existe ninguna. Descartar el componente subestimaría el conflicto. Cuando se piden masas brutas, la unión usa productos de masas. Cuando se pide normalización, el conjunto vacío no puede volver a ser no vacío, así que se puede descartar de antemano. Las rutas no vacías se acumulan en el dominio logarítmico y al final se resta la masa logarítmica máxima antes de exponenciar, evitando clasificar como cero masas compatibles extremadamente pequeñas.
