---
title: Entrenar modelos de clasificación y regresión evidenciables con PyTorch
description: Predice con DSTZ y PyTorch si lloverá y cuánto lloverá, entrena una cabeza de clasificación evidenciable, fusiona dos vistas y estima la incertidumbre de predicción a partir de la salida del modelo de regresión.
image: assets/forecast-density.png
---

# Entrenar modelos de clasificación y regresión evidenciables

Continuamos el ejemplo del [pronóstico del tiempo](evidence.md). Ahora la estación meteorológica entrega un conjunto de lecturas de sensores y entrenamos una red para predecir si lloverá. El modelo debe dar la cantidad de apoyo de cada clase y también dejar la parte que no distingue.

Al ejecutar `python -m pip install -e '.[edl,torch,jax]'` desde la raíz del repositorio se pueden ejecutar todos los ejemplos de esta página; se recomienda Python 3.12. El cálculo con tensores de PyTorch solo necesita `.[torch]`. Las funciones especiales de los ejemplos con NumPy y la lectura de datos MAT necesitan SciPy; para reproducir por separado el experimento de seis vistas, instala `.[edl,torch]`.

## Una misma probabilidad predicha puede corresponder a evidencias distintas

La red produce un número no negativo `e` para cada clase. Con una tasa base uniforme, añadir un prior unitario a cada una de las K clases da la concentración `α = e + 1`. La intensidad total `S = sum(α)` determina cuánta masa queda todavía para el conjunto completo.

```pycon
>>> from dstz import Element, ds_rule, edl, use_backend
>>> from dstz.evpiece import pignistic_probability_transformation
>>> opinion = edl.dirichlet([2, 0])
>>> opinion.alpha.tolist(), opinion.probability.tolist()
([3.0, 1.0], [0.75, 0.25])
>>> opinion.belief.tolist(), opinion.uncertainty.tolist()
([0.5, 0.0], [0.5])
>>> stronger = edl.dirichlet([8, 2])
>>> stronger.probability.tolist(), round(stronger.uncertainty.item(), 3)
([0.75, 0.25], 0.167)

```

Ambas predicciones dan un 75% de probabilidad de lluvia. La primera evidencia deja la mitad de la masa al conjunto completo y la segunda solo deja un sexto. Guardar solo la probabilidad pierde esta diferencia.

[![Beta(3, 1) y Beta(9, 3) tienen la misma media de 0.75. La segunda distribución está más concentrada.](../assets/forecast-density.png){ .lesson-figure }](../assets/forecast-density.png)

En clasificación binaria, tomando solo la componente de probabilidad de lluvia se puede dibujar su densidad con una distribución Beta. La línea discontinua marca la media común a las dos predicciones.

| Cantidad | Fórmula | Dónde se usa |
| --- | --- | --- |
| Masa de una clase `belief` | `e / S` | Parte que apoya a una clase |
| Masa del conjunto completo `uncertainty` | `K / S` | Parte aún no asignada a ninguna clase |
| Probabilidad predicha `probability` | `α / S` | Decisión tras repartir uniformemente la masa del conjunto completo |

## Conexión con la DST clásica

Otro dispositivo independiente produce `[0, 2]`, inclinado a que no llueva. Convertimos las evidencias de los dos dispositivos en asignaciones de masa y realizamos la combinación de Dempster.

```pycon
>>> classes = ["rain", "dry"]
>>> first = edl.to_evidence([2, 0], classes)
>>> first[Element({"rain"})], first[Element(set(classes))]
(0.5, 0.5)
>>> second = edl.to_evidence([0, 2], classes)
>>> result = ds_rule(first, second)
>>> round(result[Element(set(classes))], 4)
0.3333
>>> pignistic_probability_transformation(result)[Element("rain")]
0.5

```

Las dos opiniones son opuestas, así que la masa de conflicto es `0.5 × 0.5 = 0.25`. Los otros tres elementos focales reciben un tercio cada uno. Se pueden ver los intervalos con `plot_evidence(result)`. Si se desea que los elementos focales de tipo grafo expresen aristas causales o caminos, hay que proporcionar aparte aristas y operaciones de grafo; la propia puntuación de clasificación no tiene esa información.

## Entrenar una cabeza de clasificación con PyTorch

