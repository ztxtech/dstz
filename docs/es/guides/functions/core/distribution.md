# Construir y actualizar funciones de masa

[`dstz.core.distribution` API](../../../api/core/distribution.md)

## Registrar la masa de una categoría individual y de un grupo candidato {#usage-dstz.core.distribution.Evidence}

[`Evidence` · Ver principio y parámetros](../../../api/core/distribution.md#dstz.core.distribution.Evidence)

Un pronóstico meteorológico puede apoyar directamente la lluvia o puede solo establecer que se cumple uno de los dos casos, lluvia o despejado.
Registre las dos partes de masa respectivamente en el conjunto puntual y en el conjunto candidato; el ejemplo obtiene dos registros con masa total 1.
Antes de combinar evidencia también hay que comprobar que cada peso no sea negativo.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> weather = Evidence({Element({'rain'}): 0.6, Element({'rain', 'dry'}): 0.4})
>>> len(weather), sum(weather.values())
(2, 1.0)

```

## Construir una distribución de evidencia a partir de una asignación existente {#usage-dstz.core.distribution.Evidence.\_\_init\_\_}

[`Evidence.__init__` · Ver principio y parámetros](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__)

Al importar varias sentencias a la vez, envuelva primero los elementos focales como elementos y ordene los pesos como números de coma flotante.
El 1 del ejemplo representa un solo registro.
Para comprobar si está normalizada, calcule además la suma de todos los pesos.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> len(Evidence({Element({'A'}): 1.0}))
1

```

## Escribir o actualizar pesos existentes uno a uno {#usage-dstz.core.distribution.Evidence.\_\_setitem\_\_}

[`Evidence.__setitem__` · Ver principio y parámetros](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__)

Al leer resultados de sensores uno por uno, se puede crear primero una distribución vacía y luego asignar cada uno con la misma representación de elemento focal.
El ejemplo lee de vuelta 1.0, lo que indica que esta masa se ha guardado.
Asignar otra vez a la misma clave sobrescribe el valor anterior; para acumular hay que leer primero el valor original.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> source = Evidence()
>>> source[Element({'A'})] = 1.0
>>> source[Element({'A'})]
1.0

```

## Buscar el peso de un registro existente por etiqueta {#usage-dstz.core.distribution.Evidence.\_\_getitem\_\_}

[`Evidence.__getitem__` · Ver principio y parámetros](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__)

Al consultar use el mismo tipo de etiqueta que al escribir; no hace falta conservar el objeto clave creado originalmente.
El ejemplo vuelve a envolver la cadena A y sigue leyendo 1.0.
Si un elemento focal ausente debe tratarse como cero, se puede usar get con un valor predeterminado después de comprobar el tipo de la clave.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> Evidence({Element('A'): 1.0})[Element('A')]
1.0

```
