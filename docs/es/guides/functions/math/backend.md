# Cambiar el backend de matrices

[`dstz.math.backend` API](../../../api/math/backend.md)

## Confirmar qué biblioteca usarán los próximos cálculos {#usage-dstz.math.backend.get_backend}

[`get_backend` · Ver principio y parámetros](../../../api/math/backend.md#dstz.math.backend.get_backend)

Si el tipo de arreglo no coincide con lo esperado, consulte el backend dentro del bloque de código donde se ejecuta el cálculo.
El ejemplo devuelve `'numpy'`, lo que indica que actualmente se usa NumPy. Si el entrenamiento debe conservar los gradientes de PyTorch,
cambie con `use_backend('torch')` antes de llamar a las funciones numéricas.

```pycon
>>> from dstz import get_backend
>>> get_backend()
'numpy'

```

## Cambiar de backend solo para un tramo de cálculo {#usage-dstz.math.backend.use_backend}

[`use_backend` · Ver principio y parámetros](../../../api/math/backend.md#dstz.math.backend.use_backend)

Coloque la conversión de arreglos, el cálculo del modelo y el cálculo de la pérdida en el mismo bloque `with`. El ejemplo imprime `numpy`,
lo que indica que dentro del bloque se usa NumPy. Para tensores de PyTorch pase `'torch'`; para arreglos de JAX pase `'jax'`.
Al salir del bloque se restaura la configuración anterior y los arreglos ya generados conservan su tipo original.

```pycon
>>> from dstz import get_backend, use_backend
>>> with use_backend("numpy"):
...     print(get_backend())
numpy

```

## Escribir el mismo cálculo de arreglos para varios backends {#usage-dstz.math.backend.array_namespace}

[`array_namespace` · Ver principio y parámetros](../../../api/math/backend.md#dstz.math.backend.array_namespace)

Al ampliar un algoritmo numérico, llame a las funciones del backend actual mediante `arrays` dentro del bloque `with`.
El ejemplo crea un vector de un solo elemento con `(1,)`, que al convertirse en lista es `[1.0]`.
Si usa JAX, mantenga también dentro del bloque los cálculos posteriores que necesiten precisión doble.

```pycon
>>> from dstz.math.backend import array_namespace
>>> with array_namespace() as arrays:
...     print(arrays.ones((1,)).tolist())
[1.0]

```

## Llevar los datos de entrada al dispositivo donde está el modelo {#usage-dstz.math.backend.as_array}

[`as_array` · Ver principio y parámetros](../../../api/math/backend.md#dstz.math.backend.as_array)

Los enteros leídos de una lista se pueden pasar directamente; `[0, 1]` del ejemplo se convierte en `[0.0, 1.0]` de doble precisión.
Si el modelo está en un dispositivo no predeterminado de PyTorch, cambie a `'torch'` y pase `like=features`
para que el nuevo arreglo se coloque en el mismo dispositivo que el tensor de características.

```pycon
>>> from dstz.math.backend import as_array
>>> as_array([0, 1]).tolist()
[0.0, 1.0]
>>> as_array([1j], complex_values=True).tolist()
[1j]

```

## Preparar matrices base fijas para las reglas de transformación {#usage-dstz.math.backend.constant}

[`constant` · Ver principio y parámetros](../../../api/math/backend.md#dstz.math.backend.constant)

Pase por filas listas de números de igual longitud. En el ejemplo la capa exterior tiene una sola fila y la fila tiene dos elementos, así que la forma es `(1, 2)`.
Lo obtenido aquí es siempre un arreglo de NumPy. Para calcular junto con tensores del modelo, use después `as_array` para pasar al backend actual.

```pycon
>>> from dstz.math.backend import constant
>>> constant([[1, 0]]).shape
(1, 2)
>>> constant([[1, 0]]).tolist()
[[1, 0]]

```

## Calcular la función gamma logarítmica en las pérdidas de evidencia {#usage-dstz.math.backend.special_functions}

[`special_functions` · Ver principio y parámetros](../../../api/math/backend.md#dstz.math.backend.special_functions)

Al escribir las pérdidas de clasificación o de regresión, elija primero el backend que coincide con el modelo y luego tome `gammaln` o `digamma` de ese módulo.
El ejemplo usa `1.0` como autocomprobación: el valor de la función gamma es 1, así que su logaritmo es `0.0`.
Si el backend predeterminado indica que falta SciPy, instale `dstz[edl]`.

```pycon
>>> from dstz.math.backend import as_array, special_functions
>>> special_functions().gammaln(as_array([1.0])).tolist()
[0.0]

```

## Detectar valores no positivos antes de tomar logaritmos {#usage-dstz.math.backend.checked}

[`checked` · Ver principio y parámetros](../../../api/math/backend.md#dstz.math.backend.checked)

Genere el arreglo de condiciones a partir de la entrada misma y pase el valor devuelto al cálculo posterior. En el ejemplo el único valor `1.0` es mayor que cero,
así que se conserva el valor original. En cálculo inmediato, un cero lanza el mensaje de error dado; durante el trazado de JAX hay que revisar los `NaN` del resultado.

```pycon
>>> from dstz.math.backend import as_array, checked
>>> data = as_array([1])
>>> checked(data, data > 0, '需要正数').tolist()
[1.0]

```
