# 21 Codifica della permutazione e decisioni di ordinamento

!!! abstract "Punti chiave del capitolo"
    - **Problema**: l'ordine di visita dei tre nodi è B → C → A, con cornice fissa A, B, C; come codificare insieme ordine e membri e supportare l'eliminazione di una stazione e il ripristino? E su quali input vanno eseguite la fusione degli ordini in conflitto e l'ordinamento?
    - **Guida**: a cornice fissa, la presenza di ogni stazione e il collegamento diretto da una stazione all'altra possono occupare ciascuno una cella? Dopo aver eliminato una stazione, da dove si legge la nuova relazione di adiacenza? Come si confrontano due rapporti con ordini diversi?
    - **Metodo**: si scrive il percorso come matrice di adiacenza nell'ordine della cornice, con 1 sulla diagonale per le stazioni comparse e 1 fuori diagonale per gli archi diretti; la decodifica segue l'unico successore per leggere la permutazione.
    - **Confine**: la matrice occupa sempre $n^2$ celle, 9 con tre stazioni; cambiare l'ordine della cornice cambia la base, e si accettano solo percorsi diretti senza ripetizioni.

**Struttura del capitolo**

```mermaid
mindmap
  root((Codifica della permutazione e decisioni di ordinamento))
    21.1 Prima le coordinate, poi le adiacenze
      Cornice con righe e colonne fisse
      Diagonale e fuori diagonale separati
    21.2 Eliminare una stazione
      Prima decodificare e poi ricodificare
      Rivalutare le adiacenze
    21.3 Rapporti con ordini diversi
      Intersezione sinistra e destra
    21.4 Dai punteggi alla classifica
      Media campionaria ed errore standard
      Affidabilità e intersezione sinistra
    Confini
      Lo spazio cresce col quadrato del numero di stazioni
      La matrice non registra gli stati dei vertici
```

### Ripasso precedente

L'unità 13 sostituisce gli elementi focali insiemistici con permutazioni e grafi diretti: le permutazioni di lunghezza $k$ senza ripetizioni interne sono $n!/(n-k)!$; nella fusione di due permutazioni l'intersezione sinistra conserva l'ordine della prima registrazione e quella destra quello della seconda, per esempio su (A,B,C) e (C,A) l'intersezione sinistra dà (A,C) e quella destra dà (C,A). L'unità 20 assegna a ogni elemento focale insiemistico un indice binario fisso, con A sul bit meno significativo, memorizza nell'ordine insieme vuoto, A, B, AB, e per ogni insieme di interrogazione $S$ somma con segno negativo le masse degli elementi focali che condividono con $S$ un numero dispari di atomi e con segno positivo quelle con un numero pari, ottenendo $W(S)=\sum_X(-1)^{|S\cap X|}m(X)$, per esempio il vettore di masse [0.0, 0.3, 0.2, 0.5] ha spettro [1.0, −0.6, −0.4, 0.0].

Agli elementi focali permutazione e agli indici insiemistici dell'unità 20 manca una coordinata a larghezza fissa: le permutazioni possono avere lunghezze diverse, e AB a due stazioni e BCA a tre stazioni non entrano nella stessa tabella a larghezza fissa; l'indice insiemistico, sebbene fisso, conosce solo i membri, e B → C → A e C → B → A cadono entrambi in {A,B,C}, senza un posto per l'ordine. Scrivere in una tabella con righe e colonne fissate dalla cornice sia le stazioni comparse sia le relazioni dirette tra stazioni permette di leggere il ripristino dell'ordine e l'eliminazione di una stazione; la fusione di ordini in conflitto e l'ordinamento in base ai punteggi diventano procedure calcolabili, cosa che prima non era definita.

### Limiti precedenti

- **All'insieme di permutazioni manca un indice a larghezza fissa**: l'unità 13 ha sostituito gli elementi focali con permutazioni, distinguendo AB da BA, ma le permutazioni possono avere lunghezza diversa (per esempio AB e BCA) e manca un indice comune a larghezza fissa che assegni posizioni secondo la cornice.
- **Lo spettro conosce solo insiemi**: l'unità 20 assegna a ogni elemento focale un indice binario, {A,B,C} occupa una sola casella e l'ordine di comparsa non ha un posto.
- **Perdita dell'ordine**: B → C → A e C → B → A cadono entrambi in {A,B,C}, il conflitto è 0 e i due rapporti concordano.
- **Non è mancanza di precisione**: nella rappresentazione non c'è una posizione in cui registrare «B prima di C», quindi quella condizione nota non può essere usata.
- **Limiti delle codifiche esistenti**: Cheng et al. osservano che la codifica che registra gli elementi posizione per posizione (per esempio le liste di elementi in ciascuna posizione) non contiene le relazioni strutturali locali tra elementi consecutivi.

