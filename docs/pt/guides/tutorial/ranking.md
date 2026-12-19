# 21　Codificação de permutações e decisão de ordenação

!!! abstract "Pontos essenciais do capítulo"
    - **Problema**: com a ordem de visita dos três postos B → C → A e o quadro fixo A, B, C, como codificar em conjunto a ordem e os membros e permitir apagar um posto e reconstruir; sobre que entradas se fazem a fusão de ordens em conflito e a ordenação.
    - **Orientação**: num quadro fixo, pode cada posto — se aparece e de que posto há ligação direta — ocupar uma célula própria? Depois de apagar um posto, de onde se lê a nova adjacência? Como comparar dois relatórios com ordens diferentes?
    - **Método**: escrever o percurso como matriz de adjacência pela ordem do quadro, com 1 na diagonal para os postos que aparecem e 1 fora da diagonal para as arestas diretas, e descodificar a permutação seguindo o sucessor único.
    - **Limites**: a matriz ocupa sempre $n^2$ células, 9 com três postos; mudar a ordem do quadro é mudar de base, e só se aceitam caminhos dirigidos sem repetições.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Codificação de permutações e decisão de ordenação))
    21.1 Fixar primeiro as coordenadas, depois preencher a adjacência
      O quadro fixa linhas e colunas
      Diagonal e fora da diagonal separadas
    21.2 Apagar um posto
      Descodificar primeiro e codificar de novo
      Reavaliar a adjacência
    21.3 Relatórios com ordens diferentes
      Interseção esquerda e direita
    21.4 Das pontuações à classificação
      Média da amostra e erro padrão
      Fiabilidade e interseção esquerda
    Limites
      O armazenamento cresce com o quadrado dos postos
      A matriz não representa estados de vértices
