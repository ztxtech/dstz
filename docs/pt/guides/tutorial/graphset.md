---
title: Implementação em Python do conjunto de permutações aleatórias (RPS) e do conjunto de grafos aleatórios (RGS)
description: Comparar conjuntos, permutações e grafos dirigidos com registos de entrega de volumes. Através dos exemplos de interseção esquerda/direita e de fusão de grafos do DSTZ, observar como a ordem dos postos e as relações diretas influenciam o resultado.
image: assets/routes.png
---

# 13　Dos conjuntos às permutações e aos conjuntos de grafos

!!! abstract "Pontos essenciais do capítulo"
    - **Problema**: quando os registos trazem ordem e relações diretas, os elementos focais de conjunto não chegam para os representar.
    - **Orientação**: se dois registos têm os mesmos membros mas ordens diferentes, a interseção de conjuntos ainda os consegue distinguir? Ao trocar o elemento focal por uma permutação ou um grafo dirigido, como se formam os membros comuns e as arestas comuns na saída? Depois de retirar o grafo vazio, como se normalizam as massas dos restantes elementos focais?
    - **Método**: a massa passa a ser atribuída a permutações e grafos dirigidos, e depois de interseções par a par agrega-se com a mesma fórmula.
    - **Limites**: a soma das massas é 1; o custo está na escala e na não unicidade da fusão.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Dos conjuntos às permutações e aos conjuntos de grafos))
    13.1 Interseção de permutações
      Que ordem se conserva
      Interseção esquerda e direita
    13.2-13.3 Conjuntos de grafos, grafo vazio e exercícios de investigação
      O grafo inteiro como elemento focal
      Interseção pelas arestas diretas comuns
      Grafo vazio só quando não há vértices
    13.4 Semântica da aresta em falta
      Aresta não verificada não autoriza afirmar ausência
      Leitura da aresta em falta escrita no quadro
    Limites e custos
      A escala cresce com o número de arestas
      A reversão fica para a unidade 14
