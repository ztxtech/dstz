# Agrupamiento evidencial

[`dstz.clustering` API](../../api/clustering.md)

## Encontrar muestras situadas exactamente entre dos centros de conglomerado {#usage-dstz.clustering.ECMResult}

[`ECMResult` · Ver principio y parámetros](../../api/clustering.md#dstz.clustering.ECMResult)

Confirma primero que el agrupamiento ha convergido y revisa después la masa de cada fila por subconjunto de conglomerados.
En el ejemplo siguiente, la muestra intermedia cae exactamente en la posición media de los dos centros y la última columna vale 1, lo que indica que toda la masa va al conjunto formado por esos dos conglomerados.
Cuando necesites conservar esta pertenencia difusa, guarda también la columna combinada, sin quedarte solo con el máximo de las dos primeras columnas de un solo conglomerado.

```pycon
>>> from dstz.clustering import ECMResult, evidential_cmeans
>>> result: ECMResult = evidential_cmeans([[0], [1], [2]], [[0], [2]])
>>> result.converged, result.centers.tolist()
(True, [[0.0], [2.0]])
>>> result.masses[1].tolist()
[0.0, 0.0, 0.0, 1.0]

```

## Comprobar las asignaciones de agrupamiento con dos centros conocidos {#usage-dstz.clustering.evidential_cmeans}

[`evidential_cmeans` · Ver principio y parámetros](../../api/clustering.md#dstz.clustering.evidential_cmeans)

Organiza primero las muestras y los centros iniciales en matrices con un punto por fila y una característica por columna, y elige la distancia de atípico según la escala de las características.
En el ejemplo, las dos muestras coinciden cada una con un centro, así que cada fila solo tiene masa 1 en el conglomerado único correspondiente.
La primera actualización no produce desplazamiento, el objetivo es cero y la marca de convergencia es verdadera. Si los datos reales tienen una masa grande en el conjunto vacío, comprueba si la distancia de atípico se fijó demasiado pequeña.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> result = evidential_cmeans([[0], [2]], [[0], [2]])
>>> result.masses.tolist()
[[0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0]]
>>> result.objective, result.iterations, result.converged
(0.0, 1, True)

```
