# Rivedere le patch generate dai paper

Per il processo di candidatura si veda [Candidarsi per riprodurre l'algoritmo di un paper](../guides/paper.md). Ogni esecuzione gestisce un DOI e il codice candidato viene conservato solo negli artefatti di Actions. Il flusso di lavoro non ha permessi di scrivere nel repository, pubblicare commenti, unire o pubblicare.

Leggendo la fonte originale, confrontare con l'[indice dei rami di ricerca](../guides/tutorial/index.md#branches). Se il paper propone una direzione di ricerca non ancora coperta dal corso, aggiungere l'esercizio come descritto in [Estendere i rami di ricerca dai paper](index.md#research-branches). Anche se la generazione della patch candidata fallisce o esiste già un'implementazione equivalente, questo passaggio si può completare dalla fonte originale.

## Verificare i valori numerici dalla fonte originale

1. In `report.json` verificare `run_id` rispetto all'ID alla fine dell'URL della pagina di esecuzione di Actions. `run_attempt` indica il numero di tentativo di questa esecuzione. Controllare anche `base`, `doi`, `host`, `pdf_sha256` e i numeri di pagina del PDF. I numeri di pagina si contano dalla prima pagina del file. Quando è presente `layout_fractions`, aprire il PDF originale e verificare numeratore e denominatore uno per uno. Se una preprint è stata revisionata, confrontare prima il digest del file e poi controllare se sono cambiate le formule.
2. Leggere le funzioni e i due esempi in `candidate.patch`. Confermare convenzioni come insieme vuoto, insieme completo, conflitto, normalizzazione e base dei logaritmi. Quando un vettore numerico rappresenta il powerset, gli indici sono maschere di bit dei sottoinsiemi e l'indice 0 corrisponde all'insieme vuoto. Ricalcolare i valori attesi con esempi della fonte originale o con una derivazione indipendente. La funzione e gli esempi provengono dallo stesso modello e possono condividere lo stesso errore.
3. In una directory di lavoro isolata verificare l'ambito della patch e confermare che aggiunge solo `dstz/paper_*.py` e `tests/test_paper_*.py`. Non eseguire la patch sul proprio computer fino al completamento della revisione.
4. Confrontare con l'API esistente. Se esiste un'implementazione equivalente, preferire l'aggiunta di un esempio indipendente. Quando serve una nuova funzione, scegliere il modulo di appartenenza secondo [Architettura ed estensione](architecture.md), far passare i calcoli in blocco per `dstz.math.backend` e aggiungere test su confini, eccezioni e coerenza tra backend. Scrivere gli esempi d'uso nella documentazione d'uso, generare le pagine API come descritto in [Mantenere la documentazione e pubblicare](documentation.md) e verificare la navigazione.

Il passaggio 3 si può svolgere con questi due comandi per vedere l'ambito delle modifiche e controllare se la patch si applica. Nessuno dei due comandi scrive nell'albero di lavoro.

```bash
git apply --stat candidate.patch
git apply --check candidate.patch
```

## Fasi del flusso di lavoro

| Fase | Elaborazione e limiti | Come individuare problemi |
| --- | --- | --- |
| Richiesta | `scripts/paper_request.py` legge DOI e destinazione dal file dell'evento. Per il modulo fa fede il campo DOI. Le modifiche estranee vengono saltate | Confrontare con l'etichetta del modulo e controllare se ci sono più DOI distinti |
| `download` | `scripts/paper_source.py` riconosce i DOI arXiv, per gli altri DOI interroga [OpenAlex](https://developers.openalex.org/) per le posizioni aperte. Accede solo a siti HTTPS consentiti, controlla a ogni salto l'indirizzo pubblico, limite PDF 32 MiB | Verificare versione aperta, limiti del servizio e domini. Non aggiungere URL arbitrari al downloader |
| `extract` | `pdftotext` estrae le prime 100 pagine. `scripts/paper_text.py` seleziona al massimo 9500 caratteri in base a indizi come destinazione, metodo ed esempi. Se un singolo numero di equazione individua un punto univoco, usa solo un estratto della pagina corrispondente e scrive numero di pagina e numero di equazione nei vincoli di generazione | Controllare `pages` e `equation`. Se il numero di pagina è ambiguo, verificare con un estratto su più pagine. Se non si riconosce il numero indicato, si può usare il nome del metodo dalla fonte originale |
| `model` | Usa [llama.cpp b6500](https://github.com/ggml-org/llama.cpp/releases/tag/b6500) e [Qwen3 4B Instruct 2507](https://ollama.com/library/qwen3) con inferenza su CPU. Il flusso verifica gli SHA-256 del programma e del GGUF | Controllare download, checksum, codici di uscita e timeout. Aggiornando le dipendenze, verificare di nuovo fonti e digest |
| `validate` | `scripts/paper_draft.py` verifica numeri di pagina, numeri di equazione o frasi della fonte originale, limita la sintassi del corpo della funzione e costruisce due asserzioni con costanti numeriche. Supporta scalari e liste numeriche unidimensionali; i test escludono i booleani. I due valori attesi devono distinguersi entro la tolleranza del test | `validation_errors` registra il campo specifico o la posizione del troncamento. Quando il modello non trova chiaramente una base, il controllo si ferma |
| `pytest`, `failed`, `review` | `scripts/paper_workflow.py` esegue i due test in una copia temporanea. Esecuzione non terminata, non superata e in attesa di revisione umana corrispondono rispettivamente a questi tre stati | Quando un test fallisce, vedere `pytest.txt`. Non sostituire i valori attesi calcolati a mano con l'output della funzione |

Quando si converte un PDF in testo, le linee di frazione possono sparire. `fraction_hints` richiede che il numero dell'equazione compaia una sola volta nell'estratto della pagina, spazio bianco a destra del segno di uguale e numeratore e denominatore allineati nella stessa colonna. Due frazioni semplici possono comparire affiancate. Se una riga contiene altre operazioni o testo, il flusso conserva solo la fonte originale per evitare di troncare `K / S + 1` in `K / S`. Se l'estratto termina a metà della riga del denominatore, i puntini finali indicano che la riga è incompleta e il flusso omette il suggerimento di frazione. Modello e revisore vedono gli stessi suggerimenti di frazione.

`attempt` indica il numero di generazioni del modello all'interno dell'esecuzione corrente, con al massimo 660 secondi di inferenza per tentativo. Se il primo output viene troncato, il flusso scarta il contenuto incompleto e chiede al modello di accorciare la risposta. Se la prima bozza ha un errore di formato, il modello la corregge in base al campo segnalato. I due casi condividono al massimo un nuovo tentativo, e l'output dei test non viene rimandato al modello.

Controllando un esempio, leggere prima `inputs` nell'ordine dei parametri. Se la funzione accetta solo una `list[float]`, sia `[2, 0]` sia `[[2, 0]]` indicano il passaggio di un unico vettore. Due parametri scalari si passano come `[2, 0]`. Se l'escape ripetuto dei caratteri di newline rende il corpo della funzione non analizzabile, prima si ripristinano i newline e poi si eseguono gli stessi controlli di sintassi e parametri. La diagnostica distingue errori di sintassi, variabili non definite, riscrittura dei parametri e valori di ritorno mancanti.

Conversione del PDF, inferenza e test usano ciascuno un contenitore senza rete, non privilegiato e in sola lettura. Si monta solo la directory di input della fase e si limitano memoria, numero di processi e tempo di esecuzione. Il contenitore dei test riceve solo il sorgente del pacchetto e i file candidati. PDF temporanei, estratti, modelli e credenziali del repository non entrano nel pacchetto di revisione.

## Verifica e riesecuzione

I test offline coprono eventi, fonti aperte, estratti, patch e parametri dei contenitori, usando fixture scritte a mano per simulare processi esterni. L'inferenza reale richiede l'esecuzione del flusso sul ramo predefinito di GitHub. I manutentori possono attivarla manualmente senza aprire una Issue pubblica.

```bash
python -m pytest tests/test_paper*.py
gh workflow run paper.yml --ref main -f doi=10.48550/arXiv.1806.01768 \
  -f focus="Equation (1) uncertainty mass u. One list[float] evidence vector as input, return just u. Compare a nonzero example [2,0] and the zero-evidence boundary [0,0]."
gh run list --workflow paper.yml --event workflow_dispatch --limit 3
```

Aprire l'esecuzione corrispondente e verificare stato e artefatti. Gli artefatti delle esecuzioni manuali usano il numero di esecuzione al posto del numero di issue. Quando si riesegue lo stesso compito, distinguere gli artefatti per numero di esecuzione.
