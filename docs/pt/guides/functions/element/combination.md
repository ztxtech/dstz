# Gerar conjuntos e subconjuntos

[`dstz.element.combination` API](../../../api/element/combination.md)

## Agregar registos que usam escalares e conjuntos unitários {#usage-dstz.element.combination.focal_set}

[`focal_set` · Ver princípio e parâmetros](../../../api/element/combination.md#dstz.element.combination.focal_set)

Diferentes fontes de dados podem escrever a mesma cor como cadeia de caracteres ou como conjunto unitário; antes de agregar massa, unifique primeiro a representação.
O exemplo confirma que red passa a ser um conjunto com apenas uma cor.
Quando aparecer uma permutação, é preciso decidir primeiro se a ordem é descartada e só depois converter explicitamente.

```pycon
>>> from dstz.element.combination import focal_set
>>> focal_set('red') == {'red'}
True

```

## Distinguir candidatos ainda por resolver de acontecimentos que se verificam em simultâneo {#usage-dstz.element.combination.ternary_features}

[`ternary_features` · Ver princípio e parâmetros](../../../api/element/combination.md#dstz.element.combination.ternary_features)

Fixe a ordem das proposições e gere as características dos vértices elemento focal a elemento focal. Se se souber que A e B se verificam em simultâneo, atribua diretamente 1 a ambos.
O registo seguinte indica que A e B ainda estão por resolver e que C já foi excluído.

```pycon
>>> from dstz.element.combination import ternary_features
>>> ternary_features('ABC', {'A', 'B'})
{'A': 0, 'B': 0, 'C': -1}
>>> ternary_features('ABC', 'A')
{'A': 1, 'B': -1, 'C': -1}

```

## Construir uma tabela de verdade ternária completa {#usage-dstz.element.combination.ternary_codes}

[`ternary_codes` · Ver princípio e parâmetros](../../../api/element/combination.md#dstz.element.combination.ternary_codes)

Fixe primeiro a ordem das proposições e emparelhe depois cada linha de codificação com a proposição. Dois testes dão nove registos,
incluindo deteção simultânea, exclusão simultânea e qualquer resultado de teste semicerdadeiro.

```pycon
>>> from dstz.element.combination import ternary_codes
>>> list(ternary_codes(1))
[(-1,), (0,), (1,)]
>>> len(list(ternary_codes(2)))
9

```

## Verificar quantos estados contém cada elemento focal na distribuição de entropia máxima {#usage-dstz.element.combination.max_deng_codes}

[`max_deng_codes` · Ver princípio e parâmetros](../../../api/element/combination.md#dstz.element.combination.max_deng_codes)

Fixe a dimensão do referencial, exclua −1 bit a bit e conserve os átomos correspondentes a 0 e 1.
Com dois átomos há cinco códigos de massa igual, dos quais três se projetam no mesmo conjunto de dois elementos.

```pycon
>>> from dstz.element.combination import max_deng_codes
>>> list(max_deng_codes(2))
[(-1, 0), (0, -1), (0, 0), (0, 1), (1, 0)]

```

## Preparar etiquetas alfabéticas para cálculos manuais de pequena escala {#usage-dstz.element.combination.simple_space}

[`simple_space` · Ver princípio e parâmetros](../../../api/element/combination.md#dstz.element.combination.simple_space)

Para calcular três hipóteses mutuamente exclusivas, basta passar o número de hipóteses para obter etiquetas fáceis de escrever.
O exemplo só aparece como A, B, C depois de ordenado; o conjunto original não tem ordem fixa.
Se servir para índices de vetores, conserve esta ordem ordenada.

```pycon
>>> from dstz.element.combination import simple_space
>>> sorted(str(x) for x in simple_space(3))
['A', 'B', 'C']

```

## Listar os acontecimentos candidatos, incluindo o conjunto vazio {#usage-dstz.element.combination.powerset}

[`powerset` · Ver princípio e parâmetros](../../../api/element/combination.md#dstz.element.combination.powerset)

Para verificar o conflito produzido pela combinação, coloque dois átomos no mesmo referencial e ative a opção do conjunto vazio.
No exemplo, os quatro itens representam, por ordem, o conjunto vazio, apenas A, o conjunto formado pelos dois e apenas B.
O primeiro item aparece como tuplo vazio por causa da ordenação; o elemento focal real continua a guardar um conjunto.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import powerset
>>> s = {Element('A'), Element('B')}
>>> sorted(tuple(sorted(x.value)) for x in powerset(s, allow_empty=True))
[(), ('A',), ('A', 'B'), ('B',)]

```

## Implementação interna

Estas funções auxiliares são disponibilizadas para leitura do código-fonte e depuração.

### Diagnosticar membros de subconjuntos envolvidos mais do que uma vez {#usage-dstz.element.combination._raw_atoms}

[`_raw_atoms` · Ver princípio e parâmetros](../../../api/element/combination.md#dstz.element.combination._raw_atoms)

Ao misturar átomos construídos à mão com elementos gerados pelas ferramentas, podem verificar-se os valores intermédios antes de formar o subconjunto.
No exemplo, A perde uma camada de envolvimento e B conserva-se tal como está, pelo que o conjunto construído depois pode ser comparado diretamente com as etiquetas originais.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.element.combination import _raw_atoms
>>> _raw_atoms([Element('A'), 'B'])
['A', 'B']

```
