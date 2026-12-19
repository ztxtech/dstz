# Convertir entre marcos

[`dstz.evpiece.frame` API](../../../api/evpiece/frame.md)

## Llevar informes de categorías gruesas a un catálogo de categorías finas {#usage-dstz.evpiece.frame.refinement}

[`refinement` · Ver principio y parámetros](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement)

Cuando un informe antiguo solo da la categoría amplia a y el catálogo nuevo la divide en 1 y 2, proporciona para a el bloque formado por estas dos subcategorías.
En el ejemplo, 1.0 permanece en todo el bloque, lo que significa que solo se sabe que se cumple una de las dos.
Más adelante puede combinarse con evidencia de categorías finas sin repartir manualmente 0.5 a cada subcategoría.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> refinement(Evidence({Element('a'): 1.0}), {'a': {1, 2}})[Element({1, 2})]
1.0

```

## Resumir predicciones de categorías finas en evidencia de categorías amplias {#usage-dstz.evpiece.frame.coarsening}

[`coarsening` · Ver principio y parámetros](../../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening)

Al informar resultados de categorías amplias, reutiliza el catálogo del refinamiento: escribe las categorías amplias como claves y conjuntos de subcategorías como valores.
En el ejemplo, la categoría fina 1 ya se sabe que pertenece a a, por lo que la categoría amplia a recibe 1.0.
Si un elemento focal abarca dos categorías amplias, su masa permanece en el conjunto formado por esas dos categorías amplias.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import coarsening
>>> coarsening(Evidence({Element(1): 1.0}), {'a': {1, 2}})[Element({'a'})]
1.0

```

## Añadir una segunda dimensión desconocida a un informe univariante {#usage-dstz.evpiece.frame.vacuous_extension}

[`vacuous_extension` · Ver principio y parámetros](../../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension)

Para combinar un informe univariante con un informe conjunto, enumera primero todos los valores posibles de la otra dimensión y alinea el orden de las columnas.
En el ejemplo, el valor conocido a está a la izquierda y a la derecha solo está 1, por lo que el conjunto unitario formado por el par recibe 1.0.
Si a la derecha hay otros valores, inclúyelos todos en el conjunto completo; todo el conjunto de pares posibles comparte la masa original.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import vacuous_extension
>>> vacuous_extension(Evidence({Element('a'): 1.0}), {1})[Element({('a', 1)})]
1.0

```

## Extraer la evidencia de una columna a partir de un registro conjunto de dos columnas {#usage-dstz.evpiece.frame.marginalization}

[`marginalization` · Ver principio y parámetros](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization)

Los registros conjuntos colocan pares dentro de conjuntos y luego se indica qué columna conservar.
El ejemplo conserva la columna izquierda, por lo que el conjunto unitario que contiene a recibe 1.0. Si interesa la columna derecha, elige la coordenada 1 y consulta el resultado con valores de la columna derecha.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> marginalization(Evidence({Element({('a', 1)}): 1.0}))[Element({'a'})]
1.0

```

## Implementación interna

Estas funciones auxiliares se incluyen para leer el código fuente y depurar.

### Unificar la notación de los elementos focales puntuales antes de una transformación {#usage-dstz.evpiece.frame._transform}

[`_transform` · Ver principio y parámetros](../../../api/evpiece/frame.md#dstz.evpiece.frame._transform)

Al procesar datos que mezclan escalares y conjuntos, puedes usar primero el constructor de conjuntos como aplicación.
En el ejemplo, el escalar 1 se convierte en el conjunto que contiene solo 1 y la masa consultada sigue siendo 1.0.
Al sustituirlo por una aplicación propia, debe cubrir todas las claves; las entradas de masa cero también pasan por la comprobación de la aplicación.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import _transform
>>> _transform(Evidence({Element(1): 1.0}), set)[Element({1})]
1.0

```

### Comprobar que cada categoría fina tiene un único propietario {#usage-dstz.evpiece.frame._owners}

[`_owners` · Ver principio y parámetros](../../../api/evpiece/frame.md#dstz.evpiece.frame._owners)

Antes de resumir las categorías finas, enumera primero las categorías finas que contiene cada categoría gruesa.
En el ejemplo, la tabla inversa lleva la categoría fina 1 de vuelta a la categoría gruesa a, de modo que la clasificación posterior puede usarla directamente.
Si dos categorías gruesas incluyen ambas el 1, corrige la partición antes de engrosar.

```pycon
>>> from dstz.evpiece.frame import _owners
>>> _owners({'a': {1}})
{1: 'a'}

```

### Comprobar qué subclases contiene un elemento focal grueso al expandirlo {#usage-dstz.evpiece.frame.refinement.expand}

[`refinement.expand` · Ver principio y parámetros](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand)

Al investigar un elemento que falta en un resultado de refinamiento, pasa por la función de refinamiento externa un elemento focal que contenga solo a junto con sus bloques.
El ejemplo devuelve True, lo que indica que el conjunto expandido contiene tanto 1 como 2.
Si el elemento focal original contiene varias categorías gruesas, el resultado esperado es la unión de todos los bloques correspondientes.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True

```

### Comprobar si al proyectar varias filas se eliminan bien los duplicados {#usage-dstz.evpiece.frame.marginalization.project}

[`marginalization.project` · Ver principio y parámetros](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project)

Pasa por la función de marginalización externa dos filas con la misma columna izquierda y distinta columna derecha, conservando la columna izquierda.
La comparación del ejemplo devuelve True, lo que indica que tras proyectar las dos filas solo queda una a.
Las dos filas pertenecían originalmente al mismo elemento focal, por lo que la masa de ese elemento focal debe contarse una sola vez.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True

```