### Intuizioni di questa unità

- **Due tipi di informazione separati**: righe e colonne sono fissate dall'ordine della cornice; il 1 sulla diagonale registra solo la presenza della stazione in quella posizione, gli altri 1 registrano solo relazioni dirette.
- **La dimensione viene dalle coordinate**: le coordinate $n \times n$ portano in sé la dimensione; percorsi di lunghezza 2 e 3 condividono la stessa tabella, senza spazi distinti per lunghezza.
- **Il ripristino viene dall'unico successore**: la diagonale legge i nodi attivi; in un percorso non vuoto c'è esattamente un punto di partenza con grado entrante zero, e seguendo l'unico successore si legge la permutazione.
- **Conteggio di diagonale e fuori diagonale**: un percorso di lunghezza $k$ occupa $k$ uni sulla diagonale e $k-1$ uni diretti; con tre stazioni i conteggi sono 3 e 2.
- **Dopo l'eliminazione si può ricodificare**: `restrict_adjacency` di 21.2 decodifica, elimina la stazione e ricodifica; anche fusioni e calcoli marginali di 21.3 e 21.4 si svolgono su tuple di permutazioni e punteggi.

!!! important "Conclusione chiave"
    Diagonale e fuori diagonale separano due tipi di informazione; la decodifica segue l'unico successore per leggere la permutazione, e la dimensione è data dalle coordinate $n \times n$ stesse.

### Confini e costi

- **La cornice va conservata**: l'ordine della cornice fa parte delle coordinate; la stessa matrice con cornice BAC si legge come A → C → B, quindi prima di cambiare cornice va allineata.
- **Lo spazio cresce al quadrato**: la matrice occupa sempre $n^2$ celle; con tre stazioni, 9 celle di cui 4 registrano «nessun arco diretto», e la sparsità non viene sfruttata.
- **Vincolo sui percorsi**: si accettano solo percorsi diretti senza ripetizioni; registrazioni con una stazione ripetuta due volte o con percorsi biforcati non possono partecipare come permutazioni non vuote.
- **L'eliminazione non conserva gli archi diretti**: nell'esempio di 21.2 BA è adiacente nella matrice ridotta, ma nell'insieme degli archi del grafo originale non è un arco diretto.
- **Giudizi e cicli non stanno nella codifica**: la matrice non registra lo stato delle stazioni; matrici di adiacenza con cicli, biforcazioni o nodi ripetuti non si decodificano in permutazioni non vuote; l'unità 22, nel fondere grafi di ordinamento, usa `ranking_pattern` per gestire archi inversi e cicli; stati dei vertici e pareggi/ordini parziali che una singola permutazione lineare non può esprimere restano all'unità 22, e le coordinate di permutazione rappresentano solo percorsi lineari senza ripetizioni.

!!! warning "Facili trabocchetti"
    La stessa matrice con cornice BAC si legge come A → C → B; la matrice va conservata insieme alla cornice, e prima di confrontare cornici diverse occorre allinearle.

## 21.1 Prima le coordinate, poi le adiacenze {#adjacency}

In un insieme non ci sono righe né colonne; per far entrare B → C → A in un vettore di dimensione fissa occorre prima assegnare a ogni stazione una posizione di riga e colonna. Righe e colonne seguono entrambe la cornice `ABC`. Il 1 sulla diagonale indica che quella stazione è comparsa. Gli 1 nelle altre posizioni indicano che dalla stazione della riga si va direttamente alla stazione della colonna. Dopo B viene C, quindi si scrive 1 alla riga 2 colonna 3. Dopo C viene A, quindi si scrive 1 alla riga 3 colonna 1.

[![Il percorso da B a C ad A ha due voci fuori diagonale: riga B colonna C e riga C colonna A.](../../assets/adjacency.png){ .lesson-figure }](../../assets/adjacency.png)

```pycon
>>> import dstz
>>> frame = ('A', 'B', 'C')
>>> matrix = dstz.encode_adjacency('BCA', frame)
>>> matrix.tolist()
[[1.0, 0.0, 0.0], [0.0, 1.0, 1.0], [1.0, 0.0, 1.0]]
>>> event = dstz.decode_adjacency(matrix, frame)
>>> isinstance(event, dstz.Element), event.value
(True, ('B', 'C', 'A'))
>>> ''.join(event.value)
'BCA'
>>> dstz.decode_adjacency(matrix, 'BAC').value
('A', 'C', 'B')

```

In decodifica si trovano prima dalla diagonale le stazioni comparse, poi si ignora la diagonale e si cerca la stazione senza archi entranti. In questo esempio solo B non ha archi entranti; seguendo l'unico successore si ottengono in ordine C e A. Una permutazione non vuota richiede che tutte le stazioni comparse formino un percorso diretto senza ripetizioni. Cambiando la cornice in `BAC`, la seconda, terza e prima posizione rappresentano rispettivamente A, C, B, quindi la stessa matrice si decodifica come A → C → B. Nel salvare la matrice occorre salvare anche l'ordine della cornice.

