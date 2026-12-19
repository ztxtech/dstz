# 17 Ipotesi gerarchiche e combinazione sparsa

!!! abstract "Punti chiave del capitolo"
    - **Problema**: Quando gli elementi focali ammessi sono solo 7, la congiunzione può evitare di accumulare termine per termine?
    - **Guida**: Quale struttura devono avere gli elementi focali ammessi perché l'intersezione non cada fuori dalla famiglia? Quanti nodi (più l'insieme vuoto) bastano a coprire tutte le intersezioni? La massa di un'intersezione può essere accumulata in un'unica passata lungo l'albero?
    - **Metodo**: Scrivere la famiglia ammessa come nodi di un albero, a due a due annidati o disgiunti, chiusi per intersezione, e accumulare lungo la catena degli antenati per ottenere $m_{\cap}(X)$.
    - **Confini**: Il rapporto stesso deve essere un nodo; un rapporto trasversale fa fallire la formula sui nodi; tornando all'intersezione a coppie il numero di coppie è il quadrato del numero di nodi, mentre la formula sull'albero è lineare.

**Struttura del capitolo**

```mermaid
mindmap
  root((Ipotesi gerarchiche e combinazione sparsa))
    17.1 Controllo delle intersezioni
      Chiusura per intersezione
      16 sottoinsiemi compressi in 7 nodi più l'insieme vuoto
    17.2 Accumulo lungo la catena degli antenati
      Tre moltiplicazioni e due addizioni o sottrazioni
      Valori cumulati trasmessi lungo l'albero
    17.3 Rapporti trasversali
      Relazione di annidamento mancante
      Contributo della formula pari a 0
    Confini e costi
      Il rapporto deve essere un nodo
      La modifica dell'albero richiede ricalcolo
```

### Ripasso dei capitoli precedenti

L'unità 16 registra letture e stati dell'apparecchiatura in un modello di suggerimento: normale 0.8 corrisponde all'insieme di risposte $\{A,B\}$, bloccato 0.2 a $\{A,B,C\}$; sommando le probabilità degli stati che corrispondono allo stesso insieme di risposte si ottiene la massa, quindi $\operatorname{Bel}(\text{nord})=0.8$ e $\operatorname{Bel}(A)=0$. L'unità 4 moltiplica a coppie gli elementi focali di due rapporti e aggrega per intersezione: il radar attribuisce 0.6 a pioggia e 0.4 all'insieme completo, la stazione a terra 0.3 a sereno e 0.7 all'insieme completo; i quattro prodotti si raggruppano in insieme vuoto 0.18, pioggia 0.42, sereno 0.12 e insieme completo 0.28, e in condizione di compatibilità si divide per $1-K=0.82$. La funzione comune dell'unità 2 $Q(S)=\sum_{T\supseteq S}m(T)$ somma le masse degli elementi focali che contengono $S$, trasformando la congiunzione non normalizzata in una moltiplicazione termine per termine in $Q$.

Queste operazioni richiedono per definizione di intersecare a coppie gli elementi focali dei due lati; la rappresentazione $Q$ dell'unità 2 riesce a ridurre la congiunzione a una moltiplicazione termine per termine, ma deve comunque elencare $2^n$ sottoinsiemi. Il powerset di quattro stazioni ha $2^4=16$ sottoinsiemi, e anche se gli ammessi sono solo l'insieme completo, la zona nord, la zona sud e i quattro singoletti, in tutto 7, l'accoppiamento diretto genera comunque 49 coppie tra 7 elementi focali senza controllare se ogni intersezione resta nella famiglia ammessa; il problema di scala lasciato dall'unità 16 cresce con l'aumentare delle apparecchiature. Quale struttura deve avere la famiglia ammessa perché le intersezioni non escano dalla famiglia e se in questa struttura la massa di ciascuna intersezione possa evitare l'accumulo a coppie non aveva ancora risposta.

### Limiti precedenti

