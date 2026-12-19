# Den nächsten Zeitschritt vorhersagen

[`dstz.evpiece.markov` API](../../../api/evpiece/markov.md)

## Den nächsten Schritt vorhersagen, wenn der aktuelle Zustand unsicher ist {#usage-dstz.evpiece.markov.markov_predict}

[`markov_predict` · Prinzip und Parameter ansehen](../../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict)

Ist der aktuelle Zustand als a oder b bekannt, aber nicht unterscheidbar, schreibt man beide in dasselbe Fokalelement und gibt ihre Übergangstabellen getrennt an.
Im Beispiel geht a sicher nach x und b sicher nach y über, daher erhält die Menge mit x und y die Masse 1.0.
Für die nächste Vorhersage muss die nächste Übergangstabelle sowohl x als auch y abdecken.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.markov import markov_predict
>>> prior = Evidence({Element({'a', 'b'}): 1.0})
>>> model = {'a': Evidence({Element('x'): 1.0}), 'b': Evidence({Element('y'): 1.0})}
>>> markov_predict(prior, model)[Element({'x', 'y'})]
1.0

```
