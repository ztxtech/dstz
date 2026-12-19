# 22　Características de grafos e raciocínio por padrões

!!! abstract "Pontos essenciais do capítulo"
    - **Problema**: em duas inspeções com os mesmos vértices e arestas mas juízos diferentes, quando o elemento focal contém apenas vértices e arestas ambas caem no mesmo grafo e não se distinguem o confirmado do que está por distinguir.
    - **Orientação**: um vértice só tem os valores verdadeiro e falso; pode representar algo ainda por distinguir? Como colocar o juízo junto com o grafo no elemento focal, para que o mesmo grafo possa carregar juízos diferentes? Ao fundir dois grafos, por que regra se combinam os juízos nos vértices?
    - **Método**: o grafo inteiro é o elemento focal, e os vértices recebem características ternárias: $-1$ para falso, 0 para meio verdadeiro e $+1$ para verdadeiro; a interseção de grafos toma os vértices e as arestas comuns, e as características combinam-se pela regra dada pela tarefa (por exemplo, mínimo ou máximo).
    - **Limites**: o espaço de codificação tem $3^n$ linhas, 27 linhas quando $n=3$; ao calcular a entropia máxima de Deng excluem-se as 8 linhas que só usam $\pm1$, ficando 19 linhas.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Características de grafos e raciocínio por padrões))
    22.1 O mesmo grafo, duas tabelas de verdade
      Vértices com características ternárias
      Juízo inscrito nas características dos vértices
    22.2 A condição de pelo menos um 0
      Restrição da entropia máxima de Deng
      27 linhas e 19 linhas
    22.3 Como as características participam na fusão
      Interseção das arestas comuns
      Regra do mínimo ou do máximo
    22.4 Inferir o grafo de ordenação a partir de intervalos de pontuação
      Contagem e estratos
      Denominador nulo sem definição
    Limites
      Regra das características não é única
