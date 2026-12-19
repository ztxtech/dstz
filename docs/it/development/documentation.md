# Mantenere la documentazione e pubblicare

## Dove inserire le modifiche

| Contenuto | Posizione di modifica | Sincronizzazione |
| --- | --- | --- |
| Tutorial | `docs/guides/tutorial/` | Organizzare i capitoli in `tutorial_navigation` come corso, con la voce del corso per prima |
| Documentazione d'uso | Guide operative in `docs/guides/` | Partire da un problema concreto e fornire passi completi. Aggiungere le nuove pagine a `guide_navigation` |
| Guide alle funzioni | `Usage:` e `Examples:` in `dstz/` | Generazione automatica di `docs/guides/functions/`. I titoli dei moduli in cinese si configurano in `usage_titles` |
| API | Docstring di moduli e funzioni in `dstz/` | Stile Google, con tipi, opzioni, valori restituiti, eccezioni ed `Examples` coerenti con le firme. `docs/api/` è gestito dal generatore |
| Documentazione di sviluppo | `docs/development/` | Registrare confini dei moduli, fonti degli algoritmi, metodi di verifica e flussi di lavoro ingegneristici. Aggiungere le nuove pagine a `development_navigation` |

`docs/index.md` serve solo da guida. Il repository e il pacchetto di distribuzione usano `README.md`. I file sorgente di tema, navigazione e dipendenze della documentazione sono in `mkgenerate/mkinfo.json`; i risultati generati sono `mkdocs.yml`, `docs/requirements.txt`, le guide alle funzioni e le pagine API.

## Documentazione delle funzioni

Ogni classe, funzione e metodo ha una voce d'uso, comprese funzioni private e locali. Gli alias riesportati dello stesso oggetto condividono la voce nella definizione. Si possono confrontare [uso](../guides/functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.conjunctive_rule) e [API](../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule) della stessa funzione.

Inserire `Usage:` dopo lo scopo e il principio in una docstring in stile Google e prima della tabella dei parametri. La prima riga è un titolo del compito leggibile da solo; dopo una riga vuota, spiegare quando usare la funzione, come preparare gli input e come leggere l'output effettivo dell'esempio. Il codice di esempio va scritto solo in `Examples:`; le due sezioni lo condividono.

```text
Usage:
    保留两台设备的分歧

    先查看合取结果中的空集质量。示例中第一台只支持 A，第二台有 0.75 的质量
    只支持 B，所以空集上的 0.75 就是两者发生冲突的份额。
```

La pagina d'uso estrae la descrizione del compito da `Usage:` e aggiunge la trascrizione interattiva di `Examples:`. La pagina API usa i template in `docs/templates/` per trasformare `Usage:` in un collegamento a quella voce. Entrambe individuano le voci tramite modulo di definizione e nome dell'oggetto, quindi cambiare il titolo in cinese non cambia il collegamento.

1. La prima frase espone lo scopo. L'algoritmo definisce prima i simboli e poi fornisce la formula coerente con l'implementazione. Le docstring con LaTeX iniziano con `r"""`. Per le formule inline usare `$...$`; per le formule a blocco usare `$$` su righe separate, con righe vuote prima e dopo e allineamento al bordo sinistro del testo. Un rientro aggiuntivo di quattro spazi trasforma il testo in un blocco di codice.
2. `Args:` spiega per ogni parametro significato, intervallo ammesso, comportamento predefinito e tutte le opzioni finite. Il tipo può essere scritto nella firma o tra parentesi dopo il nome del parametro. Se l'unico parametro è `self` o non ci sono parametri, scrivere nel corpo `**Args:** 无需传参。` e descrivere l'oggetto o il contesto usato.
3. `Returns:` indica il tipo restituito e il significato di ogni voce; anche per le operazioni in loco specificare che restituisce `None`. Descrivere secondo il caso forma, ordine degli assi, massa dell'insieme vuoto, normalizzazione, unità, dispositivi ed effetti collaterali. Il generatore aggiunge `Yields:`, mentre le eccezioni vanno in `Raises:`.
4. `References:` riporta paper individuabili, numeri di equazione, collegamenti alla documentazione o posizioni nel codice con versione. Spiegare le modifiche del pacchetto al metodo originale. Per le funzioni di utilità generali descrivere le interfacce e le convenzioni del pacchetto da cui dipendono.
5. `Examples:` usa `>>>` per mostrare import completi, input concreti, chiamate e output verificabili. I risultati in virgola mobile possono essere arrotondati in modo appropriato. Le funzioni locali si dimostrano attraverso il punto di ingresso esterno; il generatore ne aggiunge la descrizione in fondo alla pagina del modulo.

