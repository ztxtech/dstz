# Insiemi, permutazioni, grafi e backend numerici

Con gli stessi tre atomi A, B e C, un insieme può esprimere quali membri sono presenti, una permutazione può esprimere anche l'ordine e un grafo può esprimere biforcazioni e confluenze. Si determina prima il significato di ciascun elemento focale, poi si sceglie l'operazione tra elementi focali e infine si decide come gestire un risultato vuoto.

## Ogni elemento focale ha la propria tavola di verità

Due sensori monitorano tre interruttori A, B e C. Il primo record sa solo che uno tra A e B è acceso, mentre il secondo conferma che A e B sono entrambi accesi. Entrambi i record escludono C. Scrivere solo gli interruttori coinvolti `{A, B}` perderebbe la differenza tra i due record.

[![La riga “A o B” ha caratteristiche (0, 0, −1) e massa 0.2. La riga “A e B” ha caratteristiche (+1, +1, −1) e massa 0.8.](../assets/features.png){ .lesson-figure }](../assets/features.png)

Secondo la convenzione ternaria bilanciata della sezione 2.4 di [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913), `−1` indica falso, `0` indica mezzo vero e `1` indica vero. Quando si sa solo che un giudizio non ha raggiunto `1`, restano due possibilità, `0` e `−1`. L'esempio seguente affianca lo stato ancora da distinguere della tabella 2 e lo stato di comparsa simultanea dell'equazione (14).

| Record | A | B | C | Massa assegnata all'intero record |
| --- | ---: | ---: | ---: | ---: |
| A, B da distinguere | 0 | 0 | −1 | 0.2 |
| A, B accesi insieme | 1 | 1 | −1 | 0.8 |

In un insieme di grafi casuali, ogni riga è un grafo. Qui si usa lo stesso insieme di vertici, mentre `features` registra i giudizi di quella riga. Modificando il valore di qualsiasi vertice si può assegnare massa separatamente a quel grafo. I vertici non osservati possono omettere le caratteristiche, mentre uno `0` esplicito ha un significato proprio.

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, ternary_features
>>> either = Graph("ABC", features=ternary_features("ABC", {"A", "B"}))
>>> both = Graph("ABC", features={"A": 1, "B": 1, "C": -1})
>>> readings = Evidence({Element(either): 0.2, Element(both): 0.8})
>>> [(dict(k.value.features)["A"], m) for k, m in readings.items()]
[(0, 0.2), (1, 0.8)]

```

`ternary_features` converte gli elementi focali insiemistici secondo il modello di credenza trasferibile (TBM). I membri di un elemento focale con un solo atomo prendono `1`, quelli di un elemento focale con più atomi prendono `0`, mentre le altre proposizioni del quadro prendono `−1`. Per esprimere la «comparsa simultanea», si fornisce la riga direttamente come in `both`.

La prima riga dell'equazione (14) del paper mantiene anche C come mezzo vero, con codifica `(0, 0, 0)`. Proiettando questa riga insieme alla seconda sull'insieme, si vede che massa `0.2` è assegnata a `{A, B, C}`.

```pycon
>>> from dstz.evpiece import ternary_mass
>>> pending = Graph("ABC", features=ternary_features("ABC", set("ABC")))
>>> original = Evidence({Element(pending): 0.2, Element(both): 0.8})
>>> ternary_mass(original) == {Element(set("ABC")): 0.2, Element(set("AB")): 0.8}
True

```

L'intersezione dei grafi decide quali vertici e archi conservare. `feature_rule` specifica come combinare due giudizi su un vertice comune. Qui, solo in questo esempio, si conviene di prendere il minimo dei due giudizi. Dopo l'intersezione del primo record con il secondo, A e B conservano ancora valori intermedi. `graph_rule` somma le masse degli stessi risultati.

```pycon
>>> from functools import partial
>>> operation = partial(Graph.intersection, feature_rule=lambda node, x, y: min(x, y))
>>> result = graph_rule(readings, Evidence({Element(either): 1.0}), operation)
>>> result == {Element(either): 1.0}
True
>>> sensor = Graph("ABC", features={"A": 0.35, "B": -0.1})
>>> dict(sensor.features)["A"]
0.35

