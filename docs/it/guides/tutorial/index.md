---
title: Imparare la teoria dell'evidenza · Teoria di Dempster–Shafer e pratica con Python
description: Partendo da due previsioni con la stessa probabilità di pioggia, si calcolano a mano le funzioni di credenza, si fonde evidenza in conflitto e si implementa in Python la fusione multi-vista. Il corso offre esempi, esercizi e letture guidate dei paper.
image: assets/two-stations.png
---

# Imparare la teoria dell'evidenza

Due stazioni meteorologiche prevedono entrambe una probabilità di pioggia del 50% per domani. Hanno la stessa capacità di distinguere pioggia e assenza di pioggia? Si confrontino prima i due record usati per generare le previsioni. In ciascuna riga della tabella i valori sommano a 1, e ogni colonna indica la quantità di supporto assegnata al giudizio corrispondente, chiamata **massa**.

| Stazione | Supporto esplicito alla pioggia | Supporto esplicito al bel tempo | Possibile solo l'uno o l'altro |
| --- | ---: | ---: | ---: |
| A | 0.5 | 0.5 | 0 |
| B | 0 | 0 | 1 |

Entrambe le stazioni dividono in parti uguali fra pioggia e assenza di pioggia la massa dell'ultima colonna. La stazione A ottiene $0.5+0/2=0.5$, la stazione B $0+1/2=0.5$. Se si potesse aggiungere una sola osservazione, quale stazione conserva ancora massa non assegnata a un tempo specifico?

[![Entrambe le stazioni riportano una probabilità di 0.5. Le probabilità di pioggia compatibili sono 0.5 in A e da 0 a 1 in B.](../../assets/two-stations.png){ .lesson-figure }](../../assets/two-stations.png)

Assegnando l'ultima colonna interamente all'assenza di pioggia si ottiene il limite inferiore della probabilità di pioggia. Assegnandola interamente alla pioggia si ottiene il limite superiore. Il segmento sotto le fasce colorate della figura rappresenta l'intervallo fra questi due limiti. Per la stazione A i due estremi coincidono, mentre per la stazione B l'intervallo copre tutti i valori da 0 a 1.

La differenza fra due 50% non sta nell'ultimo numero, ma nel record che lo genera. Il record della stazione A scrive separatamente «pioggia» e «sereno», quello della stazione B scrive solo «uno dei due». La probabilità puntuale conserva il risultato di quella divisione in parti uguali, ma perde fino a quale livello il record sa distinguere, cioè la risoluzione di questa evidenza. Una volta compressa la risoluzione in un unico numero, alcuni problemi non hanno più risposta: a parità di 50%, quale previsione è più affidabile (unità 5, 8); due record che sembrano concordare si confermano davvero a vicenda oppure sono solo capitati sullo stesso numero per una divisione in parti uguali (unità 7, 12); quanto della conclusione combinata viene dall'osservazione e quanto solo dal fatto che «alcune possibilità sono state escluse» (unità 4); infine, questo numero basta a ordinare le azioni oppure occorre conservare insieme i due estremi (unità 6). Tutte queste risposte sono scritte nella struttura del record e non sopravvivono alla divisione in parti uguali.

Spostare la massa su insiemi candidati equivale a rimemorizzare la risoluzione nel record: ogni insieme candidato registra una quota di supporto, e l'ultimo numero diventa il totale di queste quote ripartite in base alla dimensione dell'insieme. Il prezzo è che il record passa da una riga di numeri a una tabella di sottoinsiemi; inoltre i supporti di due fonti non si possono sommare direttamente, e lo stesso elemento focale entra contemporaneamente nei limiti di più interrogazioni (per esempio $\{雨,晴\}$ entra sia in $\operatorname{Bel}(\Omega)$ sia in $\operatorname{Pl}(\{雨\})$), quindi Bel non è additiva e va letta sempre insieme a Pl. Le unità successive affrontano una per una i problemi causati da questo prezzo.

Con una tabella di sottoinsiemi, la prima cosa da fare è leggere dalla tabella quanto supporto riceve un insieme: la somma delle masse degli insiemi contenuti in esso dà il limite inferiore, la somma degli insiemi che lo intersecano dà il limite superiore; il prezzo è che ogni lettura di un limite richiede di scorrere la tabella dei sottoinsiemi: Bel scorre i sottoinsiemi di A, Pl scorre gli elementi focali che intersecano A (unità 1). Una volta lette le quantità cumulative non si distinguono più i singoli termini; per recuperare le masse dai limiti occorre un'inversione (unità 2). I limiti valgono solo per questo record; dopo che un evento è accaduto, la condizionalizzazione ricombina questo messaggio con l'evidenza originale e ricalcola l'intera tabella (unità 3).