Il sito usa Arithmatex per analizzare il markup matematico; MathJax viene caricato da `unpkg.com` e dispone le formule in SVG. In visione offline senza cache degli script, la pagina conserva il TeX sorgente. `tests/test_documentation.py` verifica parametri rispetto alle firme, valori restituiti, riferimenti, esempi e pagine esportate. I risultati calcolati negli esempi sono verificati a parte con doctest.

## Documentazione multilingue

Il sito offre cinese semplificato, inglese, francese, spagnolo, tedesco, portoghese, russo, italiano, giapponese e coreano. Il cinese semplificato è la lingua predefinita e le pagine sorgente si trovano direttamente in `docs/`; le altre lingue mantengono lo stesso percorso relativo in `docs/<locale>/`. Nomi delle lingue, informazioni del sito e testi dell'interfaccia sono definiti insieme in `localization` dentro `mkgenerate/mkinfo.json`.

Le traduzioni dei testi redatti a mano in ogni lingua vengono mantenute insieme al sorgente. Traducendo titoli, descrizioni e testo delle tabelle, conservare blocchi di codice, formule, destinazioni dei link, percorsi delle immagini, ancore esplicite, direttive dei template e identificatori bibliografici. Le traduzioni delle docstring Python sono archiviate per modulo in `docs/i18n/<locale>/docstrings/<module>.json`, con chiavi corrispondenti al percorso completo dell'oggetto: modulo, classe, metodo o funzione. I nomi delle sezioni in stile Google restano in inglese; `Examples` deve coincidere alla lettera con il sorgente perché i test eseguono gli esempi contenuti.

Per le lingue non predefinite il ripiego sull'intera pagina è disattivato. Se manca una pagina, un catalogo di moduli, la traduzione di un oggetto o una risorsa dell'interfaccia, la build rigorosa e i test falliscono direttamente, senza pubblicare pagine tradotte che contengono ancora cinese. La build aggiunge alias di convalida per immagini e media condivisi in ogni lingua, così le traduzioni possono conservare i percorsi relativi originali pur superando il controllo rigoroso dei link. Al termine della build l'indice di ricerca di Material viene suddiviso per lingua: la lingua predefinita usa `search/search_index.json`, le altre usano `<locale>/search/search_index.json`, e sia le richieste XHR sia fetch interrogano solo l'indice della lingua corrente. Ogni lingua genera anche la propria pagina 404; la 404 radice conserva il contenuto in cinese e reindirizza alla pagina corrispondente in base al prefisso linguistico dell'URL non valido.

Il generatore scrive le pagine API e le guide alle funzioni in `docs/<locale>/api/` e `docs/<locale>/guides/functions/` per ciascuna lingua; non modificarle a mano. Dopo aver aggiunto o rimosso oggetti con docstring, aggiornare i cataloghi di ogni lingua e le pagine dei moduli corrispondenti, poi eseguire:

```bash
python mkgenerate/generate_docs.py dstz --sync
python mkgenerate/generate_docs.py dstz --check
python -m pytest tests/test_documentation.py
python -m mkdocs build --strict
```

La parete dei paper, la biblioteca dei paper e il grafo della conoscenza vengono generati in cinese semplificato nella radice del sito e con pagine corrispondenti nella directory di ogni lingua. I testi dell'interfaccia e le traduzioni visualizzate di paper, etichette, relazioni e didascalie si trovano in `data/i18n/gallery/<locale>/`; identificatori stabili, alias di corrispondenza, formule, codice e termini di ricerca restano nei file sorgente in cinese. Ogni pagina di lingua ha un collegamento canonico, collegamenti incrociati tra lingue e una voce per la documentazione in quella lingua; cambiando lingua si conservano i parametri della query e la posizione corrente nel sito. Anche i dettagli aperti di metodi e paper vengono registrati nella query, così dopo il cambio di lingua si riapre lo stesso contenuto. Aggiungendo nuovi testi visualizzati, completare le traduzioni in tutte le lingue ed eseguire `python -m pytest tests/test_gallery.py`.

