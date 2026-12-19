# Inferir distribuições marginais a partir de relações multivariadas

[`dstz.evpiece.network` API](../../../api/evpiece/network.md)

## Inferir o estado da estrada a partir das relações do tempo e do piso {#usage-dstz.evpiece.network.infer_marginal}

[`infer_marginal` · Ver princípio e parâmetros](../../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal)

Combine o tempo e o piso em linhas pela ordem dos nomes das colunas, colocando as linhas indistinguíveis no mesmo elemento focal. No exemplo, o piso está molhado quer chova quer neve, pelo que, consultando só o piso, se obtém molhado com 1.0. Depois de acrescentar outros relatórios, se quiser ver as parcelas em contradição, desative a normalização e observe a massa do conjunto vazio.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import infer_marginal
>>> source = Evidence({Element({('雨', '湿'), ('雪', '湿')}): 1.0})
>>> infer_marginal([(('天气', '路面'), source)], ('路面',))[Element({'湿'})]
1.0

```

## Implementação interna

Estas funções auxiliares são disponibilizadas para leitura do código-fonte e depuração.

### Confirmar os nomes das colunas de variáveis antes de juntar tabelas {#usage-dstz.evpiece.network._check_scope}

[`_check_scope` · Ver princípio e parâmetros](../../../api/evpiece/network.md#dstz.evpiece.network._check_scope)

Ao importar uma tabela de relações, coloque os nomes das colunas num tuplo pela ordem original e verifique primeiro nomes repetidos e colunas em branco. No exemplo, tempo e estado da estrada são dois nomes válidos, pelo que o valor devolvido é None e o teste dá True. A seguir, verifique também o número e a ordem das colunas nas linhas de dados reais.

```pycon
>>> from dstz.evpiece.network import _check_scope
>>> _check_scope(('天气', '路况')) is None
True

```

### Combinar vários caminhos que chegam à mesma relação {#usage-dstz.evpiece.network._accumulate}

[`_accumulate` · Ver princípio e parâmetros](../../../api/evpiece/network.md#dstz.evpiece.network._accumulate)

Ao verificar a massa total de um resultado de inferência, confirme primeiro se a tabela guarda massa comum ou massa em logaritmo natural. O exemplo escreve um caminho comum numa tabela vazia e lê depois 0.5 da tabela. No modo logarítmico, todos os caminhos têm de ser primeiro convertidos em logaritmos; somar diretamente os valores da tabela já não representa a massa total.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _accumulate
>>> result = Evidence()
>>> _accumulate(result, Element({(1,)}), 0.5, False)
>>> sum(result.values())
0.5

```

### Alinhar as colunas comuns de dois relatórios de sensores {#usage-dstz.evpiece.network._join}

[`_join` · Ver princípio e parâmetros](../../../api/evpiece/network.md#dstz.evpiece.network._join)

A mesma grandeza física em duas tabelas tem de usar o mesmo nome de coluna e a mesma unidade para se poder emparelhar pelo valor. No exemplo, os dois lados só suportam a temperatura 30; depois da junção continuam a ser a mesma coluna, a mesma linha e massa unitária, pelo que a comparação dá True. Se os nomes das duas colunas forem diferentes, a junção trata-as como variáveis distintas.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> factor = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _join(factor, factor) == factor
True

```

### Descobrir porque é que as colunas comuns não têm linhas correspondentes {#usage-dstz.evpiece.network._join.connect}

[`_join.connect` · Ver princípio e parâmetros](../../../api/evpiece/network.md#dstz.evpiece.network._join.connect)

Use a função de junção exterior para passar dois relatórios que só contêm a coluna de temperatura, conservando as massas em bruto para ver o conflito. No exemplo, um lado só tem 30 e o outro só tem 31, pelo que nenhuma linha satisfaz os dois registos e o resultado é o conjunto vazio. Verifique primeiro as unidades e a precisão da medição, e depois se as duas observações são realmente exclusivas.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()

```

### Verificar a massa compatível depois de eliminar a última coluna {#usage-dstz.evpiece.network._project}

[`_project` · Ver princípio e parâmetros](../../../api/evpiece/network.md#dstz.evpiece.network._project)

Quando um grupo de variáveis é irrelevante para a consulta, pode usar um tuplo vazio como colunas alvo para ver quanta massa compatível resta nessa parte. No exemplo, a linha com temperatura 30 projeta-se no tuplo vazio e o conjunto que a contém continua a ter massa 1.0. Distinga uma tabela de zero colunas que contém uma linha de uma relação vazia sem linhas; esta última representa conflito.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _project
>>> source = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _project(source, ())[1][Element({()})]
1.0

```