```

L'operazione riceve il vertice, il valore sinistro e quello destro, così vertici diversi possono avere regole proprie. Per scegliere la regola in base all'elemento focale, in `operation` di `graph_rule` si possono leggere i `features` dei due grafi e poi chiamare l'intersezione o l'unione dei grafi. Se entrambe le parti danno valori diversi senza una regola specificata, viene sollevata una `ValueError`. Quando il valore è fornito solo da un lato, il risultato conserva quel valore se mantiene il vertice.

Le caratteristiche a virgola mobile possono registrare misure continue. Se l'osservazione è di per sé un intervallo e entrambi gli estremi hanno incertezza, si può usare [l'integrazione della densità sugli elementi focali intervallo](evidence.md#interval-evidence).

### Calcolare la plausibilità con registrazioni a tre valori

Nella tabella 5 del paper, A e B indicano rispettivamente il rilevamento di cricche e di difetti del rivestimento. I due campi delle cinque classi di registrazioni usano `1`, `−1` e `0` per indicare rilevato, escluso e risultato in sospeso. Ogni riga ha la propria probabilità. Per calcolare la plausibilità di una cricca, si possono mettere in un insieme i campi con valore `0` o `1` di ogni riga e poi sommare le probabilità per insiemi uguali.

```pycon
>>> from dstz import Element, Evidence, Graph, pl
>>> from dstz.evpiece import ternary_mass
>>> rows = {(1, -1): 0.10, (-1, 1): 0.05, (1, 1): 0.20, (1, 0): 0.25, (0, 0): 0.40}
>>> records = Evidence({Element(Graph("AB", features={"A": x, "B": y})): p
...                     for (x, y), p in rows.items()})
>>> masses = ternary_mass(records)
>>> round(masses[Element({"A", "B"})], 2), round(pl(Element("A"), masses), 2)
(0.85, 0.95)

```

Le ultime tre righe conservano tutte A e B, con massa totale `0.85`. Aggiungendo lo `0.10` che conserva solo A si ottiene `Pl(A) = 0.95`. Questo passo riunisce le tre registrazioni in un unico insieme; quando occorre ancora distinguere un rilevamento da un esito in sospeso, si possono consultare le `records` originali.

Sulle stesse registrazioni si può verificare anche il codice prefisso ternario della tabella 6. In base alla probabilità di comparsa di ogni riga si calcola la lunghezza media del codice, in cifre ternarie per registrazione. Dividendo l'entropia di Shannon in bit per `log₂ 3` si ottiene l'entropia nelle stesse unità.

```pycon
>>> import math
>>> from dstz.math.stat.moment import shannon_entropy
>>> words = {(0, 0): "0", (1, 0): "1", (1, 1): "20", (1, -1): "21", (-1, 1): "22"}
>>> round(sum(p * len(words[row]) for row, p in rows.items()), 2)
1.35
>>> round(shannon_entropy(records) / math.log2(3), 3)
1.288

```

## Lasciare che l'elemento focale decida come intersecare

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, rps_left_rule, rps_right_rule
>>> left = Evidence({Element(("A", "B", "C")): 1.0})
>>> right = Evidence({Element(("C", "A")): 1.0})
>>> next(iter(rps_left_rule(left, right))).value
('A', 'C')
>>> next(iter(rps_right_rule(left, right))).value
('C', 'A')
>>> chain = Graph.from_order(("A", "B", "C"))
>>> shortcut = Graph.from_order(("A", "C"))
>>> chain.intersection(shortcut) == Graph({"A", "C"})
True

```

L'intersezione di grafi conserva vertici e archi comuni. Il primo grafo non ha l'arco `A → C`, quindi dopo l'intersezione restano solo due punti isolati. L'intersezione sinistra di permutazioni invece elimina B, lasciando A e C adiacenti nel risultato. Questa differenza stabilisce che le due intersezioni non sono intercambiabili.

