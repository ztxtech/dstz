# 22　Caratteristiche del grafo e ragionamento per pattern

!!! abstract "Punti chiave del capitolo"
    - **Problema**: Due verifiche con vertici e archi identici ma giudizi diversi, se gli elementi focali contengono solo vertici e archi, producono lo stesso grafo e non si riesce a leggere conferma e attesa di distinzione.
    - **Guida**: Un vertice ha solo i due valori vero e falso: può rappresentare ciò che non è ancora distinto? Come mettere il giudizio insieme al grafo dentro l'elemento focale, in modo che lo stesso grafo porti giudizi diversi? Quando si fondono due grafi, con quale regola si combinano i giudizi sui vertici?
    - **Metodo**: L'intero grafo fa da elemento focale e i vertici portano caratteristiche a tre valori: $-1$ falso, 0 mezzo vero, $+1$ vero; l'intersezione dei grafi prende vertici e archi comuni, mentre le caratteristiche si combinano con la regola data dal compito (per esempio minimo o massimo).
    - **Confini**: Lo spazio di codifica ha $3^n$ righe, pari a 27 quando $n=3$; nel calcolo della massima entropia di Deng si escludono le 8 righe con soli $\pm1$, lasciandone 19.

**Struttura del capitolo**

```mermaid
mindmap
  root((Caratteristiche del grafo e ragionamento per pattern))
    22.1 Lo stesso grafo, due tavole di verità
      Caratteristiche a tre valori sui vertici
      Il giudizio scritto nelle caratteristiche dei vertici
    22.2 La condizione di almeno uno 0
      Vincolo della massima entropia di Deng
      27 righe e 19 righe
    22.3 Come le caratteristiche partecipano alla fusione
      Intersezione degli archi comuni
      Regola del minimo o del massimo
    22.4 Dedurre il grafo di ordinamento dagli intervalli di punteggio
      Conteggi e livelli
      Il denominatore nullo non è definito
    Confini
      La regola sulle caratteristiche non è unica
```

### Riepilogo del materiale precedente

L'unità 13 prendeva l'intero grafo diretto come elemento focale e intersecava a coppie due record, conservando solo i vertici comuni e gli archi diretti comuni: il primo record dà alla catena A → B → C massa 0.6 e alla biforcazione A → B, A → C massa 0.4; il secondo dà al grafo diretto con il solo A → C massa 0.75 e al grafo con il solo D massa 0.25. Dopo la congiunzione non normalizzata il grafo diretto ottiene $0.4\times0.75=0.30$, il grafo con i soli due vertici isolati A e C ottiene $0.6\times0.75=0.45$ e il grafo vuoto 0.25; togliendo il grafo vuoto e normalizzando si ottengono rispettivamente 0.40 e 0.60. L'unità 21 scrive invece il cammino come matrice di adiacenza sul quadro ABC: gli 1 sulla diagonale indicano le stazioni comparse e gli 1 altrove gli archi diretti; B → C → A occupa soltanto questa tavola fissa.