```

### Revisão do material anterior

A unidade 13 tomou o grafo dirigido inteiro como elemento focal e intersetou dois a dois os dois registos, conservando apenas os vértices e as arestas diretas comuns: o primeiro registo deu massa 0,6 à cadeia A → B → C e massa 0,4 à bifurcação A → B, A → C; o segundo registo deu massa 0,75 ao grafo direto que só contém A → C e massa 0,25 ao grafo que só contém D. Após a conjunção não normalizada obtiveram-se os 0,30 do grafo direto ($0.4\times0.75=0.30$), os 0,45 do grafo com apenas os dois vértices isolados A e C ($0.6\times0.75=0.45$) e 0,25 para o grafo vazio; removendo o grafo vazio e normalizando obtiveram-se 0,40 e 0,60. A unidade 21 escreve depois o caminho como matriz de adjacência no quadro ABC, em que os 1 da diagonal marcam as estações que apareceram e os restantes 1 marcam arestas diretas; B → C → A ocupa apenas esta tabela fixa.

Estas duas representações tomam vértices e arestas como toda a informação: a interseção de grafos lê o que foi desenhado em comum, e a diagonal da matriz de adjacência só regista se uma estação apareceu. Se duas inspeções tiverem exatamente os mesmos vértices e arestas e diferirem apenas no juízo sobre os vértices (numa confirma-se que ambos estão abertos, noutra ainda está por distinguir), retirando as características dos vértices os dois grafos são o mesmo elemento focal e as massas 0,2 e 0,8 somam 1,0, sem lugar na tabela para o próprio juízo. Projetando os vértices ternários que só tomam 0 ou $+1$, os dois registos caem ambos no conjunto $\{A,B\}$, com C excluído por ter valor $-1$. Colocar o juízo junto com o grafo no elemento focal e especificar como o valor nos vértices representa estados intermédios e como se combina na fusão são as perguntas que este capítulo responde.

### Limitações anteriores

- **Representação sem juízo**: a unidade 13 obriga o elemento focal a conter o grafo, e a interseção de grafos toma os vértices e as arestas comuns; a unidade 21 guarda o caminho como matriz de adjacência; nenhuma das duas reserva lugar para um juízo nos vértices.
- **Juízo sem lugar**: duas inspeções com os mesmos vértices e as mesmas arestas caem no mesmo elemento focal quando não se acrescentam características, e as massas 0,2 e 0,8 somam 1,0; ao projetar pelas características ternárias, C é excluído por ter valor $-1$ e ambos caem em $\{A,B\}$ (massas em 22.1).
- **Juízo irrecuperável**: em 22.1, alterando 0,8 para 0,3 e a outra massa para 0,7, as massas dos conjuntos projetados não mudam e a diferença não se recupera.
- **Registo binário insuficiente**: um estado intermédio só pode escolher entre falso e verdadeiro, partilhando a mesma codificação com o verdadeiro ou o falso genuíno.

### Ideias-chave desta unidade

- **O juízo é registado com o elemento focal**: o elemento focal é determinado em conjunto pelo grafo e por um conjunto de características dos vértices; os dois registos tornam-se dois elementos focais distintos, cada um com a sua massa.
- **Ternário acomoda estados intermédios**: $-1$ para falso, 0 para meio verdadeiro e $+1$ para verdadeiro; pela ordem A, B, C, $(0,0,-1)$ e $(1,1,-1)$ separam-se na codificação.
- **Divisão de trabalho na fusão**: a interseção de grafos toma sempre os vértices e as arestas comuns, e as características dos vértices comuns são decididas por outra regra dada.
- **Limiar legível**: em 22.3, o mínimo ou o máximo correspondem a ambos os aparelhos atingirem o limiar ou a pelo menos um o atingir; o limiar $t$ lê-se diretamente nas características.
- **Estrutura da contagem interna**: um elemento focal não vazio $S$ tem $2^{|S|}-1$ escolhas internas; somando obtêm-se as 19 linhas que resultam em 22.2 de $3^3$ menos $2^3$.

!!! important "Conclusão essencial"
    As características ternárias fazem de $(0,0,-1)$ e $(1,1,-1)$ dois elementos focais, cada um com a sua massa; na fusão, a interseção de grafos toma os vértices e as arestas comuns, e as características dos vértices tomam os valores segundo a regra dada pela tarefa.

### Limites e custos

- **Regra não única**: com leituras 0 e 0,6, o mínimo dá 0 e o máximo dá 0,6; com o limiar 0,5, respetivamente um não atinge o limiar e o outro atinge.
- **Pontuação numérica e modelo de intervalos são distintos**: aqui as características são tratadas como pontuações reais e a regra tem de ser dada pela tarefa; para representar intervalos de extremos aleatórios é preciso construir outro modelo de evidência por intervalos.
- **A ordenação por intervalos depende da contagem**: quando a pontuação só tem intervalos, a ordem infere-se por contagem e estratos, e a massa do grafo de ordenação vem da proporção da contagem do grupo no total (22.4).
- **Contagem nula sem definição**: em 22.4, os intervalos dos dois candidatos são ambos $[2,2]$, todas as observações são ignoradas, o denominador da normalização é zero e o código lança `ValueError`.

!!! warning "Erros frequentes"
    A regra de fusão não é decidida automaticamente pelos dados: tomar o mínimo ou o máximo altera a conclusão e tem de ser primeiro convencionada pela tarefa.

## 22.1　O mesmo grafo, duas tabelas de verdade {#truth}

Para separar "por distinguir" e "confirmado" em dois elementos focais, é preciso primeiro dar a cada vértice uma coordenada capaz de guardar um valor intermédio. Pela ordem A, B, C, use-se $-1$ para falso, 0 para meio verdadeiro e $+1$ para verdadeiro. No primeiro registo, qual de A e B está aberto ainda está por distinguir: cada membro de um elemento focal com vários membros recebe meio verdadeiro 0 e o que está fora do elemento focal recebe $-1$, dando a codificação $(0,0,-1)$. O segundo registo confirma que ambos estão abertos, com codificação $(1,1,-1)$. Os dois grafos têm os mesmos vértices e arestas e características diferentes nos vértices, pelo que podem ser conservados como dois elementos focais; 0,2 e 0,8 são as massas destes dois elementos focais.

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

`ternary_mass` conserva os vértices com valor 0 ou $+1$ e soma depois as massas que se projetam no mesmo conjunto. Os dois registos projetam-se ambos em AB, com massa total $0.2+0.8=1$. Antes da projeção pode ler-se que a massa que confirma ambos estão abertos é 0,8. Se essa massa for alterada para 0,3 e a outra para 0,7, o resultado da projeção continua igual, pelo que não se pode recuperar este juízo a partir da massa dos conjuntos.

## 22.2　Quando é que se exige pelo menos um 0 {#0}

```pycon
>>> from dstz import ternary_codes, max_deng_codes
>>> all_rows = set(ternary_codes(3))
>>> entropy_rows = set(max_deng_codes(3))
>>> len(all_rows), len(entropy_rows), (1, 1, -1) in entropy_rows
(27, 19, False)
>>> entropy_rows == {row for row in all_rows if 0 in row}
True

