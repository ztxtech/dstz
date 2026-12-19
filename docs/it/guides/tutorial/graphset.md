---
title: Implementazione Python di insiemi di permutazioni casuali (RPS) e insiemi di grafi casuali (RGS)
description: Confronta insiemi, permutazioni e grafi diretti usando registrazioni di consegna dei pacchi. Attraverso gli esempi di intersezione sinistra–destra e di fusione di grafi di DSTZ, osserva come l'ordine delle stazioni e i collegamenti diretti influenzano i risultati.
image: assets/routes.png
---

# 13 Dagli insiemi alle permutazioni e agli insiemi di grafi

!!! abstract "Punti chiave del capitolo"
    - **Problema**: quando le registrazioni portano ordine e collegamenti diretti, gli elementi focali insiemistici non bastano a contenerli.
    - **Guida**: due registrazioni hanno gli stessi membri in ordini diversi; l'intersezione insiemistica riesce ancora a distinguerle? Una volta trasformati gli elementi focali in permutazioni o grafi diretti, come si formano nell'output i membri comuni e gli archi comuni? Dopo aver tolto il grafo vuoto, come si normalizza la massa degli elementi focali rimanenti?
    - **Metodo**: la massa passa a permutazioni e grafi diretti, si intersecano a coppie e si aggrega con la stessa formula.
    - **Confine**: le masse sommano a 1; il costo sta nella scala e nella non unicità della fusione.

**Struttura del capitolo**

```mermaid
mindmap
  root((Dagli insiemi alle permutazioni e agli insiemi di grafi))
    13.1 Intersezione di permutazioni
      Quale ordine si conserva
      Intersezione sinistra e destra
    13.2-13.3 Insiemi di grafi, grafo vuoto ed esercizi di ricerca
      L'intero grafo come elemento focale
      Intersezione per archi diretti comuni
      Grafo vuoto solo quando mancano i vertici
    13.4 Semantica degli archi mancanti
      Un arco non verificato non si può dichiarare assente
      La lettura degli archi mancanti entra nella cornice
    Confini e costi
      La scala cresce con il numero di archi
      Il ritiro è lasciato all'unità 14
```

### Ripasso precedente

L'unità 1 somma le masse degli elementi focali interamente contenuti in un evento per ottenere il limite inferiore $\operatorname{Bel}(A)$, e somma le masse degli elementi focali che intersecano l'evento per ottenere il limite superiore $\operatorname{Pl}(A)$. Nelle unità da 1 a 11 gli elementi focali sono insiemi e i membri non hanno ordine; l'unità 4 moltiplica a coppie gli elementi focali di due corpi di evidenza, aggrega per intersezione, registra come $K$ la massa con intersezione vuota e divide ogni termine non nullo per $1-K$ per normalizzare. L'unità 12 conta $2^k-1$ sottoinsiemi non vuoti per un insieme di dimensione $k$; assegnando tutta la massa a $\{甲,乙\}$ si ottiene l'entropia di Deng $\log_2 3\approx1.585$ bit; per gli eventi ordinati il numero di stati interni diventa invece il numero di tutte le permutazioni parziali non vuote di un evento ordinato di lunghezza $k$, $\sum_{j=1}^k k!/(k-j)!$; A, B, AB, BA sono quattro, e la stessa coppia di atomi dà 2 bit. La sezione 12.6 proietta la distribuzione di massima entropia ordinata sugli insiemi: i due ordini confluiscono nello stesso insieme con masse 0.1, 0.1, 0.8, entropia di Deng 2.1899 bit, una differenza di 0.1320 bit rispetto ai 2.3219 bit della distribuzione di massima entropia insiemistica.

Le permutazioni servivano solo per contare gli stati interni e calcolare l'entropia corrispondente, mentre la fusione di due permutazioni non era definita; l'intersezione insiemistica conserva solo i membri comuni e non dice nulla sull'ordine né su tratti diretti come A→C. Anche un'operazione che prende l'intero grafo come elemento focale e interseca a coppie per archi diretti comuni non era stata definita prima.

### Limiti precedenti