```

### Revisão dos capítulos anteriores

A unidade 1 soma as massas dos elementos focais completamente contidos num acontecimento para obter o limite inferior $\operatorname{Bel}(A)$, e soma as massas dos elementos focais que intersectam o acontecimento para obter o limite superior $\operatorname{Pl}(A)$. Nas 11 primeiras unidades, os elementos focais são conjuntos, sem ordem entre os membros; a unidade 4 multiplica par a par os elementos focais de duas evidências, agrega por interseção, regista a massa de interseção vazia como $K$ e divide cada termo não vazio por $1-K$ para normalizar. A unidade 12 conta $2^k-1$ subconjuntos não vazios para um conjunto de tamanho $k$; atribuindo toda a massa a $\{甲,乙\}$, a entropia de Deng vale $\log_2 3\approx1.585$ bit; para o número de estados internos de um acontecimento ordenado usa-se antes o número total de permutações parciais não vazias de um acontecimento ordenado de comprimento $k$, $\sum_{j=1}^k k!/(k-j)!$, que dá 4 para 甲, 乙, 甲乙, 乙甲, e o mesmo par de átomos dá 2 bit. A secção 12.6 projeta a distribuição de entropia máxima ordenada de volta para os conjuntos: as duas ordens fundem-se no mesmo conjunto com massas 0.1, 0.1, 0.8, entropia de Deng 2.1899 bit, com uma diferença de 0.1320 bit face aos 2.3219 bit da distribuição de entropia máxima sobre conjuntos.

As permutações serviam apenas para contar estados internos e para o cálculo de entropia correspondente, mas a fusão entre duas permutações não estava definida; a interseção de conjuntos só conserva os membros comuns e nada diz sobre a ordem nem sobre segmentos diretos como A→C. A operação que toma um grafo inteiro como elemento focal e faz interseções par a par pelas arestas diretas comuns também não estava definida antes.

### Limitações anteriores

- **Ponto cego da ordem**: (A,B,C) e (A,C,B) na representação por conjuntos são ambos $\{A,B,C\}$; a interseção par a par continua a dar apenas $\{A,B,C\}$ e não vê que as duas sequências têm ordens diferentes.
- **A projeção perde estrutura**: [Esquecer a ordem](information.md#forget-order) funde as duas ordens num conjunto; a entropia de Deng da projeção é 2.1899 bit e a da distribuição de entropia máxima sobre conjuntos é 2.3219 bit; a diferença de 0.1320 bit é precisamente a divergência KL da distribuição projetada face à distribuição ótima sobre conjuntos.
- **As arestas também escapam**: O segundo registo tem a aresta direta A→C e o primeiro segue A→B→C; a interseção de conjuntos $\{A,C\}$ só conserva os vértices comuns e não diz nada sobre esta aresta.
- **Fusão ausente**: A unidade 12 conta permutações para calcular a entropia sem definir a fusão entre permutações; a interseção esquerda e a direita vêm do conjunto de permutações aleatórias de Deng 2022, adotado em 13.1; a soma ortogonal de Wang, Li e Deng 2024 é mencionada em 13.1 e ilustrada na unidade 21.

| Informação a conservar | Primeiro registo | Segundo registo | Conteúdo comum aos dois |
| --- | --- | --- | --- |
| Postos visitados | {A,B,C} | {A,C} | A, C |
| Ordem de aparecimento dos postos | (A,B,C) | (A,C) | A antes de C |
| Segmentos diretos observados | A → B → C | A → C | dois vértices, zero arestas diretas comuns |

[![Ambas as rotas visitam A e C, mas apenas a segunda tem uma aresta direta de A para C.](../../assets/routes.png){ .lesson-figure }](../../assets/routes.png)

As três linhas da tabela comparam, respetivamente, membros, ordem e segmentos diretos; a representação por conjuntos só cobre a primeira linha, e as outras duas estão fora do seu alcance.

### A intuição desta unidade

- **Atribuição da ordem**: Conservar todas as ordens candidatas reparte a massa por várias saídas, deixando de haver uma única permutação (exemplo da soma ortogonal de Wang na unidade 21); conservar apenas um lado mantém o resultado numa única permutação, ao preço de a fusão depender da ordem das entradas.
- **Interseção esquerda e direita**: Com (A,B,C) no primeiro registo e (C,A) no segundo, dão respetivamente (A,C) e (C,A).
- **Elementos focais de grafo**: A corrente A→B→C e a bifurcação A→B, A→C têm os mesmos vértices e arestas diferentes; como elementos focais de grafo são dois candidatos distintos.
- **Exemplo de interseção de grafos**: A→C só aparece no grafo de bifurcação e contribui com $0.4\times0.75=0.30$; a corrente e o grafo direto só têm vértices comuns e contribuem com $0.6\times0.75=0.45$; sem vértices comuns cai no grafo vazio, $0.6\times0.25+0.4\times0.25=0.25$.
- **Normalização**: O denominador é 0.75; depois de retirar o grafo vazio, o grafo com aresta direta representa 0.40 e o grafo com dois vértices isolados representa 0.60; os exemplos de 13.1 e 13.2 usam apenas interseções par a par.

!!! important "Conclusão essencial"
    A definição de interseção passa a ser reunir os membros comuns pela ordem de um dos lados, ou reunir as arestas diretas comuns; a soma não normalizada e a fórmula de normalização pelos resultados não vazios ficam inalteradas.

### Limites e custos

- **Escala**: As permutações de comprimento $k$ sem repetições internas são $n!/(n-k)!$; para três átomos, os estados internos passam de 19 a 117 (critério na secção 12.4); num conjunto fixo de vértices, se todas as combinações de presença ou ausência de $d$ arestas forem permitidas, há no máximo $2^d$ redes candidatas.
- **Fusão não única**: A interseção esquerda e a direita dão duas respostas, (A,C) e (C,A); é preciso convencionar a semântica antes de as usar; o grafo só é vazio quando não tem vértices, e um grafo com vértices mas sem arestas continua a poder transportar massa. A leitura de uma aresta em falta é prescrita pelo quadro, e a secção 13.4 transforma-a numa restrição.
- **Reversão**: Para retirar um elemento depois da fusão é preciso reconstruir o elemento original a partir do resultado, o que fica para a decomposição canónica da unidade 14.

!!! warning "Armadilhas frequentes"
    Um grafo com vértices mas sem arestas não é o grafo vazio; é preciso estipular no quadro se uma aresta em falta significa «não existe» ou «não verificada» (13.4), e antes de fundir dois registos ordenados convencionar de que lado se conserva a ordem.
## 13.1　Interseção de permutações: que ordem se conserva {#_1}

Com a ordem dentro do elemento focal, a fusão tem de responder por que ordem se alinham os membros comuns. Um conjunto de permutações aleatórias (Random Permutation Set, RPS) atribui massa a acontecimentos ordenados. Num quadro com $n$ átomos, as permutações de comprimento $k$ sem repetições internas são $n!/(n-k)!$. A interseção esquerda e a interseção direita conservam apenas os membros comuns; a interseção esquerda segue a ordem do primeiro registo e a direita a do segundo registo. Se o segundo registo for alterado para (C,A), que resultado dão as duas operações?

```pycon
>>> from dstz import Element, Evidence, Graph, graph_rule, rps_left_rule, rps_right_rule
>>> original = Evidence({Element(("A", "B", "C")): 1.0})
>>> other = Evidence({Element(("C", "A")): 1.0})
>>> next(iter(rps_left_rule(original, other))).value
('A', 'C')
>>> next(iter(rps_right_rule(original, other))).value
('C', 'A')

