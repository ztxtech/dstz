# Calcola entropia, contenuto informativo e momenti

[`dstz.math.stat.moment` API](../../../../api/math/stat/moment.md)

## Calcolare la media ponderata del quadrato del contenuto informativo {#usage-dstz.math.stat.moment.high_order_moment}

[`high_order_moment` · Vedi principio e parametri](../../../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment)

Per dare più peso nella statistica agli elementi focali ad alto contenuto informativo, si può scegliere il contenuto informativo come funzione di valore e fissare l'ordine a 2. Nell'esempio i tre elementi focali hanno contenuti informativi 1, 2 e 2, e il quadrato dei bit pesato con la massa dà 2.5. Se interessa la fluttuazione del contenuto informativo attorno alla media, usare information_var, che sottrae prima la media.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import high_order_moment, information_content
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> high_order_moment(ev, information_content, 2)
2.5
>>> high_order_moment({}, information_content, 1)
0

```

## Misurare l'incertezza quando le classi candidate non sono ancora distinte {#usage-dstz.math.stat.moment.deng_entropy}

[`deng_entropy` · Vedi principio e parametri](../../../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy)

Quando un record può stabilire solo che la classe è fra A e B, si raggruppa tutta la massa nell'insieme che contiene entrambi. Questo insieme ha tre sottoinsiemi non vuoti, quindi anche con un solo elemento focale l'entropia di Deng vale circa 1.585 bit. Prima dell'input occorre togliere le voci segnaposto a massa zero, altrimenti nel calcolo del contenuto informativo di un singolo elemento focale si ottiene un errore.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import deng_entropy
>>> round(deng_entropy({Element({'A', 'B'}): 1.0}), 4)
1.585
>>> deng_entropy({})
0

```

## Calcolare l'entropia massima di Deng direttamente dal numero di atomi {#usage-dstz.math.stat.moment.max_deng_entropy}

[`max_deng_entropy` · Vedi principio e parametri](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy)