`event` può essere usato direttamente come chiave di `Evidence`, e `.value` ne estrae la tupla della permutazione. Se i nomi delle stazioni contengono più caratteri, all'ingresso si usa una sequenza come `('北站', '西站', '东站')`. [Codice sorgente di codifica e decodifica](../../api/element/adjacency.md) · [Cheng et al., rappresentazione con matrice di adiacenza](https://doi.org/10.1016/j.cja.2026.104569)

## 21.2 Eliminato C, B e A sono ancora adiacenti? {#cb-a}

Togliere una stazione dalla cornice non cambia le etichette rimanenti, ma il percorso originale la attraversava; se le due stazioni rimaste siano ancora adiacenti va stabilito di nuovo. Si sceglie la matrice `diag([1, 1, 0])`, che conserva A e B nell'ordine della cornice. `restrict_adjacency` prima decodifica, poi elimina C dalla permutazione BCA, infine ricodifica la sottosequenza BA nella stessa matrice di ordine dell'input, con righe e colonne di C tutte uguali a 0. In questa nuova matrice B → A indica la relazione di precedenza tra le stazioni conservate. Se si chiede se nel percorso originale ci fosse l'arco diretto B → A, occorre interrogare l'insieme degli archi del grafo originale.

```pycon
>>> from dstz.element.adjacency import restrict_adjacency
>>> import numpy as np
>>> reduced = restrict_adjacency(matrix, np.diag([1, 1, 0]))
>>> reduced.tolist()
[[1.0, 0.0, 0.0], [1.0, 1.0, 0.0], [0.0, 0.0, 0.0]]
>>> dstz.decode_adjacency(reduced, frame).value
('B', 'A')
>>> ('B', 'A') in dstz.Graph.from_order(event.value).edges
False

```

## 21.3 Stessi membri, ma ordine diverso {#_1}

Qui si fonde sulle tuple di permutazioni decodificate. `adjacency_rule` riceve anch'essa `Evidence` di distribuzioni di permutazioni: le codifica in matrici di adiacenza per fare l'intersezione sinistra o destra, poi le decodifica in permutazioni e combina le masse; se l'evidenza è già salvata come matrice di adiacenza, occorre prima decodificarla in tuple di permutazioni. Per due rapporti con gli stessi membri e ordine inverso, prima della fusione si deve decidere secondo l'ordine di chi disporre. I due rapporti assegnano tutta la massa rispettivamente ad AB e BA. L'intersezione sinistra dispone i membri comuni secondo l'ordine del lato sinistro, quella destra secondo l'ordine del lato destro. La somma ortogonale di Wang calcola prima i codici di posizione per i membri comuni. L'indice parte da 0; per A il codice di posizione combinato è $\max(0,1)=1$, per B è $\max(1,0)=1$. La regola richiede di scegliere un membro da ciascun gruppo di codici di posizione. Qui c'è un solo gruppo; scegliere A o B produce due permutazioni singole che dividono a metà la massa di questa coppia di rapporti $1\times1$. [Wang, Li e Deng 2024](https://doi.org/10.1016/j.fss.2024.109034)

```pycon
>>> from dstz import Element, Evidence, rps_left_rule, rps_right_rule
>>> from dstz.evpiece import wang_orthogonal_rule, rps_marginal
>>> ab, ba = Element(('A', 'B')), Element(('B', 'A'))
>>> left, right = Evidence({ab: 1.0}), Evidence({ba: 1.0})
>>> for rule in (rps_left_rule, rps_right_rule, wang_orthogonal_rule):
...     print(sorted((''.join(k.value), p) for k, p in rule(left, right).items()))
[('AB', 1.0)]
[('BA', 1.0)]
[('A', 0.5), ('B', 0.5)]

```

Ora si usa una distribuzione di massa per rappresentare un lotto di rapporti, di cui il 70% ordina AB e il 30% ordina BA. Interrogando AB, `pl_sup` somma le masse delle permutazioni con almeno un membro comune all'interrogazione, quindi $0.7+0.3=1$. `pl_oc` richiede anche che l'ordine relativo dei membri comuni coincida; lo soddisfa solo AB, quindi 0.7.

Come si distribuisce la massa delle permutazioni tra i singoli candidati? Per una permutazione di lunghezza 2, `orness` è il peso del primo classificato. Con 0.5 i due si dividono la massa. Con 0.7, A è primo in AB e secondo in BA, e il punteggio risultante è $0.7\times0.7+0.3\times0.3=0.58$. Qui la proporzione dei rapporti e il peso di posizione coincidono per caso: la prima viene dai dati, il secondo è specificato dal decisore.

