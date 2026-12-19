# Converter entre quadros

[`dstz.evpiece.frame` API](../../../api/evpiece/frame.md)

## Aplicar um relatório de categorias grosseiras a um catálogo de categorias finas {#usage-dstz.evpiece.frame.refinement}

[`refinement` · Ver princípio e parâmetros](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement)

Quando um relatório antigo indica apenas a categoria geral a e o novo catálogo a divide em 1 e 2, forneça para a o bloco formado por essas duas subcategorias.
No exemplo, 1.0 fica no bloco inteiro, o que significa que só se sabe que uma das duas se verifica.
Depois pode combinar-se com evidência de categorias finas sem necessidade de repartir manualmente metade por cada subcategoria.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> refinement(Evidence({Element('a'): 1.0}), {'a': {1, 2}})[Element({1, 2})]
1.0

```

## Agregar previsões de categorias finas em evidência de categorias gerais {#usage-dstz.evpiece.frame.coarsening}

[`coarsening` · Ver princípio e parâmetros](../../../api/evpiece/frame.md#dstz.evpiece.frame.coarsening)

Ao relatar resultados de categorias gerais, use o catálogo do refinamento, escrevendo a categoria geral como chave e o conjunto das subcategorias como valor.
No exemplo, a categoria fina 1 já permite determinar que pertence a a, pelo que a categoria geral a recebe 1.0.
Se um elemento focal abranger duas categorias gerais, a massa conserva-se no conjunto formado por essas duas categorias.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import coarsening
>>> coarsening(Evidence({Element(1): 1.0}), {'a': {1, 2}})[Element({'a'})]
1.0

```

## Acrescentar a dimensão desconhecida a um relatório univariado {#usage-dstz.evpiece.frame.vacuous_extension}

[`vacuous_extension` · Ver princípio e parâmetros](../../../api/evpiece/frame.md#dstz.evpiece.frame.vacuous_extension)

Para combinar um relatório univariado com um relatório conjunto, liste primeiro todos os valores possíveis da outra dimensão e alinhe a ordem das colunas.
No exemplo, o valor conhecido a está à esquerda e à direita só existe 1, pelo que o conjunto unitário formado pelo par recebe 1.0.
Se à direita houver outros valores, todos devem entrar no conjunto completo; todo o conjunto de combinações possíveis partilha a massa original.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import vacuous_extension
>>> vacuous_extension(Evidence({Element('a'): 1.0}), {1})[Element({('a', 1)})]
1.0

```

## Extrair uma coluna de evidência de um registo conjunto de duas colunas {#usage-dstz.evpiece.frame.marginalization}

[`marginalization` · Ver princípio e parâmetros](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization)

Os registos conjuntos colocam pares dentro de conjuntos e depois indica-se a coluna a conservar.
O exemplo conserva a coluna da esquerda, pelo que o conjunto unitário que contém a recebe 1.0. Se interessar a coluna da direita, escolha a coordenada 1
e consulte depois o resultado pelos valores da coluna da direita.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> marginalization(Evidence({Element({('a', 1)}): 1.0}))[Element({'a'})]
1.0

```

## Implementação interna

Estas funções auxiliares são disponibilizadas para leitura do código-fonte e depuração.

### Unificar a notação dos elementos focais pontuais antes da transformação {#usage-dstz.evpiece.frame._transform}

[`_transform` · Ver princípio e parâmetros](../../../api/evpiece/frame.md#dstz.evpiece.frame._transform)

Ao tratar dados que misturam escalares e conjuntos, pode usar-se primeiro o construtor de conjuntos como aplicação.
No exemplo, o escalar 1 passa a ser o conjunto que contém apenas 1 e a massa consultada continua a ser 1.0.
Ao substituir pela sua própria aplicação, ela tem de cobrir todas as chaves; os termos de massa zero também passam pela verificação da aplicação.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import _transform
>>> _transform(Evidence({Element(1): 1.0}), set)[Element({1})]
1.0

```

### Verificar se cada categoria fina tem uma única pertença {#usage-dstz.evpiece.frame._owners}

[`_owners` · Ver princípio e parâmetros](../../../api/evpiece/frame.md#dstz.evpiece.frame._owners)

Antes de agregar as categorias finas, liste para cada categoria grosseira as categorias finas que contém.
No exemplo, a tabela inversa liga a categoria fina 1 à categoria grosseira a, o que permite depois classificar diretamente por ela.
Se duas categorias grosseiras incluírem 1, corrija primeiro a partição e só depois faça o engrossamento.

```pycon
>>> from dstz.evpiece.frame import _owners
>>> _owners({'a': {1}})
{1: 'a'}

```

### Verificar que subcategorias contém o elemento focal grosseiro depois de expandido {#usage-dstz.evpiece.frame.refinement.expand}

[`refinement.expand` · Ver princípio e parâmetros](../../../api/evpiece/frame.md#dstz.evpiece.frame.refinement.expand)

Para diagnosticar omissões no resultado do refinamento, passe pela função exterior de refinamento um elemento focal que contenha apenas a e o respetivo bloco.
O exemplo devolve True, o que mostra que o mesmo conjunto expandido contém 1 e 2.
Se o elemento focal original contiver várias categorias gerais, o resultado esperado é a união de todos os blocos correspondentes.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True

```

### Verificar se a projeção de várias linhas elimina corretamente os duplicados {#usage-dstz.evpiece.frame.marginalization.project}

[`marginalization.project` · Ver princípio e parâmetros](../../../api/evpiece/frame.md#dstz.evpiece.frame.marginalization.project)

Através da função exterior de marginalização, passe duas linhas com a coluna da esquerda igual e a da direita diferente e conserve a coluna da esquerda.
A comparação do exemplo dá True, mostrando que após a projeção resta apenas um a.
As duas linhas pertenciam originalmente ao mesmo elemento focal, pelo que a massa desse elemento focal só deve ser contada uma vez.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True

```