Entrambe le rappresentazioni considerano vertici e archi come tutta l'informazione: l'intersezione dei grafi legge che cosa è stato disegnato in comune, mentre la diagonale della matrice di adiacenza registra solo se una stazione è comparsa. Se due verifiche hanno vertici e archi identici e differiscono solo nel giudizio sui vertici (una conferma che entrambi sono aperti, l'altra che sono ancora da distinguere), togliendo le caratteristiche dei vertici i due grafi diventano lo stesso elemento focale, le masse 0.2 e 0.8 si sommano a 1.0 e il giudizio non ha posto nella tavola. Proiettando con la proiezione ternaria solo i vertici di valore 0 o $+1$, entrambi i record cadono nell'insieme $\{A,B\}$, perché C ha valore $-1$ ed è escluso. Mettere il giudizio insieme al grafo dentro l'elemento focale e stabilire come i valori sui vertici rappresentino gli stati intermedi e come si combinino in fase di fusione sono le domande a cui risponde questo capitolo.

### Limiti precedenti

- **Rappresentazione senza giudizio**: l'unità 13 fa contenere il grafo all'elemento focale e l'intersezione prende vertici e archi comuni; l'unità 21 salva il cammino come matrice di adiacenza; nessuna delle due lascia un posto al giudizio sui vertici.
- **Il giudizio non ha posto**: due verifiche con vertici e archi identici, senza caratteristiche, cadono nello stesso elemento focale di grafo e le masse 0.2 e 0.8 si sommano a 1.0; con la proiezione ternaria C è escluso perché vale $-1$ ed entrambe cadono in $\{A,B\}$ (masse in 22.1).
- **Il giudizio non si recupera**: 22.1 cambia 0.8 in 0.3 e l'altro in 0.7: la massa dell'insieme proiettato non cambia e la differenza non si può recuperare.
- **Il record binario non basta**: uno stato intermedio può solo scegliere tra falso e vero e condivide la stessa codifica con il falso o il vero autentico.

### Intuizioni di questa unità

- **Il giudizio si registra con l'elemento focale**: l'elemento focale è determinato insieme dal grafo e da un insieme di caratteristiche dei vertici; i due record diventano due elementi focali diversi, ciascuno con la propria massa.
- **I tre valori accolgono lo stato intermedio**: $-1$ falso, 0 mezzo vero, $+1$ vero; nell'ordine A, B, C, $(0,0,-1)$ e $(1,1,-1)$ sono separati nella codifica.
- **Divisione dei compiti nella fusione**: l'intersezione dei grafi prende sempre vertici e archi comuni, mentre le caratteristiche dei vertici comuni dipendono da una regola data a parte.
- **La soglia si legge**: 22.3 usa minimo o massimo per indicare “entrambi soddisfano” o “almeno uno soddisfa”, e la soglia $t$ si legge direttamente sul valore della caratteristica.
- **Struttura di conteggio interna**: un elemento focale non vuoto $S$ ha $2^{|S|}-1$ scelte interne; sommandole si ottengono le 19 righe del 22.2, pari a $3^3$ meno $2^3$.

!!! important "Conclusione chiave"
    Le caratteristiche a tre valori rendono $(0,0,-1)$ e $(1,1,-1)$ due elementi focali ciascuno con la propria massa; nella fusione l'intersezione dei grafi prende vertici e archi comuni, mentre le caratteristiche dei vertici prendono il valore secondo la regola data dal compito.

### Confini e costi

- **La regola non è unica**: con letture 0 e 0.6, il minimo dà 0 e il massimo 0.6; con soglia 0.5 si giudica rispettivamente non soddisfatto e soddisfatto.
- **Punteggio numerico e modello a intervalli sono diversi**: qui il valore della caratteristica è un punteggio reale e la regola deve essere data dal compito; per rappresentare un intervallo a estremi casuali serve un modello di evidenza a intervalli a parte.
- **L'ordinamento per intervalli si basa sul conteggio**: se il punteggio è solo un intervallo, l'ordine si deduce da conteggi e livelli, e la massa del grafo di ordinamento proviene dal rapporto tra il conteggio del gruppo e il conteggio totale (22.4).
- **Conteggio nullo non definito**: in 22.4 i due candidati hanno intervallo entrambi pari a $[2,2]$, tutte le osservazioni vengono saltate, il denominatore della normalizzazione è zero e il codice solleva `ValueError`.

!!! warning "Errore frequente"
    La regola di fusione non è decisa automaticamente dai dati: prendere il minimo o il massimo cambia la conclusione e va prima concordato dal compito.

## 22.1　Lo stesso grafo, due tavole di verità {#truth}

Per separare “ancora da distinguere” e “confermato” in due elementi focali, si deve prima dare a ogni vertice una coordinata capace di contenere un valore intermedio. Nell'ordine A, B, C si usa $-1$ per il falso, 0 per il mezzo vero e $+1$ per il vero. Nel primo record, quale tra A e B sia aperto è ancora da distinguere: ogni membro dell'elemento focale a più membri si registra come mezzo vero 0, quelli fuori dall'elemento focale come $-1$, e la codifica è $(0,0,-1)$. Il secondo record conferma che entrambi sono aperti, con codifica $(1,1,-1)$. I due grafi hanno gli stessi vertici e archi e caratteristiche dei vertici diverse, quindi si possono conservare come due elementi focali separati. 0.2 e 0.8 sono rispettivamente le masse di questi due elementi focali.

[![The same three vertices support two feature vectors, (0, 0, −1) and (+1, +1, −1).](../../assets/features.png){ .lesson-figure }](../../assets/features.png)

```pycon
>>> from dstz import Element, Evidence, Graph, ternary_features, graph_rule
>>> from dstz.evpiece import ternary_mass
>>> pending = Graph('ABC', features=ternary_features('ABC', {'A', 'B'}))
>>> confirmed = Graph('ABC', features={'A': 1, 'B': 1, 'C': -1})
>>> reports = Evidence({Element(pending): 0.2, Element(confirmed): 0.8})
>>> for key, mass in reports.items():
...     print(tuple(dict(key.value.features)[x] for x in 'ABC'), mass)
(0, 0, -1) 0.2
(1, 1, -1) 0.8
>>> ternary_mass(reports) == {Element(set('AB')): 1.0}
True

```

`ternary_mass` conserva i vertici di valore 0 o $+1$, poi somma le masse proiettate sullo stesso insieme. Entrambi i record si proiettano su AB, con massa totale $0.2+0.8=1$. Prima della proiezione si legge che la massa che conferma entrambi aperti è 0.8. Se la si cambia in 0.3 e l'altra in 0.7, il risultato della proiezione resta lo stesso, quindi dalla massa dell'insieme non si può recuperare questo giudizio.

## 22.2　Quando si richiede almeno uno 0 {#0}

```pycon
>>> from dstz import ternary_codes, max_deng_codes
>>> all_rows = set(ternary_codes(3))
>>> entropy_rows = set(max_deng_codes(3))
>>> len(all_rows), len(entropy_rows), (1, 1, -1) in entropy_rows
(27, 19, False)
>>> entropy_rows == {row for row in all_rows if 0 in row}
True

```

Per registrare lo stato di un interruttore si possono usare tutte le righe di codifica, mentre nel calcolo della massima entropia di Deng solo una parte di esse entra nel conteggio: prima di tutto si deve contare dove sta la differenza. Nel calcolo dello spazio di codifica della massima entropia di Deng, ogni elemento focale non vuoto $S$ corrisponde a $2^{|S|}-1$ scelte interne. Fissato $S$, per ogni $T\subseteq S$ non vuoto si pongono a $+1$ le posizioni di $S\setminus T$, a 0 quelle di $T$, a $-1$ quelle fuori da $S$: si ottengono esattamente $2^{|S|}-1$ righe. Quando $T=\varnothing$, le posizioni dentro $S$ sono tutte $+1$ e quelle fuori da $S$ restano $-1$; queste righe, insieme alla riga tutta $-1$ ($S=\varnothing$), formano esattamente le $2^n$ righe che contengono solo $-1$ e $+1$, e per questo vengono escluse. Prendendo $S=\{A,B\}$, si conservano $(0,0,-1)$, $(0,1,-1)$ e $(1,0,-1)$. Su tutto il quadro a tre elementi, dalle $3^3$ righe si sottraggono le $2^3$ righe con soli $-1$ e $+1$, lasciandone 19. Per registrare lo stato dell'interruttore si possono usare tutte le 27 righe, compresa $(1,1,-1)$. Si vedano l'[articolo sulla codifica ternaria e gli esempi tabellari](../structure.md) e la [derivazione della massima entropia](information.md#maximum).

## 22.3　Come le caratteristiche partecipano alla fusione {#_1}

Una volta fissata l'intersezione della struttura del grafo (vertici comuni e archi comuni), le caratteristiche sui vertici comuni richiedono ancora una regola di fusione concordata a parte. Qui si usano punteggi in virgola mobile: 0.0 è la lettura reale 0, non la codifica “mezzo vero” di 22.1. Due strumenti danno sulla stessa scala ad A i punteggi 0 e 0.6. Si supponga che la condizione di accettazione sia un punteggio almeno pari alla soglia $t$. Se si richiede che entrambi la soddisfino, la condizione equivalente è $\min(x,y)\ge t$. Se basta che almeno uno la soddisfi, la condizione equivalente è $\max(x,y)\ge t$. Qui di seguito si fissa l'intersezione dei grafi e si cambia solo la regola sulle caratteristiche dei vertici comuni.

```pycon
>>> from functools import partial
>>> first = Evidence({Element(Graph('A', features={'A': 0.0})): 1.0})
>>> second = Evidence({Element(Graph('A', features={'A': 0.6})): 1.0})
>>> for rule in (min, max):
...     operation = partial(Graph.intersection, feature_rule=lambda node, x, y: rule(x, y))
...     fused = graph_rule(first, second, operation)
...     key = next(iter(fused))
...     print(dict(key.value.features)['A'], fused[key])
0.0 1.0
0.6 1.0

```

Per esempio, con $t=0.5$, secondo il minimo A non soddisfa la soglia, secondo il massimo A la soddisfa. Entrambe le fusioni hanno solo una coppia di elementi focali di grafo di massa 1, il grafo intersezione contiene A in entrambi i casi, quindi la massa del grafo risultante vale 1 in tutti e due. Il valore 0 della caratteristica qui è il punteggio reale. Per rappresentare un intervallo di misura con estremi casuali serve un [modello di evidenza a intervalli](continuous.md) a parte.

## 22.4　Dedurre il grafo di ordinamento dagli intervalli di punteggio {#eprm}

Quando il punteggio è un solo numero, l'ordine è dato direttamente dalla grandezza; quando ogni candidato ha solo un intervallo, l'ordine va letto con conteggi e livelli. Il modello di ragionamento per pattern dell'evidenza (EPRM) specifica separatamente la regola di fusione degli elementi focali e la regola decisionale basata sul risultato della fusione. Si costruisce prima l'intervallo chiuso con minimo e massimo di ogni punteggio, ottenendo per A $[1,2]$, per B $[2,3]$ e per C $[4,4]$.

Per ogni osservazione si individuano tutti gli intervalli che contengono quel punteggio e si conta una volta ciascun sottoinsieme non vuoto dei candidati corrispondenti. Se il punteggio cade negli intervalli di tutti i candidati, l'osservazione viene saltata. Il punteggio 2 sta sul confine comune di A e B e, comparendo due volte, contribuisce una volta ad A, B e AB. I punteggi 1, 3 e 4 contribuiscono una volta ad A, B e C rispettivamente, quindi cinque osservazioni producono in tutto nove conteggi.

```pycon
>>> from dstz import pattern_fusion, eprm
>>> from dstz.evpiece import score_interval_counts, score_evidence, ranking_pattern, ranking_decision
>>> scores = {'A': [1, 2], 'B': [2, 3], 'C': [4]}
>>> counts = score_interval_counts(scores)
>>> sorted((''.join(sorted(k)), v) for k, v in counts.items())
[('A', 3), ('AB', 2), ('B', 3), ('C', 1)]
>>> group = score_evidence(scores)
>>> sorted((round(p, 4), sorted(k.value.edges)) for k, p in group.items())
[(0.2222, [('A', 'C'), ('B', 'C')]), (0.7778, [('A', 'B'), ('B', 'C')])]

```

I candidati dentro uno stesso gruppo condividono la media di tutte le osservazioni del gruppo, mentre i candidati fuori dal gruppo conservano la propria media. Si dispone in livelli dalla media più bassa alla più alta e si traccia un arco da basso ad alto solo tra livelli adiacenti.

- I gruppi singoli A, B e C conservano le medie originali 1.5, 2.5 e 4, generando la stessa catena A → B → C, con massa complessiva $(3+3+1)/9=7/9$.
- Il gruppo AB ha media combinata $(1+2+2+3)/4=2$. A e B sono a pari merito e puntano ciascuno verso C: questo grafo ha massa $2/9$.

La premessa per ottenere masse dai conteggi è che il conteggio totale sia maggiore di zero. Se ci sono solo i candidati A e B e ciascuno riceve una sola volta il punteggio 2, entrambi gli intervalli chiusi valgono $[2,2]$. Entrambe le osservazioni cadono in tutti gli intervalli e secondo la regola vengono saltate. In questo caso `score_evidence` solleva `ValueError`, perché il denominatore della normalizzazione è zero.

Si aggiunga poi un'evidenza che assegna tutta la massa a A → B → C e si controllino la massa del grafo dopo la fusione e il percorso della decisione.

```pycon
>>> clear = score_evidence({'A': [1], 'B': [2], 'C': [3]})
>>> result = pattern_fusion([group, clear], ranking_pattern)
>>> list(result.values())
[1.0]
>>> sorted(eprm([group, clear], ranking_pattern, ranking_decision))
[('A', 'B', 'C')]

```

`ranking_pattern` confronta prima le occorrenze di ogni arco con quelle dell'arco opposto e conserva solo il verso strettamente prevalente. Se si accoppiano due catene si ottiene ancora la catena originale. Se si accoppia il grafo con pari merito e la catena, A → B, B → C e A → C non hanno archi opposti. In questo grafo aciclico il cammino più lungo dal punto di partenza A al punto di arrivo C è A → B → C, quindi l'operatore di ordinamento scarta l'arco diretto A → C. Le due combinazioni producono lo stesso grafo, con massa $(7/9)\times1+(2/9)\times1=1$. `ranking_decision` legge da questo unico grafo di massa massima il cammino dal punteggio basso a quello alto. Se invece si prende l'intersezione ordinaria tra il grafo con pari merito e la catena, quali archi scompaiono? Si veda il [preprint v2, algoritmi 1–5](https://arxiv.org/abs/2402.13058v2), il [codice dell'operatore di ordinamento](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern) e l'[esercizio sull'intersezione dei grafi](graphset.md).

Restano problemi da entrambi i lati, il conteggio e la semantica: $3^n$ cresce in modo esponenziale con il numero di vertici; il criterio di registrazione (27 righe) e quello di conteggio per l'entropia (19 righe) vanno concordati separatamente; con minimo o massimo le letture sul vertice comune valgono 0 e 0.6 rispettivamente, e la regola non ha una risposta unica. La trattazione del testo si ferma qui; la pagina successiva di esperimento integrato combina solo le rappresentazioni già viste e usa masse, conflitti e decisioni già ottenuti su un bollettino inoltrato.

## 22.5　Risorse correlate {#resources}

Si usi la [riduzione transitiva di NetworkX](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_reduction.html) per controllare il grafo aciclico diretto a tre punti di questo capitolo. Si aggiungano A → B, B → C e A → C e si osservi quale arco si può cancellare mantenendo la raggiungibilità tra una qualunque coppia di vertici.

## 22.6　Riferimenti bibliografici {#references}

1. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
2. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.

[Esperimento integrato　Un bollettino inoltrato](lab.md) · [Percorso di studio](index.md)
