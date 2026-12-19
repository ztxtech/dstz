# Guardar y restaurar evidencia con JSON

## Guardar un juicio

Supongamos que hay que entregar a otro programa dos juicios sobre el tiempo. `dumps` devuelve una cadena y el receptor usa `loads` para restaurar la evidencia. Las etiquetas en chino se pueden leer directamente.

```pycon
>>> import json
>>> from dstz import Element, Evidence
>>> from dstz.serialization import dumps, loads
>>> weather = Evidence({Element({'晴'}): 0.6, Element({'晴', '雨'}): 0.3, Element(set()): 0.0})
>>> text = dumps(weather)
>>> json.loads(text)['version']
1
>>> restored = loads(text)
>>> restored[Element({'晴', '雨'})]
0.3
>>> restored[Element(set())]
0.0
>>> restored == weather
True

```

Cada registro guarda solo los elementos focales ya dados y pesos de punto flotante finitos. Los pesos cero, negativos y mayores que 1 se conservan tal cual; no se rellenan elementos ausentes ni se normaliza. Antes de usar el resultado como asignación de probabilidad, comprueba el rango y la suma según lo exija la aplicación.

## Escribir en un archivo y volver a leer

Guarda el texto en UTF-8. El directorio temporal siguiente se elimina automáticamente al salir del bloque `with`.

```pycon
>>> from pathlib import Path
>>> from tempfile import TemporaryDirectory
>>> with TemporaryDirectory() as folder:
...     path = Path(folder) / 'weather.json'
...     written = path.write_text(text, encoding='utf-8')
...     saved = loads(path.read_text(encoding='utf-8'))
>>> saved == weather
True

```

## Distinguir escalares, conjuntos, permutaciones y grafos

En la versión 1, `records` es un arreglo de registros `[elemento focal, peso]`. Un escalar puede ser una cadena, un entero o un número de punto flotante finito. Los arreglos representan tuplas ordenadas, los objetos con un campo `set` representan conjuntos, y los arreglos dentro de un conjunto representan átomos de tupla de un marco producto. `set` y `frozenset` se leen de vuelta uniformemente como `set`. Los grafos guardan por separado los vértices `vertices` y las aristas dirigidas `edges`, así que los vértices aislados también se conservan. Los grafos con características guardan además un arreglo `features`, cada elemento `[vértice, valor]`. Los enteros de tres valores y las mediciones continuas se pueden leer de vuelta juntos.

```pycon
>>> from dstz import Graph
>>> route = Graph(['甲', '乙', '丙'], [('乙', '甲')])
>>> choices = Evidence({Element('甲'): 0.1, Element({'甲'}): 0.2, Element(('乙', '甲')): 0.3, Element(route): 0.4})
>>> loads(dumps(choices)) == choices
True

```

Al leer, se lanza `ValueError` si hay versión desconocida, elementos focales duplicados, valores no finitos o un grafo inválido. Las etiquetas de texto deben poder codificarse en UTF-8. Si escribes JSON a mano, usa pesos de punto flotante como `1.0`. Los detalles del formato están en [serialization](../api/serialization.md).
