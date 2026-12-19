# Ambiente di sviluppo e flusso di lavoro

Esegui i comandi seguenti dalla radice del repository. I test di base richiedono solo NumPy e pytest. Per i test combinati dei tre backend, della grafica, della documentazione e delle librerie di riferimento indipendenti si consiglia Python 3.12.

```bash
python -m pip install -e . pytest
python -m pytest
```

## Verifica completa

```bash
python -m pip install -e '.[edl,plot,torch,jax]' pytest -r docs/requirements.txt
python -m pip install pybelief==0.1.0 \
  'py-dempster-shafer @ git+https://github.com/reineking/pyds.git@30d669c5826366031ae820623e18f0546a3fa3d6'
export MPLBACKEND=Agg JAX_PLATFORMS=cpu
python -m pytest -rs
python -m pytest --doctest-modules dstz mkgenerate/generate_docs.py
python -m pytest --doctest-glob='*.md' docs/guides docs/development
python mkgenerate/generate_docs.py dstz --check
python -m mkdocs build --strict
```

`-rs` elenca i test saltati e il motivo. Con il solo pacchetto di base installato, i test dei backend opzionali e delle librerie di riferimento vengono saltati. Prima di inviare modifiche che toccano questi moduli, esegui di nuovo i test in un ambiente in cui siano installate le dipendenze corrispondenti.

## Estendere i rami di ricerca dai paper {#research-branches}

Quando leggi testi raccolti dalla biblioteca dei paper, gestisci richieste di riproduzione o consulti altri paper, scrivi prima in una frase la domanda a cui il paper risponde, poi confrontala con i [rami di ricerca di Teoria dell'evidenza pratica](../guides/tutorial/index.md#branches). Un solo testo originale può introdurre un nuovo ramo. L'antologia classica, la raccolta di metodi e le API esistenti sono solo punti di accesso per cercare contenuti correlati.

Ogni volta che incontri una formula, un algoritmo o una proposizione localizzabili, registrali secondo il [metodo di annotazione dalla fonte](documentation.md#paper-methods) e controlla fino a che punto l'implementazione e il tutorial attuali riescano a coprirli.

Per esempio, il corso attuale discute quali elementi contiene un insieme. Se un paper chiede inoltre «in che modo l'ordine degli stessi elementi influisce sul supporto», la rappresentazione a insieme originale perde l'informazione necessaria a rispondere. Occorre allora introdurre l'[insieme a permutazione casuale](../guides/tutorial/ranking.md). Sotto la stessa rappresentazione, cambiare la regola di fusione degli ordinamenti permette di aggiungere direttamente in quella sezione un esperimento di confronto.

Dopo aver confermato un nuovo ramo, completa nello stesso aggiornamento le attività seguenti.

1. Aggiungi una sottosezione nell'unità adatta, oppure crea una nuova unità per una direzione che richiede una trattazione autonoma. Scrivi la nuova domanda, le ipotesi chiave e la citazione della fonte, e fornisci un [esercizio di confronto](../guides/tutorial/papers.md#extend) ricalcolabile. Un lavoro puramente teorico può essere esposto con definizioni, proposizioni o controesempi; se le interfacce esistenti non bastano, dimostralo prima con calcoli a mano o Python di base.
2. Aggiungi la direzione alla tabella dei rami di ricerca in `docs/guides/tutorial/index.md`, con un collegamento diretto all'esercizio. In `papers.md` elenca i paper rappresentativi e gli esercizi corrispondenti. Quando aggiungi un'unità, aggiorna anche l'ordine di studio autonomo e `tutorial_navigation` in `mkgenerate/mkinfo.json`.
3. Sincronizza la navigazione secondo il [processo di manutenzione della documentazione](documentation.md), esegui gli esempi del tutorial e una build rigorosa, e verifica che il lettore riesca a trovare l'esercizio sia dalla tabella dei rami sia dalle voci dei paper.

## Aggiungere un algoritmo

Quando ricevi un DOI da un Issue, controlla prima il testo originale, la patch candidata e i risultati dei test isolati secondo il [processo di riproduzione dei paper](paper.md).

1. Scrivi prima un esempio minimo calcolabile a mano che chiarisca la cornice di discernimento, il significato dell'insieme vuoto e se le masse sono normalizzate. Aggiungi test per conflitto, casi limite e input non validi.
2. Scegli il modulo secondo [Architettura ed estensione](architecture.md). Riutilizza le operazioni sugli elementi focali e i backend numerici, e preserva le modalità di chiamata esistenti.
3. Nella documentazione delle funzioni indica input, valori restituiti, eccezioni, esempi e fonte delle formule. Nel confronto con altre librerie, registra versione, convenzioni diverse e [ambito effettivamente verificato](validation.md).
4. Nella documentazione d'uso dimostra un'attività completa. Sincronizza i nuovi moduli o le modifiche alla navigazione secondo il [processo di manutenzione della documentazione](documentation.md), controlla le differenze generate e poi esegui la verifica completa.

La configurazione di integrazione continua si trova in `.github/workflows/ci.yml`. I test di base coprono Python 3.9, 3.11 e 3.13. Python 3.9 usa Ubuntu 24.04 perché `actions/setup-python` non ha un pacchetto di installazione x64 corrispondente su Ubuntu 26.04. Le attività numeriche usano Python 3.12, quelle della documentazione 3.13. La creazione del pacchetto di distribuzione e la pubblicazione su PyPI usano flussi di lavoro distinti.
