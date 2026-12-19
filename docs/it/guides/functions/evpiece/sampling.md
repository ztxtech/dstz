# Genera o campiona evidenza da osservazioni

[`dstz.evpiece.sampling` API](../../../api/evpiece/sampling.md)

## Ottenere la massa di ogni insieme dalle verosimiglianze condizionate dell'osservazione {#usage-dstz.evpiece.sampling.generalized_bayes}

[`generalized_bayes` · Vedi principio e parametri](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes)

Per ogni ipotesi si scrive la verosimiglianza dell'osservazione sotto quell'ipotesi; le voci non devono sommare a 1.
Nell'esempio A è obbligatoria e B ha 0.2 di probabilità di aggiungersi, quindi solo l'insieme con A riceve 0.8.
Il secondo esempio, disattivando la normalizzazione, mostra lo 0.75 dell'insieme vuoto, utile per controllare la possibilità che tutte le ipotesi siano escluse.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import generalized_bayes
>>> generalized_bayes({'甲': 1, '乙': 0.2})[Element({'甲'})]
0.8
>>> generalized_bayes({'甲': 0.25}, normalize=False)[Element(set())]
0.75

```

## Estrarre direttamente campioni validi quando gli eventi non vuoti sono rari {#usage-dstz.evpiece.sampling.monte_carlo_bayes}

[`monte_carlo_bayes` · Vedi principio e parametri](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes)

Se interessa solo il caso in cui almeno un'ipotesi sia vera, si conserva l'impostazione predefinita di normalizzazione e si annotano numero di campioni e seme.
Nell'esempio la verosimiglianza grezza di A è minima, ma A è l'unica ipotesi che può essere selezionata: dieci campioni validi danno tutti A,
quindi la frequenza condizionata è 1.0. Per stimare la frequenza con cui tutte le ipotesi sono escluse si disattiva la normalizzazione.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import monte_carlo_bayes
>>> monte_carlo_bayes({'甲': 1e-30}, 10, seed=7)[Element({'甲'})]
1.0

```

## Generare un lotto di campioni di elementi focali secondo le proporzioni desiderate {#usage-dstz.evpiece.sampling.sample_focals}

[`sample_focals` · Vedi principio e parametri](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals)

Per studiare la fluttuazione casuale si usa il campionamento indipendente; per piccoli lotti dimostrativi si può distribuire per frequenze.
Nel primo esempio c'è solo A: l'insieme estratto coincide con quello atteso, quindi l'output è True.
Il secondo esempio dà ad A tre quarti della massa: su quattro posti esattamente tre vanno ad A, e il seme casuale influisce solo sull'ordine di questo lotto.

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

## Stimare l'intersezione di due rapporti con un numero finito di campioni {#usage-dstz.evpiece.sampling.monte_carlo_conjunctive}

[`monte_carlo_conjunctive` · Vedi principio e parametri](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive)

Se si vuole stimare anche la quota di conflitto, si usa il campionamento indipendente predefinito conservando l'insieme vuoto.
Nell'esempio entrambi i rapporti sostengono solo A: le intersezioni delle due coppie di campioni sono tutte A, quindi la massa empirica è 1.0.
Se i campioni compatibili sono pochi e serve solo il risultato normalizzato, si possono attivare insieme normalizzazione e campionamento di importanza.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import monte_carlo_conjunctive
>>> ev = Evidence({Element('甲'): 1.0})
>>> monte_carlo_conjunctive(ev, ev, 2)[Element({'甲'})]
1.0

```

## Conservare la massa non ancora determinata da poche osservazioni {#usage-dstz.evpiece.sampling.from_histogram}

[`from_histogram` · Vedi principio e parametri](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram)

Prima si scrivono tutte le categorie possibili nella tabella dei conteggi, anche quelle non ancora comparse.
Nell'esempio si osservano due piogge e zero giornate asciutte, con intensità del priore 2: la pioggia riceve 0.5,
e il restante 0.5 resta all'insieme completo. Eliminando la voce asciutto, la pioggia si fonderebbe con l'insieme completo e il risultato diventerebbe 1.0.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import from_histogram
>>> from_histogram({"rain": 2, "dry": 0}, strength=2)[Element({"rain"})]
0.5

```