```pycon
>>> reports = Evidence({ab: 0.7, ba: 0.3})
>>> scores = dstz.rps_measures('AB', reports)
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.7)
>>> [round(rps_marginal(reports, orness=t)[Element('A')], 2) for t in (0.5, 0.7)]
[0.5, 0.58]

```

## 21.4 Da punteggi ripetuti alla classifica {#scores}

Nelle sezioni precedenti l'input erano permutazioni già ordinate; qui l'input è una serie di punteggi, e l'ordine va prima generato dai dati, mentre il numero di valutazioni ricevute dai candidati non è lo stesso. `sample_rankings` calcola per ogni candidato con almeno due valutazioni la media campionaria e l'errore standard $s/\sqrt n$, dove $s$ è la deviazione standard campionaria e $n$ il numero di valutazioni. Attorno alla media, con l'errore standard come deviazione standard, estrae in modo indipendente punteggi normali per ciascun candidato, ordina dal punteggio più alto al più basso e stima la massa con la frequenza di comparsa di ciascuna permutazione; a parità di punteggio conserva l'ordine di iterazione del dizionario dei punteggi. Il valore predefinito è `samples=1000`; con `seed` diversi la sequenza di campionamento cambia e può cambiare la stima delle frequenze quando l'errore standard non è nullo; dato `seed` il risultato è riproducibile. Restituisce la coppia `(evidenza sulle permutazioni, dizionario degli errori standard)`. In questo esempio le valutazioni ripetute sono identiche, l'errore standard è zero e il primo giudice ottiene AB ogni volta. Il secondo giudice ha dato solo una valutazione a B, non può stimare l'errore standard di B e genera quindi solo la permutazione singola A.

```pycon
>>> from dstz.evpiece import sample_rankings, fuse_rankings
>>> one = sample_rankings({'A': [9, 9], 'B': [6, 6]}, seed=1)
>>> two = sample_rankings({'A': [8, 8], 'B': [10]}, seed=2)
>>> combined, reliability = fuse_rankings([one, two], 'AB')
>>> reliability, next(iter(combined)).value
({0: 1.0, 1: 0.75}, ('A',))

```

`fuse_rankings` assegna di default metà del peso alla copertura e metà alla precisione: la copertura è il numero di candidati validi diviso il numero di candidati della cornice, dove candidati validi sono quelli con almeno due valutazioni. Prima, per ogni fonte, si prende la media aritmetica degli errori standard dei candidati validi di quella fonte, indicata con $\bar e_i$; poi tra le fonti si prendono $e_{\max}=\max_i\bar e_i$ e $e_{\min}=\min_i\bar e_i$. Quando $e_{\max}=e_{\min}$, la precisione di tutte le fonti è posta a 1; altrimenti $p_i=(e_{\max}-\bar e_i)/(e_{\max}-e_{\min})$ (il minimo errore standard condiviso ottiene precisione 1, il massimo 0). I due giudici hanno lo stesso errore standard medio, quindi la precisione è posta a 1 per entrambi. Il primo copre due candidati e ha affidabilità 1. Il secondo ne copre uno solo, con affidabilità $(1/2+1)/2=0.75$. Si esegue l'intersezione sinistra dall'affidabilità più alta alla più bassa; AB e A hanno solo il membro comune A, quindi il risultato è A.

**Esercizio.** Aggiungi un'altra valutazione pari a 10 a B per il secondo giudice. Ora le due classifiche sono rispettivamente AB e BA, con affidabilità 1 per entrambe. Esegui di nuovo scambiando l'ordine degli input e verifica come, a parità di affidabilità, l'intersezione sinistra conservi l'ordine dato dal giudice che compare per primo nell'input. [Codice sorgente della fusione dei punteggi](../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

Resta irrisolto il giudizio stesso: la matrice registra quali due stazioni sono collegate, non lo stato in cui si trova una stazione; due registrazioni sullo stesso grafo possono avere vertici e archi del tutto identici e giudizi diversi, e di questo si occupa l'unità 22.

## 21.5 Risorse correlate {#resources}

Si usa [`itertools.permutations` di Python](https://docs.python.org/3/library/itertools.html#itertools.permutations) per enumerare `permutations("ABC", 2)`. Si codificano e poi si decodificano i sei risultati, controllando la differenza tra AB e BA nella matrice.

## 21.6 Riferimenti bibliografici (References) {#references}

1. Ruolan Cheng et al. (2026). [Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569). *Chinese Journal of Aeronautics*, 104569.
2. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
3. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).

[Unità successiva: caratteristiche del grafo e ragionamento sui pattern](patterns.md) · [Percorso di studio](index.md)
