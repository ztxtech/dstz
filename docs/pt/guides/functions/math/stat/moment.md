# Calcular entropia, conteúdo de informação e momentos

[`dstz.math.stat.moment` API](../../../../api/math/stat/moment.md)

## Calcular a média ponderada do quadrado do conteúdo de informação {#usage-dstz.math.stat.moment.high_order_moment}

[`high_order_moment` · Ver princípio e parâmetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.high_order_moment)

Para que os elementos focais com mais informação pesem mais na estatística, pode escolher-se o conteúdo de informação como função de valor e definir a ordem como 2.
No exemplo, o conteúdo de informação dos três elementos focais é 1, 2 e 2, e o quadrado em bits ponderado pela massa dá 2.5.
Se interessar a oscilação do conteúdo de informação em torno da média, use information_var, que subtrai primeiro a média.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import high_order_moment, information_content
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> high_order_moment(ev, information_content, 2)
2.5
>>> high_order_moment({}, information_content, 1)
0

```

## Medir a incerteza quando as classes candidatas ainda não estão distinguidas {#usage-dstz.math.stat.moment.deng_entropy}

[`deng_entropy` · Ver princípio e parâmetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy)

Quando um registo só consegue determinar que a classe está entre A e B, coloca-se toda a massa no conjunto que contém ambas.
Este conjunto tem três subconjuntos não vazios, pelo que, mesmo com um único elemento focal, a entropia de Deng é cerca de 1.585 bits.
Antes da entrada, elimine as entradas de massa zero; caso contrário, o cálculo do conteúdo de informação de um único elemento focal dará erro.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import deng_entropy
>>> round(deng_entropy({Element({'A', 'B'}): 1.0}), 4)
1.585
>>> deng_entropy({})
0

```

## Calcular diretamente a entropia de Deng máxima pelo número de átomos {#usage-dstz.math.stat.moment.max_deng_entropy}

[`max_deng_entropy` · Ver princípio e parâmetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy)

Para comparar a entropia de uma evidência de conjuntos com o limite teórico, passe o número de átomos de todo o quadro.
Três átomos correspondem a 19 estados de massa igual. Se ainda forem precisas as massas ótimas de cada conjunto,
pode chamar `max_deng_entropy_distribution` em quadros pequenos.

```pycon
>>> from dstz.math.stat.moment import max_deng_entropy
>>> [round(max_deng_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 2.3219, 4.2479]

```

## Comparar a dispersão da massa entre elementos focais {#usage-dstz.math.stat.moment.shannon_entropy}

[`shannon_entropy` · Ver princípio e parâmetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.shannon_entropy)

Se interessar apenas quantas opções diferentes recebem massa e se a repartição é uniforme, tome cada opção como uma chave.
No exemplo seguinte, duas classes únicas com metade cada dão entropia de 1 bit.
Se toda a massa passar para um único conjunto que contém as duas classes, resta apenas uma opção e a entropia desce a zero.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import shannon_entropy
>>> shannon_entropy({Element('A'): 0.5, Element('B'): 0.5})
1.0

```

## Quantificar quanta escolha cada evidência ainda deixa {#usage-dstz.math.stat.moment.nonspecificity}

[`nonspecificity` · Ver princípio e parâmetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity)

Quando o anotador só consegue dar um conjunto de etiquetas alternativas, coloque as etiquetas alternativas no mesmo conjunto e conserve a massa total desse conjunto.
No exemplo, toda a massa aponta para um conjunto com duas alternativas, pelo que a não especificidade é 1 bit.
Se se separar em duas classes únicas com metade cada, cada evidência deixa apenas uma escolha e este indicador torna-se zero.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import nonspecificity
>>> nonspecificity({Element({'A', 'B'}): 1.0})
1.0

```

## Avaliar a incerteza em evidência de ordenação {#usage-dstz.math.stat.moment.rps_entropy}

[`rps_entropy` · Ver princípio e parâmetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy)

Ao registar resultados de ordenação, guarde a ordem em tuplos e atribua massa separadamente a ordens contrárias.
No exemplo, toda a massa cai no tuplo com A antes de B; estes dois átomos formam duas permutações de um elemento e duas permutações completas.
Os quatro estados internos correspondem a 2 bits, sem necessidade de dividir manualmente este registo em quatro.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import rps_entropy
>>> rps_entropy({Element(('A', 'B')): 1.0})
2.0

```

## Calcular o limite superior de entropia quando se preserva a ordem das permutações {#usage-dstz.math.stat.moment.max_rps_entropy}

[`max_rps_entropy` · Ver princípio e parâmetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy)

Passe o número total de átomos que podem ser ordenados. Com três átomos, o número de estados internos agrupados por comprimento soma
`3 × 1 + 6 × 4 + 6 × 15 = 117`. Para ver as massas ótimas de cada ordem,
pode chamar `max_rps_entropy_distribution` em quadros pequenos.

```pycon
>>> from dstz.math.stat.moment import max_rps_entropy
>>> [round(max_rps_entropy(n), 4) for n in (1, 2, 3)]
[0.0, 3.3219, 6.8704]