```

Ao registar estados de interruptores todas as linhas de codificação podem ser usadas; ao calcular a entropia máxima de Deng só uma parte delas participa na contagem, e a diferença tem de ser contada primeiro. No espaço de codificação usado para calcular a entropia máxima de Deng, cada elemento focal não vazio $S$ corresponde a $2^{|S|}-1$ escolhas internas. Fixado $S$, para cada $T\subseteq S$ não vazio, colocar as posições de $S\setminus T$ a $+1$, as de $T$ a 0 e as de fora de $S$ a $-1$ dá exatamente $2^{|S|}-1$ linhas; quando $T=\varnothing$, todas as posições dentro de $S$ ficam a $+1$ e as de fora continuam a $-1$, e estas linhas, juntamente com a linha toda a $-1$ ($S=\varnothing$), formam precisamente as $2^n$ linhas que só contêm $-1$ e $+1$, pelo que são excluídas. Tomando $S=\{A,B\}$ como exemplo, conservam-se $(0,0,-1)$, $(0,1,-1)$ e $(1,0,-1)$. No quadro completo de três itens, subtraindo às $3^3$ linhas as $2^3$ que só contêm $-1$ e $+1$ restam 19 linhas. Ao registar estados de interruptores podem usar-se todas as 27 linhas, incluindo $(1,1,-1)$. Ver [artigo sobre codificação ternária e exemplo de tabela](../structure.md) e [dedução da entropia máxima](information.md#maximum).

## 22.3　Como as características participam na fusão {#_1}

Depois de fixar a interseção da estrutura do grafo (vértices e arestas comuns), as características dos vértices comuns ainda precisam de uma regra de combinação convencionada à parte. Aqui usam-se pontuações em vírgula flutuante, em que 0.0 é uma leitura real de 0 e não o meio verdadeiro da codificação de 22.1. Dois instrumentos dão a A pontuações de 0 e 0,6 na mesma escala. Suponha-se que a condição de decisão é a pontuação atingir pelo menos o limiar $t$. Se se exigir que ambos atinjam o limiar, a condição equivalente é $\min(x,y)\ge t$. Se bastar que um deles o atinja, a condição equivalente é $\max(x,y)\ge t$. Abaixo fixa-se a interseção dos grafos e altera-se apenas a regra das características dos vértices comuns.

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

Por exemplo, com $t=0.5$, pelo mínimo A não atinge o limiar e pelo máximo A atinge-o. Nas duas fusões há apenas um par de elementos focais de grafo com massa 1, e o grafo intersetado contém A em ambos os casos, pelo que a massa do grafo resultante é 1 nas duas. Aqui o valor 0 das características é uma pontuação real. Para representar uma faixa de medição com extremos aleatórios é preciso construir um [modelo de evidência por intervalos](continuous.md).

## 22.4　Inferir o grafo de ordenação a partir de intervalos de pontuação {#eprm}

Quando a pontuação é um único número, a ordem sai diretamente da sua magnitude; quando cada candidato só tem um intervalo, a ordem tem de ser lida por contagem e estratos. O modelo de raciocínio por padrões de evidência (EPRM) especifica separadamente a regra de fusão dos elementos focais e a regra de decisão baseada no resultado da fusão. Comece-se por construir um intervalo fechado com o mínimo e o máximo de cada pontuação, obtendo $[1,2]$ para A, $[2,3]$ para B e $[4,4]$ para C.

Para cada observação, encontram-se todos os intervalos que contêm essa pontuação e conta-se uma vez cada subconjunto não vazio dos candidatos correspondentes. Se a pontuação cai nos intervalos de todos os candidatos, a observação é ignorada. A pontuação 2 está na fronteira comum de A e B, e as suas duas ocorrências contribuem uma vez cada para A, B e AB. As pontuações 1, 3 e 4 contribuem uma vez cada para A, B e C, respetivamente, pelo que as cinco observações produzem nove contagens.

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

Os candidatos de cada grupo partilham a média de todas as observações do grupo, e os candidatos fora do grupo conservam as suas próprias médias. Estratifica-se pela média de baixo para cima e traça-se uma aresta apenas entre estratos adjacentes, do menor para o maior valor.

- Nos grupos de um só item, A, B e C conservam as médias originais 1,5, 2,5 e 4, gerando a mesma cadeia A → B → C com massa total $(3+3+1)/9=7/9$.
- O grupo AB tem média combinada $(1+2+2+3)/4=2$. A e B ficam empatados e apontam ambos para C, e este grafo tem massa $2/9$.

A premissa para obter massas a partir das contagens é que a contagem total seja maior que zero. Se houver apenas os candidatos A e B e cada um receber uma única pontuação 2, os dois intervalos fechados são $[2,2]$. As duas observações caem em todos os intervalos e são ignoradas pela regra. Nesse caso `score_evidence` lança `ValueError`, porque o denominador da normalização é zero.

Acrescente-se depois uma evidência que atribui toda a massa a A → B → C e verifique as massas dos grafos e o caminho da decisão depois da fusão.

```pycon
>>> clear = score_evidence({'A': [1], 'B': [2], 'C': [3]})
>>> result = pattern_fusion([group, clear], ranking_pattern)
>>> list(result.values())
[1.0]
>>> sorted(eprm([group, clear], ranking_pattern, ranking_decision))
[('A', 'B', 'C')]