## Sincronizzazione e controlli

Eseguire dalla radice del repository. Dopo aver modificato un modulo, `Usage:`, `Examples:` o la descrizione di una funzione locale, sincronizzare e controllare entrambe le sezioni.

```bash
python -m pip install -e . pytest -r docs/requirements.txt
python mkgenerate/generate_docs.py dstz --sync
python mkgenerate/generate_docs.py dstz --check
python -m pytest tests/test_documentation.py
python -m mkdocs build --strict
```

`--sync` conserva le pagine scritte a mano. Se a un oggetto manca la guida all'uso o l'output atteso, o se una pagina generata perde il modulo corrispondente, il generatore segnala la posizione e interrompe la scrittura. `--check` esegue un controllo in sola lettura dei file generati e verifica che ogni lingua abbia le stesse pagine scritte a mano, con gli stessi percorsi e lo stesso numero della lingua predefinita; una pagina mancante o in eccesso causa un errore. La build rigorosa controlla anche pagine Markdown mancanti dalla navigazione, collegamenti tra pagine e oggetti Python non risolti.

Quando si modifica il comportamento di una funzione, aggiornare anche i tutorial e gli esempi che la usano. Eseguire gli esempi API e Markdown come descritto in [Verifica completa](index.md), per evitare che la documentazione si costruisca ma gli esempi non funzionino.

## Esportazione stand-alone

`-o` esporta in una directory indipendente configurazione, pagina iniziale, tutorial, documentazione d'uso, API, documentazione di sviluppo e illustrazioni. La build usa il pacchetto installato corrente. Il comando seguente genera un'anteprima in una directory temporanea senza modificare `site/` nel repository.

```bash
preview=$(mktemp -d)
python mkgenerate/generate_docs.py dstz -o "$preview"
python -m mkdocs build --strict -f "$preview/mkdocs.yml"
```

Quando `--config` specifica un'altra configurazione che riusa i tutorial o la documentazione d'uso di questo repository, il generatore completa le voci mancanti `usage_titles`, `markdown_extensions`, `extra_css` e `extra_javascript` da `mkgenerate/mkinfo.json`. Se una configurazione più vecchia elenca ancora *Imparare la teoria dell'evidenza* in `guide_navigation`, si può spostare l'intera voce del corso in `tutorial_navigation`, mantenendo gli indirizzi delle pagine originali.

Su desktop il lungo indice si scorre nella barra laterale sinistra. `docs/stylesheets/sidebar.css` sottrae dall'altezza del viewport la barra superiore di `2.4rem` e i margini di `1.2rem` in alto e in basso della barra laterale. Dopo l'aggiornamento del tema, usare [Combinare insiemi, permutazioni e grafi](../guides/functions/evpiece/dual.md) per verificare che il fondo della pagina possa scorrere fino all'ultima voce dell'indice, confermando anche che il menu a cassetto si apra ancora su mobile.

## Manutenere il sito del progetto