```

Se o primeiro registo fixar a ordem de partida e o segundo apenas indicar os postos a conservar, a interseção esquerda dá (A,C). Se as duas ordens tiverem igual importância, trocar as entradas não deve alterar o resultado arbitrariamente, e é preciso examinar outras operações. Wang, Li e Deng estudaram outra soma ortogonal, cuja implementação no DSTZ reparte a massa de um par de entradas por várias ordens candidatas. Verifique primeiro se o problema admite várias saídas e escolha depois o operador. [Deng 2022](https://doi.org/10.15837/ijccc.2022.1.4542) · [Wang, Li e Deng 2024](https://doi.org/10.1016/j.fss.2024.109034)

## 13.2　Ponto de partida do GraphSet　o grafo inteiro como elemento focal {#graphset}

Uma permutação só dá uma ordem linear; perante uma bifurcação é preciso mudar de elemento focal: uma triagem envia o volume de A para B ou para C, e o esquema ramifica-se. Escrevendo o padrão como $G=(V,E)$, onde $V$ é o conjunto de postos e $E$ o conjunto de arestas diretas dirigidas. Um conjunto de grafos aleatórios (Random Graph Set, RGS) atribui massa a cada grafo candidato. Dois grafos com os mesmos vértices podem transportar informações diferentes nas arestas.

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

Supondo que os grafos candidatos dos dois registos tomam valores independentes, a massa conjunta de cada par de grafos é o produto das duas massas. A interseção de grafos por predefinição conserva apenas os vértices comuns e as arestas diretas comuns. A→C só aparece no grafo de bifurcação e contribui com $0.4\times0.75=0.30$. A corrente e o grafo direto só têm vértices comuns e contribuem com $0.6\times0.75=0.45$. O grafo que só contém D não tem vértices comuns com nenhum dos dois candidatos, e o grafo vazio recebe a massa $0.6\times0.25+0.4\times0.25=0.25$. O grafo com apenas os vértices isolados A e C continua a ser um grafo não vazio. Depois de retirar o grafo vazio, o grafo com a aresta direta A→C representa $0.30/0.75=0.40$.

```pycon
>>> normalized = graph_rule(scan, check)
>>> round(normalized[Element(direct)], 3), round(normalized[Element(isolated)], 3)
(0.4, 0.6)
>>> chain.intersection(direct) == isolated
True
>>> Graph.from_order(("A", "C")) == isolated
False

