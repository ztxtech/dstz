# Usa operatori di pattern per fondere evidenza e inferire classifiche

[`dstz.evpiece.eprm` API](../../../api/evpiece/eprm.md)

## Fondere un gruppo di rapporti nell'ordine delle fonti {#usage-dstz.evpiece.eprm.pattern_fusion}

[`pattern_fusion` · Vedi principio e parametri](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.pattern_fusion)

Prima si mappano le varie fonti nello stesso spazio di eventi. Usando l'intersezione tra insiemi, nell'esempio B entra in conflitto con A,
quindi tutta la massa rimanente va ad A. L'operatore può non soddisfare la commutatività o l'associatività: il terzo rapporto
si combina con il risultato già normalizzato dei primi due.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import pattern_fusion
>>> first = Evidence({Element({'A'}): 0.25, Element({'B'}): 0.75})
>>> second = Evidence({Element({'A'}): 1.0})
>>> pattern_fusion([first, second], set.intersection) == second
True

```

## Scegliere una regola di decisione per lo stesso risultato di fusione {#usage-dstz.evpiece.eprm.eprm}

[`eprm` · Vedi principio e parametri](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.eprm)

Per evidenze insiemistiche, per default si decide secondo la massima probabilità di scommessa; nell'esempio si usa `criterion` per passare alla massima credenza.
Per evidenze su grafi di ordinamento si passano rispettivamente `ranking_pattern` e `ranking_decision`.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import eprm
>>> source = Evidence({Element({'A'}): 0.8, Element({'B'}): 0.2})
>>> eprm([source, source], set.union, preferences={'criterion': 'bel'}) == {Element({'A'})}
True

```

## Scoprire quali candidati un'osservazione riesce a distinguere {#usage-dstz.evpiece.eprm.score_interval_counts}

[`score_interval_counts` · Vedi principio e parametri](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_interval_counts)

Ogni voce ha come estremi il proprio minimo e il proprio massimo. Nell'esempio il punteggio 2 compare due volte e in entrambe
colpisce insieme A e B, quindi il gruppo formato dai due si accumula due volte. I valori che colpiscono tutte le voci si saltano secondo l'algoritmo 2.

```pycon
>>> from dstz.evpiece.eprm import score_interval_counts
>>> counts = score_interval_counts({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> counts[frozenset('AB')], counts[frozenset('A')]
(2, 3)

```

## Convertire più gruppi di punteggi in un ordine parziale con massa {#usage-dstz.evpiece.eprm.score_evidence}

[`score_evidence` · Vedi principio e parametri](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.score_evidence)

Nell'esempio i tre gruppi di un singolo elemento generano la stessa catena, per un totale di 7. Il gruppo di 2 con A e B uniti dà invece
due archi che puntano entrambi a C. Si può usare `score_interval_counts` per vedere prima le frequenze dei gruppi.

```pycon
>>> from dstz import Element, Graph
>>> from dstz.evpiece.eprm import score_evidence
>>> source = score_evidence({'A': [1, 2], 'B': [2, 3], 'C': [4]})
>>> source[Element(Graph.from_order('ABC'))] == 7 / 9
True

```

## Fondere ordinamenti con direzioni divergenti {#usage-dstz.evpiece.eprm.ranking_pattern}

[`ranking_pattern` · Vedi principio e parametri](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern)

Due grafi sostengono A prima di B e un grafo sostiene la direzione opposta: contandoli insieme resta l'arco da A a B.
In `pattern_fusion` si passano solo due grafi per volta, ogni passaggio restituisce un grafo semplice e i voti del passaggio precedente si azzerano.

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import ranking_pattern
>>> ab, ba = Graph.from_order('AB'), Graph.from_order('BA')
>>> ranking_pattern(ab, ba) == Graph(())
True
>>> ranking_pattern(ab, ab, ba) == ab
True

```

## Estrarre gli ordinamenti locali sostenuti dall'evidenza {#usage-dstz.evpiece.eprm.ranking_decision}

[`ranking_decision` · Vedi principio e parametri](../../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_decision)

Se A e B precedono entrambi C ma non si possono confrontare tra loro, nell'esempio si conservano due percorsi.
Quando più grafi sono ottimali a pari livello, si chiama prima insieme `ranking_pattern`; le voci isolate non danno ordinamento.
Anche per un singolo grafo vincente si filtra per partenza e arrivo, per evitare che archi condivisi da percorsi diversi formino una scorciatoia.

```pycon
>>> from dstz import Element, Evidence, Graph
>>> from dstz.evpiece.eprm import ranking_decision
>>> graph = Graph('ABC', [('A', 'C'), ('B', 'C')])
>>> sorted(ranking_decision(Evidence({Element(graph): 1.0})))
[('A', 'C'), ('B', 'C')]

```

## Implementazione interna

Queste funzioni di supporto sono fornite per leggere il codice sorgente e per il debug.

### Distinguere un grafo senza archi da un grafo vuoto {#usage-dstz.evpiece.eprm._empty_pattern}

[`_empty_pattern` · Vedi principio e parametri](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._empty_pattern)

Se il grafo ha ancora vertici, la fusione generica li conserva. Anche lo scalare 0 è un evento valido.

```pycon
>>> from dstz import Graph
>>> from dstz.evpiece.eprm import _empty_pattern
>>> _empty_pattern(Graph('A')), _empty_pattern(Graph(())), _empty_pattern(0)
(False, True, False)

```

### Escludere gli eventi a massa nulla dalla fusione o dalla decisione {#usage-dstz.evpiece.eprm._pattern_source}

[`_pattern_source` · Vedi principio e parametri](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._pattern_source)

Si controlla prima tutta la distribuzione, per non lasciare che input non validi si annullino più tardi nelle moltiplicazioni e somme.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece.eprm import _pattern_source
>>> source = Evidence({Element(()): 0.0, Element(('A',)): 1.0})
>>> len(_pattern_source(source, lambda order: not order))
1

```

### Trovare l'ultimo passo dei cammini più lunghi a pari lunghezza {#usage-dstz.evpiece.eprm._longest_predecessors}

[`_longest_predecessors` · Vedi principio e parametri](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_predecessors)

Si propaga la distanza in ordine topologico. Se un vertice è raggiungibile attraverso più percorsi di uguale lunghezza, si conservano tutti i predecessori ottimali.

```pycon
>>> from dstz.evpiece.eprm import _longest_predecessors
>>> graph = {'A': {'B', 'C'}, 'B': {'C'}, 'C': set()}
>>> _longest_predecessors('A', graph, 'ABC')['C']
{'B'}

```

### Eliminare le scorciatoie che saltano voci intermedie {#usage-dstz.evpiece.eprm._longest_edges}

[`_longest_edges` · Vedi principio e parametri](../../../api/evpiece/eprm.md#dstz.evpiece.eprm._longest_edges)

Se esiste già un percorso da A a B e poi a C, l'arco diretto verso C viene rimosso. Prima si calcola in ordine topologico
la distanza massima da ogni punto di partenza, poi si risale dai punti di arrivo, evitando di enumerare tutti i percorsi.

```pycon
>>> from dstz.evpiece.eprm import _longest_edges
>>> kept = _longest_edges({('A', 'B'), ('B', 'C'), ('A', 'C')})
>>> sorted(kept)
[('A', 'B'), ('B', 'C')]

```