```pycon
>>> first = Evidence({Element(chain): 1.0})
>>> second = Evidence({Element(shortcut): 1.0})
>>> graph_rule(first, second, Graph.union)[Element(chain.union(shortcut))]
1.0
>>> from dstz.evpiece import combine_focals
>>> combined = combine_focals(first, second, Graph.intersection)
>>> combined[Element(Graph({"A", "C"}))]
1.0

```

1. **Come si combinano due elementi focali?** `combine_focals` passa i valori originali di due elementi focali a `operation` e ottiene un risultato per ogni coppia. Nell'esempio sopra si usa `Graph.intersection` per l'intersezione di grafi.
2. **Come si combinano due masse?** [`combine_focals`](../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) moltiplica le masse di ogni coppia di elementi focali e somma i prodotti con lo stesso risultato. Per cambiare il modo di combinare le masse occorre scrivere un'altra funzione di calcolo della massa.

Una coppia di permutazioni può produrre più ordini candidati; `wang_orthogonal_rule` distribuisce in parti uguali il prodotto delle masse di quella coppia tra i candidati. `graph_rule` normalizza per impostazione predefinita sulla somma delle masse dei grafi non vuoti; con `normalize=False` si conserva il conflitto. Un grafo non è vuoto finché ha almeno un vertice.

## Rappresentare le permutazioni con matrici di adiacenza

La diagonale registra quali elementi sono comparsi, mentre la parte fuori diagonale collega solo i due elementi adiacenti. In `A → B → C` si toglie B; la permutazione permette comunque di stabilire che A precede C, quindi limitando ad A e C si deve ricostruire il percorso.

```pycon
>>> from dstz import Element, Evidence, encode_adjacency, decode_adjacency, rps_measures
>>> from dstz.element.adjacency import adjacency_intersection
>>> abc = encode_adjacency("ABC", "ABC")
>>> ca = encode_adjacency("CA", "ABC")
>>> decode_adjacency(adjacency_intersection(abc, ca), "ABC").value
('A', 'C')
>>> decode_adjacency(adjacency_intersection(abc, ca, side="right"), "ABC").value
('C', 'A')
>>> rankings = Evidence({Element(("A", "C")): .7, Element(("C", "A")): .3})
>>> scores = rps_measures("AC", rankings)
>>> scores["pl_sup"], scores["pl_oc"]
(1.0, 0.7)

```

Entrambe le permutazioni contengono A e C, quindi la plausibilità dell'insieme di supporto è 1. Se si richiede anche che l'ordine reciproco coincida, resta solo 0.7.
Dati più gruppi di punteggi, si possono usare [sample_rankings, fuse_rankings e rps_marginal](functions/evpiece/rps.md) per generare evidenza di permutazioni dalle osservazioni, fonderla in base all'affidabilità e poi ripartire la massa per posizione. Qui i punteggi più alti vengono prima. [Cheng et al., definizioni 9–12 e sezione 6.2](https://doi.org/10.1016/j.cja.2026.104569)

## Dedurre l'ordine su un grafo da intervalli di punteggio

Nel primo gruppo gli intervalli di A e B si sovrappongono in 2, mentre il secondo gruppo li separa. `score_evidence` genera evidenza su grafi in base alla sovrapposizione degli intervalli. Qui la freccia va dal punteggio basso a quello alto e `ranking_decision` restituisce il cammino dal basso all'alto.

```pycon
>>> from dstz import eprm, pattern_fusion
>>> from dstz.evpiece import score_evidence, ranking_pattern, ranking_decision
>>> group1 = score_evidence({"A": [1, 2], "B": [2, 3], "C": [4]})
>>> group2 = score_evidence({"A": [1], "B": [2], "C": [3]})
>>> sorted(eprm([group1, group2], ranking_pattern, ranking_decision))
[('A', 'B', 'C')]

```

