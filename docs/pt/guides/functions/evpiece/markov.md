# Prever o passo temporal seguinte

[`dstz.evpiece.markov` API](../../../api/evpiece/markov.md)

## Prever o passo seguinte quando o estado atual é incerto {#usage-dstz.evpiece.markov.markov_predict}

[`markov_predict` · Ver princípio e parâmetros](../../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict)

Quando se sabe que o estado atual é a ou b mas não se consegue distingui-los, coloque-os no mesmo elemento focal e forneça as tabelas de transição separadamente.
No exemplo, a passa deterministicamente para x e b para y, pelo que o conjunto que contém x e y recebe 1.0.
Para continuar a prever, a tabela de transição seguinte tem de cobrir tanto x como y.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.markov import markov_predict
>>> prior = Evidence({Element({'a', 'b'}): 1.0})
>>> model = {'a': Evidence({Element('x'): 1.0}), 'b': Evidence({Element('y'): 1.0})}
>>> markov_predict(prior, model)[Element({'x', 'y'})]
1.0

```
