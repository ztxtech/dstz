# Costruisci e fondi grafi diretti

[`dstz.element.graph` API](../../../api/element/graph.md)

## Registrare con archi diretti le relazioni tra candidati {#usage-dstz.element.graph.Graph}

[`Graph` · Vedi principio e parametri](../../../api/element/graph.md#dstz.element.graph.Graph)

Se l'osservazione contiene sia relazioni di precedenza sia candidati senza collegamento, si raccolgono separatamente tutti i vertici e gli archi diretti noti.
Nell'esempio c'è un solo arco, ma tutti e tre i vertici sono nel grafo.
Dopo aver incapsulato il grafo come elemento, si può assegnare massa all'intero grafo.

```pycon
>>> from dstz.element.graph import Graph
>>> graph = Graph(['a', 'b', 'c'], [('a', 'b')])
>>> len(graph.edges), sorted(graph.vertices)
(1, ['a', 'b', 'c'])

```

## Verificare se i vertici senza archi vengono conservati {#usage-dstz.element.graph.Graph.\_\_init\_\_}

[`Graph.__init__` · Vedi principio e parametri](../../../api/element/graph.md#dstz.element.graph.Graph.__init__)

Prima di costruire un grafo da una lista di archi si prepara l'elenco completo dei vertici, elencando in particolare i nodi che non compaiono nella lista degli archi.
Nell'esempio è collegato solo a con b; controllando l'insieme dei vertici si ottiene comunque `True`, a indicare che anche c è stato salvato.
Si possono anche registrare separatamente i giudizi dei vertici con `features`. Nella seconda costruzione A ha valore `0`,
B ha valore `0.25` e C non è registrato. Leggendo A si ottiene `0`, distinguibile dalla mancanza di C.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('abc', [('a', 'b')]).vertices == frozenset('abc')
True
>>> dict(Graph('ABC', features={'A': 0, 'B': 0.25}).features)['A']
0

```

## Convertire i passi operativi in dipendenze tra elementi adiacenti {#usage-dstz.element.graph.Graph.from_order}

[`Graph.from_order` · Vedi principio e parametri](../../../api/element/graph.md#dstz.element.graph.Graph.from_order)

Quando l'ordine dei passi è noto, si passano nomi di passo distinti nell'ordine di esecuzione.
L'esempio conferma che prima a poi b equivale a un arco diretto da a a b.
Per nomi di passo con più caratteri si passa una lista, evitando la suddivisione in caratteri.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab') == Graph('ab', [('a', 'b')])
True

```

## Trovare le direzioni concordi in due flussi {#usage-dstz.element.graph.Graph.intersection}

[`Graph.intersection` · Vedi principio e parametri](../../../api/element/graph.md#dstz.element.graph.Graph.intersection)

Prima di confrontare i flussi si unificano i nomi dei passi, poi si prende l'intersezione dei due grafi.
Nell'esempio entrambi i lati hanno a e b, ma la direzione del collegamento è opposta, quindi il risultato coincide con il grafo senza archi che contiene solo quei due vertici.
Per stabilire se non ci sono passi comuni occorre controllare l'insieme dei vertici.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab').intersection(Graph.from_order('ba')) == Graph('ab')
True

```

## Raccogliere i passi comparsi in più record {#usage-dstz.element.graph.Graph.union}

[`Graph.union` · Vedi principio e parametri](../../../api/element/graph.md#dstz.element.graph.Graph.union)

Quando si ordinano due flussi parziali, si mettono in grafi distinti i vertici e gli archi osservati da ciascuno, poi si prende l'unione.
Nell'esempio entrambi i vertici isolati vengono conservati e il risultato coincide con il grafo che contiene solo a e b.
Per inferire anche relazioni di precedenza servono evidenze aggiuntive per aggiungere archi.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('a').union(Graph('b')) == Graph('ab')
True

```

## Implementazione interna

Queste funzioni di supporto sono fornite per leggere il codice sorgente e per il debug.

### Confrontare giudizi diversi sullo stesso vertice in due grafi {#usage-dstz.element.graph.Graph._merge_features}

[`Graph._merge_features` · Vedi principio e parametri](../../../api/element/graph.md#dstz.element.graph.Graph._merge_features)

Quando si chiama l'intersezione o l'unione di grafi si passa una regola per gestire i valori dei due lati. Un valore presente da un solo lato si conserva direttamente,
e un vertice senza valore assegnato da nessuno dei due resta assente.

```pycon
>>> from dstz import Graph
>>> a = Graph('x', features={'x': 1})
>>> b = Graph('x', features={'x': 0})
>>> dict(a.intersection(b, feature_rule=lambda node, x, y: min(x, y)).features)
{'x': 0}

```
