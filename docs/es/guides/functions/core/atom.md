# Definir y comparar elementos focales

[`dstz.core.atom` API](../../../api/core/atom.md)

## Elegir campos de identidad para un elemento focal personalizado {#usage-dstz.core.atom.Item}

[`Item` · Ver principio y parámetros](../../../api/core/atom.md#dstz.core.atom.Item)

Cuando un elemento focal personalizado se va a usar como clave de diccionario, elige primero los atributos que determinan si dos elementos son iguales y declara esos nombres en la subclase.
En el ejemplo se crean dos elementos con el mismo nombre a partir de una subclase concreta; en el conjunto queda solo uno, lo que muestra que se tratan como la misma clave.

```pycon
>>> from dstz.core.atom import Element, Item
>>> labels = [Element('A'), Element('A')]
>>> isinstance(labels[0], Item), len(set(labels))
(True, 1)

```

## Comprobar si una subclase completó la inicialización de la clase base {#usage-dstz.core.atom.Item.\_\_init\_\_}

[`Item.__init__` · Ver principio y parámetros](../../../api/core/atom.md#dstz.core.atom.Item.__init__)

Al depurar un elemento personalizado al que le falta un atributo interno, confirma primero que el constructor de la subclase llama al inicializador de la clase base.
En el ejemplo, True indica que el atributo reservado se ha vaciado; la etiqueta A real debe leerse igualmente de la propiedad pública value.

```pycon
>>> from dstz.core.atom import Element
>>> Element('A')._value is None
True

```

## Confirmar qué campos de identificación declara una subclase {#usage-dstz.core.atom.Item.idattr}

[`Item.idattr` · Ver principio y parámetros](../../../api/core/atom.md#dstz.core.atom.Item.idattr)

Al diseñar un tipo nuevo, enumera los atributos necesarios para la comparación y el hash, sin incluir información mutable como el nombre visible.
El ejemplo lee la implementación por omisión de la propiedad abstracta y obtiene una tupla vacía, mientras que un elemento concreto devuelve una lista con value, lo que indica que la subclase ya especificó el criterio de comparación.

```pycon
>>> from dstz.core.atom import Element, Item
>>> Item.idattr.fget(Element('A'))
()
>>> Element('A').idattr
['value']

```

## Decidir si dos registros pueden compartir un elemento focal {#usage-dstz.core.atom.Item.\_\_eq\_\_}

[`Item.__eq__` · Ver principio y parámetros](../../../api/core/atom.md#dstz.core.atom.Item.__eq__)

Antes de combinar registros de fuentes distintas, unifica las etiquetas de ambos lados en la misma forma de valor.
En el ejemplo dos elementos focales de conjunto creados de forma independiente se comparan como iguales, y se puede usar uno para buscar el registro escrito con el otro.
Si un lado usa la cadena A y el otro un conjunto que solo contiene A, primero hay que unificar la representación.

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A'}) == Element({'A'})
True

```

## Verificar claves de diccionario con distinto orden de entrada {#usage-dstz.core.atom.Item.\_\_hash\_\_}

[`Item.__hash__` · Ver principio y parámetros](../../../api/core/atom.md#dstz.core.atom.Item.__hash__)

Dos registros pueden listar el mismo conjunto de candidatos en distinto orden; al crear el índice se pueden envolver como elementos focales de conjunto.
El ejemplo devuelve True, lo que muestra que el valor de hash coincide aunque se invierta el orden de entrada.
Que el hash coincida aún puede deberse a una colisión; para decidir si dos elementos focales son iguales hay que usar la comparación de igualdad.

```pycon
>>> from dstz.core.atom import Element
>>> hash(Element({'A', 'B'})) == hash(Element({'B', 'A'}))
True

```

## Distinguir un conjunto de candidatos de una lista ordenada de candidatos {#usage-dstz.core.atom.Element}

[`Element` · Ver principio y parámetros](../../../api/core/atom.md#dstz.core.atom.Element)

Cuando solo se sabe que la respuesta está entre A y B se usa un conjunto; cuando hay que registrar quién va primero, se usa una tupla.
En el ejemplo, al intercambiar el orden de los miembros el elemento focal de conjunto sigue siendo igual, pero el de permutación no.
Antes de crear una distribución, determina si la tarea necesita conservar el orden.

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A', 'B'}) == Element({'B', 'A'})
True
>>> Element(('A', 'B')) == Element(('B', 'A'))
False

```

## Guardar una clasificación existente como elemento focal de permutación {#usage-dstz.core.atom.Element.\_\_init\_\_}

[`Element.__init__` · Ver principio y parámetros](../../../api/core/atom.md#dstz.core.atom.Element.__init__)

Ordena la clasificación en una tupla según su orden y entrégala al constructor para que un conjunto no pierda las posiciones.
En la tupla leída, B sigue delante de A.
Si se usa un conjunto mutable, no modifiques in situ el conjunto que ya se usó como clave después de crear el elemento.

```pycon
>>> from dstz.core.atom import Element
>>> Element(('B', 'A')).value
('B', 'A')

```

## Depurar por qué la información adicional no afecta a la deduplicación {#usage-dstz.core.atom.Element.idattr}

[`Element.idattr` · Ver principio y parámetros](../../../api/core/atom.md#dstz.core.atom.Element.idattr)

Si tras añadir una nota a un elemento dos registros siguen fusionándose en la misma clave, revisa qué campos intervienen en la comparación.
En el ejemplo la lista solo contiene value, lo que muestra que aunque las notas difieran, dos elementos del mismo tipo siguen siendo iguales si el valor es el mismo.

```pycon
>>> from dstz.core.atom import Element
>>> Element(1).idattr
['value']

```

## Mostrar una sola etiqueta de clima en la leyenda {#usage-dstz.core.atom.Element.\_\_str\_\_}

[`Element.__str__` · Ver principio y parámetros](../../../api/core/atom.md#dstz.core.atom.Element.__str__)

Al mostrar la clase predicha, se puede convertir el elemento en texto y pasarlo a la leyenda.
El ejemplo obtiene rain, sin el nombre de la clase envolvente.
Un texto con el mismo nombre puede venir de tipos distintos, así que al consultar pesos más adelante hay que conservar el elemento original.

```pycon
>>> from dstz.core.atom import Element
>>> str(Element('rain'))
'rain'

```

## Reconocer el orden de una permutación en la salida de depuración {#usage-dstz.core.atom.Element.\_\_repr\_\_}

[`Element.__repr__` · Ver principio y parámetros](../../../api/core/atom.md#dstz.core.atom.Element.__repr__)

Al revisar un lote de permutaciones, primero se puede ver cómo se muestra un elemento dentro de un contenedor.
En el ejemplo, los paréntesis y la coma indican que la tupla subyacente pone 2 antes que 1.
Para recuperar el objeto desde un registro, hay que usar otra interfaz de serialización de evidencia que guarde la información de tipo.

```pycon
>>> from dstz.core.atom import Element
>>> repr(Element((2, 1)))
'(2, 1)'

```

## Contar cuántos candidatos contiene un elemento focal de conjunto {#usage-dstz.core.atom.Element.\_\_len\_\_}

[`Element.__len__` · Ver principio y parámetros](../../../api/core/atom.md#dstz.core.atom.Element.__len__)

Si se va a repartir la masa por igual entre los candidatos, primero representa los candidatos como un conjunto y luego comprueba la longitud del elemento.
El 2 del ejemplo indica que rojo y azul ocupan una posición cada uno.
La longitud del conjunto vacío es cero, así que antes de repartir hay que tratar el conflicto.

```pycon
>>> from dstz.core.atom import Element
>>> len(Element({'red', 'blue'}))
2

```

## Leer etiquetas de permutación una a una en el orden original {#usage-dstz.core.atom.Element.\_\_iter\_\_}

[`Element.__iter__` · Ver principio y parámetros](../../../api/core/atom.md#dstz.core.atom.Element.__iter__)

Cuando se necesita procesar una clasificación de colores en secuencia, coloca los colores en una tupla y luego itera sobre el elemento.
El ejemplo lee red y blue en su orden original, mientras que las cadenas y los enteros dan listas vacías.
Para leer una sola etiqueta, accede directamente a value para no confundir un escalar con un elemento focal vacío.

```pycon
>>> from dstz.core.atom import Element
>>> list(Element(('red', 'blue')))
['red', 'blue']
>>> list(Element('AB')), list(Element(3))
([], [])

```

## Contar los átomos distintos que cubren las etiquetas {#usage-dstz.core.atom.atom_set}

[`atom_set` · Ver principio y parámetros](../../../api/core/atom.md#dstz.core.atom.atom_set)

Para saber qué clases intervienen en varios registros, primero extrae los átomos de cada valor y luego toma su unión.
El ejemplo devuelve True, lo que muestra que red participa como una etiqueta completa.
Si también hay que comparar posiciones, conserva la permutación original, porque la conversión pierde el orden.

```pycon
>>> from dstz.core.atom import atom_set
>>> atom_set('red') == {'red'}
True

```
