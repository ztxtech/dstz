# Conjuntos, permutações, grafos e backend numérico

Com os mesmos três átomos A, B e C, um conjunto expressa que membros existem, uma permutação expressa também a ordem, e um grafo pode expressar bifurcações e convergências. Primeiro determina-se o significado do elemento focal, depois escolhe-se a operação entre elementos focais e, por fim, decide-se como tratar o resultado vazio.

## Cada elemento focal tem a sua própria tabela de verdade

Dois sensores monitorizam três interruptores A, B e C. O primeiro registo só sabe que um de A e B está ligado, e o segundo confirma que A e B estão ambos ligados. Os dois registos excluem C. Se apenas se escreverem os interruptores envolvidos `{A, B}`, perde-se a diferença entre os dois registos.

[![A linha «A ou B» tem características (0, 0, −1) e massa 0.2. A linha «A e B» tem características (+1, +1, −1) e massa 0.8.](../assets/features.png){ .lesson-figure }](../assets/features.png)

Segundo a convenção de base ternária equilibrada da secção 2.4 de [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913), `−1` representa falso, `0` representa meio-verdadeiro e `1` representa verdadeiro. Saber apenas que um juízo não atingiu `1` deixa ainda as duas possibilidades `0` e `−1`. De seguida, o estado por distinguir da tabela 2 e o estado de ocorrência simultânea da equação (14) são colocados no mesmo exemplo.

| Registo | A | B | C | Massa atribuída a todo o registo |
| --- | ---: | ---: | ---: | ---: |
| A, B por distinguir | 0 | 0 | −1 | 0.2 |
| A, B ligados em simultâneo | 1 | 1 | −1 | 0.8 |

Num conjunto de grafos aleatórios, cada linha é um grafo. Aqui usa-se o mesmo conjunto de vértices e registam-se em `features` os juízos dessa linha. Alterar o valor de qualquer vértice permite atribuir massa a este grafo isoladamente. Os vértices sem observação podem omitir a característica, mas um `0` explícito tem significado próprio.

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, ternary_features
>>> either = Graph("ABC", features=ternary_features("ABC", {"A", "B"}))
>>> both = Graph("ABC", features={"A": 1, "B": 1, "C": -1})
>>> readings = Evidence({Element(either): 0.2, Element(both): 0.8})
>>> [(dict(k.value.features)["A"], m) for k, m in readings.items()]
[(0, 0.2), (1, 0.8)]

```

`ternary_features` converte elementos focais de conjunto segundo o modelo de crença transferível (TBM). Um elemento focal unitário recebe `1` no seu membro, um elemento focal com vários membros recebe `0` em cada membro, e as restantes proposições do quadro recebem `−1`. Para expressar «ocorrência simultânea», indica-se diretamente a linha, como em `both`.

Na primeira linha da equação (14) do artigo, C também é mantido como meio-verdadeiro, com o código `(0, 0, 0)`. Projetando esta linha e a segunda no conjunto, vê-se que a massa `0.2` é atribuída a `{A, B, C}`.

```pycon
>>> from dstz.evpiece import ternary_mass
>>> pending = Graph("ABC", features=ternary_features("ABC", set("ABC")))
>>> original = Evidence({Element(pending): 0.2, Element(both): 0.8})
>>> ternary_mass(original) == {Element(set("ABC")): 0.2, Element(set("AB")): 0.8}
True

```

A interseção de grafos determina que vértices e arestas se conservam. A forma de combinar dois juízos num vértice comum é especificada por `feature_rule`. Aqui, apenas neste exemplo, convenciona-se tomar o menor dos dois juízos. Depois de intersetar o primeiro registo com o segundo, A e B conservam valores intermédios. `graph_rule` acumula as massas dos resultados iguais.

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

A operação recebe o vértice, o valor da esquerda e o valor da direita, pelo que vértices diferentes podem ter regras diferentes. Para escolher a regra por elemento focal, pode ler-se `features` dos dois grafos dentro de `operation` em `graph_rule` e só depois chamar a interseção ou a união de grafos. Quando os dois lados dão valores diferentes e não se especifica regra, é lançado `ValueError`. Quando só um dos lados dá valor, esse valor é mantido se o vértice continuar no resultado.

As características em vírgula flutuante podem registar medições contínuas. Se a observação for ela própria um intervalo e ambos os extremos tiverem incerteza, pode usar-se a [integração de densidades de elementos focais intervalares](evidence.md#interval-evidence).

### Calcular a verosimilhança a partir de registos ternários

Na tabela 5 do artigo, A e B representam, respetivamente, deteção de fissuras e de defeitos no revestimento. Nos dois campos dos cinco tipos de registo de inspeção, `1`, `−1` e `0` indicam detetado, excluído e resultado pendente. Cada linha tem a sua própria probabilidade. Para calcular a verosimilhança da fissura, pode reunir-se num conjunto os campos cujo valor em cada linha é `0` ou `1` e somar as probabilidades dos conjuntos iguais.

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

As três últimas linhas conservam A e B, com massa total `0.85`. Acrescentando os `0.10` que só conservam A, obtém-se `Pl(A) = 0.95`. Este passo junta três tipos de registo num único conjunto; quando for necessário distinguir entre detetado e pendente, ainda se pode consultar o `records` original.

Os mesmos registos servem também para verificar o código de prefixo ternário da tabela 6. A partir da probabilidade de ocorrência de cada linha calcula-se o comprimento médio do código, em dígitos ternários por registo. Dividindo a entropia de Shannon em bits por `log₂ 3`, obtém-se a entropia nas mesmas unidades.

```pycon
>>> import math
>>> from dstz.math.stat.moment import shannon_entropy
>>> words = {(0, 0): "0", (1, 0): "1", (1, 1): "20", (1, -1): "21", (-1, 1): "22"}
>>> round(sum(p * len(words[row]) for row, p in rows.items()), 2)
1.35
>>> round(shannon_entropy(records) / math.log2(3), 3)
1.288

