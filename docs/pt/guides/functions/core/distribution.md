# Construir e atualizar funções de massa

[`dstz.core.distribution` API](../../../api/core/distribution.md)

## Registar a massa de uma única categoria e de um grupo candidato {#usage-dstz.core.distribution.Evidence}

[`Evidence` · Ver princípio e parâmetros](../../../api/core/distribution.md#dstz.core.distribution.Evidence)

A previsão meteorológica pode apoiar diretamente a chuva ou apenas estabelecer que se verifica um dos dois casos, chuva e céu limpo. Registe as duas parcelas de massa, respetivamente, no conjunto singular e no conjunto candidato; o exemplo obtém dois registos com massa total 1. Antes de combinar evidências é preciso verificar ainda se cada peso é não negativo.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> weather = Evidence({Element({'rain'}): 0.6, Element({'rain', 'dry'}): 0.4})
>>> len(weather), sum(weather.values())
(2, 1.0)

```

## Construir uma distribuição de evidência a partir de uma tabela existente {#usage-dstz.core.distribution.Evidence.\_\_init\_\_}

[`Evidence.__init__` · Ver princípio e parâmetros](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__init__)

Ao importar várias afirmações de uma vez, envolva primeiro os elementos focais em elementos e organize os pesos como números de vírgula flutuante.
O 1 do exemplo representa um único registo.
Para verificar se está normalizada, é preciso calcular à parte a soma de todos os pesos.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> len(Evidence({Element({'A'}): 1.0}))
1

```

## Escrever ou atualizar pesos existentes um a um {#usage-dstz.core.distribution.Evidence.\_\_setitem\_\_}

[`Evidence.__setitem__` · Ver princípio e parâmetros](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__setitem__)

Ao ler os resultados dos sensores um a um, pode criar-se primeiro uma distribuição vazia e atribuir depois cada um com a mesma representação de elemento focal.
O exemplo lê de volta 1.0, o que indica que esta massa foi guardada.
Atribuir novamente à mesma chave sobrescreve o valor antigo; para acumular é preciso ler primeiro o valor original.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> source = Evidence()
>>> source[Element({'A'})] = 1.0
>>> source[Element({'A'})]
1.0

```

## Procurar o peso de um registo existente pelo rótulo {#usage-dstz.core.distribution.Evidence.\_\_getitem\_\_}

[`Evidence.__getitem__` · Ver princípio e parâmetros](../../../api/core/distribution.md#dstz.core.distribution.Evidence.__getitem__)

Na consulta use o mesmo tipo de rótulo que na escrita; não é preciso conservar o objeto chave criado inicialmente.
O exemplo volta a envolver a cadeia A e continua a ler 1.0.
Se um elemento focal em falta deve ser tratado como zero, pode usar-se get com valor predefinido depois de verificar o tipo da chave.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> Evidence({Element('A'): 1.0})[Element('A')]
1.0

```