- **Accoppiamento a coppie necessario**: la congiunzione è definita sul powerset e non include il controllo della famiglia ammessa; il powerset di quattro stazioni ha $2^4=16$ elementi, mentre gli ammessi sono solo l'insieme completo, la zona nord, la zona sud e i quattro singoletti, in tutto 7; applicando direttamente la definizione si accoppiano 7 elementi focali, per 49 coppie.
- **Anche la tabella richiede l'accoppiamento**: verificare la chiusura per intersezione è solo una ricerca in tabella, ma il costo resta nell'accoppiamento e cresce con il quadrato del numero di elementi focali; con quattro stazioni le 49 coppie si possono ancora controllare riga per riga, ma raddoppiando il numero di elementi focali le coppie quadruplicano.
- **Condizioni non determinate**: non esisteva un criterio per stabilire quale struttura debba avere la famiglia ammessa perché le intersezioni non ne escano; con quattro stazioni i 7 nodi potevano essere verificati solo controllando a coppie 49 intersezioni, e non era definito se in questa struttura la massa di ogni intersezione potesse evitare l'accumulo a coppie.

### Intuizione di questa unità

- **Nodi dell'albero**: si scrive ogni insieme della famiglia ammessa come un nodo dell'albero con tutte le sue foglie; due nodi qualsiasi o uno contiene l'altro, oppure sono disgiunti; nel primo caso l'intersezione è il nodo più piccolo, nel secondo è l'insieme vuoto (17.1).
- **Chiusura**: la chiusura per intersezione resta dentro questi 7 nodi e l'insieme vuoto, comprimendo 16 sottoinsiemi in 7 nodi più l'insieme vuoto; un albero binario completo con $n$ foglie ha $2n-1$ nodi (un albero in cui ogni nodo interno ha almeno due figli ne ha al più $2n-1$), in relazione lineare con il numero di stazioni.
- **Aggregazione lungo la catena**: sia $Q_i(X)$ la massa dell'$i$-esimo rapporto accumulata lungo la catena degli antenati fino alla radice, inclusa $X$; perché l'intersezione sia esattamente $X$, almeno un lato deve scegliere $X$, sottraendo la sovrapposizione in cui entrambi lo scelgono.
- **Costo sui nodi**: un calcolo si riduce a tre moltiplicazioni e due addizioni o sottrazioni; i valori cumulati del nodo padre si trasmettono lungo l'albero, ogni arco percorre una sola volta, e non compaiono più 49 coppie.

!!! important "Formula chiave"
    $$m_{\cap}(X)=m_1(X)Q_2(X)+m_2(X)Q_1(X)-m_1(X)m_2(X)$$

### Confini e costi