```

## Deixar o elemento focal decidir como intersetar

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

A interseção de grafos conserva os vértices e as arestas comuns. O primeiro grafo não tem a aresta `A → C`, por isso a interseção fica reduzida a dois pontos isolados. A interseção à esquerda de permutações elimina B, deixando A e C adjacentes no resultado. Esta diferença faz com que as duas interseções não sejam intercambiáveis.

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

1. **Como se opera sobre dois elementos focais?** `combine_focals` entrega os valores originais dos dois elementos focais a `operation`, e cada par dá um resultado. O exemplo acima usa `Graph.intersection` para a interseção de grafos.
2. **Como se combinam as duas massas?** [`combine_focals`](../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) multiplica as massas de cada par de elementos focais e depois acumula os produtos dos resultados iguais. Para alterar a forma de combinar as massas, é necessário escrever outra função de cálculo de massas.

Um par de permutações pode dar origem a várias ordenações candidatas, e `wang_orthogonal_rule` divide igualmente por todas elas o produto das massas do par. Por omissão, `graph_rule` normaliza pela soma das massas dos grafos não vazios; passando `normalize=False` conserva-se o conflito. Um grafo não é vazio enquanto tiver pelo menos um vértice.

## Representar permutações com matrizes de adjacência

A diagonal regista que itens ocorreram, e a parte fora da diagonal só liga dois itens adjacentes. Ao retirar B de `A → B → C`, a permutação continua a determinar que A precede C, pelo que ao restringir a A e C é necessário reconectar o caminho.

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

Ambas as permutações contêm A e C, pelo que a verosimilhança do conjunto de suporte é 1. Se se exigir também que a ordem relativa coincida, resta apenas 0.7.
Quando existem vários conjuntos de pontuações, pode usar-se [sample_rankings, fuse_rankings e rps_marginal](functions/evpiece/rps.md) para gerar evidência de permutações a partir das observações, combiná-las segundo a fiabilidade e distribuir depois a massa por posição. Aqui a pontuação mais alta fica à frente. [Cheng et al., definições 9–12 e secção 6.2](https://doi.org/10.1016/j.cja.2026.104569)

## Inferir a ordem num grafo a partir de intervalos de pontuação

No primeiro grupo, os intervalos de valores de A e B intersectam-se em 2; no segundo grupo é possível separá-los. `score_evidence` gera evidência de grafos a partir da sobreposição de intervalos. Aqui as setas apontam da pontuação mais baixa para a mais alta, e `ranking_decision` devolve caminhos do mais baixo para o mais alto.

```pycon
>>> from dstz import eprm, pattern_fusion
>>> from dstz.evpiece import score_evidence, ranking_pattern, ranking_decision
>>> group1 = score_evidence({"A": [1, 2], "B": [2, 3], "C": [4]})
>>> group2 = score_evidence({"A": [1], "B": [2], "C": [3]})
>>> sorted(eprm([group1, group2], ranking_pattern, ranking_decision))
[('A', 'B', 'C')]

