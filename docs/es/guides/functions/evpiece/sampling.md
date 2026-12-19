# Generar o muestrear evidencia a partir de observaciones

[`dstz.evpiece.sampling` API](../../../api/evpiece/sampling.md)

## Obtener las masas de los conjuntos a partir de las verosimilitudes condicionales de una observación {#usage-dstz.evpiece.sampling.generalized_bayes}

[`generalized_bayes` · Ver principio y parámetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes)

Escriba la verosimilitud de la observación bajo cada hipótesis; los valores no tienen que sumar 1.
En el ejemplo, A es seguro y B tiene probabilidad 0.2 de unirse, así que solo el conjunto con A recibe 0.8.
En el segundo ejemplo, al desactivar la normalización se lee 0.75 en el conjunto vacío, útil para comprobar la posibilidad de que se descarten todas las hipótesis.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import generalized_bayes
>>> generalized_bayes({'甲': 1, '乙': 0.2})[Element({'甲'})]
0.8
>>> generalized_bayes({'甲': 0.25}, normalize=False)[Element(set())]
0.75

```

## Extraer muestras válidas directamente cuando los eventos no vacíos son raros {#usage-dstz.evpiece.sampling.monte_carlo_bayes}

[`monte_carlo_bayes` · Ver principio y parámetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes)

Si solo importa el caso en que se cumple al menos una hipótesis, conserve la normalización predeterminada y registre el número de muestras y la semilla.
En el ejemplo, A tiene una verosimilitud original extremadamente pequeña, pero es la única hipótesis que puede seleccionarse, así que las diez extracciones válidas devuelven A
y la frecuencia condicional es 1.0. Para estimar la frecuencia de que se descarten todas las hipótesis, desactive la normalización.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import monte_carlo_bayes
>>> monte_carlo_bayes({'甲': 1e-30}, 10, seed=7)[Element({'甲'})]
1.0

```

## Generar un lote de muestras de elementos focales con las proporciones objetivo {#usage-dstz.evpiece.sampling.sample_focals}

[`sample_focals` · Ver principio y parámetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals)

Use muestreo independiente para estudiar fluctuaciones aleatorias, o reparto por frecuencias para fabricar pequeños lotes de datos de demostración.
En el primer ejemplo solo está A, así que el conjunto extraído coincide con lo esperado y la salida es True.
En el segundo ejemplo, A recibe tres cuartas partes de la masa y exactamente tres de las cuatro plazas van a A; la semilla aleatoria solo afecta al orden de este lote.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import sample_focals
>>> sample_focals(Evidence({Element('甲'): 1.0}), 1)[0].value == {'甲'}
True
>>> source = Evidence({Element('甲'): 0.75, Element('乙'): 0.25})
>>> sample_focals(source, 4, quantization=True, seed=1).count(Element({'甲'}))
3

```

## Estimar la intersección de dos informes con un número finito de muestras {#usage-dstz.evpiece.sampling.monte_carlo_conjunctive}

[`monte_carlo_conjunctive` · Ver principio y parámetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive)

Si desea estimar también la proporción de conflicto, use el muestreo independiente predeterminado y conserve el conjunto vacío.
En el ejemplo ambos informes solo apoyan a A, y las intersecciones de los dos pares de muestras son todas A, así que la masa empírica es 1.0.
Si las muestras compatibles son raras y solo se necesita el resultado normalizado, active la normalización y el muestreo de importancia a la vez.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import monte_carlo_conjunctive
>>> ev = Evidence({Element('甲'): 1.0})
>>> monte_carlo_conjunctive(ev, ev, 2)[Element({'甲'})]
1.0

```

## Conservar masa sin determinar a partir de pocas observaciones {#usage-dstz.evpiece.sampling.from_histogram}

[`from_histogram` · Ver principio y parámetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram)