```

## Verificar quão diferentes são os conteúdos de informação dos elementos focais {#usage-dstz.math.stat.moment.information_var}

[`information_var` · Ver princípio e parâmetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

Ao comparar duas distribuições com conteúdo médio de informação semelhante, confirme primeiro que cada soma de massas é 1 e compare depois a variância do conteúdo de informação.
No exemplo, o conteúdo de informação das três classes únicas é 1, 2 e 2 bits, todas a meia bit da média ponderada 1.5, pelo que a variância é 0.25 bits quadrados.
Um mapeamento vazio também devolve zero; ao ver variância zero, confirme primeiro que a entrada tem realmente dados.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_var
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> information_var(ev)
0.25
>>> information_var({})
0

```

## Comparar o conteúdo de informação de acontecimentos de uma classe e de acontecimentos ordenados {#usage-dstz.math.stat.moment.information_content}

[`information_content` · Ver princípio e parâmetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.information_content)

Determine primeiro que estados internos quer contar e passe depois a massa deste elemento focal na distribuição original.
Com massa igual a 0.5, uma classe única A tem um só estado interno e conteúdo de informação de 1 bit.
Para A e B ordenados, ao escolher o gerador de permutações os quatro estados internos aumentam o conteúdo para 3 bits; manter o conjunto de partes por omissão deixaria de contar uma ordem.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import information_content
>>> information_content(Element('A'), 0.5)
1.0
>>> from dstz.element.permutation import permutation_set
>>> information_content(Element(('A', 'B')), 0.5, event_generator=permutation_set)
3.0

```

## Encontrar elementos focais com conteúdo de informação acima da média da distribuição {#usage-dstz.math.stat.moment.central_information_content}

[`central_information_content` · Ver princípio e parâmetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment.central_information_content)

Retire da mesma atribuição de massas o elemento focal e a massa correspondente, conservando a distribuição completa para calcular a média.
Com uma única classe, o desvio é zero. No segundo exemplo, o conteúdo de informação de A é 1 bit, abaixo da média 1.5, pelo que o resultado é menos 0.5 bits.
Para destacar entradas com conteúdo de informação acima da média, basta conservar os elementos focais com desvio positivo.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import central_information_content
>>> central_information_content(Element('A'), 1, {Element('A'): 1})
0.0
>>> ev = {Element('A'): 0.5, Element('B'): 0.25, Element('C'): 0.25}
>>> central_information_content(Element('A'), 0.5, ev)
-0.5

```

## Implementação interna

Estas funções auxiliares são disponibilizadas para leitura do código-fonte e depuração.

### Verificar o intervalo de entrada da entropia máxima {#usage-dstz.math.stat.moment._check_frame_size}

[`_check_frame_size` · Ver princípio e parâmetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment._check_frame_size)

Conte primeiro o número de átomos distintos nos dados e calcule depois o limite superior. Com um único átomo ainda existe um estado viável;
um quadro vazio não tem elementos focais não vazios a que se possa atribuir massa positiva.

```pycon
>>> from dstz.math.stat.moment import _check_frame_size
>>> _check_frame_size(1) is None
True

```

### Diagnosticar as entradas de massa zero ignoradas no cálculo de entropia {#usage-dstz.math.stat.moment._positive_items}

[`_positive_items` · Ver princípio e parâmetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment._positive_items)

Ao depurar funções estatísticas, percorra este gerador interno para ver que entradas participam realmente na soma.
No exemplo, A tem massa zero, pelo que a saída contém apenas B com massa 1; um mapeamento vazio não produz nenhum item.
Para verificar todos os dados é preciso iterar até ao fim; os valores ilegais de entradas posteriores só dão erro quando são lidos.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.math.stat.moment import _positive_items
>>> ev = {Element('A'): 0.0, Element('B'): 1.0}
>>> [(key.value, mass) for key, mass in _positive_items(ev)]
[('B', 1.0)]
>>> list(_positive_items({}))
[]

```

### Verificar o número de estados internos de um elemento focal de permutação {#usage-dstz.math.stat.moment._rps_state_count}

[`_rps_state_count` · Ver princípio e parâmetros](../../../../api/math/stat/moment.md#dstz.math.stat.moment._rps_state_count)

Passe o número de átomos distintos no elemento focal. Três átomos formam 3 permutações de um elemento,
6 permutações de dois elementos e 6 permutações completas, num total de 15.

```pycon
>>> from dstz.math.stat.moment import _rps_state_count
>>> [_rps_state_count(k) for k in range(4)]
[0, 1, 4, 15]

```
