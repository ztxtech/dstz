# Multivariate Inference and State Prediction

## Inferring Road Conditions from Rain Evidence

A weather station assigns mass 0.8 to “rain”, and the remaining 0.2 says only that it may rain or may not rain.
In this simplified scenario, the road is wet when it rains and dry when it does not rain. Putting both allowed cases in the same focal element
means that only this relation is known and neither case has been selected yet.

[![Rain implies a wet road. No rain implies a dry road.](../assets/wet-road.png){ .lesson-figure }](../assets/wet-road.png)

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece import infer_marginal
>>> weather = Evidence({Element({'雨'}): 0.8, Element({'雨', '晴'}): 0.2})
>>> road = Evidence({Element({('雨', '湿'), ('晴', '干')}): 1.0})
>>> factors = [(('天气',), weather), (('天气', '路面'), road)]
>>> result = infer_marginal(factors, ('路面',))
>>> result[Element({'湿'})], result[Element({'湿', '干'})]
(0.8, 0.2)
>>> joint = infer_marginal(factors, ('路面', '天气'))
>>> joint[Element({('湿', '雨')})]
0.8

```

Single variables use sets of atoms, and multiple variables use sets of tuples. The column order in each row matches that factor's variable names,
and the output follows the query order. Variables with the same name must use the same value convention. Each piece of evidence has masses summing to one.

## Checking Conflict

If a road sensor asserts that the road is dry, it conflicts with the part of the weather station's evidence that explicitly supports rain.
First use `normalize=False` to inspect the mass of the empty set, then decide whether to use the normalized result.

```pycon
>>> observed = factors + [(('路面',), Evidence({Element({'干'}): 1.0}))]
>>> raw = infer_marginal(observed, ('路面',), normalize=False)
>>> raw[Element(set())], raw[Element({'干'})]
(0.8, 0.2)
>>> infer_marginal(observed, ('路面',))[Element({'干'})]
1.0

```

The normalized 1.0 reflects only the remaining 0.2. Conflict from all components is counted in the empty set, including components
not connected to the queried variables. Under total conflict, only the unnormalized result can be inspected; the default call raises `ValueError`.

Combine only finite-set evidence that is suitable for conjunction. Reusing the same source counts the evidence repeatedly. Intermediate relations in dense networks may be large, and factor order affects the amount of computation. Products of extremely small masses may fall outside the floating-point range. When only the normalized result is needed, call the default mode directly; it computes in the log domain.

## Predicting the Next Time Step

Suppose that when it rains today, the mass for rain tomorrow is 0.75 and the mass for clearing is 0.25. When it is clear today, it will definitely be clear tomorrow. Today's forecast leaves 0.2 for both kinds of weather; how do we compute where this part goes tomorrow?

```pycon
>>> from dstz.evpiece import markov_predict
>>> transitions = {
...     "雨": Evidence({Element({"雨"}): 0.75, Element({"晴"}): 0.25}),
...     "晴": Evidence({Element({"晴"}): 1.0}),
... }
>>> tomorrow = markov_predict(weather, transitions)
>>> [round(tomorrow[Element(key)], 2) for key in ({"雨"}, {"晴"}, {"雨", "晴"})]
[0.6, 0.25, 0.15]

```

The 0.8 that explicitly supports rain today is split between rain and clear tomorrow, giving 0.6 and 0.2. For the 0.2 that cannot be distinguished today, take the union of the successors of the two states. Of this, 0.05 comes from two transitions that both point to clear, and the remaining 0.15 is still ambiguous. This yields 0.6, 0.25, and 0.15.

`markov_predict` applies when successor evidence is given for each state and the transitions are independent. If what is known is the set of allowed joint values among several variables, use [infer_marginal](../api/evpiece/network.md) to describe those constraints directly.
