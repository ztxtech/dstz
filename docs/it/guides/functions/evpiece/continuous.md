# Rappresenta e combina evidenza continua con intervalli

[`dstz.evpiece.continuous` API](../../../api/evpiece/continuous.md)

## Descrivere l'intervallo di misura con la distribuzione degli estremi {#usage-dstz.evpiece.continuous.IntervalEvidence}

[`IntervalEvidence` · Vedi principio e parametri](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence)

Se ogni misura fornisce solo un intervallo, si determinano prima i limiti inferiore e superiore di tutti gli estremi possibili, poi si descrive con una funzione la densità con cui compaiono le varie coppie di estremi. L'esempio limita gli estremi a `[0, 1]`: l'estremo sinistro non può superare il destro, quindi l'area selezionabile vale `0.5` e la densità uniforme va posta a `2`.
`bel(0, 0.5)` restituisce `0.25`, cioè un quarto degli intervalli cade interamente nella metà sinistra.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(0, 0.5), 6)
0.25

```

## Regolare la precisione dell'integrazione di una densità liscia {#usage-dstz.evpiece.continuous.IntervalEvidence.\_\_init\_\_}

[`IntervalEvidence.__init__` · Vedi principio e parametri](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__)

Si calcola prima con il valore predefinito `panels=2`, poi si raddoppia il numero di pannelli e si confronta la stabilità dei risultati di interesse.
Ogni pannello stima l'errore con Gauss–Kronrod e si suddivide in modo adattivo. Alla costruzione si controllano solo i punti di campionamento e i tre vertici, quindi picchi stretti o valori negativi locali possono sfuggire.
L'esempio porta il dominio di supporto a `[0, 2]`: l'area selezionabile delle coppie di estremi diventa `2` e la densità costante deve valere `0.5` perché la massa totale sia `1`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 2, lambda l, r: 0.5, panels=3)
>>> round(e.bel(0, 2), 8)
1.0

```

## Distinguere densità e massa di un intervallo {#usage-dstz.evpiece.continuous.IntervalEvidence.density}

[`IntervalEvidence.density` · Vedi principio e parametri](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density)

Per verificare una funzione di densità personalizzata, si passa una coppia di estremi. L'esempio restituisce `2.0` in `(0.2, 0.8)`.
La densità può essere maggiore di 1 mentre la probabilità di una singola coppia di estremi resta zero. Per calcolare la massa che cade in un intervallo si usa `bel`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda l, r: 2).density(0.2, 0.8)
2.0

```

## Calcolare la massa che cade interamente nell'intervallo obiettivo {#usage-dstz.evpiece.continuous.IntervalEvidence.bel}

[`IntervalEvidence.bel` · Vedi principio e parametri](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel)

Si usa `bel` quando si richiede che l'intero intervallo di misura sia dentro l'intervallo ammesso. L'esempio interroga `[-1, 0.5]`; gli estremi possono stare solo in `[0, 1]`, quindi l'intervallo effettivo è `[0, 0.5]`. Lo `0.25` restituito conta solo gli intervalli con entrambi gli estremi in questo intervallo; gli intervalli che superano `0.5` non vengono contati.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(-1, 0.5), 6)
0.25

```

## Calcolare la massa che ha almeno un punto in comune con la query {#usage-dstz.evpiece.continuous.IntervalEvidence.pl}

[`IntervalEvidence.pl` · Vedi principio e parametri](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl)

Per sapere se l'intervallo di misura può contenere un certo valore, lo si passa come entrambi gli estremi della query. Nell'esempio metà degli intervalli copre `0.5`, quindi `pl(0.5, 0.5)` restituisce `0.5`.
Per gli stessi dati `bel(0.5, 0.5)` vale zero, perché una densità continua non ha massa concentrata in quel punto.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> ranges = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(ranges.pl(0.5, 0.5), 6), ranges.bel(0.5, 0.5)
(0.5, 0.0)

```

## Interrogare la massa che contiene l'intero intervallo obiettivo {#usage-dstz.evpiece.continuous.IntervalEvidence.q}

[`IntervalEvidence.q` · Vedi principio e parametri](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q)

Si usa `q` quando si richiede che una singola misura contenga contemporaneamente tutti i valori da `0.25` a `0.75`.
L'estremo sinistro può stare solo in `[0, 0.25]`, l'estremo destro solo in `[0.75, 1]`.
Nell'esempio la densità è `2`, quindi gli intervalli ammissibili valgono `2 × 0.25 × 0.25 = 0.125`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).q(0.25, 0.75), 6)
0.125

```

## Verificare dopo la fusione la proporzione di conflitto {#usage-dstz.evpiece.continuous.IntervalEvidence.combine}

[`IntervalEvidence.combine` · Vedi principio e parametri](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine)

