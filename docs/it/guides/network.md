# Inferenza multivariata e predizione dello stato

## Inferire lo stato della strada dall'evidenza di pioggia

La stazione meteorologica assegna una massa di 0.8 alla «pioggia», e il restante 0.2 dice solo che potrebbe piovere oppure no.
In questo scenario semplificato, quando piove la strada è bagnata, quando non piove è asciutta. Mettere queste due situazioni ammesse nello stesso elemento focale
significa conoscere solo questa relazione, senza aver ancora scelto una delle due.

[![La pioggia implica una strada bagnata. L'assenza di pioggia implica una strada asciutta.](../assets/wet-road.png){ .lesson-figure }](../assets/wet-road.png)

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

Per una variabile si usano insiemi di atomi, per più variabili insiemi di tuple. L'ordine delle colonne di ogni riga corrisponde ai nomi delle variabili di quel fattore,
e l'output segue l'ordine della query. Variabili con lo stesso nome devono usare la stessa convenzione di valori. La somma delle masse di ogni evidenza è uno.

## Verificare il conflitto

Se il sensore della strada stabilisce che la strada è asciutta, esso entra in conflitto con la parte di evidenza con cui la stazione meteorologica sostiene esplicitamente la pioggia.
Prima si guarda la massa dell'insieme vuoto con `normalize=False`, poi si decide se usare il risultato normalizzato.

```pycon
>>> observed = factors + [(('路面',), Evidence({Element({'干'}): 1.0}))]
>>> raw = infer_marginal(observed, ('路面',), normalize=False)
>>> raw[Element(set())], raw[Element({'干'})]
(0.8, 0.2)
>>> infer_marginal(observed, ('路面',))[Element({'干'})]
1.0

```

Il valore 1.0 dopo la normalizzazione riflette solo il restante 0.2. Il conflitto di tutte le componenti viene contato nell'insieme vuoto, comprese le componenti
non collegate alla variabile interrogata. Con conflitto totale si può guardare solo il risultato non normalizzato; la chiamata predefinita lancia `ValueError`.

Mettere insieme solo evidenze su insiemi finiti adatte alla congiunzione. Riutilizzare la stessa fonte conta l'evidenza più volte. Le relazioni intermedie in una rete densa possono essere molto grandi, e l'ordine dei fattori influisce sul costo di calcolo. Prodotti di masse molto piccoli possono uscire dall'intervallo rappresentabile in virgola mobile. Quando serve solo il risultato normalizzato, si chiama direttamente la modalità predefinita, che calcola nel dominio dei logaritmi.

## Prevedere l'istante successivo

Supponiamo che, se oggi piove, domani piova ancora con massa 0.75 e diventi sereno con massa 0.25. Se oggi è sereno, domani è sereno di sicuro. La previsione di oggi lascia 0.2 alle due condizioni del tempo: come si calcola dove va questa parte per domani?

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

Gli 0.8 che sostengono esplicitamente la pioggia di oggi si dividono tra pioggia e sereno di domani, ottenendo 0.6 e 0.2. Il 0.2 di oggi non distinguibile deve prendere l'unione dei successori dei due stati.
Di esso, 0.05 ha entrambe le transizioni che puntano al sereno, e il restante 0.15 resta indistinto. Si ottengono così 0.6, 0.25 e 0.15.

`markov_predict` si applica quando si danno le evidenze dei successori di ogni stato e le transizioni sono indipendenti. Se invece si conoscono i valori congiunti ammessi tra più variabili, si descrivono direttamente quei vincoli con [infer_marginal](../api/evpiece/network.md).