Per confrontare l'entropia di un'evidenza insiemistica con il limite superiore teorico, si passa il numero di atomi dell'intera cornice. Tre atomi corrispondono a 19 stati di uguale massa. Se serve anche la massa ottimale di ciascun insieme, su una cornice piccola si può chiamare `max_deng_entropy_distribution`.

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy
>>> [round(max_deng_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 2.3219, 4.2479]

```

## Confrontare quanto è dispersa la massa fra elementi focali diversi {#usage-dstz.math.stat.moment.shannon_entropy}

[`shannon_entropy` · Vedi principio e parametri](../../../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy)

Se interessa solo in quante opzioni diverse è stata divisa la massa e se la divisione è uniforme, si tratta ogni opzione come una chiave. Nell'esempio seguente due singoli ricevono ciascuno metà della massa, e l'entropia è 1 bit. Se invece si mette tutta la massa sullo stesso insieme che contiene le due classi, qui resta una sola opzione e l'entropia scende a zero.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import shannon_entropy
>>> shannon_entropy({Element('A'): 0.5, Element('B'): 0.5})
1.0

```

## Quantificare quante scelte lascia ancora ogni evidenza {#usage-dstz.math.stat.moment.nonspecificity}

[`nonspecificity` · Vedi principio e parametri](../../../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity)

Quando un annotatore può fornire solo un insieme di etichette alternative, si mettono le etichette nello stesso insieme e si conserva la massa complessiva del gruppo. Nell'esempio tutta la massa va a un insieme con due scelte, e la non specificità vale 1 bit. Se invece si divide in due singoli con metà della massa ciascuno, ogni evidenza lascia una sola scelta e questa misura diventa zero.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import nonspecificity
>>> nonspecificity({Element({'A', 'B'}): 1.0})
1.0

```

## Valutare l'incertezza nell'evidenza di ordinamento {#usage-dstz.math.stat.moment.rps_entropy}

[`rps_entropy` · Vedi principio e parametri](../../../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy)

Quando si registra un risultato di ordinamento, si conserva l'ordine in una tupla e si assegnano masse separate agli ordini opposti. Nell'esempio tutta la massa va sulla tupla con A prima di B; questi due atomi possono formare due permutazioni di un elemento e due permutazioni complete. I quattro stati interni corrispondono a 2 bit, e non serve dividere a mano questo record in quattro voci.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import rps_entropy
>>> rps_entropy({Element(('A', 'B')): 1.0})
2.0

```

## Calcolare il limite superiore dell'entropia conservando l'ordine delle permutazioni {#usage-dstz.math.stat.moment.max_rps_entropy}

[`max_rps_entropy` · Vedi principio e parametri](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy)

Si inserisce il numero totale di atomi che possono partecipare all'ordinamento. Con tre atomi, il totale degli stati interni raggruppati per lunghezza è `3 × 1 + 6 × 4 + 6 × 15 = 117`. Per vedere la massa ottimale di ogni ordine, su una cornice piccola si può chiamare `max_rps_entropy_distribution`.

```pycon
>>> from dstz.math.stat.moment import max_rps_entropy
>>> [round(max_rps_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 3.3219, 6.8704]

```

## Controllare quanto differiscono i contenuti informativi di elementi focali diversi {#usage-dstz.math.stat.moment.information_var}

[`information_var` · Vedi principio e parametri](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

Per confrontare due distribuzioni con contenuti informativi medi simili, si verifica prima che ciascuna somma delle masse sia 1, poi si confrontano le rispettive varianze del contenuto informativo. Nell'esempio i tre singoli hanno contenuti informativi 1, 2 e 2 bit, tutti a mezzo bit dalla media ponderata 1.5, quindi la varianza è 0.25 bit². Anche una mappa vuota restituisce zero, quindi quando si vede varianza zero occorre prima controllare che l'input contenga davvero dati.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_var
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> information_var(ev)
0.25
>>> information_var({})
0

```

## Confrontare il contenuto informativo di eventi singoli e ordinati {#usage-dstz.math.stat.moment.information_content}

[`information_content` · Vedi principio e parametri](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_content)

Prima si decide quali stati interni contare, poi si passa la massa di quell'elemento focale nella distribuzione originale. Con la stessa massa 0.5, il singolo A ha un solo stato interno e il contenuto informativo è 1 bit. Per A e B ordinati, scegliendo il generatore di permutazioni si ottengono quattro stati interni che portano il contenuto informativo a 3 bit; con l'insieme delle parti predefinito si sarebbe contato un ordine in meno.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_content
>>> information_content(Element('A'), 0.5)
1.0
>>> from dstz.element.permutation import permutation_set
>>> information_content(Element(('A', 'B')), 0.5, event_generator=permutation_set)
3.0

```

## Individuare gli elementi focali con contenuto informativo superiore alla media della distribuzione {#usage-dstz.math.stat.moment.central_information_content}

[`central_information_content` · Vedi principio e parametri](../../../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content)

Si prendono l'elemento focale e la massa corrispondente dalla stessa assegnazione di massa, e si conserva l'intera distribuzione per calcolare la media. Con un solo singolo lo scostamento è zero. Nel secondo esempio A ha contenuto informativo 1 bit, inferiore alla media 1.5, quindi il risultato è meno 0.5 bit. Per selezionare le voci con contenuto informativo superiore alla media basta conservare gli elementi focali con scostamento positivo.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import central_information_content
>>> central_information_content(Element('A'), 1, {Element('A'): 1})
0.0
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> central_information_content(Element('A'), 0.5, ev)
-0.5

```

## Implementazione interna

Queste funzioni di supporto sono fornite per leggere il codice sorgente e per il debug.

### Controllare l'intervallo di input per l'entropia massima {#usage-dstz.math.stat.moment._check_frame_size}

[`_check_frame_size` · Vedi principio e parametri](../../../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size)

Occorre contare il numero di atomi distinti nei dati prima di calcolare il limite superiore. Con un solo atomo resta comunque uno stato ammissibile; una cornice vuota non ha elementi focali non vuoti a cui assegnare massa positiva.

```pycon
>>> from dstz.math.stat.moment import _check_frame_size
>>> _check_frame_size(1) is None
True

```

### Ispezionare le voci a massa zero saltate nel calcolo dell'entropia {#usage-dstz.math.stat.moment._positive_items}

[`_positive_items` · Vedi principio e parametri](../../../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items)

Depurando le funzioni statistiche, iterando su questo generatore interno si vede quali voci partecipano davvero alla somma. Nell'esempio A ha massa zero e l'output contiene solo B con massa 1; una mappa vuota non produce alcuna voce. Per controllare l'intero insieme di dati bisogna iterare fino in fondo: un valore illegale di una voce successiva viene segnalato solo quando la si legge.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import _positive_items
>>> ev = {Element('A'): 0.0, Element('B'): 1.0}
>>> [(key.value, mass) for key, mass in _positive_items(ev)]
[('B', 1.0)]
>>> list(_positive_items({}))
[]

```

### Verificare il numero di stati interni di un elemento focale di permutazione {#usage-dstz.math.stat.moment._rps_state_count}

[`_rps_state_count` · Vedi principio e parametri](../../../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count)

Si passa il numero di atomi distinti nell'elemento focale. Tre atomi possono formare 3 permutazioni di un elemento, 6 permutazioni di due elementi e 6 permutazioni complete, per un totale di 15.

```pycon
>>> from dstz.math.stat.moment import _rps_state_count
>>> [_rps_state_count(k) for k in range(4)]
[0, 1, 4, 15]

```