Per vedere i grafi e le loro masse prima della decisione, si chiama `pattern_fusion([group1, group2], ranking_pattern)`.
La fusione avviene a coppie nell'ordine indicato e ogni passo divide per la massa totale degli eventi non vuoti. In caso di conflitto completo viene sollevata una `ValueError`.
Per le convenzioni specifiche si vedano [Fusione di pattern e decisione](functions/evpiece/eprm.md) e [Zhan et al., sezione 3.5 e algoritmi 1–5](https://arxiv.org/abs/2402.13058v2).

## Estendere l'insieme di grafi casuali con NetworkX

In un insieme di grafi casuali (Random Graph Set, RGS), un grafo è un elemento focale e la massa è assegnata all'intero grafo. Sia `A → B → C` sia `A → C` permettono di raggiungere C da A. Per conservare questa comune relazione di raggiungibilità nel risultato della fusione, basta passare all'`operation` di `graph_rule` una funzione che riceve due grafi e ne restituisce uno.

È possibile installare la dipendenza opzionale NetworkX usata in questo esempio con `python -m pip install networkx`. Aggiungere prima tutti i vertici al grafo diretto e poi gli archi, in modo da conservare i punti isolati e la direzione degli archi. Usare [`transitive_closure`](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_closure.html) per aggiungere archi alle coppie raggiungibili; `reflexive=None` evita di generare cappi.

```pycon
>>> import networkx as nx
>>> from dstz import Element, Evidence, Graph, graph_rule
>>> def reachability(graph: Graph) -> Graph:
...     network = nx.DiGraph()
...     network.add_nodes_from(graph.vertices)
...     network.add_edges_from(graph.edges)
...     paths = nx.transitive_closure(network, reflexive=None)
...     return Graph(paths.nodes, paths.edges, features=graph.features)
...
>>> def common_reachability(left: Graph, right: Graph) -> Graph:
...     return reachability(left).intersection(reachability(right))
...
>>> chain = Graph.from_order(("A", "B", "C"))
>>> shortcut = Graph.from_order(("A", "C"))
>>> first = Evidence({Element(chain): 0.6, Element(shortcut): 0.4})
>>> second = Evidence({Element(shortcut): 0.75, Element(Graph({"D"})): 0.25})
>>> direct = graph_rule(first, second, normalize=False)
>>> reachable = graph_rule(first, second, operation=common_reachability, normalize=False)
>>> target = Element(shortcut)
>>> isolated = Element(Graph({"A", "C"}))
>>> empty = Element(Graph(()))
>>> for result in (direct, reachable):
...     print(f"{result.get(target, 0.0):.2f}",
...           f"{result.get(isolated, 0.0):.2f}",
...           f"{result.get(empty, 0.0):.2f}")
0.30 0.45 0.25
0.75 0.00 0.25

```

Le tre colonne danno nell'ordine la massa grezza del grafo con il solo arco `A → C`, del grafo con i soli due punti isolati A e C e del grafo vuoto.

Nella prima riga le frecce indicano collegamenti diretti. Un arco si conserva solo se si intersecano entrambe le vie dirette, con massa `0.4 × 0.75 = 0.30`. L'intersezione della catena con la via diretta lascia solo due punti isolati, dando `0.6 × 0.75 = 0.45`. Nella seconda riga le frecce indicano raggiungibilità, anche passando per B, quindi la massa di `A → C` è `0.30 + 0.45 = 0.75`.

Il grafo con solo D non ha vertici in comune con nessuno dei due grafi della prima evidenza, quindi i due conflitti valgono `0.25`. Provare a sostituire D con A e rieseguire l'esempio. A quel punto il conflitto di entrambe le righe è nullo e con `reachable.get(Element(Graph({"A"})), 0.0)` si legge lo `0.25` ottenuto dal grafo con il solo vertice A.

Per conservare la relazione di raggiungibilità supportata da una delle due fonti, si può prima sostituire A nella seconda evidenza con la D dell'esempio originale, poi cambiare `intersection` in `union` dentro `common_reachability`.

## Disegnare le relazioni di collegamento

`plot_focals` accetta un'evidenza di permutazioni o un'evidenza di grafi. Ogni elemento focale ha un sottografo, ordinato per massa. Nel primo grafo qui sotto, tra A e B ci sono archi in entrambe le direzioni e D è un punto isolato. L'ultimo elemento focale non ha vertici e conserva il conflitto di 0.1.

```pycon
>>> from dstz import plot_focals
>>> network = Graph("ABCD", [("A", "B"), ("B", "A"), ("B", "C")])
>>> graphs = Evidence({Element(network): 0.55, Element(shortcut): 0.35, Element(Graph(())): 0.1})
>>> drawing = plot_focals(graphs)
>>> len(drawing.axes), len(plot_focals(left).axes)
(3, 1)

```

![Tre elementi focali grafo con masse 0.55, 0.35 e 0.1, che rappresentano rispettivamente un grafo a quattro vertici, una catena e il grafo vuoto.](structured.png)

Si salva con `drawing.savefig("graphs.svg")`. Qui si usano etichette brevi per mostrare grafi piccoli; per reti complesse è opportuno mostrare i grafi a gruppi.

## Quando vale la pena usare array

Se ogni evidenza ha solo pochi elementi focali, è preferibile usare `Evidence` sparso. Se si dispone già di un intero lotto di vettori, con l'ultima dimensione ordinata secondo i sottoinsiemi binari, si può usare la trasformata di Möbius veloce. Nel quadro `["A", "B"]`, gli indici 0, 1, 2 e 3 indicano nell'ordine l'insieme vuoto, A, B e l'insieme completo. I due vettori devono usare lo stesso ordine di atomi.

```pycon
>>> from dstz import get_backend, use_backend
>>> from dstz.math.matrix.transforms import mass_vector, combine_vectors, from_mass_vector
>>> frame = ["A", "B"]
>>> source = Evidence({Element({"A"}): 0.6, Element(set(frame)): 0.4})
>>> with use_backend("numpy"):
...     vector = mass_vector(source, frame)
...     fused = combine_vectors(vector, [0, 0, 0.3, 0.7])
...     print([round(value, 2) for value in fused.tolist()])
[0.18, 0.42, 0.12, 0.28]
>>> result = from_mass_vector(fused, frame, atol=1e-12)
>>> round(result[Element(set())], 2)
0.18
>>> get_backend()
'numpy'

```

Per passare a `torch` o `jax` basta sostituire il nome in `use_backend("numpy")`. Si possono annidare e, uscendo dal blocco di codice, si ripristina l'impostazione precedente. Le dimensioni iniziali di `combine_vectors` possono essere trasmesse per broadcast, mentre la lunghezza dell'asse finale deve coincidere. L'interfaccia ad array conserva il grafo di calcolo; tornando a `Evidence` sparso si usano numeri in virgola mobile di Python.

In `powerset_transform`, `commonality` calcola la somma sui sovrainsiemi e `implicability` la somma sui sottoinsiemi. Entrambe conservano il termine dell'insieme vuoto, quindi il termine di indice zero di `commonality` è la massa totale e quello di `implicability` è il conflitto. La vecchia interrogazione scalare `dstz.q` esclude la massa dell'insieme vuoto; `q(∅)` è la somma delle masse non vuote. Se si mescolano queste due definizioni, la trasformata inversa perde il conflitto.

`belief_transform` calcola in blocco Bel o Pl. Nessuna delle due registra direttamente la massa dell'insieme vuoto; nell'inverso il conflitto si recupera sottraendo dalla massa totale nota il valore dell'insieme completo. La massa totale predefinita è 1; per dati non normalizzati si passa `total_mass`.

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> bounds = belief_transform(fused, domain="plausibility")
>>> [round(value, 2) for value in bounds.tolist()]
[0.0, 0.7, 0.4, 0.82]
>>> restored = belief_transform(bounds, domain="plausibility", inverse=True)
>>> [round(value, 2) for value in restored.tolist()]
[0.18, 0.42, 0.12, 0.28]

```

La trasformata veloce elabora ogni bit una volta e richiede `O(n 2ⁿ)` operazioni e `O(2ⁿ)` memoria per vettore. Con 20 atomi, un vettore in doppia precisione occupa 8 MiB, mentre una matrice quadrata esplicita richiederebbe 8 TiB. Il calcolo reale produce anche array intermedi e gradienti. Con molti atomi si può usare `monte_carlo_conjunctive` per stimare la frequenza delle intersezioni; in caso di conflitto molto elevato un campionamento finito potrebbe non incontrare alcuna coppia compatibile.

## La stessa massa, numeri diversi di stati interni

```pycon
>>> from dstz.math.stat.moment import deng_entropy, rps_entropy, shannon_entropy, nonspecificity
>>> pair = Evidence({Element(("A", "B")): 1.0})
>>> [round(measure(pair), 3) for measure in (shannon_entropy, nonspecificity, deng_entropy, rps_entropy)]
[0.0, 1.0, 1.585, 2.0]

```

Con la massa concentrata su un unico elemento focale, l'entropia di Shannon calcolata per categorie di massa vale 0. Questo elemento focale ha due atomi e la non specificità vale 1 bit. L'entropia di Deng conta tre sottoinsiemi non vuoti, mentre l'entropia RPS conta quattro permutazioni non vuote. Le due danno rispettivamente `log₂ 3` e `log₂ 4`.

`ternary_codes` fornisce lo spazio ternario completo dell'equazione (18), inclusi il falso e il vero totali. Nel calcolo della massima entropia di Deng, le tabelle 3 e 4 del paper enumerano solo le codifiche con almeno una posizione mezzo vera. $n$ proposizioni hanno $3^n-2^n$ codifiche di questo tipo, ciascuna con uguale massa per riga.

```pycon
>>> from dstz import max_deng_codes, ternary_codes
>>> len(list(ternary_codes(2))), len(list(ternary_codes(3)))
(9, 27)
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]
>>> len(list(max_deng_codes(3)))
19