Escriba primero todas las categorías posibles en la tabla de recuentos, aunque alguna categoría todavía no haya aparecido.
En el ejemplo se observan dos días de lluvia y cero días secos, con fuerza de previa 2, así que la lluvia recibe 0.5
y el 0.5 restante queda en el conjunto completo. Si elimina la entrada seca, la lluvia se funde con el conjunto completo y el resultado pasa a 1.0.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import from_histogram
>>> from_histogram({"rain": 2, "dry": 0}, strength=2)[Element({"rain"})]
0.5

```

## Implementación interna

Estas funciones auxiliares se incluyen para leer el código fuente y depurar.

### Comprobar los valores de verosimilitud de una tabla externa {#usage-dstz.evpiece.sampling._probability}

[`_probability` · Ver principio y parámetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability)

Antes de muestrear, confirme que la entrada es un número entre cero y uno; los porcentajes deben dividirse primero entre cien.
En el ejemplo, el entero 1 se convierte en el flotante 1.0, que indica selección segura. Aunque un indicador booleano parezca igual a 1,
primero hay que confirmar su significado; no puede pasarse directamente como probabilidad.

```pycon
>>> from dstz.evpiece.sampling import _probability
>>> _probability(1)
1.0

```

### Averiguar qué hipótesis deben sortearse aleatoriamente {#usage-dstz.evpiece.sampling._split_likelihoods}

[`_split_likelihoods` · Ver principio y parámetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods)

Enumere primero cada hipótesis y su verosimilitud condicional una sola vez, y decida después si solo importan los resultados no vacíos.
En el ejemplo, A es seguro y B no puede seleccionarse, así que el primer elemento contiene solo A y el segundo es una lista vacía;
no hace falta sortear más hipótesis. Si todas las verosimilitudes son cero, solo se puede continuar cuando se conserva el conjunto vacío.

```pycon
>>> from dstz.evpiece.sampling import _split_likelihoods
>>> _split_likelihoods({'甲': 1, '乙': 0}, True)
({'甲'}, [])

```

### Verificar que los candidatos de muestreo corresponden a los pesos {#usage-dstz.evpiece.sampling._population}

[`_population` · Ver principio y parámetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._population)

Cuando el resultado del muestreo parezca incorrecto, compruebe que cada elemento focal de masa positiva y su peso aparecen en la misma posición en las dos listas.
En el ejemplo solo hay un candidato, A, y la segunda lista contiene únicamente 1.0, así que todo sorteo debe dar en A.
Si reordena los candidatos, mueva también los pesos correspondientes.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import _population
>>> _population(Evidence({Element('甲'): 1.0}))[1]
[1.0]

```

### Preparar una fuente aleatoria independiente para un experimento de muestreo {#usage-dstz.evpiece.sampling._generator}

[`_generator` · Ver principio y parámetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator)

En experimentos exploratorios se puede dejar que el sistema inicialice la semilla automáticamente; para reproducir un experimento conviene fijar una semilla entera y el orden de los candidatos.
En el ejemplo, True indica que ya se obtuvo un generador independiente, aunque todavía no se ha extraído ninguna muestra.
Reutilice este generador para extracciones consecutivas dentro de un mismo experimento; reconstruirlo cada vez con la misma semilla repite el comienzo de la secuencia.

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _generator
>>> isinstance(_generator(1, None), random.Random)
True

```

### Comprobar la contribución de cada acierto en el muestreo condicional {#usage-dstz.evpiece.sampling._conditional_hits}

[`_conditional_hits` · Ver principio y parámetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits)

Para un lote de elementos focales izquierdos ya extraídos, prepare los candidatos derechos y sus pesos y elija solo entre los compatibles.
En el ejemplo ambos lados contienen solo rojo y la masa compatible es 1.0, así que el conteo ponderado de un acierto también es 1.0.
Si solo una parte de la masa derecha es compatible con el lado izquierdo, cada acierto aporta menos de 1 y al final aún hace falta una normalización común.

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _conditional_hits
>>> focal = frozenset({"red"})
>>> _conditional_hits([focal], ([focal], [1.0]), random.Random(1))[focal]
1.0

```