Una singola evidenza dà solo limiti; due fonti vanno usate insieme: la fusione aggrega per intersezione le masse dei due lati, e le parti non corrispondenti vengono compresse nel denominatore dalla normalizzazione (unità 4). La parte compressa nel denominatore non può essere buttata via così, e nemmeno una fonte duplicata può essere contata due volte: la destinazione della massa di conflitto, l'affidabilità delle fonti e la massa dell'insieme vuoto nel mondo aperto meritano un trattamento separato (unità 5). I limiti non bastano ancora a ordinare le azioni: occorre comprimerli in uno strato di probabilità confrontabili, e i criteri di decisione fanno questo passo (unità 6).

Fin qui le masse sono date da persone o da regole. Quando si hanno solo verosimiglianze, regole esperte, campioni o uscite di rete, costruire le masse diventa un problema a sé: consonanza e possibilità, basi di regole multi-attributo, tabelle di relazioni multivariate, vicini e prototipi, apprendimento profondo dell'evidenza danno ciascuno un modo di costruirle (unità da 7 a 11); una volta costruite, occorre anche misurare separatamente conflitto e non specificità (unità 12).

L'insieme come contenitore non ha né ordine né struttura: gli elementi focali vanno estesi a insiemi di permutazioni e insiemi di grafi (unità 13); dopo la fusione non si riesce a recuperare i singoli fattori, i parametri stessi sono incerti, e le letture sono accoppiate allo stato tramite relazioni di evidenziazione (unità da 14 a 16). Il numero di elementi focali cresce esponenzialmente con il numero di atomi, la fusione esatta non è calcolabile per intero, e ipotesi gerarchiche e campionamento prendono il sopravvento (unità 17, 18). Quando gli elementi focali diventano intervalli, gli abbinamenti passano da finiti a non numerabili (unità 19); nel caso finito gli abbinamenti a coppie per l'intersezione crescono comunque con il quadrato del numero di elementi focali, e spostare la congiunzione sul lato della funzione comune permette di sostituirla con prodotti termine per termine (unità 2, 20). Infine si torna alla struttura stessa: i percorsi devono potersi salvare e recuperare termine per termine, e giudizi diversi sullo stesso grafo devono potersi conservare separatamente (unità 21, 22).

Per leggere le unità successive bastano due cose: concetti di base di probabilità come probabilità condizionata, indipendenza e attesa, e l'uso di array NumPy per indicizzazione e somme. Non serve aver studiato prima analisi funzionale o teoria della misura; dove compaiono integrali sono indicati la variabile di integrazione e il dominio di supporto, e si può ricalcolare dalla definizione.

## Verificare in Python i limiti di probabilità

Nella directory radice del repository eseguire `python -m pip install -e .` e aprire Python. Digitare in ordine il codice dopo `>>>`; il prompt di continuazione `...` può essere omesso. Ogni pagina parte da una nuova sessione e al suo interno il codice si esegue a segmenti consecutivi. Gli esercizi di base usano solo NumPy e DSTZ. Le [istruzioni di installazione](../index.md) elencano le estensioni necessarie per grafica, addestramento e altri backend.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> rain, dry = Element({"雨"}), Element({"晴"})
>>> sky = Element({"雨", "晴"})
>>> first = Evidence({rain: 0.5, dry: 0.5})
>>> second = Evidence({sky: 1.0})
>>> [(float(bel(rain, m)), float(pl(rain, m))) for m in (first, second)]
[(0.5, 0.5), (0.0, 1.0)]