```

### Revisão dos capítulos anteriores

A unidade 13 substitui os elementos focais de conjunto por permutações e grafos dirigidos: as permutações de comprimento $k$ sem repetições internas são $n!/(n-k)!$; ao fundir duas permutações, a interseção esquerda conserva a ordem do primeiro registo e a direita a do segundo, por exemplo (A,B,C) com (C,A) dá (A,C) na interseção esquerda e (C,A) na direita. A unidade 20 atribui a cada elemento focal de conjunto um índice binário fixo, com A no bit menos significativo, guardando por ordem o conjunto vazio, A, B e AB; para cada conjunto de consulta $S$, soma com sinal negativo as massas dos elementos focais que partilham com $S$ um número ímpar de átomos e com sinal positivo as que partilham um número par, obtendo $W(S)=\sum_X(-1)^{|S\cap X|}m(X)$; por exemplo, o vetor de massas [0.0, 0.3, 0.2, 0.5] tem espetro [1.0, −0.6, −0.4, 0.0].

Os elementos focais de permutação e os índices de conjunto da unidade 20 têm cada um uma lacuna de coordenadas de largura fixa: o comprimento das permutações pode variar, pelo que AB com dois postos e BCA com três não cabem na mesma tabela de largura fixa; o índice de conjunto, embora fixo, só reconhece os membros, e B → C → A e C → B → A caem ambos em {A,B,C}, sem lugar para a ordem. Escrever numa tabela de linhas e colunas fixadas pelo quadro tanto os postos que aparecem como as relações diretas entre postos permite ler a ordem reconstruída e a remoção de um posto; a fusão de ordens em conflito e a ordenação a partir de pontuações não estavam definidas antes como procedimentos calculáveis.

### Limitações anteriores

- **O conjunto de permutações não tem índice de largura fixa**: A unidade 13 trocou os elementos focais por permutações, e AB e BA podem separar-se, mas o comprimento das permutações pode variar (por exemplo AB e BCA), faltando um índice comum de largura fixa que distribua posições pelo quadro.
- **O espetro só reconhece conjuntos**: A unidade 20 atribui a cada elemento focal um índice binário; {A,B,C} ocupa uma única célula, e a ordem não tem lugar.
- **Perda da ordem**: B → C → A e C → B → A caem ambos em {A,B,C}, com conflito 0 e os dois iguais.
- **Não é falta de precisão**: a representação não tem onde guardar «B antes de C», pelo que essa condição conhecida não pode ser usada.
- **Limitações da codificação existente**: Cheng e outros assinalam que as codificações que registam os elementos posição a posição (por exemplo, listando os elementos de cada posição para registar a permutação) não contêm as relações estruturais locais entre elementos consecutivos.

### A intuição desta unidade

- **As duas classes de informação ficam separadas**: as linhas e colunas são fixadas pela ordem do quadro, o 1 diagonal só regista que o posto dessa posição apareceu e os restantes 1 só registam relações diretas.
- **O tamanho vem das coordenadas**: as coordenadas $n \times n$ trazem o tamanho consigo, pelo que caminhos de comprimento 2 e 3 partilham a mesma tabela, sem espaço separado por comprimento.
- **A reconstrução vem do sucessor único**: a diagonal dá os nós ativos; num caminho não vazio há exatamente um início de grau de entrada zero, e segue-se o sucessor único para ler a permutação.
- **Contagem na diagonal e fora dela**: um caminho de comprimento $k$ ocupa $k$ uns diagonais e $k-1$ uns de ligação direta, ou seja, 3 e 2 para três postos.
- **Depois de apagar um posto ainda se pode recodificar**: `restrict_adjacency` de 21.2 descodifica primeiro, apaga o posto e codifica de novo; a fusão e os cálculos marginais de 21.3 e 21.4 fazem-se também sobre tuplos de permutação e pontuações.

!!! important "Conclusão essencial"
    A diagonal e o resto da matriz separam duas classes de informação, e a descodificação lê a permutação seguindo o sucessor único; o tamanho é dado pelas próprias coordenadas $n \times n$.

### Limites e custos

- **O quadro tem de ser guardado**: a ordem do quadro faz parte das coordenadas; a mesma matriz lê-se como A → C → B no quadro BAC, e antes de mudar de quadro é preciso alinhar.
- **O armazenamento cresce com o quadrado**: a matriz ocupa sempre $n^2$ células; das 9 células com três postos, 4 registam «não há aresta direta», sem explorar a esparsidade.
- **Restrição de caminho**: só se aceitam caminhos dirigidos sem repetições; registos com um posto repetido ou com ramificação da rota não podem participar como permutação não vazia.
- **Apagar um posto não conserva a aresta direta**: no exemplo de 21.2, BA são adjacentes na matriz reduzida, mas não são uma aresta direta no conjunto de arestas do grafo original.
- **Juízos e ciclos ficam fora da codificação**: a matriz não consegue representar o estado de um posto; matrizes de adjacência com ciclos, ramificações ou nós repetidos não descodificam para uma permutação não vazia, e a unidade 22 usa `ranking_pattern` para tratar arestas inversas e ciclos ao fundir grafos de ordenação; o estado dos vértices e os desempates ou ordens parciais que uma única ordem linear não exprime ficam para a unidade 22, pois as coordenadas de permutação só representam caminhos lineares sem repetições.

!!! warning "Armadilhas frequentes"
    A mesma matriz lê-se como A → C → B no quadro BAC; a matriz tem de ser guardada junto com o quadro, e antes de comparar entre quadros é preciso alinhar.

## 21.1　Fixar primeiro as coordenadas e preencher depois a adjacência {#adjacency}

Um conjunto não tem linhas nem colunas; para fazer B → C → A caber num vetor de tamanho fixo, é preciso atribuir primeiro a cada posto uma posição de linha e coluna. As linhas e as colunas estão ambas pela ordem do quadro `ABC`. Um 1 na diagonal indica que esse posto apareceu. Um 1 nas restantes posições indica que se vai diretamente do posto da linha para o posto da coluna. Depois de B vem C, logo escreve-se 1 na linha 2, coluna 3. Depois de C vem A, logo escreve-se 1 na linha 3, coluna 1.

[![A rota de B para C para A tem duas entradas fora da diagonal, na linha B coluna C e na linha C coluna A.](../../assets/adjacency.png){ .lesson-figure }](../../assets/adjacency.png)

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

Na descodificação, comece por encontrar na diagonal os postos que aparecem e depois, ignorando a diagonal, procure o posto sem aresta de entrada. Neste exemplo só B não tem aresta de entrada, e seguindo o sucessor único obtêm-se C e depois A. Uma permutação não vazia exige que todos os postos que aparecem formem um caminho dirigido sem repetições. Mudando o quadro para `BAC`, as posições 2, 3 e 1 passam a representar A, C e B, respetivamente, e a mesma matriz descodifica-se como A → C → B. Ao guardar a matriz é preciso guardar também a ordem do quadro.

`event` pode usar-se diretamente como chave de `Evidence`, e `.value` devolve o tuplo da permutação. Se os nomes dos postos tiverem vários caracteres, use na entrada uma sequência como `('北站', '西站', '东站')`. [Código de codificação e descodificação](../../api/element/adjacency.md) · [Cheng e outros, representação por matriz de adjacência](https://doi.org/10.1016/j.cja.2026.104569)

## 21.2　Apagar C: B e A continuam adjacentes? {#cb-a}

Apagar um posto do quadro não afeta as restantes etiquetas, mas o percurso original passava por ele, e é preciso decidir de novo se os dois postos restantes continuam adjacentes. Escolha a matriz `diag([1, 1, 0])`, que conserva A e B pela ordem do quadro. `restrict_adjacency` descodifica primeiro, apaga depois C da permutação BCA e recodifica por fim a subsequência BA numa matriz da mesma ordem do que a entrada, com as linhas e colunas correspondentes a C, não escolhido, todas a 0. O B → A nesta nova matriz representa a relação de ordem entre os postos conservados. Para perguntar se na rota original existe uma aresta direta B → A, deve consultar-se o conjunto de arestas do grafo original.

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

## 21.3　Concordam nos membros, mas não na ordem {#_1}

A fusão seguinte faz-se sobre os tuplos de permutação já descodificados. `adjacency_rule` recebe também um `Evidence` de distribuição de permutações: codifica primeiro em matriz de adjacência, faz a interseção esquerda ou direita, e descodifica em seguida de volta para permutações, fundindo as massas; se a evidência já estiver guardada como matrizes de adjacência, é preciso descodificá-la primeiro em tuplos de permutação. Com dois relatórios de membros iguais e ordens opostas, é preciso decidir antes da fusão por que ordem se alinha. Os dois relatórios dão toda a massa a AB e BA, respetivamente. A interseção esquerda alinha os membros comuns pela ordem da esquerda, e a direita pela ordem da direita. A soma ortogonal de Wang calcula primeiro um código de posição para os membros comuns. Os índices começam em 0; o código de posição combinado de A é $\max(0,1)=1$ e o de B é $\max(1,0)=1$. A regra exige escolher um membro em cada grupo de códigos de posição. Aqui há apenas um grupo: escolher A ou escolher B produz duas permutações singleton, que repartem a massa $1\times1$ deste par de relatórios. [Wang, Li e Deng 2024](https://doi.org/10.1016/j.fss.2024.109034)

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

Represente-se agora um lote de relatórios por uma distribuição de massa, em que 70% ordenam AB e 30% ordenam BA. Na consulta AB, `pl_sup` soma a massa das permutações com pelo menos um membro comum com a consulta, logo $0.7+0.3=1$. `pl_oc` exige ainda que a ordem relativa dos membros comuns coincida; só AB o satisfaz, logo vale 0.7.

Como repartir a massa de uma permutação pelos candidatos singulares? Para uma permutação de comprimento 2, `orness` é o peso da primeira posição. Com 0.5, os dois lugares repartem a massa por igual. Com 0.7, A está em primeiro lugar em AB e em segundo em BA, o que dá a pontuação $0.7\times0.7+0.3\times0.3=0.58$. Aqui a proporção dos relatórios e o peso de posição coincidem por acaso: a primeira vem dos dados e o segundo é fixado por quem decide.

```pycon
>>> reports = Evidence({ab: 0.7, ba: 0.3})
>>> scores = dstz.rps_measures('AB', reports)
>>> scores['pl_sup'], scores['pl_oc']
(1.0, 0.7)
>>> [round(rps_marginal(reports, orness=t)[Element('A')], 2) for t in (0.5, 0.7)]
[0.5, 0.58]