- **Il rapporto deve essere un nodo**: quando il rapporto dice che il pacco è in A o C, $\{A,C\}$ interseca la zona nord ma nessuno dei due contiene l'altro; su $X=\{A\}$ la formula di 17.2 dà 0, mentre nell'esempio di 17.3 il valore effettivo è $0.6\times1=0.6$; una formula scritta per l'albero non può sostituire l'intersezione a coppie.
- **L'albero cambia**: aggiungere una zona o un'associazione tra zone cambia l'insieme dei nodi, quindi chiusura e valori cumulati vanno ricalcolati.
- **Scala**: un albero binario completo con $n$ foglie ha $2n-1$ nodi (un albero generale ne ha al più $2n-1$, più l'insieme vuoto); la formula sui nodi accumula una volta per arco per ogni rapporto, con costo lineare nel numero di nodi; tornando all'intersezione a coppie il numero di coppie è il quadrato del numero di nodi, quindi si passa al campionamento solo per rapporti trasversali o con molti nodi. La sezione 17.3 usa un rapporto trasversale per individuare il passaggio esatto in cui la formula fallisce, e l'unità 18 passa al campionamento per stimare intersezioni e conflitto.

!!! warning "Errore frequente"
    Rapporti trasversali come $\{A,C\}$ non sono annidati con la zona nord; su $X=\{A\}$ la formula di 17.2 dà 0, mentre nell'esempio di 17.3 il valore effettivo è $0.6\times1=0.6$; se la struttura ad albero cambia, chiusura e valori cumulati vanno ricalcolati.
## 17.1 Controllare prima quali intersezioni possono comparire {#_1}

Prima di usare l'albero occorre verificare: intersecando due elementi focali ammessi qualsiasi, il risultato resta nella famiglia? Si rappresenta ogni nodo dell'albero come l'insieme di tutte le foglie nel sottoalbero radicato in quel nodo. Due nodi qualsiasi o uno contiene l'altro, oppure sono disgiunti. Nel primo caso l'intersezione è l'insieme più piccolo, nel secondo l'intersezione è vuota. Quattro stazioni hanno in tutto $2^4=16$ sottoinsiemi; per la congiunzione basta registrare sette nodi e l'insieme vuoto che rappresenta il conflitto.

[![La radice copre tutti i depositi. Il ramo nord contiene A e B, il ramo sud C e D.](../../assets/depots.png){ .lesson-figure }](../../assets/depots.png)

```pycon
>>> from itertools import product
>>> nodes = [frozenset(s) for s in ('ABCD', 'AB', 'CD', 'A', 'B', 'C', 'D')]
>>> intersections = {x & y for x, y in product(nodes, repeat=2)}
>>> len(intersections), intersections == set(nodes) | {frozenset()}
(8, True)

```

Questa proprietà fa restare la congiunzione esatta sempre nella tavola originale. Confrontando il [capitolo 12](https://doi.org/10.1007/978-3-540-44792-4_12) e il [capitolo 18](https://doi.org/10.1007/978-3-540-44792-4_18) dell'antologia, si può prima individuare la famiglia di ipotesi ammesse dagli autori e poi vedere come si usa un albero per accelerare il calcolo. Qui si verifica con la congiunzione sparsa generale il calcolo manuale sull'albero.

## 17.2 Accumulare la massa lungo la catena degli antenati {#_2}

La chiusura garantisce solo che l'intersezione resti nella tavola, ma non dice quanta massa debba ricevere: accoppiando a due a due i 7 nodi restano 49 coppie. Si supponga che due scanner forniscano evidenza in modo indipendente. Il primo dà 0.6 alla zona nord e 0.4 al nodo radice. Il secondo dà 0.5 alla stazione A, 0.2 alla zona sud e 0.3 alla radice. Si calcola il contributo di ogni coppia di elementi focali moltiplicando le masse dei due lati.

- A appartiene sia alla zona nord sia al nodo radice, quindi la massa di A è $(0.6+0.4)\times0.5=0.5$.
- La zona sud interseca la radice dando la zona sud, con massa $0.4\times0.2=0.08$. La zona sud e la zona nord sono disgiunte, con massa di conflitto $0.6\times0.2=0.12$.
- Lo 0.3 che il secondo scanner dà alla radice interseca la zona nord e la radice del primo, dando $0.6\times0.3=0.18$ per la zona nord e $0.4\times0.3=0.12$ per la radice.

In normalizzazione la massa totale delle intersezioni non vuote è $1-0.12=0.88$, quindi la massa di A è $0.5/0.88\approx0.5682$.

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule
>>> root, north, south, a, b, c, d = [Element(set(s)) for s in nodes]
>>> first = Evidence({north: 0.6, root: 0.4})
>>> second = Evidence({a: 0.5, south: 0.2, root: 0.3})
>>> raw = conjunctive_rule(first, second)
>>> [round(raw[k], 3) for k in (a, north, south, root, Element(set()))]
[0.5, 0.18, 0.08, 0.12, 0.12]
>>> round(ds_rule(first, second)[a], 4)
0.5682

```

Per ogni nodo non vuoto $X$, si scrive $Q_i(X)$ come la massa dell'$i$-esimo rapporto accumulata lungo la catena degli antenati fino alla radice, inclusa $X$ stessa. Perché l'intersezione sia esattamente $X$, almeno un lato deve mettere direttamente massa su $X$, mentre l'altro la mette su $X$ o su un suo antenato ($Q$ include già quest'ultimo). Sottraendo la sovrapposizione in cui entrambi lo scelgono si ottiene

$$
m_{\cap}(X)=m_1(X)Q_2(X)+m_2(X)Q_1(X)-m_1(X)m_2(X).
$$

Qui si calcolano solo i nodi non vuoti; la massa di conflitto sull'insieme vuoto va calcolata a parte. Quando la massa totale è 1, $m_{\cap}(\varnothing)=1-\sum_{X \text{ è un nodo}}m_{\cap}(X)$.

```pycon
>>> from dstz import q
>>> for x in (root, north, south, a, b, c, d):
...     u, v = first.get(x, 0.0), second.get(x, 0.0)
...     predicted = u * q(x, second) + v * q(x, first) - u * v
...     assert abs(predicted - raw.get(x, 0.0)) < 1e-12

```

Si trasmette il valore cumulato del nodo padre lungo l'albero dalla radice, e ogni arco viene percorso una sola volta. Le interrogazioni `q` sopra sono comode per il controllo termine per termine; per sfruttare la velocità dell'albero si può memorizzare il risultato del nodo padre. Anche [il problema di calcolo del capitolo 8](https://doi.org/10.1007/978-3-540-44792-4_8) si può leggere così: individuare prima la struttura dell'input e poi stimare quante voci vanno effettivamente calcolate.

## 17.3 Quale passaggio rompe un rapporto trasversale {#_3}

La conclusione di 17.1 si basa sull'annidamento o sulla disgiunzione dei nodi, e la formula di 17.2 lo scrive in ogni termine. Un terzo scanner riferisce che il pacco è in A o C, assegnando tutta la massa a $\{A,C\}$. Questo insieme interseca la zona nord, ma nessuno dei due contiene l'altro. L'intersezione è esattamente $\{A\}$, e nessuno dei due rapporti le assegna massa direttamente. Sostituendo nella formula sopra, la massa diretta su A di entrambi i rapporti è zero, quindi la formula dà zero, mentre il contributo effettivo è $0.6\times1=0.6$. Pertanto non basta controllare che le intersezioni restino nella famiglia ammessa (chiusura per intersezione); tutti gli elementi focali devono essere nodi dello stesso albero, cioè a due a due annidati o disgiunti. Aggiungendo $\{A,C\}$ e l'insieme vuoto ai 7 nodi originali si ottiene ancora una famiglia di 9 insiemi chiusa per intersezione, ma non è una struttura di stratificazione, e la formula fallisce ancora.

```pycon
>>> across = Evidence({Element(set('AC')): 1.0})
>>> first.get(a, 0.0), across.get(a, 0.0), conjunctive_rule(first, across)[a]
(0.0, 0.0, 0.6)

```

A questo punto si può tornare all'[intersezione a coppie](../../api/evpiece/dual.md#dstz.evpiece.dual.conjunctive_rule). Se i nodi rappresentano variabili diverse come tempo e condizioni stradali, si veda l'[eliminazione locale](networks.md), che sfrutta le variabili condivise dai fattori.

Restano irrisolti scala e condizioni: la chiusura è garantita dall'albero, ma appena compare un rapporto trasversale la formula sui nodi deve tornare all'intersezione a coppie; anche il numero di nodi può diventare troppo grande perché la fusione a coppie riesca a finire. Il capitolo successivo passa al campionamento per stimare intersezioni e conflitto.

## 17.4 Risorse correlate {#resources}

[BFTA 2025 Lezione 4 · Modelli grafici e calcolo locale](https://www.bfasociety.org/BFTA2025/index.html#programme) offre dispense pubbliche. Confrontare l'albero delle ipotesi e il grafo delle variabili, scrivendo rispettivamente quale oggetto rappresenta un nodo.

## 17.5 Riferimenti (References) {#references}

1. Jean Gordon, Edward H. Shortliffe (2008). [A Method for Managing Evidential Reasoning in a Hierarchical Hypothesis Space](https://doi.org/10.1007/978-3-540-44792-4_12). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 311–344.
2. Glenn Shafer, Roger Logan (2008). [Implementing Dempster’s Rule for Hierarchical Evidence](https://doi.org/10.1007/978-3-540-44792-4_18). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 449–476.
3. Jeffrey A. Barnett (2008). [Computational Methods for A Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_8). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 197–216.

[Unità successiva: calcolo approssimato e campionamento ad alto conflitto](sampling.md) · [Percorso di studio](index.md)