```

Para ver os grafos e as respetivas massas antes da decisão, chame `pattern_fusion([group1, group2], ranking_pattern)`.
Funde par a par pela ordem dada e divide em cada passo pela massa total dos eventos não vazios. Em caso de conflito total, lança `ValueError`.
As convenções concretas estão em [Fusão de padrões e decisão](functions/evpiece/eprm.md) e [Zhan et al., secção 3.5 e algoritmos 1–5](https://arxiv.org/abs/2402.13058v2).

## Estender conjuntos de grafos aleatórios com NetworkX

Num conjunto de grafos aleatórios (Random Graph Set, RGS), um grafo é um elemento focal e a massa é atribuída ao grafo inteiro. Tanto `A → B → C` como `A → C` permitem alcançar C a partir de A. Para que o resultado da fusão conserve esta relação de alcançabilidade comum, basta passar a `operation` de `graph_rule` uma função que recebe dois grafos e devolve um grafo.

Pode instalar a dependência opcional NetworkX deste exemplo com `python -m pip install networkx`. Primeiro acrescentam-se todos os vértices ao grafo dirigido e só depois as arestas, o que preserva os vértices isolados e a orientação das arestas. Usa-se [`transitive_closure`](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_closure.html) para acrescentar arestas aos pares de vértices alcançáveis; `reflexive=None` evita criar laços.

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

As três colunas dão, por ordem, as massas em bruto do grafo `A → C` com uma única aresta, do grafo com apenas A e C como dois vértices isolados e do grafo vazio.

Na primeira linha, as setas representam ligação direta. A aresta só se conserva se as duas ligações diretas intersectarem, com massa `0.4 × 0.75 = 0.30`. A interseção da cadeia com a ligação direta reduz-se a dois vértices isolados, dando `0.6 × 0.75 = 0.45`. Na segunda linha, as setas representam alcançabilidade, contando também o percurso por B, pelo que a massa de `A → C` é `0.30 + 0.45 = 0.75`.

O grafo só com D não tem vértices comuns com nenhum dos dois grafos da primeira evidência, pelo que os dois conflitos são ambos `0.25`. Experimente substituir D por A e voltar a executar o exemplo. Nesse caso, os conflitos das duas linhas são nulos, e com `reachable.get(Element(Graph({"A"})), 0.0)` lê-se o `0.25` que obtém o grafo só com o vértice A.

Para conservar a relação de alcançabilidade apoiada por qualquer das fontes, volte a substituir A por D na segunda evidência, como no exemplo original, e troque `intersection` por `union` em `common_reachability`.

## Desenhar as relações de ligação

`plot_focals` aceita evidência de permutações ou evidência de grafos. Cada elemento focal tem um subgráfico, ordenado por massa. No primeiro gráfico abaixo, entre A e B há arestas nos dois sentidos e D é um vértice isolado. O último elemento focal não tem vértices e conserva 0.1 de conflito.

```pycon
>>> from dstz import plot_focals
>>> network = Graph("ABCD", [("A", "B"), ("B", "A"), ("B", "C")])
>>> graphs = Evidence({Element(network): 0.55, Element(shortcut): 0.35, Element(Graph(())): 0.1})
>>> drawing = plot_focals(graphs)
>>> len(drawing.axes), len(plot_focals(left).axes)
(3, 1)

```

![Três elementos focais de grafo com massas 0.55, 0.35 e 0.1, que representam, respetivamente, um grafo de quatro vértices, uma cadeia e o grafo vazio.](structured.png)

Guarde com `drawing.savefig("graphs.svg")`. Aqui usam-se etiquetas curtas para mostrar grafos pequenos; em redes complexas é preferível mostrar em grupos.

## Quando vale a pena usar matrizes

Se cada evidência tiver apenas alguns elementos focais, prefira a `Evidence` esparsa. Se já existirem vetores em lote, com a última dimensão ordenada pelo subconjunto binário, pode usar-se a transformação rápida de Möbius. No quadro `["A", "B"]`, os índices 0, 1, 2 e 3 representam, por ordem, o conjunto vazio, A, B e o conjunto completo. Os dois vetores têm de usar a mesma ordem de átomos.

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

Basta trocar o nome em `use_backend("numpy")` por `torch` ou `jax` para mudar. A escolha pode ser aninhada e, ao sair do bloco de código, repõe-se a definição anterior. As dimensões iniciais de `combine_vectors` podem ser difundidas por broadcast, mas o comprimento do último eixo tem de coincidir. A interface de matrizes conserva o grafo de computação; ao voltar à `Evidence` esparsa usam-se números de vírgula flutuante do Python.

Em `powerset_transform`, `commonality` calcula a soma sobre superconjuntos e `implicability` a soma sobre subconjuntos. Ambos conservam o termo do conjunto vazio, pelo que o termo zero do primeiro é a massa total e o termo zero do segundo é o conflito. A antiga consulta escalar `dstz.q` exclui a massa do conjunto vazio, e `q(∅)` é a soma das massas não vazias. Misturar estas duas definições faz com que a transformação inversa perca o conflito.

`belief_transform` calcula Bel ou Pl em lote. Nenhum dos dois regista diretamente a massa do conjunto vazio, por isso a inversão recupera o conflito subtraindo ao valor do conjunto completo a massa total conhecida. A massa total predefinida é 1; ao tratar dados não normalizados, passe `total_mass`.

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> bounds = belief_transform(fused, domain="plausibility")
>>> [round(value, 2) for value in bounds.tolist()]
[0.0, 0.7, 0.4, 0.82]
>>> restored = belief_transform(bounds, domain="plausibility", inverse=True)
>>> [round(value, 2) for value in restored.tolist()]
[0.18, 0.42, 0.12, 0.28]

```

