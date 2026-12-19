# Predecir el siguiente paso temporal

[`dstz.evpiece.markov` API](../../../api/evpiece/markov.md)

## Predecir el paso siguiente cuando el estado actual es incierto {#usage-dstz.evpiece.markov.markov_predict}

[`markov_predict` · Ver principio y parámetros](../../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict)

Cuando se sabe que el estado actual es a o b pero no se pueden distinguir, colócalos en el mismo elemento focal y proporciona sus tablas de transición por separado.
En el ejemplo, a pasa con certeza a x y b pasa con certeza a y, así que el conjunto que contiene x e y recibe 1.0.
Al continuar la predicción, la siguiente tabla de transición debe cubrir a la vez x e y.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.markov import markov_predict
>>> prior = Evidence({Element({'a', 'b'}): 1.0})
>>> model = {'a': Evidence({Element('x'): 1.0}), 'b': Evidence({Element('y'): 1.0})}
>>> markov_predict(prior, model)[Element({'x', 'y'})]
1.0

```
