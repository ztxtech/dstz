# Comparar e tratar conflitos

[`dstz.evpiece.fusion` API](../../../api/evpiece/fusion.md)

## Verificar se duas fontes são completamente mutuamente exclusivas {#usage-dstz.evpiece.fusion.conflict_mass}

[`conflict_mass` · Ver princípio e parâmetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conflict_mass)

Antes de escolher a combinação normalizada, alinhar primeiro a codificação das classes e calcular a quantidade de conflito.
No exemplo, uma fonte só reconhece a classe 1 e a outra só reconhece a classe 2; devolver 1.0 significa que não há massa compatível.
Nesse caso a conjunção normalizada não tem denominador disponível; pode rever-se a observação ou escolher explicitamente uma regra que conserve o conflito.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conflict_mass
>>> conflict_mass(Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0}))
1.0

```

## Devolver ao conjunto de todos os candidatos os julgamentos que não se podem reconciliar {#usage-dstz.evpiece.fusion.yager_rule}

[`yager_rule` · Ver princípio e parâmetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.yager_rule)

Se, quando os relatórios entram em contradição, se quiser reconsiderar todas as classes, passar o referencial completo, incluindo classes que nenhum dos dois relatórios menciona.
No exemplo, as classes 1 e 2 estão em conflito total, pelo que o conjunto completo que contém 1, 2 e 3 recebe 1.0.
Se o referencial for omitido, a classe 3 não aparecerá no resultado.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import yager_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> yager_rule(a, b, {1, 2, 3})[Element({1, 2, 3})]
1.0

```

## Limitar a divergência aos candidatos que entram em conflito {#usage-dstz.evpiece.fusion.dubois_prade_rule}

[`dubois_prade_rule` · Ver princípio e parâmetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.dubois_prade_rule)

Quando os dois relatórios conseguem ambos restringir o conjunto de candidatos mas discordam sobre a classe concreta, é possível conservar todas as opções propostas por esse par de relatórios.
No exemplo, as classes 1 e 2 são mutuamente exclusivas e o conjunto formado por elas recebe 1.0.
Mesmo que exista ainda a classe 3 no catálogo, este par em conflito não a leva para os candidatos.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import dubois_prade_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> dubois_prade_rule(a, b)[Element({1, 2})]
1.0

```

## Repartir o conflito de dois relatórios de volta pelos apoios originais {#usage-dstz.evpiece.fusion.pcr5_rule}

[`pcr5_rule` · Ver princípio e parâmetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

Quando se quer que a massa em disputa regresse aos julgamentos originais, conservar as massas originais que cada fonte dá a cada elemento focal.
No exemplo, os dois lados apoiam classes diferentes com 1.0 e têm o mesmo peso, pelo que a classe 1 recebe 0.5,
e a outra metade vai para a classe 2. Se participarem três ou mais fontes ao mesmo tempo, passar todas de uma vez à regra multivariada.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr5_rule
>>> a, b = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr5_rule(a, b)[Element({1})]
0.5

```

## Tratar de uma só vez vários relatórios de classificação em conflito {#usage-dstz.evpiece.fusion.pcr6_rule}

[`pcr6_rule` · Ver princípio e parâmetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr6_rule)

Passar em conjunto todas as fontes que devem ser contabilizadas, para evitar que a fusão par a par altere a repartição.
No exemplo, dois relatórios apoiam apenas a classe 1 e o outro apoia apenas a classe 2, pelo que os primeiros recebem dois terços,
e a comparação é True. Repetir o mesmo relatório aumenta a contagem, pelo que é necessário verificar registos duplicados antes de usar.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import pcr6_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> pcr6_rule(left, left, right)[Element({1})] == 2 / 3
True

```

## Ajustar os pesos da interseção e da união segundo o grau de conflito {#usage-dstz.evpiece.fusion.florea_rule}

[`florea_rule` · Ver princípio e parâmetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.florea_rule)

Quando se quer conservar os julgamentos comuns se os relatórios concordam e alargar o conjunto de candidatos se divergem muito, pode usar-se esta regra.
No exemplo, os dois relatórios estão em conflito total, o peso da parte da interseção desce a zero e a união das classes 1 e 2 recebe 1.0.
Se a jusante for obrigatório escolher uma única classe, ainda é preciso escolher outro critério de decisão.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import florea_rule
>>> left, right = Evidence({Element(1): 1.0}), Evidence({Element(2): 1.0})
>>> florea_rule(left, right)[Element({1, 2})]
1.0

```

## Criar uma linha de base de média com pesos iguais para vários relatórios de classificação {#usage-dstz.evpiece.fusion.mean_rule}

[`mean_rule` · Ver princípio e parâmetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.mean_rule)

Depois de alinhar as classes de cada relatório, passar cada fonte uma vez; os elementos focais ausentes numa fonte contam como zero.
O exemplo dá apenas um relatório, pelo que a massa da classe 1 continua a ser 1.0, o que permite verificar a notação das chaves.
Se se acrescentar outro relatório que só apoia a classe 2, as duas classes ficam cada uma com metade.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import mean_rule
>>> mean_rule(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```

## Medir a diferença entre dois relatórios com classes compostas {#usage-dstz.evpiece.fusion.jousselme_distance}

[`jousselme_distance` · Ver princípio e parâmetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.jousselme_distance)

Ao comparar as saídas de dois métodos, conservar os elementos focais compostos e unificar os identificadores das classes, para que conjuntos com sobreposição manifestem similaridade.
No exemplo, a distância de um relatório a si próprio é 0.0, o que serve de verificação de consistência.
Ao comparar vários relatórios, pode ordenar-se pela distância crescente para encontrar o resultado mais próximo do relatório de referência.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import jousselme_distance
>>> a = Evidence({Element(1): 1.0})
>>> jousselme_distance(a, a)
0.0

```

## Reduzir o conjunto de candidatos com uma condição já confirmada {#usage-dstz.evpiece.fusion.conditioning}

[`conditioning` · Ver princípio e parâmetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning)

Só quando a nova informação pode ser tratada como facto certo se deve usar como acontecimento condicionante.
No exemplo, o relatório original permite 1 ou 2; depois de confirmar o acontecimento 1, a massa do ponto único 1 passa a ser 1.0.
Se a condição não intersectar nenhum elemento focal de massa positiva, há que rever a origem da condição, pois não é possível normalizar diretamente.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import conditioning
>>> conditioning(Evidence({Element({1, 2}): 1.0}), 1)[Element({1})]
1.0

```

## Implementação interna

Estas funções auxiliares são disponibilizadas para leitura do código-fonte e depuração.

### Verificar o formato da evidência de mundo fechado antes da fusão {#usage-dstz.evpiece.fusion._closed}

[`_closed` · Ver princípio e parâmetros](../../../api/evpiece/fusion.md#dstz.evpiece.fusion._closed)

Ao importar um relatório de classificação, confirmar primeiro que todas as classes possíveis estão no referencial e que o conjunto vazio não tem massa positiva.
No exemplo, depois de introduzir o escalar 1, a consulta com o conjunto unitário ainda lê 1.0.
Se o relatório original atribuiu massa ao conjunto vazio, esclarecer primeiro o que essa massa representa antes de decidir se se adotam regras de mundo fechado.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.fusion import _closed
>>> _closed(Evidence({Element(1): 1.0}))[Element({1})]
1.0

```