`classification_loss` necesita **evidencia no negativa** y etiquetas one-hot de la misma forma. Aplica Softplus a la salida cruda de la red. El valor devuelto conserva la dimensión de lote y es el llamador quien decide cómo agregarlo.

```pycon
>>> import torch
>>> from torch.nn.functional import softplus
>>> readings = torch.tensor([[1.0], [-1.0]], dtype=torch.float64)
>>> labels = torch.tensor([[1, 0], [0, 1]])
>>> head = torch.nn.Linear(1, 2, bias=False, dtype=torch.float64)
>>> _ = torch.nn.init.zeros_(head.weight)
>>> optimizer = torch.optim.SGD(head.parameters(), lr=0.1)
>>> with use_backend("torch"):
...     optimizer.zero_grad()
...     loss = edl.classification_loss(softplus(head(readings)), labels, kl_weight=0.1).mean()
...     loss.backward()
...     optimizer.step()
...     updated = edl.classification_loss(softplus(head(readings)), labels, kl_weight=0.1).mean()
...     print(updated.item() < loss.item())
True

```

`kind="mse"` es el error cuadrático esperado con varianza de predicción, `"log"` es la verosimilitud marginal logarítmica negativa y `"digamma"` es la esperanza de la entropía cruzada. Se elige uno de los tres. `kl_weight` es 0 por defecto. Pasar `min(1.0, epoch / 10)` permite aumentar gradualmente durante las diez primeras épocas la penalización de la evidencia de clases erróneas. Comprobar que la pérdida baja en un paso verifica la conexión del gradiente; el rendimiento de generalización hay que medirlo aparte con datos de validación.

## Entrenar con dos vistas

Apila las evidencias de distintos sensores con forma `(..., número de vistas, número de clases)`; el orden de las clases debe ser el mismo en todas las vistas. `fuse_views` usa solo una clase y el conjunto completo, evitando la enumeración del conjunto potencia. En el caso de dos vistas, calcula para cada clase `e₁ + e₂ + e₁ e₂ / K`, que se deduce de la razón entre la masa de una clase y la masa del conjunto completo tras la combinación de Dempster.

```pycon
>>> views = [[2, 0], [0, 2]]
>>> fused = edl.fuse_views(views)
>>> fused.tolist(), edl.dirichlet(fused).probability.tolist()
([2.0, 2.0], [0.5, 0.5])
>>> edl.to_evidence(fused, classes) == result
True
>>> with use_backend("torch"):
...     batch = torch.tensor([views], dtype=torch.float64, requires_grad=True)
...     objective = edl.multiview_loss(batch, [[1, 0]], kl_weight=0.2)
...     objective.mean().backward()
...     print(batch.grad.shape == batch.shape)
True

```

`multiview_loss` suma el riesgo `digamma` de cada vista y del resultado fusionado con la regularización KL. La entrada deben ser mediciones distintas del mismo lote de muestras. Si se duplica dos veces la salida del mismo dispositivo, la combinación de Dempster cuenta dos veces el apoyo. Para fuentes que puedan solaparse, se puede comparar en la fase de inferencia con [conjunción cautelosa](evidence.md).

### Entrenar una vez con dígitos manuscritos de seis vistas

