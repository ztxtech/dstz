# Definir e comparar elementos focais

[`dstz.core.atom` API](../../../api/core/atom.md)

## Escolher os campos de identidade para um elemento focal personalizado {#usage-dstz.core.atom.Item}

[`Item` · Ver princípio e parâmetros](../../../api/core/atom.md#dstz.core.atom.Item)

Quando um elemento focal personalizado tiver de ser usado como chave de dicionário, escolha primeiro os atributos que determinam se dois elementos são iguais e declare depois esses nomes na subclasse.
No exemplo, criam-se dois elementos com o mesmo nome a partir de uma subclasse concreta; na coleção fica apenas um, o que mostra que são tratados como a mesma chave.

```pycon
>>> from dstz.core.atom import Element, Item
>>> labels = [Element('A'), Element('A')]
>>> isinstance(labels[0], Item), len(set(labels))
(True, 1)

```

## Verificar se a subclasse concluiu a inicialização da classe base {#usage-dstz.core.atom.Item.\_\_init\_\_}

[`Item.__init__` · Ver princípio e parâmetros](../../../api/core/atom.md#dstz.core.atom.Item.__init__)

Ao diagnosticar um elemento personalizado a que falta um atributo interno, confirme primeiro que o construtor da subclasse chama o inicializador da classe base.
No exemplo, `True` indica que o atributo reservado foi limpo; o rótulo A real deve continuar a ler-se do atributo público value.

```pycon
>>> from dstz.core.atom import Element
>>> Element('A')._value is None
True

```

## Confirmar que campos de identidade uma subclasse declara {#usage-dstz.core.atom.Item.idattr}

[`Item.idattr` · Ver princípio e parâmetros](../../../api/core/atom.md#dstz.core.atom.Item.idattr)

Ao conceber um tipo novo, liste os atributos necessários para a comparação e para o hash e não inclua informação mutável, como nomes de exibição.
O exemplo lê diretamente a implementação predefinida da propriedade abstrata e obtém uma tupla vazia, enquanto um elemento concreto devolve uma lista com value, o que mostra que a subclasse já especificou a base da comparação.

```pycon
>>> from dstz.core.atom import Element, Item
>>> Item.idattr.fget(Element('A'))
()
>>> Element('A').idattr
['value']

```

## Determinar se dois registos podem partilhar um elemento focal {#usage-dstz.core.atom.Item.\_\_eq\_\_}

[`Item.__eq__` · Ver princípio e parâmetros](../../../api/core/atom.md#dstz.core.atom.Item.__eq__)

Antes de combinar registos de origens diferentes, unifique os rótulos dos dois lados na mesma forma de valor.
No exemplo, dois elementos focais de conjunto criados independentemente comparam-se como iguais, pelo que se pode usar um para procurar o registo escrito com o outro.
Se um lado usar a cadeia A e o outro usar um conjunto só com A, unifique primeiro a representação.

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A'}) == Element({'A'})
True

```

## Verificar as chaves de dicionário com diferentes ordens de entrada {#usage-dstz.core.atom.Item.\_\_hash\_\_}

[`Item.__hash__` · Ver princípio e parâmetros](../../../api/core/atom.md#dstz.core.atom.Item.__hash__)

Dois registos podem listar os mesmos candidatos em ordens diferentes; ao construir um índice, envolvem-se em elementos focais de conjunto.
O exemplo devolve True, o que significa que inverter a ordem de entrada dá o mesmo hash.
Hashes iguais podem ainda colidir; use a comparação de igualdade para decidir se os elementos focais são iguais.

```pycon
>>> from dstz.core.atom import Element
>>> hash(Element({'A', 'B'})) == hash(Element({'B', 'A'}))
True

```

## Distinguir um conjunto de candidatos de uma lista ordenada de candidatos {#usage-dstz.core.atom.Element}

[`Element` · Ver princípio e parâmetros](../../../api/core/atom.md#dstz.core.atom.Element)

Use um conjunto quando se sabe apenas que a resposta está entre A e B; use uma tupla quando é preciso registar a ordem dos candidatos.
No exemplo, trocar os membros de lugar deixa iguais os elementos focais de conjunto, mas torna diferentes os elementos focais de permutação.
Antes de construir uma distribuição, decida primeiro se a tarefa tem de preservar a ordem.

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A', 'B'}) == Element({'B', 'A'})
True
>>> Element(('A', 'B')) == Element(('B', 'A'))
False

```

## Guardar uma classificação existente como elemento focal de permutação {#usage-dstz.core.atom.Element.\_\_init\_\_}

[`Element.__init__` · Ver princípio e parâmetros](../../../api/core/atom.md#dstz.core.atom.Element.__init__)

Organize a classificação como uma tupla pela ordem antes de a passar ao construtor, para que um conjunto não perca as posições.
Na tupla lida de volta, B continua antes de A.
Se se usar um conjunto mutável, nunca modifique o conjunto no local depois de o elemento ter sido usado como chave.

```pycon
>>> from dstz.core.atom import Element
>>> Element(('B', 'A')).value
('B', 'A')

```

## Diagnosticar por que informação adicional não afeta a deduplicação {#usage-dstz.core.atom.Element.idattr}

[`Element.idattr` · Ver princípio e parâmetros](../../../api/core/atom.md#dstz.core.atom.Element.idattr)

Depois de acrescentar uma nota a um elemento, se dois registos continuarem a fundir-se na mesma chave, inspecione os campos usados na comparação.
A lista do exemplo contém apenas value, o que mostra que, mesmo com notas diferentes, dois elementos do mesmo tipo com o mesmo valor continuam iguais.

```pycon
>>> from dstz.core.atom import Element
>>> Element(1).idattr
['value']

```

## Mostrar um único rótulo meteorológico na legenda {#usage-dstz.core.atom.Element.\_\_str\_\_}

[`Element.__str__` · Ver princípio e parâmetros](../../../api/core/atom.md#dstz.core.atom.Element.__str__)

Ao apresentar uma classe prevista, converta o elemento em texto antes de o passar à legenda.
O exemplo obtém rain sem o nome da classe de invólucro.
Texto com o mesmo nome pode vir de tipos diferentes, pelo que se deve conservar o elemento original ao consultar pesos mais tarde.

```pycon
>>> from dstz.core.atom import Element
>>> str(Element('rain'))
'rain'

```

## Identificar a ordem de uma permutação na saída de depuração {#usage-dstz.core.atom.Element.\_\_repr\_\_}

[`Element.__repr__` · Ver princípio e parâmetros](../../../api/core/atom.md#dstz.core.atom.Element.__repr__)

Ao inspecionar um lote de permutações, veja primeiro como um único elemento se apresenta dentro de um contentor.
Os parênteses e a vírgula do exemplo mostram que a tupla subjacente coloca 2 antes de 1.
Para reconstruir objetos a partir de registos, use uma interface de serialização de evidência para guardar a informação de tipo.

```pycon
>>> from dstz.core.atom import Element
>>> repr(Element((2, 1)))
'(2, 1)'

```

## Contar quantos candidatos tem um elemento focal de conjunto {#usage-dstz.core.atom.Element.\_\_len\_\_}

[`Element.__len__` · Ver princípio e parâmetros](../../../api/core/atom.md#dstz.core.atom.Element.__len__)

Ao preparar a divisão igual da massa pelos candidatos, represente primeiro os candidatos como conjunto e verifique depois o comprimento do elemento.
O 2 do exemplo indica que o vermelho e o azul ocupam cada um uma posição.
O conjunto vazio tem comprimento zero; trate o conflito antes de dividir a massa por igual.

```pycon
>>> from dstz.core.atom import Element
>>> len(Element({'red', 'blue'}))
2

```

## Ler os rótulos de uma permutação item a item na ordem original {#usage-dstz.core.atom.Element.\_\_iter\_\_}

[`Element.__iter__` · Ver princípio e parâmetros](../../../api/core/atom.md#dstz.core.atom.Element.__iter__)

Ao processar uma classificação de cores em sequência, coloque as cores numa tupla e itere sobre o elemento.
O exemplo lê red e blue pela ordem original, enquanto cadeias e inteiros dão listas vazias.
Para ler um único rótulo, aceda diretamente a value, para não confundir um escalar com um elemento focal vazio.

```pycon
>>> from dstz.core.atom import Element
>>> list(Element(('red', 'blue')))
['red', 'blue']
>>> list(Element('AB')), list(Element(3))
([], [])

```

## Contar os diferentes átomos cobertos por rótulos {#usage-dstz.core.atom.atom_set}

[`atom_set` · Ver princípio e parâmetros](../../../api/core/atom.md#dstz.core.atom.atom_set)

Para saber que classes aparecem em vários registos, extraia primeiro os átomos de cada valor e forme depois a união.
O exemplo devolve True, o que mostra que red participa como um rótulo completo.
Se também for necessário comparar posições, conserve a permutação original, porque a conversão descarta a ordem.

```pycon
>>> from dstz.core.atom import atom_set
>>> atom_set('red') == {'red'}
True

```
