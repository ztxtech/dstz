# Combinar e retrair evidência com matrizes

[`dstz.math.matrix.dual` API](../../../../api/math/matrix/dual.md)

## Verificar uma regra de combinação com uma matriz à escolha {#usage-dstz.math.matrix.dual.matrix_rule}

[`matrix_rule` · Ver princípio e parâmetros](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule)

Passe a ordem dos átomos da matriz tal como está para `fod`. O exemplo usa `get_qfrm(2)` para verificar a conjunção: leia primeiro o conflito `0.75` e o `0.25` que fica para `A` e, em seguida, coloque o resultado em primeiro lugar e defina `mul=False` para retirar a segunda peça de evidência. A segunda peça de evidência guarda `0.25` para o conjunto completo, pelo que todas as somas sobre superconjuntos são positivas e a primeira peça de evidência pode ser recuperada depois da retração. Se ela só suportar `B`, a conjunção já não distingue se a primeira peça apoia `A` ou o conjunto vazio. Quando aparece `0/0`, só se obtém uma solução candidata.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.const import get_qfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> matrix, frame = get_qfrm(2), ['A', 'B']
>>> result = matrix_rule(first, second, matrix, frame)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)
>>> matrix_rule(result, second, matrix, frame, mul=False) == first
True

```

## Conservar a divergência entre dois dispositivos {#usage-dstz.math.matrix.dual.conjunctive_rule}

[`conjunctive_rule` · Ver princípio e parâmetros](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule)

Quando dois dispositivos avaliam independentemente o mesmo alvo, pode calcular primeiro a conjunção e ver quanta evidência se contradiz. No exemplo, o primeiro só suporta `A`, e o segundo dá `0.75` a `B` e deixa o restante aberto a `A` ou `B`. O `0.75` no conjunto vazio do resultado é conflito, e a massa que fica para `A` é `0.25`. Se for precisa normalização adicional pelas massas não vazias, considere `dstz.ds_rule`.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import conjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> result = conjunctive_rule(first, second)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)

```

## Retirar um dispositivo de um resultado conjuntivo {#usage-dstz.math.matrix.dual.de_conjunctive_rule}

[`de_conjunctive_rule` · Ver princípio e parâmetros](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule)

Quando um dispositivo precisa de nova calibração, pode primeiro remover a evidência que contribuiu antes. Passe o resultado conjuntivo que conserva o conflito em `ev1` e a evidência original do dispositivo em `ev2`. O exemplo recupera massa `1.0` em `A` para o outro dispositivo. Aqui `ev2` atribui `0.25` ao conjunto completo, pelo que todas as somas sobre superconjuntos são não nulas. Se alguma soma sobre superconjuntos for zero, várias peças de evidência podem produzir o mesmo resultado mesmo conservando o conflito. Se só se guardou o resultado normalizado, a quantidade original de conflito já se perdeu. Em ambos os casos, é preferível recalcular a partir dos dados brutos.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> combined = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> known = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> de_conjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## Reunir candidatos apoiados por pelo menos um dispositivo {#usage-dstz.math.matrix.dual.disjunctive_rule}

[`disjunctive_rule` · Ver princípio e parâmetros](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule)

Quando só se sabe que pelo menos um dispositivo é fiável mas não se consegue dizer qual, podem conservar-se os candidatos indicados por ambos. No exemplo, o primeiro só escolhe `A`, e o segundo escolhe `B` ou admite ambos. Depois da combinação, a massa em `{'A', 'B'}` é `1.0`, o que significa que os dois candidatos ainda não se distinguem; não se pode concluir que cada um tenha metade da probabilidade.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import disjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> disjunctive_rule(first, second)[Element({'A', 'B'})]
1.0

```

## Recuperar a outra peça de evidência a partir de uma união de candidatos {#usage-dstz.math.matrix.dual.de_disjunctive_rule}

[`de_disjunctive_rule` · Ver princípio e parâmetros](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule)

Quando se conhece a atribuição original de uma fonte e o resultado disjuntivo das duas fontes, passe-os pela ordem "resultado, fonte conhecida". No exemplo, a fonte conhecida tem massa `0.25` no conjunto vazio, o que conserva a informação necessária para distinguir a outra peça de evidência, e por isso se recupera massa `1.0` em `A`. Se as somas sobre subconjuntos da fonte conhecida contiverem zero, é melhor guardar também os registos originais.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_disjunctive_rule
>>> combined = Evidence({Element({'A'}): 0.25, Element({'A', 'B'}): 0.75})
>>> known = Evidence({Element(set()): 0.25, Element({'B'}): 0.75})
>>> de_disjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## Implementação interna

Estas funções auxiliares são disponibilizadas para leitura do código-fonte e depuração.

### Diagnosticar componentes nulas na combinação inversa {#usage-dstz.math.matrix.dual._combine}

[`_combine` · Ver princípio e parâmetros](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine)

Ao depurar `matrix_rule`, observe primeiro os dois vetores transformados. Coloque os valores combinados à esquerda e o fator conhecido à direita, e passe `False`. No exemplo, o primeiro termo dá `0.5`, enquanto os dois números do segundo termo são zero, pelo que o zero devolvido é apenas um valor candidato. Para trabalhar com a evidência original, chame diretamente a função de combinação inversa correspondente.

```pycon
>>> from dstz.math.backend import as_array
>>> from dstz.math.matrix.dual import _combine
>>> _combine(as_array([1, 0]), as_array([2, 0]), False).tolist()
[0.5, 0.0]

```

### Decidir se um resultado de inversão serve como atribuição de massa {#usage-dstz.math.matrix.dual._positive_masses}

[`_positive_masses` · Ver princípio e parâmetros](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses)

Ao verificar um resultado de inversão, passe a ordem original dos átomos. No exemplo, as duas posições representam o conjunto vazio e `{'A'}`, respetivamente, e a distribuição devolvida conserva apenas a segunda com massa `1.0`. Se um valor negativo exceder a tolerância, reveja a matriz e o fator conhecido; tomar o valor absoluto alteraria a atribuição de massa.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.dual import _positive_masses
>>> _positive_masses([0, 1], ['A'])[Element({'A'})]
1.0

```

### Confirmar qual transformação uma regra de combinação usa {#usage-dstz.math.matrix.dual._standard_rule}

[`_standard_rule` · Ver princípio e parâmetros](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule)

Ao depurar uma regra padrão, comece com uma peça de evidência que só suporta `A` como teste. A conjunção usa `commonality` e passa `True`; as duas entradas são conhecidas como `A`, pelo que o resultado deve manter-se igual. Com dados reais, chame diretamente `conjunctive_rule` ou `disjunctive_rule` e deixe que escolham a transformação.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import _standard_rule
>>> source = Evidence({Element({'A'}): 1.0})
>>> _standard_rule(source, source, 'commonality', True) == source
True

```
