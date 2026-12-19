# Costruisci distribuzioni a massima entropia

[`dstz.math.stat.distribution` API](../../../../api/math/stat/distribution.md)

## Costruire un riferimento a massima entropia secondo una regola personalizzata degli eventi {#usage-dstz.math.stat.distribution.max_entropy_distribution}

[`max_entropy_distribution` · Vedi principio e parametri](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution)

Scegliere prima lo spazio degli atomi e poi decidere se gli eventi distinguono l'ordine. L'esempio usa l'insieme delle parti per generare due singole classi e una combinazione, per un totale di tre eventi candidati.
Le due singole classi hanno uno stato interno ciascuna, la combinazione ne ha tre, quindi le masse sono 0.2, 0.2 e 0.6.
Se si vuole solo limitare l'intervallo di conteggio degli stati interni, si può passare una funzione di filtro; gli eventi candidati restano comunque.

```pycon
>>> from dstz.element.combination import powerset, simple_space
>>> from dstz.math.stat.distribution import max_entropy_distribution
>>> len(max_entropy_distribution(2, simple_space, powerset))
3
>>> ev = max_entropy_distribution(2, simple_space, powerset)
>>> sorted(round(mass, 2) for mass in ev.values())
[0.2, 0.2, 0.6]

```

## Calcolare il limite superiore dell'entropia di Deng per cornici di discernimento di piccole dimensioni {#usage-dstz.math.stat.distribution.max_deng_entropy_distribution}

[`max_deng_entropy_distribution` · Vedi principio e parametri](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_deng_entropy_distribution)

Per valutare quanto l'entropia di Deng di una distribuzione sia lontana dal limite, costruire prima il riferimento con lo stesso numero di atomi e poi calcolare l'entropia del riferimento con deng_entropy.
Con due atomi l'insieme completo contiene tre sottoinsiemi non vuoti, quindi ottiene massa 0.6, mentre le due singole classi si dividono il restante 0.4.
Con zero atomi si restituisce una mappa vuota; prima di confrontare occorre verificare che nella cornice ci siano classi selezionabili.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution
>>> round(max_deng_entropy_distribution(2)[Element({'A', 'B'})], 2)
0.6
>>> len(max_deng_entropy_distribution(0))
0

```

## Costruire un riferimento a massima entropia per eventi con ordine {#usage-dstz.math.stat.distribution.max_rps_entropy_distribution}

[`max_rps_entropy_distribution` · Vedi principio e parametri](../../../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution)

Per confrontare l'entropia di permutazione di un risultato di ordinamento, generare la distribuzione di riferimento con il numero di atomi ordinabili.
Nell'esempio A prima di B e B prima di A valgono 0.4 ciascuno, le due permutazioni di un solo elemento valgono 0.1 ciascuna.
Conservare l'ordine della tupla prima di calcolare l'entropia di permutazione: convertire in insieme unisce ordini opposti.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.distribution import max_rps_entropy_distribution
>>> max_rps_entropy_distribution(2)[Element(('A', 'B'))]
0.4
>>> sorted(round(mass, 2) for mass in max_rps_entropy_distribution(2).values())
[0.1, 0.1, 0.4, 0.4]

```
