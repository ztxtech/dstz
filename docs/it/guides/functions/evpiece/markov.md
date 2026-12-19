# Predici il passo temporale successivo

[`dstz.evpiece.markov` API](../../../api/evpiece/markov.md)

## Prevedere il passo successivo quando lo stato corrente è incerto {#usage-dstz.evpiece.markov.markov_predict}

[`markov_predict` · Vedi principio e parametri](../../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict)

Quando lo stato corrente è noto essere a o b ma non si riesce a distinguerli, si scrivono nello stesso elemento focale e si forniscono separatamente le tabelle di transizione. Nell'esempio a passa con certezza a x e b con certezza a y, quindi l'insieme che contiene x e y riceve 1.0. Per continuare la previsione, la tabella di transizione successiva deve coprire sia x sia y.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.markov import markov_predict
>>> prior = Evidence({Element({'a', 'b'}): 1.0})
>>> model = {'a': Evidence({Element('x'): 1.0}), 'b': Evidence({Element('y'): 1.0})}
>>> markov_predict(prior, model)[Element({'x', 'y'})]
1.0

```