```

Si raccolgono in un insieme gli atomi con valore `0` o `1` in ogni riga. Con due atomi, le ultime tre righe corrispondono tutte a `{A, B}`, quindi questo insieme riceve `3/5`, mentre i due insiemi con un solo atomo ricevono `1/5` ciascuno. Per verificare l'equazione (15) del paper dalle codifiche, si può proiettare la massa ugualmente ripartita tra le righe sugli insiemi e calcolare l'entropia di Deng.

```pycon
>>> frame = "ABC"
>>> codes = list(max_deng_codes(len(frame)))
>>> uniform = Evidence({Element(Graph(frame, features=dict(zip(frame, code)))): 1 / len(codes)
...                     for code in codes})
>>> math.isclose(deng_entropy(ternary_mass(uniform)), math.log2(19))
True

```

### Se si conosce solo il numero di atomi, come si calcola il limite superiore dell'entropia

Se serve solo il limite superiore, basta passare il numero di atomi del quadro di discernimento. `max_deng_entropy` calcola il numero di stati con $3^n-2^n$ dell'equazione (15). `max_rps_entropy` conta per lunghezza di permutazione; entrambe le funzioni evitano il costo di enumerare gli elementi focali.

Prima di confrontare l'entropia misurata con il limite superiore, si uniforma la rappresentazione degli elementi focali e si sommano le masse dello stesso elemento focale. Per esempio, se `Element("A")` e `Element({"A"})` indicano entrambi l'insieme singoletto A e hanno ciascuno massa `0.5`, passando direttamente le due chiavi a `deng_entropy` si ottiene 1 bit. Dopo la fusione A ha massa `1.0` e l'entropia è 0 bit. Anche i singoletti nelle permutazioni vanno scritti in modo uniforme come `Element(("A",))`.

Per esempio, se A, B e C possono comparire in qualsiasi ordine, i tre singoletti di permutazione hanno 1 stato interno ciascuno, i sei di due elementi ne hanno 4 ciascuno e i sei di tre elementi ne hanno 15 ciascuno. In totale $3\times1+6\times4+6\times15=117$, cui corrisponde un'entropia RPS massima di $\log_2 117$ bit. [Maximum Entropy of Random Permutation Set, equazione (19) e tabella 1](https://arxiv.org/abs/2203.11941v1)

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(max_deng_entropy(3), deng_entropy(ternary_mass(uniform)))
True

```

Per vedere quanta massa riceve ciascun elemento focale, su un quadro piccolo si possono chiamare `max_deng_entropy_distribution` o `max_rps_entropy_distribution` in `dstz.math.stat.distribution`.

La pagina successiva introduce [come addestrare un modello di evidenza](learning.md).
