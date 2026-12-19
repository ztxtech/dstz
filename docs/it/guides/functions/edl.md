# Addestra modelli di classificazione e regressione

[`dstz.edl` API](../../api/edl.md)

## Distinguere le probabilità di classificazione dall'evidenza che supporta direttamente ciascuna classe {#usage-dstz.edl.Opinion}

[`Opinion` · Vedi principio e parametri](../../api/edl.md#dstz.edl.Opinion)

In un report di classificazione, si possono mostrare insieme le probabilità previste e la massa non assegnata a una classe specifica.
Nell'esempio la prima classe riceve direttamente massa 0.5, mentre altri 0.5 restano all'insieme completo.
Dividendo equamente questa massa tra le due classi, la probabilità prevista della prima diventa 0.75.

```pycon
>>> from dstz.edl import Opinion, dirichlet
>>> opinion: Opinion = dirichlet([2, 0])
>>> opinion.belief.tolist(), opinion.uncertainty.tolist()
([0.5, 0.0], [0.5])
>>> opinion.probability.tolist()
[0.75, 0.25]

```

## Calcolare la deviazione standard prevista per una singola osservazione {#usage-dstz.edl.Prediction}

[`Prediction` · Vedi principio e parametri](../../api/edl.md#dstz.edl.Prediction)

Per riportare l'intervallo di oscillazione della prossima osservazione, sommare prima le due varianze e poi estrarre la radice quadrata.
Nell'esempio la media prevista è 5, la varianza del rumore è 2 e la varianza a posteriori della media è 1, quindi la deviazione standard prevista è circa 1.732.
Se interessa solo la deviazione standard della media stessa, si estrae la radice della sola seconda varianza.

```pycon
>>> from math import sqrt
>>> from dstz.edl import Prediction, regression_prediction
>>> prediction: Prediction = regression_prediction([5, 2, 3, 4])
>>> float(prediction.mean), float(prediction.aleatoric), float(prediction.epistemic)
(5.0, 2.0, 1.0)
>>> round(sqrt(float(prediction.aleatoric + prediction.epistemic)), 3)
1.732

```

## Convertire l'evidenza del classificatore in probabilità previste {#usage-dstz.edl.dirichlet}

[`dirichlet` · Vedi principio e parametri](../../api/edl.md#dstz.edl.dirichlet)

Inserire l'evidenza non negativa nell'ordine delle classi usato in addestramento, conservando la scala dei valori senza prima normalizzare la somma a 1.
Nell'esempio solo la prima classe riceve 2 unità di evidenza; la seconda ha comunque probabilità prevista 0.25, perché le due classi condividono un prior uniforme.
Se occorre scegliere una classe, si prende la colonna con probabilità maggiore e poi si risale all'etichetta nello stesso ordine.

```pycon
>>> from dstz.edl import dirichlet
>>> dirichlet([2, 0]).probability.tolist()
[0.75, 0.25]

```

## Consegnare il risultato di classificazione meteo alle regole di fusione dell'evidenza {#usage-dstz.edl.to_evidence}

[`to_evidence` · Vedi principio e parametri](../../api/edl.md#dstz.edl.to_evidence)

Estrarre una previsione dal batch e riempire in ordine le colonne di output con le due etichette pioggia e assenza di pioggia.
Nell'esempio il valore 0.5 trovato appartiene all'insieme completo formato dalle due etichette, indicando che metà della massa non distingue le due condizioni meteo.
Nel fonderlo con il risultato di un'altra stazione meteo, verificare prima che entrambi usino lo stesso insieme di etichette.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.edl import to_evidence
>>> to_evidence([2, 0], ['rain', 'dry'])[Element({'rain', 'dry'})]
0.5

```

## Unire l'evidenza dello stesso campione in viste diverse {#usage-dstz.edl.fuse_views}

[`fuse_views` · Vedi principio e parametri](../../api/edl.md#dstz.edl.fuse_views)

Disporre le varie viste dello stesso campione come righe, assicurandosi che la stessa colonna corrisponda sempre alla stessa classe.
Due viste danno entrambe 2 unità di evidenza alla prima classe, che dopo la fusione diventa 6; l'altra classe, supportata solo dalla seconda vista, ottiene 1.
Questi due numeri possono superare 1; per riportare probabilità si passa poi il risultato della fusione a dirichlet.

```pycon
>>> from dstz.edl import fuse_views
>>> fuse_views([[2, 0], [2, 1]]).tolist()
[6.0, 1.0]

```

## Verificare la perdita di classificazione con un campione a evidenza zero {#usage-dstz.edl.classification_loss}

[`classification_loss` · Vedi principio e parametri](../../api/edl.md#dstz.edl.classification_loss)

Nel debug dell'addestramento binario, usare prima evidenza zero e l'etichetta one-hot della prima classe, mantenendo il peso di regolarizzazione a zero.
L'errore quadratico predefinito include la varianza della probabilità e dà 0.6667. Con la perdita logaritmica, la probabilità della classe vera è metà e corrisponde a 0.6931.
Per confrontare perdite di epoche diverse bisogna fissare il metodo di calcolo. Prima di provare `kind="digamma"` o un `kl_weight` non nullo con NumPy, installare SciPy dalla radice del repository con `python -m pip install -e '.[edl]'`.

```pycon
>>> from dstz.edl import classification_loss
>>> round(float(classification_loss([0, 0], [1, 0])), 4)
0.6667
>>> round(float(classification_loss([0, 0], [1, 0], kind="log")), 4)
0.6931

```

## Verificare la somma dei termini di perdita nell'addestramento multi-vista {#usage-dstz.edl.multiview_loss}

[`multiview_loss` · Vedi principio e parametri](../../api/edl.md#dstz.edl.multiview_loss)

Nell'esempio la funzione digamma viene calcolata con NumPy; installare prima SciPy dalla radice del repository con `python -m pip install -e '.[edl]'`.
Le più viste dello stesso campione condividono un'unica etichetta one-hot, senza aggiungere la dimensione della vista all'etichetta.
Nell'esempio nessuna delle due viste ha evidenza e ciascuna produce 1 perdita; la fusione ne aggiunge 1, per un totale di 3.
Se l'addestramento richiede la media sul batch, basta calcolare la media per campione sul risultato restituito.

```pycon
>>> from dstz.edl import multiview_loss
>>> round(float(multiview_loss([[0, 0], [0, 0]], [1, 0])), 5)
3.0

```

## Trasformare i punteggi grezzi della testa di regressione in parametri validi {#usage-dstz.edl.nig_parameters}

[`nig_parameters` · Vedi principio e parametri](../../api/edl.md#dstz.edl.nig_parameters)

L'ultimo strato della rete emette quattro numeri reali per ogni bersaglio; inviare insieme queste quattro colonne alla conversione.
Nell'esempio si conserva la media 2 della prima colonna. Le ultime tre colonne ricevono zero e, dopo la conversione, il parametro di forma vale circa 1.6931 e peso di precisione e scala circa 0.6931.
Per il calcolo della varianza prevista e della perdita di addestramento si riutilizzano questi parametri, evitando conversioni ripetute.

```pycon
>>> from dstz.edl import nig_parameters
>>> bool(nig_parameters([0, 0, 0, 0])[2] > 1)
True
>>> [round(float(value), 4) for value in nig_parameters([2, 0, 0, 0])]
[2.0, 0.6931, 1.6931, 0.6931]

```

## Osservare separatamente il rumore di osservazione e l'incertezza della media {#usage-dstz.edl.regression_prediction}

[`regression_prediction` · Vedi principio e parametri](../../api/edl.md#dstz.edl.regression_prediction)

Per confrontare due modelli di regressione, usare target nella stessa unità e le quattro colonne di parametri già convertite, esaminando separatamente le due varianze.
Nell'esempio 1.0 descrive solo la varianza a posteriori della media, mentre il rumore dei dati contribuisce per 2.0.
Per valutare l'intervallo di errore di previsione di una singola osservazione si deve usare la varianza totale prevista pari a 3.0.

```pycon
>>> from dstz.edl import regression_prediction
>>> float(regression_prediction([0, 2, 3, 4]).epistemic)
1.0

```

## Verificare la perdita quando la previsione di regressione coincide con il target {#usage-dstz.edl.regression_loss}

[`regression_loss` · Vedi principio e parametri](../../api/edl.md#dstz.edl.regression_loss)

Nell'esempio la funzione log-gamma viene calcolata con NumPy; installare prima SciPy dalla radice del repository con `python -m pip install -e '.[edl]'`.
Preparare un valore target per ogni gruppo di parametri, facendo coincidere prima il target con la media prevista.
Nell'esempio il residuo è zero e la penalità sull'evidenza si annulla; la distribuzione prevista ha ancora larghezza e la log-verosimiglianza negativa è 0.9808.
Per osservare l'effetto del coefficiente di regolarizzazione, si può porre il target a 1 e confrontare i risultati con coefficiente zero e con il valore predefinito.

```pycon
>>> from dstz.edl import regression_loss
>>> round(float(regression_loss([0, 1, 2, 1], 0)), 4)
0.9808

```

## Implementazione interna

Queste funzioni di supporto sono fornite per leggere il codice sorgente e per il debug.

### Diagnosticare errori di ordine delle colonne e di valore nei parametri di regressione {#usage-dstz.edl._nig_components}

[`_nig_components` · Vedi principio e parametri](../../api/edl.md#dstz.edl._nig_components)

Nell'integrare un modello esterno, prendere prima una riga di parametri già convertiti e controllare se la terza colonna contiene il parametro di forma.
Nell'esempio il terzo termine estratto è 2, che soddisfa il requisito di essere maggiore di 1 per calcolare la varianza.
Se questa colonna contiene ancora punteggi grezzi della rete, convertire prima l'intera riga con nig_parameters.

```pycon
>>> from dstz.edl import _nig_components
>>> float(_nig_components([0, 1, 2, 1])[2])
2.0

```
