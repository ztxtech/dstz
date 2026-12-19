# Richiedere la riproduzione di un algoritmo da un articolo

Apri il [modulo di richiesta di riproduzione di un articolo](https://github.com/ztxtech/dstz/issues/new?template=paper.yml) e compila titolo e un DOI. Più specifico è l'algoritmo che vuoi riprodurre, più facile è trovare la formula corrispondente. Per esempio, per calcolare l'incertezza dal vettore di evidenza di un classificatore, si può compilare così.

| Campo | Esempio |
| --- | --- |
| Titolo dell'articolo | Evidential Deep Learning to Quantify Classification Uncertainty |
| DOI | `10.48550/arXiv.1806.01768` |
| Formula o algoritmo obiettivo | `Equation (1) uncertainty mass u. One list[float] evidence vector as input, return just u. Compare a nonzero example [2,0] and the zero-evidence boundary [0,0].` |

La [formula (1)](https://arxiv.org/pdf/1806.01768#page=3) di questo articolo divide il numero di classi per la forza totale. Con input `[2, 0]`, le forze delle due classi sono 3 e 1 e l'incertezza è `2 / 4 = 0.5`. Con input `[0, 0]`, l'incertezza è 1. Questo esempio si può verificare direttamente con l'[interfaccia EDL](../api/edl.md) esistente.

Il campo obiettivo può contenere solo il numero di formula e il nome del metodo. Per verificare un certo confine conviene indicare chiaramente parametri e valore restituito. Il `list[float]` dell'esempio indica che la funzione riceve un vettore di evidenza con una componente per classe. Nella ricerca delle formule si saltano i numeri di esempio tra parentesi quadre.

```pycon
>>> from dstz import edl
>>> edl.dirichlet([2, 0]).uncertainty.item()
0.5
>>> edl.dirichlet([0, 0]).uncertainty.item()
1.0

```

Entrambi gli esempi sono classificazioni binarie. Passando alla classificazione ternaria `[1, 1, 1]`, la forza totale è `2 + 2 + 2 = 6`, quindi `u = 3 / 6 = 0.5`. Se il codice fissa il numero di classi a 2, calcola `2 / (3 + 2) = 0.4`.

```pycon
>>> edl.dirichlet([1, 1, 1]).uncertainty.item()
0.5

```

## Visualizzare i risultati

1. Dopo l'invio, trova l'`Issue #numero` corrispondente nell'[elenco delle riproduzioni di articoli in Actions](https://github.com/ztxtech/dstz/actions/workflows/paper.yml) e apri il riepilogo dell'esecuzione.
2. Dopo aver effettuato l'accesso a GitHub, scarica `paper-numero-tentativo` in **Artifacts**. L'archivio viene conservato per 14 giorni. `report.json` registra DOI, sito di origine, impronta dei file e avanzamento. Dopo una generazione riuscita ci sono anche `candidate.patch` e `pytest.txt`, che contengono rispettivamente la patch di funzione e test e l'output misurato.
3. Confronta formula, ordine degli input ed esempio con l'articolo. Per esempio, nell'esempio sopra il numeratore è il numero di classi `K`. Se sia la funzione generata sia l'esempio omettono `K`, entrambi i test possono comunque passare. Sostituendo l'evidenza zero si scopre il problema: nella classificazione binaria `1 / S` dà solo `0.5`, mentre la formula originale `K / S` dovrebbe dare `1`. I manutentori controllano le interfacce esistenti e le condizioni di applicabilità e decidono se integrare.

## Quando non si ottiene una patch

- **Testo completo mancante**. Il sistema cerca un PDF pubblico tramite DOI. Si può cambiare il DOI con quello di un preprint pubblico. Non serve caricare il testo completo né fornire un account; il flusso non apre allegati o link di download presenti nell'issue.
- **Formula non trovata**. Scansioni, formule in immagine e impaginazione a due colonne possono influire sul riconoscimento. Conviene scrivere il nome dell'algoritmo e il numero di formula dal testo originale; il campo obiettivo legge al massimo 160 caratteri. Concentrarsi ogni volta su una funzione verificabile con uno scalare o con una lista numerica monodimensionale.
- **Esempio fallito**. Apri `pytest.txt` per vedere valore atteso e valore effettivo e aggiungi il calcolo a mano nell'issue. I manutentori possono consultare il [flusso di revisione](../development/paper.md) per la diagnosi.

Anche la sola presenza di un DOI o di un link `doi.org` nel titolo o nel corpo di un'issue normale può avviare il flusso. Modificare il DOI o l'obiettivo nel modulo fa ripartire l'esecuzione. Modificare solo altro testo o pubblicare un commento non la fa ripartire.