```

As duas últimas linhas mostram o efeito da ordem das operações. Se primeiro se converte a permutação em corrente e depois se tomam as arestas diretas comuns, A e C não ficam ligados; se primeiro se faz a interseção esquerda das permutações (A,B,C) e (C,A) e só depois se converte em corrente, obtém-se uma corrente com a aresta direta A→C, diferente do grafo com vértices isolados. Esta aresta passou a significar «adjacentes depois da filtragem». [O exemplo de NetworkX com a relação de alcançabilidade](../structure.md) daria uma terceira interpretação.

## 13.3　Artigo, implementação e questões ainda em aberto {#_2}

A interseção esquerda e direita de 13.1 e a interseção de grafos de 13.2 usam apenas o próprio operador de fusão; a definição dos operadores e as convenções deste pacote devem ser completadas aqui. A pré-publicação de Zhan, Li e Deng discute diferentes tipos de evidência com operações sobre padrões. Ao ler as Eqs. (21)–(22) e o Algoritmo 1 da secção 3.5, registe primeiro como um par de padrões produz uma saída. Leia depois as secções 4.2 e 4.3 e verifique como as operações entre grafos entram neste enquadramento. Aqui usa-se fixamente a versão v2. [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2)

O [Graph](../../api/element/graph.md#dstz.element.graph.Graph) do DSTZ usa grafos dirigidos simples sem lacetes. Os exemplos acima usam apenas vértices e arestas. Se os vértices e as arestas forem exatamente iguais mas os registos tiverem juízos diferentes sobre o estado dos interruptores, pode anexar-se a cada elemento focal de grafo a [sua própria tabela de verdade](../structure.md). A seguir usam-se ainda grafos sem características: a operação por predefinição toma os vértices e as arestas comuns, e o grafo só conta como vazio quando não tem vértices; com um $f$ personalizado, a comutatividade e a associatividade ficam a cargo de quem chama. Seja $f$ uma operação que devolve um grafo para cada par de entradas; a massa bruta é

$$
u(G)=\sum_{f(G_1,G_2)=G}m_1(G_1)m_2(G_2).
$$

O denominador da normalização é a soma da massa bruta de todos os grafos com vértices. Assim, no exemplo acima o denominador é exatamente 0.75. Pode entrar pela [utilização da combinação de grafos](../functions/evpiece/dual.md#usage-dstz.evpiece.dual.graph_rule) em [graph_rule](../../api/evpiece/dual.md#dstz.evpiece.dual.graph_rule), e ver depois [Graph.intersection](../../api/element/graph.md#dstz.element.graph.Graph.intersection) e [combine_focals](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals). A comparação entre a notação do denominador no original e a convenção deste pacote está nas [notas de reprodução](../../development/validation.md).

**Exercício de investigação um.** Suponha que não há características nos vértices: esquecer todas as arestas depois da interseção por predefinição é o mesmo que esquecer as arestas antes de fazer a interseção de conjuntos? Escrevendo a projeção como $\rho(G)=V(G)$, tem-se

$$
\rho(G_1\cap G_2)=\rho(G_1)\cap\rho(G_2).
$$

As massas dos grafos correspondentes ao mesmo conjunto de vértices somam-se, e o grafo vazio e o conjunto vazio também se correspondem. Por isso, quando a massa total dos resultados com vértices não vazios é positiva, as duas ordens de cálculo dão a mesma evidência de conjuntos normalizada. O custo é deixar de poder responder às questões sobre arestas diretas.

**Exercício de investigação dois.** É possível guardar apenas a probabilidade de aparecimento de cada aresta? Num conjunto fixo de vértices, sejam duas arestas $e_1,e_2$. O sujeito A atribui metade da massa ao grafo que tem ambas as arestas e metade ao grafo sem nenhuma delas. O sujeito B atribui metade ao grafo que só tem a primeira aresta e metade ao grafo que só tem a segunda. Nas duas distribuições, a probabilidade de aparecimento de cada aresta é 0.5. A probabilidade de ambas as arestas aparecerem ao mesmo tempo é 0.5 em A e 0 em B.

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

Este cálculo trata cada grafo como um candidato completo, e o acontecimento é «o grafo candidato contém as arestas indicadas». Se os registos vierem de um scanner que só verificou parte dos troços, como se devem interpretar as arestas em falta?

## 13.4　Exercício de investigação três　Uma aresta não verificada permite afirmar que não existe? {#partial-graphs}

A pergunta deixada no fim de 13.3 é se uma aresta em falta deve ler-se como inexistente ou como não verificada; esta secção transforma-a numa restrição do quadro. Continuam fixos A, B, C, e só se permite o aparecimento das duas arestas acima. O primeiro scanner confirma A→B e não verifica B→C. Liste primeiro as redes completas compatíveis com o seu registo. O grafo que só tem A→B e a corrente `chain` com as duas arestas satisfazem os requisitos. Se o scanner também relatar explicitamente que B→C não existe, resta apenas o primeiro grafo.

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

Quando B→C não foi verificado, apenas `chain` contém essa aresta entre as duas redes candidatas. O elemento focal intersecta `has_second`, mas não está completamente contido nesse acontecimento, pelo que o limite inferior é 0 e o superior é 1. Depois de excluir explicitamente B→C, a interseção do elemento focal com o acontecimento é vazia e ambos os limites são 0.

O segundo scanner confirma apenas B→C. É compatível com o primeiro tipo de registo e está totalmente em conflito com o segundo. Tomar diretamente a interseção das arestas desenhadas pelos dois scanners daria três vértices isolados.

```pycon
>>> seen_second = Evidence({has_second: 1.0})
>>> ds_rule(unchecked, seen_second)[Element({chain})]
1.0
>>> conflict_mass(absent, seen_second)
1.0
>>> only_first.intersection(only_second) == Graph("ABC")
True