Quando due fonti indipendenti adottano la stessa distribuzione degli estremi, si può usare lo stesso oggetto distribuzione per mostrare la fusione. Nell'esempio un terzo delle coppie di intervalli non si interseca. Con `normalize=False` la massa non vuota sull'intero dominio di supporto è circa `0.666667`.
Dopo la normalizzazione predefinita quel valore è `1.0`, e si può comunque leggere con `conflict` il conflitto prima della normalizzazione.
Con forte conflitto, a causa della precisione in virgola mobile, `conflict` può risultare `1.0`. Comunanza e derivate si combinano strato per strato e il numero di pannelli è il massimo tra i due valori delle fonti.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> source = IntervalEvidence(0, 1, lambda left, right: 2)
>>> raw = source.combine(source, normalize=False)
>>> normalized = source.combine(source)
>>> round(raw.bel(0, 1), 6), round(normalized.bel(0, 1), 6)
(0.666667, 1.0)
>>> round(normalized.conflict, 6)
0.333333

```

## Implementazione interna

Queste funzioni di supporto sono fornite per leggere il codice sorgente e per il debug.

### Verificare il tipo dei dati di intervallo {#usage-dstz.evpiece.continuous._finite}

[`_finite` · Vedi principio e parametri](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite)

Quando si diagnosticano errori su estremi o densità, controllare prima i valori letti singolarmente. L'esempio converte l'intero `2` in `2.0`.
Se l'input è un valore booleano o infinito, occorre tornare al registro originale per capirne il motivo.

```pycon
>>> from dstz.evpiece.continuous import _finite
>>> _finite(2)
2.0

```

### Integrare un singolo estremo {#usage-dstz.evpiece.continuous.IntervalEvidence._integrate}

[`IntervalEvidence._integrate` · Vedi principio e parametri](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate)

Quando si esegue il debug dell'integrale di un estremo, si controllano prima i limiti con una funzione di una variabile calcolabile a mano. L'esempio integra `x` da 0 a 1 e il valore restituito `0.5` è l'area del triangolo tra la retta e l'asse orizzontale.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda l, r: 2)
>>> round(e._integrate(lambda x: x, 0, 1), 8)
0.5

```

### Controllare la densità sui nodi di integrazione {#usage-dstz.evpiece.continuous.IntervalEvidence._value}

[`IntervalEvidence._value` · Vedi principio e parametri](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value)

L'integratore ha già stabilito l'ordine degli estremi sinistro e destro, quindi occorre solo controllare il valore restituito dalla callback.

```pycon
>>> from dstz import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda x, y: 6 * x)._value(0.5, 0.8)
3.0

```

### Gestire piccoli intervalli lontani dallo zero {#usage-dstz.evpiece.continuous.IntervalEvidence._sample}

[`IntervalEvidence._sample` · Vedi principio e parametri](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample)

Si supponga che l'origine sia un timestamp molto grande. Se sommando l'offset di misura vengono arrotondate le cifre meno significative, si ripristina la variazione lineare con la densità sulle coordinate adiacenti. La griglia si divide lungo la diagonale dal basso a sinistra all'alto a destra, così il campionamento soddisfa sempre estremo sinistro minore o uguale all'estremo destro. Per densità con curvatura forte conviene prima convertire il timestamp in secondi relativi all'inizio.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(1e9, 1e9 + 1, lambda x, y: 6 * (x - 1e9))
>>> round(e._sample(1e9, 0.1, 1e9, 0.2), 10)
0.6

```

### Integrare sull'estremo sinistro dell'intersezione {#usage-dstz.evpiece.continuous.IntervalEvidence._left_mass}

[`IntervalEvidence._left_mass` · Vedi principio e parametri](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass)

Si usa `a` come origine locale. La lunghezza dell'intervallo di integrazione è data direttamente dalla differenza tra gli estremi e si aggiunge di nuovo l'origine solo quando si passa la funzione di densità. Così, anche se `a` è molto grande, le distanze tra i nodi dei pannelli si conservano.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._left_mass(0, 0.5, None), 6)
0.75

```

### Verificare la massa di un intervallo di query stretto {#usage-dstz.evpiece.continuous.IntervalEvidence._slice}

[`IntervalEvidence._slice` · Vedi principio e parametri](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice)

Si integra direttamente il primo gruppo per evitare di sottrarre due comunanze quasi uguali. Nell'esempio l'estremo sinistro è fissato a `0.25` e si integra l'estremo destro da `0.25` a `0.75`, ottenendo la densità di bordo `1`.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._slice(0, 0.25, 0.75)[1], 6)
1.0

```

### Verificare la densità locale dopo più fusioni {#usage-dstz.evpiece.continuous.IntervalEvidence._terms}

[`IntervalEvidence._terms` · Vedi principio e parametri](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms)

Si scelgono gli estremi nel dominio di supporto dell'intersezione e si legge l'ultimo termine con `density`. Per due fonti uniformi la densità non normalizzata è $16x(1-y)$ e in $(0.25,0.75)$ vale 1.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(e.combine(e, False).density(0.25, 0.75), 6)
1.0

```

### Verificare una query puntiforme {#usage-dstz.evpiece.continuous._interval}

[`_interval` · Vedi principio e parametri](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval)

Per una query puntiforme si passa lo stesso valore a entrambi gli estremi. Nell'esempio i due `1` diventano `1.0` e l'intervallo resta valido. L'errore di ordine scatta solo quando l'estremo sinistro è maggiore del destro.

```pycon
>>> from dstz.evpiece.continuous import _interval
>>> _interval(1, 1)
(1.0, 1.0)

```