Descarga [el archivo MAT original del repositorio de los autores de TMC](https://github.com/hanmenghan/TMC/blob/a3272b8746861c76a3461943b5eee51df5b5a8fe/TMC%20ICLR/datasets/handwritten_6views.mat) y ejecuta el comando siguiente desde la raíz del repositorio, sustituyendo el último elemento por la ruta del archivo. El script verifica el resumen de los datos; los datos no se distribuyen con el paquete.

```bash
OMP_NUM_THREADS=1 python -m example.multiview /path/to/handwritten_6views.mat
```

Los seis grupos de características provienen del mismo dígito. Cada grupo usa una capa lineal y Softplus para generar evidencia de diez clases. Al terminar la ejecución, `accuracy` indica la proporción de predicciones correctas, `uncertainty` es la masa media del conjunto completo y `brier` mide el error cuadrático entre la probabilidad predicha y la etiqueta verdadera. La división de datos, el preprocesamiento y un conjunto de resultados comparables están en [Validación y reproducción de algoritmos](../development/validation.md).

## Una cabeza de regresión para predecir la lluvia

Se cambia la cabeza de clasificación por cuatro salidas y mediante `nig_parameters` se obtienen los parámetros `(γ, ν, α, β)` de una distribución normal-inversa-gamma. `γ` es la media predicha, `ν` representa el peso de precisión de esa media, y `α` y `β` son la forma y la escala de la inversa-gamma, respectivamente. Se exige `ν > 0`, `α > 1`, `β > 0`.

```pycon
>>> params = [0, 1, 2, 1]
>>> estimate = edl.regression_prediction(params)
>>> float(estimate.mean), float(estimate.aleatoric), float(estimate.epistemic)
(0.0, 1.0, 1.0)
>>> round(float(edl.regression_loss(params, 0)), 6)
0.980829
>>> regression = torch.nn.Linear(1, 4, bias=False, dtype=torch.float64)
>>> _ = torch.nn.init.constant_(regression.weight, 0.2)
>>> optimizer = torch.optim.SGD(regression.parameters(), lr=0.01)
>>> with use_backend("torch"):
...     optimizer.zero_grad()
...     parameters = edl.nig_parameters(regression(readings))
...     loss = edl.regression_loss(parameters, [1.0, 0.0], regularization=0.1).mean()
...     loss.backward()
...     optimizer.step()
...     print(bool(torch.isfinite(regression.weight.grad).all()))
True

```

En el primer ejemplo el objetivo es exactamente igual a la media, la regularización del error es cero y la verosimilitud logarítmica negativa de Student t es `ln(8/3)`. Si la unidad es milímetros, la varianza del ruido de los datos `β / (α − 1)` y la varianza posterior de la media `β / (ν (α − 1))` son ambas 1 milímetro cuadrado, y la varianza de predicción es 2 milímetros cuadrados. Una misma densidad de predicción puede provenir de distintas combinaciones de parámetros. En aplicaciones reales también se debe comprobar la cobertura del intervalo de predicción; no basta con estos dos valores para decidir que el modelo está calibrado.

## Cambiar a JAX o usar prototipos en lugar de la cabeza de clasificación

```pycon
>>> import jax
>>> import jax.numpy as jnp
>>> with use_backend("jax"):
...     gradient = jax.jit(jax.grad(lambda values: edl.classification_loss(values, [1, 0])))
...     derivative = gradient(jnp.array([0.3, 0.7]))
...     print(derivative.shape, bool(jnp.isfinite(derivative).all()))
(2,) True
>>> from dstz.enn import prototype_masses
>>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
[0.5, 0.0, 0.5]

```

`prototype_masses` atenúa el soporte según la distancia entre la muestra y cada prototipo y luego fusiona con la regla de Dempster. La salida anterior ya son masas: los dos primeros términos corresponden a las dos clases y el último al conjunto completo. La longitud del último eje de ese arreglo es `K + 1`, que no tiene el mismo significado que los `K` valores de evidencia de la cabeza de clasificación ni que los componentes `2**K` del conjunto potencia completo.

Durante el entrenamiento se mantiene la forma de tensor. `to_evidence` convierte una sola muestra a flotantes de Python y es apto para la interpretación y la decisión tras el entrenamiento. Al compilar con JAX, los valores inválidos se propagan como `NaN`; revisa la entrada en el punto de entrada de los datos. En [Algoritmo y fuentes](../development/validation.md) se pueden encontrar el artículo, el código de los autores y el alcance de la implementación de este paquete.

## Cuando no hay etiquetas de clase

La agrupación por medias C evidenciable (ECM) permite asignar una muestra a un conjunto formado por varios cúmulos. Colocando los dos centros iniciales en 0 y 2, la muestra intermedia 1 queda exactamente en la media de los dos centros.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> fit = evidential_cmeans([[0], [1], [2]], [[0], [2]])
>>> fit.converged, fit.masses[1].tolist()
(True, [0.0, 0.0, 0.0, 1.0])
>>> middle = from_mass_vector(fit.masses[1], ["left", "right"])
>>> middle[Element({"left", "right"})]
1.0

```

La masa de esta muestra está toda en el elemento focal compuesto. La primera columna es el conjunto vacío y representa la parte atípica. Cuanto mayor es `delta`, más cuesta asignar masa al conjunto vacío. La ECM de conjunto potencia completo almacena `2**número de cúmulos` valores por muestra y es adecuada para pocos cúmulos. Con datos reales se deben comparar varios centros iniciales y juzgar el resultado combinando `objective` y `converged`.
