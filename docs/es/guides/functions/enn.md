# Calcular masas a partir de distancias a prototipos

[`dstz.enn` API](../../api/enn.md)

## Ver la masa del conjunto completo cuando las opiniones de los prototipos se oponen {#usage-dstz.enn.prototype_masses}

[`prototype_masses` · Ver principio y parámetros](../../api/enn.md#dstz.enn.prototype_masses)

Alinea primero la escala de las características de las muestras y los prototipos, y completa después pertenencia, fiabilidad y precisión en el orden de fila de los prototipos.
En el ejemplo, la muestra coincide con el primer prototipo, pero su fiabilidad es solo 0.5, así que la mitad de la masa queda en el conjunto completo.
Al añadir un prototipo igual de fiable pero que apoya otra categoría, las dos categorías y el conjunto completo ocupan cada uno cerca de un tercio, y el último término representa la masa que aún no permite distinguir las dos categorías.

```pycon
>>> from dstz.enn import prototype_masses
>>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
[0.5, 0.0, 0.5]
>>> masses = prototype_masses([0], [[0], [0]], [[1, 0], [0, 1]], [0.5, 0.5], [1, 1])
>>> [round(float(value), 4) for value in masses]
[0.3333, 0.3333, 0.3333]

```