- **Cecità all'ordine**: (A,B,C) e (A,C,B) nella rappresentazione insiemistica diventano entrambi $\{A,B,C\}$; l'intersezione a coppie dà di nuovo solo $\{A,B,C\}$ e non mostra che i due percorsi hanno ordini diversi.
- **La proiezione perde struttura**: [togliere l'ordine](information.md#forget-order) fonde i due ordini in un insieme; l'entropia di Deng proiettata è 2.1899 bit contro 2.3219 bit della distribuzione di massima entropia insiemistica; la differenza di 0.1320 bit è esattamente la divergenza KL della distribuzione proiettata rispetto alla distribuzione insiemistica ottima.
- **Anche gli archi restano inesprimibili**: la seconda registrazione ha l'arco diretto A→C, la prima A→B→C; l'intersezione insiemistica $\{A,C\}$ conserva solo i vertici comuni e non dice nulla su quell'arco.
- **Fusione mancante**: l'unità 12 usa il conteggio delle permutazioni per l'entropia ma non definisce la fusione tra permutazioni; l'intersezione sinistra e destra compaiono in Deng 2022 sugli insiemi di permutazioni casuali e sono adottate in 13.1; la somma ortogonale di Wang, Li e Deng 2024 è menzionata in 13.1 e calcolata nell'unità 21.

| Informazione da conservare | Prima registrazione | Seconda registrazione | Contenuto comune a entrambe |
| --- | --- | --- | --- |
| Stazioni visitate | {A,B,C} | {A,C} | A, C |
| Ordine di comparsa delle stazioni | (A,B,C) | (A,C) | A prima di C |
| Tratti diretti osservati | A → B → C | A → C | Due vertici, zero archi diretti comuni |

[![Entrambi i percorsi visitano A e C, ma solo il secondo ha un arco diretto da A a C.](../../assets/routes.png){ .lesson-figure }](../../assets/routes.png)

Le tre righe della tabella confrontano rispettivamente membri, ordine e tratti diretti; la rappresentazione insiemistica copre solo la prima riga, mentre le altre due sono contenuti che non è in grado di restituire.

### Intuizioni di questa unità

- **Dove sta l'ordine**: conservare tutti gli ordini candidati distribuisce la massa su più output, non più una sola permutazione (si veda l'esempio di somma ortogonale di Wang nell'unità 21); conservarne un solo lato lascia come risultato una sola permutazione, al prezzo che la fusione dipende dall'ordine degli input.
- **Intersezione sinistra e destra**: con (A,B,C) come primo e (C,A) come secondo, le due danno rispettivamente (A,C) e (C,A).
- **Elementi focali grafo**: la catena A→B→C e la biforcazione A→B, A→C hanno gli stessi vertici ma archi diversi, e come elementi focali grafo sono due candidati.
- **Esempio di intersezione di grafi**: A→C compare solo nel grafo biforcato e contribuisce con $0.4\times0.75=0.30$; la catena e il grafo diretto hanno solo vertici comuni e contribuiscono con $0.6\times0.75=0.45$; senza vertici comuni si finisce nel grafo vuoto, $0.6\times0.25+0.4\times0.25=0.25$.
- **Normalizzazione**: il denominatore è 0.75; tolto il grafo vuoto, i grafi con arco diretto valgono 0.40 e il grafo con due vertici isolati vale 0.60; gli esempi di 13.1 e 13.2 usano solo intersezioni a coppie.

!!! important "Conclusione chiave"
    La definizione di intersezione diventa membri comuni ordinati secondo un lato, oppure archi diretti comuni; la formula di accumulo non normalizzata e quella normalizzata per i risultati non vuoti restano invariate.

### Confini e costi

- **Scala**: le permutazioni di lunghezza $k$ senza ripetizioni interne sono $n!/(n-k)!$; per tre atomi gli stati interni passano da 19 a 117 (criterio nella sezione 12.4); su un insieme fisso di vertici, se ogni combinazione di presenza e assenza di $d$ archi è ammessa, le reti candidate sono al massimo $2^d$.
- **Fusione non unica**: l'intersezione sinistra e quella destra danno due risposte, (A,C) e (C,A); prima di usarle va concordata la semantica; il grafo vuoto conta solo quando mancano i vertici, mentre vertici presenti senza archi restano un grafo che può portare massa, e la lettura degli archi mancanti è fissata dalla cornice, che la sezione 13.4 scrive come vincolo.
- **Ritiro**: dopo la fusione, voler ritirare un elemento significa ricavare il precedente dal risultato; resta all'unità 14 con la decomposizione canonica.

!!! warning "Facili trabocchetti"
    Un grafo con vertici presenti ma senza archi non è il grafo vuoto; che un arco mancante vada letto come assente o come non verificato va stabilito nella cornice (13.4); prima di fondere due registrazioni ordinate si deve concordare quale lato conserva l'ordine.
## 13.1 Quale ordine conserva l'intersezione di permutazioni {#_1}

L'ordine è entrato negli elementi focali, e la fusione deve rispondere secondo l'ordine di chi si dispongono i membri comuni. L'insieme di permutazioni casuali (Random Permutation Set, RPS) assegna massa agli eventi ordinati. Su una cornice con $n$ atomi, le permutazioni di lunghezza $k$ senza ripetizioni interne sono $n!/(n-k)!$. L'intersezione sinistra e quella destra conservano solo i membri comuni: la sinistra segue l'ordine della prima registrazione, la destra quello della seconda. Se si cambia la seconda registrazione in (C,A), che risultati danno le due operazioni?

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, rps_left_rule, rps_right_rule
>>> original = Evidence({Element(("A", "B", "C")): 1.0})
>>> other = Evidence({Element(("C", "A")): 1.0})
>>> next(iter(rps_left_rule(original, other))).value
('A', 'C')
>>> next(iter(rps_right_rule(original, other))).value
('C', 'A')

```

Se la prima registrazione fissa l'ordine di partenza e la seconda specifica solo le stazioni da conservare, con l'intersezione sinistra si ottiene (A,C). Se i due ordinamenti contano ugualmente, scambiare gli input non dovrebbe cambiare il risultato a caso, e occorre considerare altre operazioni. Wang, Li e Deng studiano un'altra somma ortogonale; l'implementazione di DSTZ distribuisce la massa di una coppia di input tra più ordini candidati. Prima si stabilisce se il problema ammette più output, poi si sceglie l'operatore concreto. [Deng 2022](https://doi.org/10.15837/ijccc.2022.1.4542) · [Wang, Li e Deng 2024](https://doi.org/10.1016/j.fss.2024.109034)

## 13.2 Il punto di partenza di GraphSet: l'intero grafo come elemento focale {#graphset}

Le permutazioni danno solo un ordine lineare; davanti a una biforcazione occorre cambiare elemento focale: una smistatrice invia il pacco da A a B o a C, e il diagramma di flusso si biforca. Si scrive il modello come $G=(V,E)$, dove $V$ è l'insieme delle stazioni e $E$ l'insieme degli archi diretti. L'insieme di grafi casuali (Random Graph Set, RGS) assegna massa a ogni grafo candidato. Due grafi con gli stessi vertici possono comunque avere archi che portano informazione diversa.

```pycon
>>> chain = Graph.from_order(("A", "B", "C"))
>>> fork = Graph("ABC", [("A", "B"), ("A", "C")])
>>> chain.vertices == fork.vertices, chain.edges == fork.edges
(True, False)
>>> scan = Evidence({Element(chain): 0.6, Element(fork): 0.4})
>>> direct = Graph.from_order(("A", "C"))
>>> check = Evidence({Element(direct): 0.75, Element(Graph({"D"})): 0.25})
>>> raw = graph_rule(scan, check, normalize=False)
>>> isolated, empty = Graph("AC"), Graph(())
>>> [round(raw[Element(g)], 3) for g in (direct, isolated, empty)]
[0.3, 0.45, 0.25]

```

Supponiamo che i grafi candidati delle due registrazioni assumano valori indipendenti: la massa congiunta di ogni coppia di grafi è il prodotto delle due masse. Di default l'intersezione di grafi conserva solo vertici comuni e archi diretti comuni. A→C compare solo nel grafo biforcato e contribuisce con $0.4\times0.75=0.30$. La catena e il grafo diretto hanno solo vertici comuni e contribuiscono con $0.6\times0.75=0.45$. Il grafo con il solo D non ha vertici comuni con nessuno dei due candidati, e la massa del grafo vuoto è $0.6\times0.25+0.4\times0.25=0.25$. Il grafo con i soli due vertici isolati A, C è ancora un grafo non vuoto. Tolto il grafo vuoto, i grafi con l'arco diretto A→C valgono $0.30/0.75=0.40$.

```pycon
>>> normalized = graph_rule(scan, check)
>>> round(normalized[Element(direct)], 3), round(normalized[Element(isolated)], 3)
(0.4, 0.6)
>>> chain.intersection(direct) == isolated
True
>>> Graph.from_order(("A", "C")) == isolated
False

```

Le ultime due righe mostrano l'effetto dell'ordine delle operazioni. Trasformando prima la permutazione in catena e poi cercando gli archi diretti comuni, A e C non sono collegati; se invece si fa prima l'intersezione sinistra di permutazioni tra (A,B,C) e (C,A) e poi si trasforma in catena, si ottiene una catena con l'arco diretto A→C, diversa dal grafo con vertici isolati. Quell'arco significa ormai «adiacenti dopo il filtro». [Esempio NetworkX che passa alla relazione di raggiungibilità](../structure.md) darebbe una terza interpretazione.

## 13.3 Articoli, implementazione e problemi ancora da studiare {#_2}

Le intersezioni sinistra/destra di 13.1 e l'intersezione di grafi di 13.2 usano solo l'operatore di fusione; la definizione dell'operatore e le convenzioni di questo pacchetto vanno completate qui. Il preprint di Zhan, Li e Deng discute diversi tipi di evidenza con operazioni di pattern. Leggendo le equazioni (21)–(22) e l'algoritmo 1 della sezione 3.5, prima si annota come una coppia di pattern produce l'output. Poi si leggono le sezioni 4.2 e 4.3 per verificare come grafi e operazioni su grafi entrano in questo quadro. Qui si usa fissata la versione v2. [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2)

La classe [Graph](../../api/element/graph.md#dstz.element.graph.Graph) di DSTZ usa grafi diretti semplici senza cappi. Gli esempi sopra usano solo vertici e archi. Se vertici e archi sono identici ma le registrazioni danno giudizi diversi sullo stato degli interruttori, si può allegare a ciascun elemento focale grafo [la propria tavola di verità](../structure.md). Qui si continua con grafi senza caratteristiche: le operazioni predefinite prendono vertici comuni e archi comuni, e il grafo conta come vuoto solo se mancano i vertici; passando a una $f$ personalizzata, commutatività e associatività vanno confermate dal chiamante. Sia $f$ un'operazione che restituisce un grafo per ogni coppia di input; la massa grezza è

$$
u(G)=\sum_{f(G_1,G_2)=G}m_1(G_1)m_2(G_2).
$$

La massa del denominatore di normalizzazione è la somma delle masse grezze di tutti i grafi con vertici. Così il denominatore dell'esempio è esattamente 0.75. Si può entrare da [uso della combinazione di grafi](../functions/evpiece/dual.md#usage-dstz.evpiece.dual.graph_rule) in [graph_rule](../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule), e poi vedere [Graph.intersection](../../api/element/graph.md#dstz.element.graph.Graph.intersection) e [combine_focals](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals). Il confronto tra la notazione del denominatore nell'articolo originale e le convenzioni di questo pacchetto è in [note di riproduzione](../../development/validation.md).

**Esercizio di ricerca 1.** Supponiamo che non ci siano caratteristiche sui vertici: dimenticare tutti gli archi dopo l'intersezione predefinita è uguale a dimenticare prima gli archi e poi fare l'intersezione insiemistica? Scrivendo la proiezione come $\rho(G)=V(G)$, si ha

$$
\rho(G_1\cap G_2)=\rho(G_1)\cap\rho(G_2).
$$

Si sommano le masse dei grafi che corrispondono allo stesso insieme di vertici; anche il grafo vuoto e l'insieme vuoto si corrispondono. Perciò, quando la massa totale dei risultati con vertici non vuoti è positiva, i due ordini di calcolo danno lo stesso corpo di evidenza insiemistico normalizzato. Il prezzo è non poter più rispondere alla domanda sugli archi diretti.

**Esercizio di ricerca 2.** Si può conservare solo la probabilità di comparsa di ciascun arco? Su un insieme fisso di vertici, siano due archi $e_1,e_2$. A assegna metà della massa al grafo con entrambi gli archi e metà a quello senza nessuno dei due. B assegna metà al grafo con solo il primo arco e metà a quello con solo il secondo. In entrambe le distribuzioni la probabilità di comparsa di ciascun arco è 0.5. La probabilità che i due archi compaiano insieme è 0.5 in A e 0 in B.

```pycon
>>> first, second = ("A", "B"), ("B", "C")
>>> together = Evidence({Element(chain): 0.5, Element(Graph("ABC")): 0.5})
>>> apart = Evidence({Element(Graph("ABC", [edge])): 0.5 for edge in (first, second)})
>>> for source in (together, apart):
...     events = [{first}, {second}, {first, second}]
...     print([sum(w for g, w in source.items() if edges <= g.value.edges) for edges in events])
[0.5, 0.5, 0.5]
[0.5, 0.5, 0]

```

Questo calcolo tratta ogni grafo come un candidato completo; l'evento è «il grafo candidato contiene l'arco specificato». Se la registrazione viene da uno scanner che ha controllato solo parte dei tratti, come si devono intendere gli archi mancanti?

## 13.4 Esercizio di ricerca 3: un arco non verificato si può dichiarare assente? {#partial-graphs}

La domanda lasciata alla fine di 13.3 è se un arco mancante vada letto come assente o come non verificato; questa sezione la scrive come vincolo nella cornice. Si fissano ancora A, B, C, ammettendo solo i due archi precedenti. Il primo scanner conferma A→B e non ha controllato B→C. Si elencano prima le reti complete compatibili con la sua registrazione. Sia il grafo con il solo A→B sia la `chain` con entrambi gli archi soddisfano il requisito. Se lo scanner riportasse anche esplicitamente che B→C non esiste, resterebbe solo il primo grafo.

```pycon
>>> from dstz import bel, pl, ds_rule
>>> from dstz.evpiece import conflict_mass
>>> only_first = Graph("ABC", [first])
>>> only_second = Graph("ABC", [second])
>>> unchecked = Evidence({Element({only_first, chain}): 1.0})
>>> absent = Evidence({Element({only_first}): 1.0})
>>> has_second = Element({only_second, chain})
>>> [(float(bel(has_second, m)), float(pl(has_second, m))) for m in (unchecked, absent)]
[(0.0, 1.0), (0.0, 0.0)]

```

Quando B→C non è verificato, tra i due grafi candidati solo `chain` contiene quell'arco. L'elemento focale interseca `has_second`, ma non è completamente contenuto nell'evento; quindi il limite inferiore è 0 e quello superiore è 1. Escluso esplicitamente B→C, l'intersezione tra elemento focale ed evento è vuota e entrambi i limiti sono 0.

Il secondo scanner conferma solo B→C. È compatibile con la registrazione precedente e completamente in conflitto con la seconda. Intersecando direttamente gli archi disegnati dai due scanner si ottengono tre vertici isolati.

```pycon
>>> seen_second = Evidence({has_second: 1.0})
>>> ds_rule(unchecked, seen_second)[Element({chain})]
1.0
>>> conflict_mass(absent, seen_second)
1.0
>>> only_first.intersection(only_second) == Graph("ABC")
True

```

Qui si usano due livelli di insiemi. `Element(graph)` tratta un grafo come pattern, e l'intersezione di grafi risponde a «cosa è stato disegnato in comune». Gli atomi della cornice esterna sono reti complete; `Element({graph1, graph2})` è un elemento focale che contiene due reti compatibili, e l'intersezione insiemistica risponde a quali reti i due vincoli ammettono in comune. Il secondo caso è il modello finito costruito in questo esercizio. Su un insieme fisso di vertici, se ogni combinazione di presenza e assenza di $d$ archi è ammessa, le reti candidate sono $2^d$. Si provi a registrare i vincoli con due insiemi, «archi confermati» e «archi esclusi». Nella fusione gli archi confermati si uniscono, gli archi esclusi si uniscono; se un arco cade sia nell'insieme dei confermati sia in quello degli esclusi, non esiste rete compatibile. Con ulteriori vincoli di connessione o di assenza di cicli occorre anche verificare se esiste un intero grafo che soddisfi i vincoli.

**Riportare il grafo alla decisione.** Se ciò che lo scanner perde è il numero della fonte del messaggio, i due grafi possono rappresentare ciascuno un'intera relazione di inoltro. Prima si riconoscono le fonti indipendenti in ciascun grafo, poi si pesano i costi dei due scenari. Si provi a calcolare [quando vale la pena cambiare mezzo](lab.md#uncertain-source).

Per vedere come la stessa catena si memorizza come matrice, si può fare [codifica della permutazione](ranking.md#adjacency). Per assegnare un valore punto per punto agli interruttori del grafo, si può fare [caratteristiche del grafo e ragionamento sui pattern](patterns.md).

Restano due tipi di problemi. Il primo è la scala: in 13.4 le reti candidate sono al massimo $2^d$, e con molti archi l'enumerazione non riesce completa; il campionamento può approssimare l'accoppiamento degli elementi focali (unità 18), ma rappresentazione e campionamento delle reti candidate vanno stabiliti a parte. Il secondo è la reversibilità della fusione: dopo aver unito due corpi di evidenza, voler ritirare uno dei due richiede di ricavare il precedente dal risultato, e se ne occupa l'unità 14 con la decomposizione canonica.

## 13.5 Risorse correlate {#resources}

La terza interpretazione menzionata alla fine di 13.2 legge gli archi come raggiungibilità anziché come archi diretti; qui si verifica con un algoritmo già disponibile. Si usa la [chiusura transitiva di NetworkX](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_closure.html) per confrontare diretto e raggiungibile. Prima si prende la chiusura di A → B → C e si elimina B, poi si scambiano i due passi. Quale procedimento lascia A → C?

## 13.6 Riferimenti bibliografici (References) {#references}

1. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).
2. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
3. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.

[Unità successiva: decomposizione canonica, conflitto interno e ritiro dell'evidenza](decomposition.md) · [Percorso di studio](index.md)
