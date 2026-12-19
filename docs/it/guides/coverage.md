# Passare da altre librerie di evidenza

Prima si allineano il quadro di discernimento, il significato dell'insieme vuoto e il modo di normalizzare, poi si confrontano le due uscite. Se una libreria restituisce un vettore, occorre anche verificare in quale ordine dispone gli atomi.

## Scegliere la funzione corrispondente

| Progetto e versione verificata | Cosa si può fare in DSTZ | Cosa resta da gestire a parte nella migrazione |
| --- | --- | --- |
| [reineking/pyds 0.7, commit 30d669c](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py) | Bel, Pl, Q e inversione, congiunzione, disgiunzione, congiunzione cauta, condizionamento, decomposizione canonica, bayesiano generalizzato e campionamento diretto, campionamento indipendente e per conteggio, campionamento per importanza condizionato, BetP e BetP inverso, stima per conteggio IDM, [predizione esatta di Markov](network.md) | Callback di transizione casuale, stime di istogrammi basate su intervalli di confidenza, campionamento da distribuzioni di probabilità ammissibili |
| [pybelief 0.1.0](https://pypi.org/project/pybelief/0.1.0/) | Masse sparse, vettori a maschera di bit, query, congiunzione, Dempster, Yager, conflitto, sconto, condizionamento, BetP, Pl normalizzata, nonspecificità ed entropia di Deng | Metodi degli oggetti e soglie di potatura. I JSON esterni vanno convertiti nel [formato DSTZ](serialization.md) |
| [R ibelief 1.3.1](https://cran.r-project.org/web/packages/ibelief/ibelief.pdf) | Conversioni tra masse e Bel, Pl, Q, somma sui sottoinsiemi, pesi di congiunzione; PCR6, media aritmetica, sconto e sei criteri di decisione | Pesi della decomposizione disgiuntiva `v`, mappatura completa dei numeri di combinazione, generazione casuale di masse. La scelta dei pesi di Florea si trova nella tabella seguente |
| [R dst 1.8.0](https://cran.r-project.org/package=dst) | Estensione vuota e marginalizzazione sul prodotto binario di quadri, raffinamento, coarsening, funzioni comuni e inversione di Möbius, [eliminazione locale multivariata](network.md) | La tavola delle relazioni e i nomi delle colonne vanno convertiti in tuple di nomi di variabili ed elementi focali insiemistici. L'eliminazione attuale segue l'ordine di prima comparsa |
| [R evclust 2.0.3](https://cran.r-project.org/src/contrib/Archive/evclust/evclust_2.0.3.tar.gz) e [Python evclust 0.2.1](https://pypi.org/project/evclust/0.2.1/) | [ECM su tutto l'insieme delle parti](learning.md) con centri iniziali dati, output delle masse dei sottoinsiemi di cluster per ciascun campione e del valore obiettivo | RECM, clustering con vincoli, KEVCLUS, BPEC, valutazione del clustering e predizione del modello vanno confrontati separatamente per ciascuna versione |

## Convertire masse a maschera di bit in elementi focali

Su `["pioggia", "sereno"]`, la maschera di bit 1 rappresenta la pioggia, 2 il sereno, 3 l'insieme completo formato da entrambi. Gli indici assenti si riempiono con zero. Cambiare l'ordine degli atomi cambia il significato di ciascun indice.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector, mass_vector
>>> frame = ["雨", "晴"]
>>> weights = {1: 0.6, 3: 0.4}
>>> vector = [weights.get(mask, 0.0) for mask in range(2 ** len(frame))]
>>> source = from_mass_vector(vector, frame)
>>> source[Element({"雨"})], source[Element({"雨", "晴"})]
(0.6, 0.4)
>>> mass_vector(source, frame).tolist()
[0.0, 0.6, 0.0, 0.4]

```

## Convenzioni diverse con lo stesso nome

| Caso | Come allineare |
| --- | --- |
| Congiunzione | `conjunctive_rule` conserva il conflitto. `ds_rule` normalizza i termini non vuoti sulla loro somma effettiva, come comportamento predefinito di `pyds.combine_conjunctive`. Con conflitto totale `ds_rule` solleva `ValueError` |
| Conflitto | `conflict_mass` restituisce la massa dell'insieme vuoto K a mondo chiuso per due fonti. `pyds.conflict` restituisce il peso del conflitto `−ln(1−K)`, infinito positivo con conflitto totale |
| Sconto | `shafer_discounting(ev, 0.8)` conserva l'80% del supporto, corrispondente a `discount(0.2)` di `pybelief` |
| Funzione comune | La query sparsa `q(∅)` esclude la massa dell'insieme vuoto. La somma veloce sui soprainsiemi include l'insieme vuoto e la voce zero è la massa totale. La decomposizione canonica usa quest'ultima |
| Regola di fusione | `florea_rule` usa pesi simmetrici e in caso di conflitto totale passa alla disgiunzione. La regola 7 di `ibelief` usa pesi logaritmici |
| Decisione | BetP rifiuta per impostazione predefinita gli elementi focali vuoti. `normalize_conflict=True` rimuove prima il conflitto. `decide` conserva tutti i risultati a parità; `bel_reject` può restituire un insieme vuoto per indicare rifiuto |
| Contenuto informativo | `pybelief.specificity()` corrisponde a `nonspecificity`. Il contenuto informativo è in bit, mentre la perdita EDL usa il logaritmo naturale |

I confronti numerici tra versioni, le differenze note e le fonti dai lavori originali si trovano in [Validazione e riproduzione degli algoritmi](../development/validation.md).