```

Aqui usaram-se dois níveis de conjuntos. `Element(graph)` trata um grafo como padrão, e a interseção de grafos responde «o que foi desenhado em comum». Os átomos do quadro externo são redes completas; `Element({graph1, graph2})` é o elemento focal que contém duas redes compatíveis, e a interseção de conjuntos responde que redes as duas restrições permitem em comum. O último é o modelo finito construído neste exercício. Num conjunto fixo de vértices, se qualquer combinação de presença ou ausência de $d$ arestas for possível, há $2^d$ redes candidatas. Experimente registar as restrições com dois conjuntos, «arestas confirmadas» e «arestas excluídas». Na fusão, as arestas confirmadas tomam a união e as excluídas também a união; basta que uma aresta pertença simultaneamente ao conjunto de confirmadas e ao de excluídas para não haver rede compatível. Dada uma restrição adicional de conectividade ou de ausência de ciclos, é ainda preciso verificar se existe um grafo inteiro que a satisfaça.

**Trazer o grafo de volta à decisão.** Se o scanner tiver perdido o número de origem da mensagem, os dois grafos podem representar cada um uma relação de reencaminhamento completa. Identifique primeiro as fontes independentes em cada grafo e pondere depois os custos das duas situações. Experimente calcular [quando vale a pena mudar de meio de transporte](lab.md#uncertain-source).

Para ver como a mesma corrente é armazenada como matriz, faça a [codificação de permutações](ranking.md#adjacency). Para atribuir valores item a item aos interruptores de um grafo, faça a [caracterização de grafos e o raciocínio por padrões](patterns.md).

Ficam duas classes de questões. A primeira é a escala: as redes candidatas de 13.4 são no máximo $2^d$, e com muitas arestas a enumeração fica incompleta; a amostragem pode aproximar o emparelhamento de elementos focais (unidade 18), mas a representação e a amostragem de redes candidatas precisam de ser definidas à parte. A segunda é a reversibilidade da fusão: para retirar uma das duas evidências depois de as fundir é preciso reconstruí-la a partir do resultado, o que fica a cargo da decomposição canónica da unidade 14.

## 13.5　Recursos relacionados {#resources}

A terceira interpretação referida no fim de 13.2 lê as arestas em termos de alcançabilidade e não de ligação direta; aqui verifica-se com um algoritmo já existente. Use o [fecho transitivo do NetworkX](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_closure.html) para comparar ligação direta e alcançabilidade. Tome primeiro o fecho de A → B → C e elimine depois B, e em seguida troque a ordem dos dois passos. Qual das formas de proceder deixa A → C?

## 13.6　Referências {#references}

1. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).
2. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
3. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.

[Próxima unidade　Decomposição canónica, conflito interno e retirada de evidência](decomposition.md) · [Percurso de aprendizagem](index.md)
