# Guardar y cargar evidencia

[`dstz.serialization` API](../../api/serialization.md)

## Guardar una distribución vacía como texto legible {#usage-dstz.serialization.dumps}

[`dumps` · Ver principio y parámetros](../../api/serialization.md#dstz.serialization.dumps)

Cuando todavía no ha llegado ninguna observación, se puede guardar primero una distribución vacía para seguir añadiendo registros después de leerla. En el ejemplo, la versión es 1 y el arreglo de registros está vacío, lo que indica que no se escribió ningún elemento focal. Al guardar en un archivo, escribe la cadena devuelta en UTF-8.

```pycon
>>> from dstz.core.distribution import Evidence
>>> from dstz.serialization import dumps
>>> dumps(Evidence())
'{"version":1,"records":[]}'

```

## Leer evidencia externa y comprobar el peso de un elemento {#usage-dstz.serialization.loads}

[`loads` · Ver principio y parámetros](../../api/serialization.md#dstz.serialization.loads)

Tras recibir un archivo de evidencia, primero lee todo el archivo en UTF-8 y luego pasa el texto al analizador. El ejemplo busca la etiqueta de cadena 甲 y obtiene 0.5, lo que muestra que el peso original se conservó. Si se va a usar como asignación de probabilidad completa, también hay que comprobar la otra mitad de la masa que falta.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.serialization import loads
>>> loads('{"version":1,"records":[["甲",0.5]]}')[Element('甲')]
0.5

```

## Implementación interna

Estas funciones auxiliares se incluyen para leer el código fuente y depurar.

### Restaurar etiquetas compuestas utilizables como claves de diccionario {#usage-dstz.serialization._label}

[`_label` · Ver principio y parámetros](../../api/serialization.md#dstz.serialization._label)

Al leer de JSON una etiqueta formada por una región y un número, activa la opción de decodificación para aceptar arreglos. El ejemplo conserva el orden de 甲 y del número 2, y la tupla obtenida se puede poner directamente en un conjunto. Al escribir en sentido inverso se debe pasar una tupla y conservar las opciones por defecto.

```pycon
>>> from dstz.serialization import _label
>>> _label(['甲', 2], decoding=True)
('甲', 2)

```

### Revisar la representación de un elemento focal no ordenado antes de escribirlo {#usage-dstz.serialization._encode}

[`_encode` · Ver principio y parámetros](../../api/serialization.md#dstz.serialization._encode)

Al comparar dos registros exportados, primero se puede comprobar cómo se convierte un conjunto en un objeto con marca de tipo. En el ejemplo, los dos números de entrada aparecen bajo el campo `set` y se ordenan como 1, 2 según el texto codificado. El orden textual de números de varios dígitos puede diferir del orden numérico.

```pycon
>>> from dstz.serialization import _encode
>>> _encode({2, 1})
{'set': [1, 2]}

```

### Identificar nombres de campo duplicados durante el análisis {#usage-dstz.serialization._object}

[`_object` · Ver principio y parámetros](../../api/serialization.md#dstz.serialization._object)

Al revisar JSON externo, primero haz que el analizador conserve los pares originales para evitar que el último valor de un campo con el mismo nombre sobrescriba al anterior. En el ejemplo el campo de versión aparece una sola vez, así que se puede restaurar como diccionario. Si aparece repetido, se informa un error aunque ambos valores sean 1.

```pycon
>>> from dstz.serialization import _object
>>> _object([('version', 1)])
{'version': 1}

```

### Restaurar arreglos anidados como miembros de un conjunto {#usage-dstz.serialization._members}

[`_members` · Ver principio y parámetros](../../api/serialization.md#dstz.serialization._members)

Al leer etiquetas de espacio producto, el arreglo externo enumera los miembros y cada arreglo interno representa una etiqueta compuesta. El ejemplo restaura solo una tupla formada por 1 y 2.
Si se quieren representar dos átomos independientes, colócalos uno al lado del otro en el arreglo externo.

```pycon
>>> from dstz.serialization import _members
>>> _members([[1, 2]])
{(1, 2)}

```