```

Ogni coppia di numeri dà in ordine il limite inferiore e il limite superiore della probabilità di pioggia. La stazione A ha un intervallo di larghezza 0, la stazione B di larghezza 1. Se l'obiettivo è distinguere meglio i due tempi, conviene aggiungere osservazioni alla stazione B. La regola di divisione in parti uguali fornisce un numero utilizzabile per decidere, e fa anche sparire da quel numero la differenza di capacità discriminante fra i due record.

Per spiegare dal codice i due estremi della stazione B, si legga prima [come interrogare il supporto](../functions/math/func.md), poi si apra il codice sorgente di [bel](../../api/math/func.md#dstz.math.func.bel) e di [pl](../../api/math/func.md#dstz.math.func.pl). Nell'esempio «sereno» rappresenta tutti i casi senza pioggia. L'unico insieme candidato della stazione B, `{雨, 晴}`, contiene entrambi i tempi e non permette di determinare la pioggia, quindi `bel` conta 0. Questo insieme ha intersezione non vuota con `{雨}`, la pioggia resta possibile, quindi `pl` conta l'intera massa 1.

Leggendo direttamente il Markdown nel repository, si può anche digitare `import inspect` nella sessione Python appena aperta e poi eseguire `print(inspect.getsource(bel))` per vedere la funzione effettivamente chiamata su questa macchina. Per verificare una per una tutte le righe di input e le uscite attese di una pagina, eseguire nella directory radice del repository il comando qui sotto, sostituendo `lab.md` con un qualsiasi file di unità che contenga esempi Python.

```bash
python -m doctest -v docs/guides/tutorial/lab.md
```

La sequenza di unità ordinata per dipendenze all'inizio è una retta; le tre tabelle seguenti non cambiano questa retta, cambiano solo l'ingresso: scegliere un percorso per obiettivo dà un punto di partenza per arrivare rapidamente a un risultato verificabile, cercare esperimenti per ramo di ricerca riordina le unità per direzione, imparare da soli in ordine ripristina la retta sotto forma di numeri di unità e elenca per ciascuna unità la domanda a cui rispondere e l'implementazione corrispondente. A parte la riga «scrivere una rassegna o preparare un seminario», che rimanda alle tre pagine di guida fuori dalla sequenza di unità, tutti gli altri archi partono da questa retta.

## Scegliere un percorso per obiettivo

| Da dove cominciare | Ordine consigliato | Risultato che si può controllare da soli dopo lo studio |
| --- | --- | --- |
| Primo contatto con la teoria dell'evidenza | [Probabilità inferiori e superiori](bounds.md) → [Fusione di due fonti](combination.md) → [Decisione](decisions.md) → [Esperimento integrato](lab.md) | Calcolare a mano il conflitto e le due decisioni, e spiegare perché differiscono |
| Aver già studiato probabilità | [Probabilità inferiori e superiori](bounds.md) → [Inversione](transforms.md) → [Condizionalizzazione](conditioning.md) → [Possibilità e verosimiglianza](possibility.md) | Costruire due risposte diverse della stessa evidenza sotto due semantiche di aggiornamento |
| Fare fusione e ragionamento su informazioni | [Fusione di due fonti](combination.md) → [Conflitto e dipendenza](conflict.md) → [Valutazione multi-attributo](reasoning.md) → [Propagazione locale](networks.md) | Riconoscere fonti duplicate, distinguere affidabilità e importanza, seguire la distribuzione marginale |
| Fare apprendimento automatico | [Decisione](decisions.md) → [Vicini, prototipi e clustering](learning.md) → [Apprendimento profondo](deep.md) → [Pratica di addestramento](../learning.md) | Ricalcolare le masse dall'uscita della rete, progettare un controllo di calibrazione indipendente |
| Ricercare nuove rappresentazioni di eventi | [Contenuto informativo](information.md) → [Permutazioni e insiemi di grafi](graphset.md) → [Esperimento integrato](lab.md) | Spiegare come togliere l'ordine cambia la distribuzione a massima entropia, e calcolare come la probabilità della sorgente del grafo influisce sulla decisione |
| Scrivere una rassegna o preparare un seminario | [Tradizione di ricerca](traditions.md) → [Guida capitolo per capitolo alla raccolta classica](classics.md) → [Scegliere i paper per problema](papers.md) | Confrontare due lavori originali e indicare su quale ipotesi si separano |

## Trovare esperimenti per ramo di ricerca {#branches}

| Direzione | Due problemi da confrontare con le mani |
| --- | --- |
| Insiemi casuali, assegnazioni di credenza di base e probabilità imprecise | [Ottenere limiti inferiori e superiori dall'osservazione](bounds.md) · [Aggiornare una alla volta le probabilità compatibili](conditioning.md) |
| Inferenza statistica e modelli parametrici | [Ricavare la macchina dai campioni](inference.md) · [Prevedere l'osservazione successiva con i conteggi](possibility.md) |
| Rappresentazione della conoscenza e verifica | [Modello di evidenziazione e logica epistemica](hints.md#knowledge) · [Tracciare le credenziali condivise](hints.md#audit) |
| Rappresentazione e decomposizione delle funzioni di credenza | [Invertire le masse dalla funzione comune](transforms.md) · [Decomposizione canonica e ritrattazione](decomposition.md) |
| Distanze fra evidenze, conflitto e fusione multi-sorgente | [Conflitto quando la distanza è zero](conflict.md) · [Regola mista e PCR5](conflict.md#_1) · [Ridistribuzione del conflitto multi-sorgente](conflict.md#redistribution) |
| Teoria dell'evidenza generalizzata e assegnazioni di credenza complesse | [Massa fuori cornice](conflict.md#open-world) · [Fase e ampiezza](conflict.md#complex) |
| Numeri D e assegnazioni incomplete | [Confrontare la suddivisione in parti uguali del valore integrale e della parte assegnata](conflict.md#d-numbers) |
| Dipendenza fra fonti e affidabilità | [Congiunzione prudente e sconto](conflict.md) · [Peso del conflitto interno](decomposition.md#internal) |
| Modello di credenza trasferibile e decisione | [BetP e perdita peggiore](decisions.md) · [Tasso base nella logica soggettiva](deep.md#opinion) |
| Possibilità, insiemi sfocati ed evidenza continua | [Gradi di appartenenza degli insiemi sfocati casuali](possibility.md#random-fuzzy) · [Densità di intervalli sull'asse reale](continuous.md) |
| Ragionamento evidenziale e basi di regole di credenza (BRB) | [Da input alla sintesi dei conseguenti](reasoning.md#brb) · [Base di regole di credenza estesa](reasoning.md#extended) |
| Apprendimento di basi di regole di credenza | [Adattare i conseguenti dai campioni](reasoning.md#training) · [Uscita distribuzionale e mista](reasoning.md#distribution-training) · [Propagazione di regole gerarchiche](reasoning.md#hierarchical) · [Aggiungere regole online](reasoning.md#online) |
| Ipotesi gerarchiche, reti di evidenza e modelli dinamici | [Fusione su albero](hierarchy.md) · [Eliminazione di variabili e previsione di Markov](networks.md) |
| Calcolo numerico e ragionamento approssimato | [Matrice di combinazione](transforms.md#smets-table) · [Campionamento per importanza condizionato](sampling.md) |
| Analisi spettrale | [Tabella dei segni di Walsh–Hadamard](spectral.md) · [Campionamento e inversione di Fourier](spectral.md#fourier) |
| Misure di informazione ed entropia | [Entropia di Shannon, non specificità ed entropia di Deng](information.md) · [Trasformazione della temperatura e varianza del contenuto informativo](information.md#temperature) |
| Classificazione evidenziale, reti neurali e clustering | [Scelta dei vicini e prototipi](learning.md#knn) · [Cluster composti e punti anomali](learning.md) |
| Apprendimento profondo dell'evidenza | [Classificazione di Dirichlet e regressione evidenziale](deep.md) · [Fusione multi-vista](deep.md#view-conflict) |
| Insiemi di permutazioni casuali | [Matrice di adiacenza e decisioni di ordinamento](ranking.md) · [Entropia dopo aver tolto l'ordine](information.md#forget-order) |
| Insiemi di grafi casuali e ragionamento per pattern evidenziale | [Intersezione di grafi e archi non osservati](graphset.md#partial-graphs) · [Caratteristiche ternarie e grafi di punteggio](patterns.md) |

## Studio autonomo in ordine

| Unità | Domanda a cui rispondere | Implementazione corrispondente |
| --- | --- | --- |
| [1　Dalla mappatura a più valori alle probabilità inferiori e superiori](bounds.md) | Perché un'osservazione può supportare un intero insieme? | `bel`, `pl` |
| [2　Masse, funzione comune e inversione](transforms.md) | Si può recuperare la massa originale da una tabella di limiti inferiori e superiori? | `q`, `belief_transform` |
| [3　Dopo aver conosciuto un evento](conditioning.md) | Filtrare prima i mondi impossibili o aggiornare le probabilità una alla volta? | `conditioning`, `refinement` |
| [4　Come combinare due messaggi](combination.md) | Quale ipotesi introducono rispettivamente prodotto, intersezione e normalizzazione? | `conjunctive_rule`, `ds_rule` |
| [5　Conflitto, affidabilità e fonti duplicate](conflict.md) | Anche due pareri identici possono generare conflitto? | `conflict_mass`, `cautious_rule` |
| [6　Dalla credenza all'azione](decisions.md) | Dopo aver conservato la massa dell'insieme vuoto, come decidere se prendere l'ombrello? | `pignistic_probability_transformation`, `decide` |
| [7　Possibilità, verosimiglianza e conteggio](possibility.md) | Quante evidenze possono corrispondere allo stesso supporto singolo? | `inverse_pignistic`, `generalized_bayes`, `from_histogram` |
| [8　Valutazione multi-attributo e base di regole di credenza (BRB)](reasoning.md) | Cosa rappresentano i numeri con pesi e affidabilità uguali? | `shafer_discounting`, `rule_activation`, `brb_inference` |
| [9　Propagazione multivariata e previsione dello stato](networks.md) | Dalla pioggia al manto stradale, quando si elimina il tempo? | `infer_marginal`, `markov_predict` |
| [10　Vicini, prototipi e clustering](learning.md) | Un campione cade fra due cluster: come esprimere l'esitazione? | `prototype_masses`, `evidential_cmeans` |
| [11　Apprendimento profondo dell'evidenza](deep.md) | A parità di probabilità di classificazione, quanta informazione può ancora emettere il modello? | `dirichlet`, `fuse_views`, `regression_prediction` |
| [12　Incertezza e contenuto informativo](information.md) | Quanto contribuiscono il numero, la dimensione e la struttura interna degli elementi focali? | `nonspecificity`, `deng_entropy`, `rps_entropy` |
| [13　Da insiemi a permutazioni e insiemi di grafi](graphset.md) | Togliere un nodo intermedio genera un nuovo arco? | `rps_left_rule`, `Graph.intersection`, `graph_rule` |
| [14　Decomposizione canonica, conflitto interno e ritrattazione dell'evidenza](decomposition.md) | Dopo aver combinato due supporti semplici, si riescono a recuperare i fattori originali? | `canonical_weights`, `from_canonical_weights` |
| [15　Inferire i parametri dai campioni](inference.md) | Note le verosimiglianze di due macchine, perché si possono ancora costruire tre tabelle di masse diverse? | `generalized_bayes`, `ds_rule` |
| [16　Modello di evidenziazione, logica epistemica e verifica](hints.md) | Sapendo che il pacco è nella zona nord, si può dire in quale stazione si trova? | `Evidence`, `bel`, `pl` |
| [17　Ipotesi gerarchiche e fusione sparsa](hierarchy.md) | Un rapporto che attraversa due zone invalida quale operazione sull'albero? | `conjunctive_rule`, `q` |
| [18　Calcolo approssimato e campionamento ad alto conflitto](sampling.md) | Estrarre cento conflitti permette di affermare che due rapporti sono del tutto contraddittori? | `monte_carlo_conjunctive`, `monte_carlo_bayes` |
| [19　Evidenza continua e sovrapposizione di intervalli](continuous.md) | Fra un intervallo casuale esattamente uguale a un punto e uno che lo copre, quanta differenza di probabilità c'è? | `IntervalEvidence` |
| [20　Due spettri del vettore di masse](spectral.md) | Da dove vengono i valori spettrali negativi, e quali frequenze bastano a recuperare le masse? | `walsh_hadamard_transform`, `fourier_transform` |
| [21　Codifica di permutazioni e decisioni di ordinamento](ranking.md) | Come combinare due classifiche con gli stessi membri e ordine opposto? | `encode_adjacency`, `wang_orthogonal_rule` |
| [22　Caratteristiche di grafo e ragionamento per pattern](patterns.md) | Due grafi con la stessa struttura possono esprimere giudizi diversi? | `ternary_mass`, `pattern_fusion`, `eprm` |
| [Esperimento integrato　Una previsione inoltrata](lab.md) | Si può risalire dai risultati della decisione alla fonte originale? | Confrontare le rappresentazioni sparsa, vettoriale e a grafo |

Quando si studia ogni unità, prima si calcola a mano una quantità intermedia dai dati del problema, poi si esegue il codice per verificarla. Negli esercizi varianti si cambia solo una condizione e si indica quale termine della formula ha influenzato. Per esempio, nell'unità 4 si toglie l'unico candidato comune ai due rapporti e si osserva come cambia il denominatore della normalizzazione.

I [riferimenti bibliografici](#references) in fondo a ogni pagina elencano i testi originali, consultabili cliccando il titolo. Per altri materiali di accompagnamento si veda [corsi pubblici, atti e software](papers.md#resources). Quando si incontra una direzione di ricerca non ancora trattata dal corso, si può iniziare a estendere il tutorial da [un paper e un esempio](papers.md#extend). Per aggiungere un metodo a DSTZ, si può inviare secondo la [procedura di riproduzione dei paper](../paper.md). Il confronto numerico con il codice esistente è in [verifica e riproduzione degli algoritmi](../../development/validation.md).

## Risorse correlate {#resources}

La lezione 1 del [corso pubblico BFTA 2025](https://www.bfasociety.org/BFTA2025/index.html#programme) introduce le funzioni di credenza, e le lezioni 2 e 3 trattano conflitto e combinazione. Arrivati all'unità 12, si possono ricalcolare entropia e divergenza KL seguendo le [dispense di teoria dell'informazione e gli esempi Python](information.md#resources).

## Riferimenti bibliografici (References) {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
3. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