## Implementazione interna

Queste funzioni di supporto sono fornite per leggere il codice sorgente e per il debug.

### Controllare i valori di verosimiglianza in una tabella esterna {#usage-dstz.evpiece.sampling._probability}

[`_probability` · Vedi principio e parametri](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability)

Prima del campionamento si conferma che l'input sia un numero tra zero e uno; le percentuali vanno prima divise per cento.
Nell'esempio l'intero 1 diventa il numero in virgola mobile 1.0, che indica selezione certa. Anche un flag booleano che sembra uguale a 1
va chiarito nel significato prima di usarlo, e non si può passare direttamente come probabilità.

```pycon
>>> from dstz.evpiece.sampling import _probability
>>> _probability(1)
1.0

```

### Stabilire quali ipotesi richiedono un'estrazione casuale {#usage-dstz.evpiece.sampling._split_likelihoods}

[`_split_likelihoods` · Vedi principio e parametri](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods)

Prima si elencano una volta per ciascuna l'ipotesi e la sua verosimiglianza condizionata, poi si decide se interessano solo i risultati non vuoti.
Nell'esempio A è obbligatoria e B non può essere selezionata, quindi la prima voce contiene solo A, la seconda è una lista vuota,
e in seguito non servono altre estrazioni. Se tutte le verosimiglianze sono zero, si può continuare solo conservando l'insieme vuoto.

```pycon
>>> from dstz.evpiece.sampling import _split_likelihoods
>>> _split_likelihoods({'甲': 1, '乙': 0}, True)
({'甲'}, [])

```

### Verificare che candidati di campionamento e pesi corrispondano {#usage-dstz.evpiece.sampling._population}

[`_population` · Vedi principio e parametri](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._population)

Quando il risultato del campionamento è anomalo, si controlla che ogni elemento focale a massa positiva e il suo peso compaiano nella stessa posizione nelle due liste.
Nell'esempio c'è solo il candidato A e la seconda lista contiene solo 1.0, quindi ogni estrazione deve colpire A.
Se si riordinano i candidati, bisogna spostare insieme i pesi corrispondenti.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import _population
>>> _population(Evidence({Element('甲'): 1.0}))[1]
[1.0]

```

### Preparare una sorgente casuale indipendente per un esperimento di campionamento {#usage-dstz.evpiece.sampling._generator}

[`_generator` · Vedi principio e parametri](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator)

Negli esperimenti esplorativi si può lasciare che il sistema inizializzi automaticamente il seme; per riprodurre un esperimento si fissano il seme intero e l'ordine dei candidati.
Nell'esempio True indica che si è ottenuto un generatore indipendente, senza ancora aver estratto campioni.
Nel corso di un esperimento conviene riutilizzare questo generatore per estrazioni consecutive: ricrearlo ogni volta con lo stesso seme rigioca la sequenza dall'inizio.

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _generator
>>> isinstance(_generator(1, None), random.Random)
True

```

### Controllare il contributo di ogni successo nel campionamento condizionato {#usage-dstz.evpiece.sampling._conditional_hits}

[`_conditional_hits` · Vedi principio e parametri](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits)

Per un lotto di elementi focali di sinistra già estratti si preparano candidati di destra e relativi pesi, scegliendo solo tra le voci compatibili.
Nell'esempio entrambi i lati hanno solo rosso: la massa compatibile è 1.0, quindi anche il conteggio ponderato di un successo è 1.0.
Se a destra solo una parte della massa è compatibile con la sinistra, il contributo di ogni successo è minore di 1 e alla fine bisogna normalizzare tutto.

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _conditional_hits
>>> focal = frozenset({"red"})
>>> _conditional_hits([focal], ([focal], [1.0]), random.Random(1))[focal]
1.0

```
