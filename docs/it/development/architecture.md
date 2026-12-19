# Architettura ed estensione

## Quali moduli attraversa un corpo di evidenza

Prendiamo due previsioni meteorologiche. `Element({"雨"})` determina il significato di un evento, mentre `Evidence` ne registra la massa ricevuta. `ds_rule` interseca gli elementi focali, accumula i prodotti delle masse e normalizza con la somma delle masse non vuote. Se al posto degli insiemi si usano permutazioni, l'intersezione di permutazioni decide da quale lato si conserva l'ordine. I passi che combinano le masse restano comunque riutilizzabili.

| Responsabilità | Modulo | Convenzione da mantenere durante l'estensione |
| --- | --- | --- |
| Eventi e distribuzioni | [atom](../api/core/atom.md), [distribution](../api/core/distribution.md) | Il valore della chiave determina l'uguaglianza. Non modificare una chiave dopo averla inserita in un dizionario. I pesi sono numeri in virgola mobile e ciascun algoritmo verifica a modo proprio i requisiti di normalizzazione |
| Strutture degli elementi focali | [combination](../api/element/combination.md), [permutation](../api/element/permutation.md), [graph](../api/element/graph.md) | Insiemi, permutazioni e grafi hanno valori vuoti e operazioni di intersezione diversi. Gli atomi a tupla di una cornice prodotto stanno dentro un insieme |
| Operazioni sulle evidenze | [evpiece](../api/evpiece/index.md) | Le operazioni unarie e binarie riutilizzano `combine_focals`. È la regola a decidere se il conflitto viene conservato, normalizzato o ridistribuito |
| Rappresentazione numerica | [transforms](../api/math/matrix/transforms.md), [backend](../api/math/backend.md) | L'ultimo asse dell'array codifica i sottoinsiemi nello stesso ordine degli atomi, mentre le dimensioni iniziali servono per i lotti. Le differenze tra le librerie numeriche sono concentrate nel backend |
| Apprendimento | [EDL](../api/edl.md), [ENN](../api/enn.md), [ECM](../api/clustering.md) | Distinguere tre tipi di output: evidenza categoriale, massa su una singola classe più l'insieme completo, massa sull'intero insieme delle parti |
| Salvataggio e grafica | [serialization](../api/serialization.md), [visualization](../api/visualization.md) | JSON registra il tipo e i pesi degli elementi focali. La grafica carica Matplotlib su richiesta |

## Come aggiungere un backend numerico

Gli algoritmi sugli array ottengono namespace degli array, conversione in doppia precisione e funzioni speciali tramite `dstz.math.backend`. Il backend corrente è memorizzato in un `ContextVar`, e `use_backend` ripristina la scelta precedente all'uscita. Anche se dentro il blocco di codice viene sollevata un'eccezione, l'impostazione esterna resta valida.

```pycon
>>> from dstz import get_backend, use_backend
>>> from dstz.math.matrix.transforms import combine_vectors
>>> with use_backend("numpy"):
...     result = combine_vectors([0.0, 0.6, 0.0, 0.4], [0.0, 0.0, 0.3, 0.7])
...     print([round(value, 2) for value in result.tolist()])
[0.18, 0.42, 0.12, 0.28]
>>> get_backend()
'numpy'

```

Per aggiungere un backend, registra il nome in `dstz/math/backend.py` e gestisci nello stesso modulo le differenze di dispositivo, precisione, broadcasting e funzioni speciali. Gli algoritmi di livello superiore che usano gli operatori comuni non richiedono modifiche. `tests/test_backend.py` controlla dove vengono importate le librerie numeriche nel pacchetto, il ripristino del contesto e la coerenza tra risultati sparsi e risultati in array. Un nuovo backend deve aggiungere anche i corrispondenti test di gradiente e di lotto.

Un `Evidence` sparso memorizza float di Python. `mass_vector` lo codifica in un array, mentre `from_mass_vector` e `edl.to_evidence` riconvertono un singolo risultato in oggetto. La perdita di addestramento dovrebbe usare direttamente i tensori: dopo la riconversione in oggetto non è più possibile propagare all'indietro lungo quel percorso.

## Come l'eliminazione locale conserva il conflitto

[L'inferenza su rete](../api/evpiece/network.md) rappresenta un elemento focale multivariato come un insieme di assegnazioni ammesse. Per eliminare una variabile, si uniscono prima i fattori che contengono quella variabile, si richiede l'uguaglianza di tutte le colonne con lo stesso nome, poi si elimina la colonna e si fondono gli elementi focali con la stessa proiezione. Le variabili vengono elaborate nell'ordine di prima apparizione e i valori restituiti sono ordinati secondo la query.

Una componente indipendente a cui restano zero colonne ha ancora due esiti. `{()}` indica che esiste un'assegnazione compatibile, mentre l'insieme vuoto indica che non ne esiste alcuna. Scartare la componente sottostimerebbe il conflitto. Quando si richiedono le masse grezze, il join usa i prodotti delle masse. Quando si richiede la normalizzazione, l'insieme vuoto non può tornare non vuoto e si può scartare in anticipo. I percorsi non vuoti si accumulano nel dominio logaritmico e alla fine si sottrae il massimo logaritmo della massa prima di esponenziare, evitando di classificare come zero masse compatibili estremamente piccole.