```

## 21.4　De pontuações repetidas à classificação {#scores}

Nas secções anteriores a entrada eram permutações já ordenadas; nesta secção a entrada é uma sequência de pontuações, e a ordem tem de ser gerada primeiro a partir dos dados, com os candidatos a receberem números diferentes de pontuações. `sample_rankings` calcula, para cada candidato com pelo menos duas pontuações, a média da amostra e o erro padrão $s/\sqrt n$, onde $s$ é o desvio padrão da amostra e $n$ o número de pontuações. Com a média como centro e o erro padrão como desvio padrão, retira independentemente pontuações normais para os candidatos, ordena-as da pontuação mais alta para a mais baixa e estima as massas pela frequência de cada permutação; em caso de empate conserva-se a ordem de iteração do dicionário de pontuações. Por predefinição `samples=1000`; sequências de amostragem com `seed` diferentes podem alterar a estimativa das frequências quando o erro padrão é não nulo, e um `seed` dado torna o resultado reprodutível. Devolve o par `(evidência de permutações, dicionário de erros padrão)`. Neste exemplo as pontuações repetidas são exatamente iguais, o erro padrão é zero e o primeiro avaliador dá sempre AB. O segundo avaliador só pontuou B uma vez, pelo que não se pode estimar o erro padrão de B e só se gera a permutação singleton A.

```pycon
>>> from dstz.evpiece import sample_rankings, fuse_rankings
>>> one = sample_rankings({'A': [9, 9], 'B': [6, 6]}, seed=1)
>>> two = sample_rankings({'A': [8, 8], 'B': [10]}, seed=2)
>>> combined, reliability = fuse_rankings([one, two], 'AB')
>>> reliability, next(iter(combined)).value
({0: 1.0, 1: 0.75}, ('A',))