```

`ranking_pattern` compara primeiro o número de ocorrências de cada aresta com o da sua aresta inversa e conserva a direção que está estritamente em vantagem. Ao emparelhar duas cadeias obtém-se ainda a cadeia original. Ao emparelhar o grafo empatado com a cadeia, A → B, B → C e A → C não têm aresta inversa. Nesta cadeia sem ciclos, o caminho mais longo do início A ao fim C é A → B → C, pelo que o operador de ordenação descarta a aresta direta A → C. Os dois emparelhamentos dão o mesmo grafo, com massa $(7/9)\times1+(2/9)\times1=1$. `ranking_decision` lê neste único grafo de massa máxima o caminho do menor para o maior valor. Se, em vez disso, se tomar a interseção comum de grafos entre o grafo empatado e a cadeia, que arestas desaparecem? Para mais detalhes, ver [preprint v2, algoritmos 1–5](https://arxiv.org/abs/2402.13058v2), [código do operador de ordenação](../../api/evpiece/eprm.md#dstz.evpiece.eprm.ranking_pattern) e [exercício de interseção de grafos](graphset.md).

As questões que ficam estão do lado da contagem e da semântica: $3^n$ cresce exponencialmente com o número de vértices, e a convenção de registo (27 linhas) e a contagem para a entropia (19 linhas) têm de ser convencionadas em separado; com o mínimo ou o máximo, as leituras nos vértices comuns são respetivamente 0 e 0,6, e a regra em si não tem resposta única. O método do texto fecha aqui, e a experiência integradora da página seguinte combina apenas representações já existentes, aplicando as massas, conflitos e decisões já disponíveis a um relatório reenviado.

## 22.5　Recursos relacionados {#resources}

Use a [redução transitiva do NetworkX](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.dag.transitive_reduction.html) para verificar o grafo dirigido acíclico de três pontos deste capítulo. Acrescente A → B, B → C e A → C, e observe qual das arestas pode ser removida mantendo a alcançabilidade entre quaisquer dois pontos.

## 22.6　Referências (References) {#references}

1. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
2. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.

[Experiência integradora　Um relatório reenviado](lab.md) · [Percurso de aprendizagem](index.md)
