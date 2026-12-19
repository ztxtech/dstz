::: dstz.element.permutation

## Funciones locales

Estas funciones solo están disponibles dentro de la función que las contiene. Los ejemplos las llaman a través de esa función.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `order_code_intersection.swap_key_value(input_dict)` {#dstz.element.permutation.order_code_intersection.swap_key_value data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;order_code_intersection.swap_key_value'}

Convierte el diccionario «elemento -> código de posición» en «código de posición -> lista de elementos».

Cuando un mismo código de posición corresponde a varios elementos, estos se añaden a la lista en el orden de inserción en el diccionario original, para que quien llame pueda agruparlos en consecuencia.

[Ver uso · Rastrear los múltiples resultados que produce un empate de posición][usage-dstz.element.permutation.order_code_intersection.swap_key_value]

**Argumentos**

- input_dict (dict): Asignación de elementos comunes a códigos de posición enteros no negativos; puede estar vacía.

**Valores devueltos**

dict: Diccionario nuevo cuyas claves son los valores del diccionario original y cuyos valores son listas formadas por las claves del original.

**Excepciones**

- TypeError: Un código de posición no es hashable.

**Referencias**

El paso de agrupación de `order_code_intersection` en `dstz/element/permutation.py @ v0.0.8`.
Mediante la función externa se observan los órdenes candidatos cuando dos elementos comparten el código de posición 1.

**Ejemplos**

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]
```
