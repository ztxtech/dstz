# Entrenar modelos de clasificación y regresión

[`dstz.edl` API](../../api/edl.md)

## Distinguir las probabilidades de clasificación de la evidencia que apoya directamente a cada clase {#usage-dstz.edl.Opinion}

[`Opinion` · Ver principio y parámetros](../../api/edl.md#dstz.edl.Opinion)

Al informar una clasificación, se pueden mostrar juntas las probabilidades previstas
y la masa no asignada a ninguna clase concreta.
En el ejemplo, la primera clase recibe directamente una masa de 0.5 y otra
0.5 queda para el conjunto total. Tras repartir esa masa por igual entre las dos
clases, la probabilidad prevista de la primera clase pasa a ser 0.75.

```pycon
>>> from dstz.edl import Opinion, dirichlet
>>> opinion: Opinion = dirichlet([2, 0])
>>> opinion.belief.tolist(), opinion.uncertainty.tolist()
([0.5, 0.0], [0.5])
>>> opinion.probability.tolist()
[0.75, 0.25]

```

## Calcular la desviación estándar predictiva de una observación individual {#usage-dstz.edl.Prediction}

[`Prediction` · Ver principio y parámetros](../../api/edl.md#dstz.edl.Prediction)

Al informar el rango de fluctuación de la próxima observación, primero se suman las dos varianzas y después se toma la raíz cuadrada.
En el ejemplo, la media prevista es 5, la varianza del ruido es 2 y la varianza a posteriori de la media es 1, así que la desviación estándar predictiva es aproximadamente 1.732.
Si solo interesa la desviación estándar de la media en sí, se toma únicamente la raíz cuadrada del segundo término.

```pycon
>>> from math import sqrt
>>> from dstz.edl import Prediction, regression_prediction
>>> prediction: Prediction = regression_prediction([5, 2, 3, 4])
>>> float(prediction.mean), float(prediction.aleatoric), float(prediction.epistemic)
(5.0, 2.0, 1.0)
>>> round(sqrt(float(prediction.aleatoric + prediction.epistemic)), 3)
1.732

```

## Convertir la evidencia de la cabeza de clasificación en probabilidades previstas {#usage-dstz.edl.dirichlet}

[`dirichlet` · Ver principio y parámetros](../../api/edl.md#dstz.edl.dirichlet)

Coloca la evidencia no negativa en el orden de clases usado en el entrenamiento, conservando su magnitud, sin escalar antes el total a 1.
En el ejemplo, solo la primera clase obtuvo 2 unidades de evidencia; la segunda conserva una probabilidad prevista de 0.25 porque ambas clases comparten el prior uniforme.
Si hay que elegir una clase, toma la columna de mayor probabilidad y busca la etiqueta correspondiente en el mismo orden.

```pycon
>>> from dstz.edl import dirichlet
>>> dirichlet([2, 0]).probability.tolist()
[0.75, 0.25]

```

## Entregar el resultado de una clasificación del tiempo a una regla de fusión de evidencia {#usage-dstz.edl.to_evidence}

[`to_evidence` · Ver principio y parámetros](../../api/edl.md#dstz.edl.to_evidence)

Toma una predicción del lote y asigna los dos rótulos, lluvia y no lluvia, en el orden de las columnas de salida.
El 0.5 que se obtiene en el ejemplo pertenece al conjunto total formado por los dos rótulos, lo que indica que una mitad de la masa no puede distinguir ambos estados del tiempo.
Al fusionarlo con el resultado de otra estación meteorológica, comprueba primero que ambas usen el mismo conjunto de rótulos.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.edl import to_evidence
>>> to_evidence([2, 0], ['rain', 'dry'])[Element({'rain', 'dry'})]
0.5

```

## Combinar la evidencia de las distintas vistas de una misma muestra {#usage-dstz.edl.fuse_views}

[`fuse_views` · Ver principio y parámetros](../../api/edl.md#dstz.edl.fuse_views)

Coloca las vistas de la misma muestra en filas y asegúrate de que la misma columna corresponde siempre a la misma clase.
Las dos vistas dan 2 unidades de evidencia a la primera clase, que tras la fusión pasa a 6; otra clase, apoyada solo por la segunda vista, obtiene 1.
Estos números pueden superar 1; para informar probabilidades hay que pasar el resultado de la fusión a dirichlet.

```pycon
>>> from dstz.edl import fuse_views
>>> fuse_views([[2, 0], [2, 1]]).tolist()
[6.0, 1.0]

```

## Comprobar la pérdida de clasificación con muestras de evidencia cero {#usage-dstz.edl.classification_loss}

[`classification_loss` · Ver principio y parámetros](../../api/edl.md#dstz.edl.classification_loss)

Al depurar el entrenamiento de clasificación binaria, empieza con evidencia cero y la etiqueta one-hot de la primera clase, manteniendo el peso de regularización en cero.
La pérdida cuadrática por defecto incluye la varianza de la probabilidad y da 0.6667. Con la pérdida logarítmica, la probabilidad de la clase verdadera es la mitad, lo que corresponde a 0.6931.
Al comparar pérdidas de distintas épocas de entrenamiento hay que fijar la misma forma de cálculo. Antes de probar `kind="digamma"` o un `kl_weight` distinto de cero con NumPy, instala SciPy ejecutando `python -m pip install -e '.[edl]'` en la raíz del repositorio.

```pycon
>>> from dstz.edl import classification_loss
>>> round(float(classification_loss([0, 0], [1, 0])), 4)
0.6667
>>> round(float(classification_loss([0, 0], [1, 0], kind="log")), 4)
0.6931

```

## Comprobar la suma de las pérdidas de un entrenamiento con varias vistas {#usage-dstz.edl.multiview_loss}

[`multiview_loss` · Ver principio y parámetros](../../api/edl.md#dstz.edl.multiview_loss)

El ejemplo usa NumPy para calcular la función digamma; antes ejecuta `python -m pip install -e '.[edl]'` en la raíz del repositorio para instalar SciPy.
Las distintas vistas de una misma muestra comparten una etiqueta one-hot, que no necesita una dimensión de vista.
En el ejemplo, ninguna de las dos vistas tiene evidencia y cada una produce 1 de pérdida; el resultado de la fusión añade otro 1, para un total de 3.
Si el entrenamiento necesita el promedio por lote, basta con promediar el resultado por muestra.

```pycon
>>> from dstz.edl import multiview_loss
>>> round(float(multiview_loss([[0, 0], [0, 0]], [1, 0])), 5)
3.0

```

## Convertir las puntuaciones brutas de la cabeza de regresión en parámetros válidos {#usage-dstz.edl.nig_parameters}

[`nig_parameters` · Ver principio y parámetros](../../api/edl.md#dstz.edl.nig_parameters)

La última capa de la red emite cuatro números reales por objetivo; pasa las cuatro columnas juntas a la conversión.
En el ejemplo se conserva la media 2 de la primera columna. Las tres columnas restantes reciben cero, con lo que tras la conversión el parámetro de forma es aproximadamente 1.6931 y el peso de precisión y la escala son aproximadamente 0.6931.
Al calcular la varianza predictiva y la pérdida de entrenamiento se comparte este conjunto de parámetros para evitar convertirlo dos veces.

```pycon
>>> from dstz.edl import nig_parameters
>>> bool(nig_parameters([0, 0, 0, 0])[2] > 1)
True
>>> [round(float(value), 4) for value in nig_parameters([2, 0, 0, 0])]
[2.0, 0.6931, 1.6931, 0.6931]

```

## Ver por separado la incertidumbre del ruido de observación y la de la media {#usage-dstz.edl.regression_prediction}

[`regression_prediction` · Ver principio y parámetros](../../api/edl.md#dstz.edl.regression_prediction)

Al comparar dos modelos de regresión, usa objetivos en las mismas unidades y las cuatro columnas de parámetros ya convertidos para examinar por separado las dos varianzas.
El 1.0 del ejemplo describe solo la varianza a posteriori de la media; el ruido de los datos aporta además 2.0.
Para evaluar el rango de error predictivo de una sola observación se debe usar la varianza predictiva, que suma 3.0.

```pycon
>>> from dstz.edl import regression_prediction
>>> float(regression_prediction([0, 2, 3, 4]).epistemic)
1.0

```

## Comprobar la pérdida cuando la predicción de regresión coincide con el objetivo {#usage-dstz.edl.regression_loss}

[`regression_loss` · Ver principio y parámetros](../../api/edl.md#dstz.edl.regression_loss)

El ejemplo usa NumPy para calcular la función log-gamma; antes ejecuta `python -m pip install -e '.[edl]'` en la raíz del repositorio para instalar SciPy.
Prepara un valor objetivo para cada conjunto de parámetros; empieza haciendo que el objetivo sea exactamente igual a la media predictiva.
En el ejemplo el residuo es cero y la penalización de evidencia desaparece, pero la distribución predictiva aún tiene anchura: la log-verosimilitud negativa es 0.9808.
Para observar el efecto del coeficiente de regularización, cambia el objetivo a 1 y compara el resultado con el coeficiente en cero y con el valor por defecto.

```pycon
>>> from dstz.edl import regression_loss
>>> round(float(regression_loss([0, 1, 2, 1], 0)), 4)
0.9808

```

## Implementación interna

Estas funciones auxiliares se incluyen para leer el código fuente y depurar.

### Diagnosticar el orden de columnas y los valores incorrectos de los parámetros de regresión {#usage-dstz.edl._nig_components}

[`_nig_components` · Ver principio y parámetros](../../api/edl.md#dstz.edl._nig_components)

Al conectar un modelo externo, toma primero una fila de parámetros ya convertidos y comprueba si el parámetro de forma está en la tercera columna.
El tercer término que separa el ejemplo es 2, que cumple el requisito de ser mayor que 1 al calcular la varianza.
Si esa columna aún contiene puntuaciones brutas de la red, primero hay que convertir toda la fila con nig_parameters.

```pycon
>>> from dstz.edl import _nig_components
>>> float(_nig_components([0, 1, 2, 1])[2])
2.0

```