```

`fuse_rankings` atribui por predefinição metade do peso à cobertura e metade à precisão: a cobertura é o número de candidatos válidos dividido pelo número de candidatos do quadro, e um candidato é válido quando tem pelo menos duas pontuações. Para cada fonte, tome primeiro a média aritmética dos erros padrão dos seus candidatos válidos, denotada $\bar e_i$; e entre as fontes tome $e_{\max}=\max_i\bar e_i$ e $e_{\min}=\min_i\bar e_i$. Quando $e_{\max}=e_{\min}$, a precisão de todas as fontes é registada como 1; caso contrário, $p_i=(e_{\max}-\bar e_i)/(e_{\max}-e_{\min})$ (o erro padrão médio mais baixo, mesmo empatado, recebe precisão 1, e o mais alto recebe 0). Os dois avaliadores têm o mesmo erro padrão médio, logo a precisão de ambos é 1. O primeiro cobre dois candidatos e tem fiabilidade 1. O segundo só cobre um, com fiabilidade $(1/2+1)/2=0.75$. Fazendo a interseção esquerda por fiabilidade decrescente, AB e A só têm o membro comum A, logo o resultado é A.

**Exercício.** Acrescente outra pontuação 10 ao B do segundo avaliador. As duas classificações passam a ser AB e BA, com fiabilidade 1 em ambas. Volte a executar trocando a ordem das entradas e verifique como, com fiabilidade empatada, a interseção esquerda conserva a ordem dada pelo avaliador que vem primeiro na entrada. [Código da fusão de pontuações](../../api/evpiece/rps.md#dstz.evpiece.rps.fuse_rankings)

O que fica por resolver é o próprio juízo: a matriz regista que dois postos estão ligados, mas não consegue registar em que estado está um posto; dois registos sobre o mesmo grafo podem ter vértices e arestas exatamente iguais e juízos diferentes, e é a unidade 22 que retoma essa questão.

## 21.5　Recursos relacionados {#resources}

Use [`itertools.permutations` do Python](https://docs.python.org/3/library/itertools.html#itertools.permutations) para enumerar `permutations("ABC", 2)`. Codifique e descodifique de novo cada um dos seis resultados e verifique a diferença entre AB e BA na matriz.

## 21.6　Referências {#references}

1. Ruolan Cheng et al. (2026). [Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569). *Chinese Journal of Aeronautics*, 104569.
2. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
3. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).

[Próxima unidade　Características de grafos e raciocínio por padrões](patterns.md) · [Percurso de aprendizagem](index.md)