La [raccolta di metodi](https://ztxtech.github.io/dstz/it/) e la documentazione API vengono costruite dallo stesso commit. In `example/gallery.yml`, per ogni metodo, registrare riferimento bibliografico, interfaccia, definizioni di variabili, formule LaTeX e derivazioni. Esempi e test importano ciascuno le funzioni necessarie e dipendono solo dal pacchetto base. I test usano `assert` per verificare un esempio indipendente; due blocchi di codice stampano separatamente i risultati attesi. In fase di build l'implementazione viene estratta dallo stesso commit e le formule vengono convertite in MathML.

In `assets/gallery/figures/index.yml` registrare numeri di figura, versioni, pagine, fonti e interpretazioni verificati. Se l'immagine originale può essere mostrata, compilare `image`; se si dispone solo di didascalia o numero di pagina, conservare la voce al testo originale. Le schede dei metodi prive di fonte per la figura mostrano una formula.

La prima facciata (parete dei paper) raccoglie i primi 200 riferimenti per numero di citazioni del corpus corrente, i paper effettivamente citati dalla documentazione MkDocs, da `data/paper_methods.yml` e da `example/gallery.yml`, e i paper delle regole; l'unione di queste tre categorie viene ordinata per numero di citazioni. Schede e filtri indicano solo il livello di citazioni: Top 10, Top 20, Top 50, Top 200; i livelli si includono a vicenda, quindi un paper Top 10 appartiene anche a Top 20, Top 50 e Top 200. La parte visiva della scheda usa nell'ordine l'immagine originale della raccolta di metodi, una figura del paper, una formula del paper; se mancano tutte e tre, in build viene generata una copertina SVG riproducibile; se l'immagine originale non si carica, la scheda ripiega nel browser sulla formula, e in assenza di formula sulla copertina. Le formule dei paper sono in `data/paper_visuals.yml`, con chiave `citation` del record principale (DOI o identificatore arXiv), e per ogni record si indicano `formula` (LaTeX completo), l'opzionale `preview_formula` (formula compatta per la scheda), la posizione nell'originale `note` e la fonte di verifica `source`; se esiste un'immagine originale ridistribuibile, si aggiungono anche `image`, `label`, `caption`, `source_url`, `credit`. La build verifica chiavi, conversione LaTeX–MathML, link HTTPS e percorsi delle immagini locali.

### Manutenere le etichette di ricerca e le connessioni tra paper

Il [grafo dei paper](https://ztxtech.github.io/dstz/it/#map) mostra per impostazione predefinita l'intero grafo della conoscenza: compaiono insieme tutte le etichette di ricerca (attualmente 27) e i nodi dei paper della prima facciata, mentre i paper non ancora assegnati a una direzione sono raggruppati in «Paper non classificati». Le etichette sono collegate tra loro da relazioni di predecessore, successore e somiglianza, e i nodi dei paper si collegano alla loro direzione. La pagina non richiede di scegliere prima un paper o una direzione: permette di trascinare, zoomare, cercare, filtrare per fonte del paper, cambiare tipo di collegamento e layout; selezionando un'etichetta si vedono i paper classici, i più recenti nella libreria e gli altri paper della stessa direzione, selezionando un paper si vedono l'anteprima visiva, le direzioni di ricerca, i paper correlati e i collegamenti ai dettagli del metodo o del paper. La vista cronologica delle etichette permette di consultare tutte le direzioni per anno. I dati delle etichette del grafo provengono da `data/labels.yml`, i nodi dei paper dalla parete dei paper e le descrizioni delle citazioni da `data/relations.yml`; l'implementazione è in `assets/gallery/graph.js` e in build i dati vengono incorporati con `#graph-index`.

Modificare `data/labels.yml` per aggiornare il grafo. L'identificatore inglese di ogni voce serve per i collegamenti, mentre `name` è il nome visualizzato.

| Campo | Manutenzione |
| --- | --- |
| `classic` | Scegliere un paper rappresentativo che illustri il metodo centrale della direzione. Inserire l'identificatore del metodo o un DOI in `data/papers.jsonl`. Il grafo preferisce l'anno di pubblicazione indicato nella pagina del metodo e altrimenti usa l'anno del riferimento. |
| `methods` | Identificatori di metodi che appartengono chiaramente a questa direzione. Un metodo può appartenere a più direzioni; indicare qui anche i metodi usati come paper classici. |
| `include` | Facoltativo. Per i paper difficili da classificare in modo accurato dal solo titolo, inserire dopo verifica una lista di DOI dalla libreria di partenza. |
| `aliases` | Nomi e abbreviazioni in cinese e inglese della stessa tecnica, per esempio `EDL` e `evidential deep learning`. Gli alias completi servono per ricerca ed etichettatura. |
| `terms` | Frasi per confrontare i titoli. In build si ignorano maiuscole/minuscole, accenti e trattini; il confronto si limita alle frasi separate da virgole o punti e virgola. Basta che corrisponda una frase per aggiungere il paper. Anche i nuovi riferimenti giornalieri seguono la stessa regola. |
| `previous` | Etichette immediatamente precedenti, che rappresentano il lavoro precedente da conoscere per studiare questa direzione. L'anno del paper classico precedente deve essere più vecchio; i successivi vengono completati a ritroso dallo script di build. |
| `similar` | Direzioni correlate. Basta inserire un lato; in build vengono generati collegamenti bidirezionali. |

I paper più recenti della libreria si scelgono in ordine decrescente di `published`, con la precisione della data fornita dalla fonte. Un preprint può precedere la data di pubblicazione formale. Per i paper della stessa etichetta si mostrano prima i riferimenti che condividono più etichette con l'articolo selezionato, poi ordinati per data. Dopo aver aggiunto una direzione, controllare i risultati di corrispondenza, in particolare le frasi condivise tra più campi.

Le citazioni reali e i confronti tra metodi sono salvati in `data/relations.yml`. La citazione va dal paper citato al paper citante, con `reference` e `url`. Nei confronti tra metodi si compila `note`. Nella pagina del metodo si può espandere «Citazioni e confronti tra metodi» per consultare la fonte originale. I riferimenti non ancora associati a un'etichetta appaiono come «Da classificare» e si possono cercare nella biblioteca dei paper.

### Cercare paper per tecnica e problema di ricerca

La [biblioteca dei paper](https://ztxtech.github.io/dstz/it/#papers) permette di filtrare insieme per tecnica, problema di ricerca e anno. Per esempio, selezionando [apprendimento profondo evidenziale e diagnosi dei guasti](https://ztxtech.github.io/dstz/it/#papers/edl/faults), cliccando sull'etichetta blu della direzione di ricerca si entra nel grafo, mentre cliccando sull'etichetta verde del problema si vedono i compiti simili. Cercare `EDL`, `deep evidential learning` o “证据深度学习” trova lo stesso identificatore `edl`.

Le direzioni di ricerca esistenti riusano gli identificatori di `data/labels.yml`. Altre tecniche e problemi vanno in `data/tags.yml`, con ogni riga che contiene nell'ordine identificatore, categoria (`technique` o `problem`), nome visualizzato e frasi di corrispondenza. Prima di aggiungerne uno, controllare nomi e alias esistenti; i sinonimi si aggiungono alla voce originale. In build vengono controllati identificatori duplicati e conflitti di nome tra etichette, ignorando maiuscole/minuscole, accenti, spazi e punteggiatura nel confronto. Ogni build etichetta di nuovo l'intera libreria, quindi le revisioni del vocabolario aggiornano anche i paper vecchi.

Le basi dell'etichettatura includono metodi verificati, paper assegnati, frasi del titolo, parole chiave della fonte e termini dell'abstract. Quando manca una base per il problema di ricerca può restare vuoto. In `papers.json` scaricato, `tags` di primo livello è il vocabolario, mentre `tags` di ogni paper associa identificatori a basi di etichettatura. `labels` contiene gli identificatori di tecniche che possono entrare nel grafo.

La ricerca incrementale estrae dagli abstract forniti da arXiv, OpenAlex e Crossref le frasi composte da più parole presenti nel vocabolario. `abstract_terms` salva le frasi corrispondenti; `abstract:` indica che l'abstract menziona il concetto, che può comparire nel contesto o in un esperimento di confronto. Per confermare quale algoritmo un paper proponga o adotti, consultare la posizione nel testo originale indicata da `paper:`.

Dopo aver verificato il collegamento al codice fornito dagli autori nella pagina del paper o del progetto, scrivere la pagina principale del repository GitHub nel campo `repository` del riferimento. La biblioteca dei paper supporta la ricerca per nome del repository. Le voci non ancora associate si trovano in SQLite con `WHERE repository IS NULL`.

`papers.sqlite` associa riferimenti ed etichette tramite `citation`. La chiave primaria composta di `paper_tags` garantisce che la stessa etichetta compaia una sola volta per ogni paper. `tags` registra nome visualizzato e categoria, `tag_aliases` salva gli alias di ricerca e `sources` salva la data dell'ultima ricerca riuscita. La query seguente elenca i paper che usano l'EDL per la diagnosi dei guasti e la base di ciascuna etichetta.

```sql
SELECT p.title, p.published, p.url, tech.evidence, task.evidence
FROM papers AS p
JOIN paper_tags AS tech ON tech.citation = p.citation
JOIN paper_tags AS task ON task.citation = p.citation
WHERE tech.tag_id = 'edl' AND task.tag_id = 'faults'
ORDER BY p.published DESC;
```

I riferimenti conservano tipo bibliografico, editore, lingua, volume e fascicolo, pagine, numero d'articolo, identificatore OpenAlex e voce del metodo forniti dalla fonte. `keywords`, `issn`, `isbn` e `authors` usano array JSON. `keywords` conserva classificazioni o parole chiave fornite dalla fonte, mentre le etichette normalizzate si interrogano tramite `paper_tags`.

### Annotare i metodi dalla fonte originale {#paper-methods}

Titolo e parole chiave aiutano a scegliere i paper. Una volta trovato nella fonte originale un passaggio riproducibile, scrivere il metodo in `data/paper_methods.yml`. Per esempio, il paper di Yang et al. del 2007 usa sia l'attivazione di regole sia discute diversi obiettivi di addestramento. Cercare `brb-activation` trova i due paper che condividono questo passaggio, mentre cercare `brb-numerical-training` individua il modello di ottimizzazione per output numerici.

1. Verificare il DOI o l'identificatore arXiv e la versione in `data/papers.jsonl`. Per un nuovo paper aggiungere prima il riferimento, conservando i due identificatori dello stesso lavoro. Se il capitolo e la pubblicazione originale hanno DOI propri, citare la versione effettivamente letta.
2. In `data/paper_methods.yml` riusare l'`id` di un metodo esistente e aggiungere a `sources` `[identificatore del riferimento, posizione nell'originale e contenuto del calcolo]`. Scrivere una versione preprint come `1806.01768v3`. Altrimenti creare una nuova voce di metodo con `id`, `name` univoci e `branch` da `data/labels.yml`. Lo stesso paper può supportare più metodi. Un lavoro puramente teorico può registrare una definizione, una proposizione o un controesempio. Quando compare una nuova direzione, aggiungere in sincronia [ramo ed esercizio](index.md#research-branches).
3. In `api` inserire il nome completo della funzione che implementa questo passaggio. `tutorial` punta alla sottosezione di *Imparare la teoria dell'evidenza* che dimostra il metodo, per esempio `reasoning.md#activation`. Usare `exercise` quando viene dimostrato solo un caso speciale o un passaggio parziale. Omettere il campo se non esiste un punto di ingresso corrispondente. Eseguire `python -m pytest tests/test_gallery.py tests/test_documentation.py` per verificare annotazioni ed esempi.

Eseguire `python -m scripts.paper_coverage` per verificare localmente citazioni e punti di ingresso dei metodi. `--site` può specificare una directory di anteprima contenente `papers.json`, mentre `--resume-pages` può leggere uno snapshot pubblicato. Riferimenti e annotazioni vengono uniti per identificatore. Dopo un cambio di versione di un preprint, rileggere il passaggio corrispondente prima di aggiornare l'identificatore. In fase di build del sito del progetto, `papers.json` e `paper_tags.evidence` di SQLite conservano le posizioni nell'originale che iniziano con `paper:`, filtrabili per identificatore di metodo. Ogni annotazione descrive solo la fonte del passaggio elencato.

### Build e ricerca giornaliera

Eseguire i comandi seguenti dalla radice del repository. Aprire `index.html` nella directory temporanea per visualizzare l'anteprima della pagina iniziale. Omettere `--refresh` permette di costruire la raccolta di metodi offline.

```bash
python -m pytest tests/test_gallery.py
preview=$(mktemp -d)
python -m mkdocs build --strict --site-dir "$preview/docs"
python -m scripts.build_gallery "$preview" --refresh
```

`.github/workflows/pages.yml` pubblica quando `main` viene aggiornato, ogni giorno alle 02:17 UTC o quando viene eseguito manualmente da `main`. Il flusso esegue ogni esempio e test della pagina e verifica output e collegamenti API. `--resume-pages` legge il `papers.json` pubblicato, mentre in locale si legge per impostazione predefinita lo snapshot nella directory di anteprima. Entrambi vengono uniti a `data/papers.jsonl`, poi le fonti vengono ricercate di nuovo per i sette giorni precedenti la data dell'ultimo successo.

arXiv ricerca in priorità la data di revisione e, quando il servizio è occupato, completa i record a lotti per data di prima sottomissione. Crossref cerca i DOI registrati di recente, mentre OpenAlex cerca le frasi del titolo per data di pubblicazione. I termini di ricerca sono in `scripts/paper_library.py`. La deduplicazione usa DOI, identificatore arXiv, collegamento all'originale e titolo con cognome del primo autore: la versione pubblicata formalmente è il record principale, mentre altri identificatori di ristampe in volumi o preprint vanno in `versions`; quando il titolo viene riscritto e autori e insiemi di termini si sovrappongono molto, `library.consolidate` unisce di nuovo il preprint. `published` conserva la precisione originale della data.

Semantic Scholar completa a lotti il numero di citazioni; i numeri mancanti vengono interrogati uno per uno con Crossref, mentre `citation_source` e `cited_at` registrano fonte e data della statistica. I paper di conferenza senza DOI o non ancora indicizzati possono restare temporaneamente senza numero, e in quel caso la voce mostra solo il nome della sede. La biblioteca dei paper ordina per impostazione predefinita per numero di citazioni decrescente e può passare all'ordine per data di pubblicazione; con limiti di frequenza dell'API si può rieseguire la query, e `.agents/local/citation-cache.json` registra i DOI già interrogati.

`ccf`, `ccf_type` e `venue_short` provengono da `data/venues.yml`, generato dalla [lista raccomandata CCF 2026](https://ccf.atom.im/):

```bash
python -m scripts.paper_venues --update
```

Il confronto delle riviste usa nome completo, nome completo della conferenza, abbreviazioni e alias. Per le riviste si usano solo corrispondenze esatte e alias, per evitare di classificare erroneamente “Journal of Advanced Computational Intelligence and Intelligent Informatics” come “Computational Intelligence”; per le conferenze si ammettono il prefisso “Proceedings of” e l'anno. Il livello cambia con la versione del catalogo; dopo l'aggiornamento basta ricostruire.

Gli atti senza DOI (NeurIPS, ICML, ICLR, UAI, ecc.) vengono aggiunti nella build giornaliera tramite il filtro conferenze di Semantic Scholar. UAI e AISTATS pubblicati da PMLR offrono solo pagine web; il riferimento salva la pagina originale in `link`, che il sito usa come voce «Originale». Le altre conferenze hanno DOI Crossref ed entrano nell'archivio con i nuovi DOI. Per un completamento e riordino una tantum usare:

```bash
python -m scripts.paper_curate --conferences --enrich --merge --rank --write --report
```

Il comando cerca in sequenza conferenze CCF A e B, completa le citazioni, unisce i titoli uguali, assegna i livelli, poi riscrive `data/papers.jsonl` e aggiorna `.agents/local/paper-duplicates.md`. `--enrich` interroga Semantic Scholar a lotti, salta un lotto quando è limitato e completa i restanti uno per uno con Crossref.

Se una singola fonte fallisce, conservare i suoi vecchi record e la data di ricerca. Se falliscono tutte le fonti o fallisce la verifica dello snapshot storico, interrompere la pubblicazione. Si può scaricare l'archivio del sito dall'ultimo flusso Pages riuscito, estrarre `papers.json` nella directory di anteprima e rieseguire i comandi di build precedenti per recuperare. I nuovi riferimenti possono richiedere l'implementazione tramite il [modulo di riproduzione](../guides/paper.md).

## Controlli prima della pubblicazione

Read the Docs usa l'ambiente Python specificato in `.readthedocs.yaml`, `docs/requirements.txt` e il `mkdocs.yml` committato. I file generati devono essere committati insieme al sorgente. Prima di pubblicare il pacchetto Python, controllare la versione in `pyproject.toml`, il contenuto della distribuzione e l'installazione in un ambiente pulito.

```bash
python -m pip install build twine
python -m build
python -m twine check --strict dist/*
```

I comandi sopra eseguono solo build e verifica locali. Il rilascio tramite tag e le prove su TestPyPI sono gestiti da `.github/workflows/publish.yml`; si vedano le [istruzioni di rilascio del README](https://github.com/ztxtech/dstz#发布).