A transformação rápida processa cada bit binário uma vez; cada vetor precisa de `O(n 2ⁿ)` operações e `O(2ⁿ)` de armazenamento. Um vetor de dupla precisão com 20 átomos ocupa 8 MiB, e uma matriz quadrada explícita precisaria de 8 TiB. O cálculo real produz ainda matrizes intermédias e gradientes. Com muitos átomos pode usar-se `monte_carlo_conjunctive` para estimar a frequência das interseções; com conflito muito elevado, uma amostragem finita pode não encontrar nenhum par compatível.

## A mesma massa, números diferentes de estados internos

```pycon
>>> from dstz.math.stat.moment import deng_entropy, rps_entropy, shannon_entropy, nonspecificity
>>> pair = Evidence({Element(("A", "B")): 1.0})
>>> [round(measure(pair), 3) for measure in (shannon_entropy, nonspecificity, deng_entropy, rps_entropy)]
[0.0, 1.0, 1.585, 2.0]

```

A massa está concentrada num único elemento focal e, calculada pelas classes de massa, a entropia de Shannon é 0. Esse elemento focal tem dois átomos, pelo que a não especificidade é 1 bit. A entropia de Deng conta três subconjuntos não vazios e a entropia de RPS conta quatro permutações não vazias, dando `log₂ 3` e `log₂ 4`, respetivamente.

`ternary_codes` dá o espaço ternário completo da equação (18), incluindo todos falsos e todos verdadeiros. Ao calcular a entropia máxima de Deng, as tabelas 3 e 4 do artigo enumeram apenas os códigos com pelo menos um dígito meio-verdadeiro. Para $n$ proposições há $3^n-2^n$ códigos desse tipo, com massa igual em cada linha.

```pycon
>>> from dstz import max_deng_codes, ternary_codes
>>> len(list(ternary_codes(2))), len(list(ternary_codes(3)))
(9, 27)
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]
>>> len(list(max_deng_codes(3)))
19

```

Reúnam-se num conjunto os átomos cujo valor em cada linha é `0` ou `1`. Com dois átomos, as três últimas linhas correspondem todas a `{A, B}`, pelo que este conjunto recebe `3/5` e cada um dos dois conjuntos unitários recebe `1/5`. Para verificar a equação (15) do artigo a partir dos códigos, pode projetar-se nos conjuntos a massa dividida igualmente por linha e calcular depois a entropia de Deng.

```pycon
>>> frame = "ABC"
>>> codes = list(max_deng_codes(len(frame)))
>>> uniform = Evidence({Element(Graph(frame, features=dict(zip(frame, code)))): 1 / len(codes)
...                     for code in codes})
>>> math.isclose(deng_entropy(ternary_mass(uniform)), math.log2(19))
True

```

### Como calcular o limite superior da entropia conhecendo apenas o número de átomos

Se só for necessário o limite superior, basta passar o número de átomos do quadro de discernimento. `max_deng_entropy` calcula o número de estados com $3^n-2^n$ da equação (15). `max_rps_entropy` conta pelo comprimento das permutações, e ambas as funções evitam o custo de enumerar os elementos focais.

Antes de comparar a entropia medida com o limite superior, unifique a representação dos elementos focais e combine as massas do mesmo elemento focal. Por exemplo, se `Element("A")` e `Element({"A"})` representam ambos o conjunto unitário A e cada um tem massa `0.5`, entregar as duas chaves diretamente a `deng_entropy` calcula 1 bit. Depois de combinadas, a massa de A é `1.0` e a entropia é 0 bit. As permutações unitárias também devem escrever-se de forma uniforme como `Element(("A",))`.

Por exemplo, quando A, B e C podem aparecer em qualquer ordem, as três permutações unitárias têm 1 estado interno cada, as seis permutações de dois elementos têm 4 cada e as seis permutações de três elementos têm 15 cada. No total, $3\times1+6\times4+6\times15=117$, e a entropia máxima de RPS correspondente é $\log_2 117$ bit. [Maximum Entropy of Random Permutation Set, equação (19) e tabela 1](https://arxiv.org/abs/2203.11941v1)

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(max_deng_entropy(3), deng_entropy(ternary_mass(uniform)))
True

```

Quando for necessário ver quanto de massa recebe cada elemento focal, pode chamar-se, num quadro pequeno, `max_deng_entropy_distribution` ou `max_rps_entropy_distribution` de `dstz.math.stat.distribution`.

O próximo artigo explica [como treinar modelos de evidência](learning.md).
