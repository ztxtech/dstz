# Preservar a ordem dos candidatos

[`dstz.element.permutation` API](../../../api/element/permutation.md)

## Listar todas as classificações não vazias de dois candidatos {#usage-dstz.element.permutation.permutation_set}

[`permutation_set` · Ver princípio e parâmetros](../../../api/element/permutation.md#dstz.element.permutation.permutation_set)

Quando for necessário considerar ao mesmo tempo os casos de escolher apenas um e de escolher dois, passe dois candidatos e mantenha as definições por omissão.
O exemplo lista quatro resultados, contando como distintos A em primeiro e B em primeiro.
Se também for preciso representar conflito, pode ativar a opção de permutação vazia.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import permutation_set
>>> s = {Element('A'), Element('B')}
>>> sorted(x.value for x in permutation_set(s))
[('A',), ('A', 'B'), ('B',), ('B', 'A')]

```

## Filtrar candidatos comuns pela ordem da lista principal {#usage-dstz.element.permutation.left_intersection}

[`left_intersection` · Ver princípio e parâmetros](../../../api/element/permutation.md#dstz.element.permutation.left_intersection)

Coloque à esquerda a lista cuja ordem se quer conservar; a outra lista serve apenas para filtrar.
No primeiro exemplo, 3 continua antes de 2; no segundo, os dois 1 são eliminados por não constarem à direita.
Se as duas listas forem trocadas, a ordem que se conserva pode mudar.

```pycon
>>> from dstz.element.permutation import left_intersection
>>> left_intersection((1, 3, 2), (2, 3))
(3, 2)
>>> left_intersection((1, 1, 2), (2,))
(2,)

```

## Combinar duas classificações e identificar itens empatados {#usage-dstz.element.permutation.order_code_intersection}

[`order_code_intersection` · Ver princípio e parâmetros](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection)

As duas classificações têm de ser lidas repetidamente, por isso converta primeiro os iteradores de uso único em tuplos.
No primeiro exemplo, a posição combinada de c é anterior à de b, pelo que só há um resultado.
No segundo exemplo, a e b empatam, obtendo-se duas candidatas singulares; ao distribuir massa é preciso considerar os dois resultados.

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('b', 'c'), ('c', 'a', 'b'))
[('c', 'b')]
>>> order_code_intersection('ab', 'ba')
[('a',), ('b',)]

```

## Implementação interna

Estas funções auxiliares são disponibilizadas para leitura do código-fonte e depuração.

### Verificar a ordem das etiquetas antes da expansão em permutações {#usage-dstz.element.permutation._raw_atoms}

[`_raw_atoms` · Ver princípio e parâmetros](../../../api/element/permutation.md#dstz.element.permutation._raw_atoms)

Quando a classificação mistura elementos envolvidos e etiquetas originais, verifique se os membros passados ao construtor de permutações já estão desembrulhados.
O exemplo lê B, A, mostrando que o primeiro item, depois de retirar o invólucro, continua à frente.
Se a entrada já for um conjunto, não é possível recuperar a classificação original.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.permutation import _raw_atoms
>>> _raw_atoms([Element('B'), 'A'])
['B', 'A']

```

### Rastrear os vários resultados produzidos por posições empatadas {#usage-dstz.element.permutation.order_code_intersection.swap_key_value}

[`order_code_intersection.swap_key_value` · Ver princípio e parâmetros](../../../api/element/permutation.md#dstz.element.permutation.order_code_intersection.swap_key_value)

Ao depurar a interseção por código de ordem, podem usar-se duas classificações de cores completamente inversas para acionar o passo interno de agrupamento.
Vermelho e azul caem ambos no código de posição 1; o grupo escolhe apenas uma cor de cada vez, por isso a chamada externa devolve dois tuplos singulares.
Este passo ocorre dentro da função e o efeito do agrupamento pode ser observado nas ordens candidatas devolvidas.

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]

```
