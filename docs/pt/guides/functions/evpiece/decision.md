# Tomar decisões a partir da evidência

[`dstz.evpiece.decision` API](../../../api/evpiece/decision.md)

## Decidir se se deve rejeitar entre candidatos empatados {#usage-dstz.evpiece.decision.decide}

[`decide` · Ver princípio e parâmetros](../../../api/evpiece/decision.md#dstz.evpiece.decision.decide)

Quando só se pode escolher uma classe, veja primeiro se o critério predefinido dá uma resposta única. No exemplo, toda a massa está no conjunto formado por A e B; após a divisão igual, os dois empatam, e tomar o primeiro item do conjunto perderia a informação do empate.
Para conservar a opção de rejeição, use `bel_reject`; no segundo exemplo, o 0.4 de A é inferior ao 0.6 do seu complemento, pelo que se devolve um conjunto vazio e se pode enviar esta amostra para revisão.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.decision import decide
>>> decide(Evidence({Element({'A', 'B'}): 1.0})) == {Element({'A'}), Element({'B'})}
True
>>> source = Evidence({Element('A'): 0.4, Element('B'): 0.3, Element('C'): 0.3})
>>> decide(source, criterion='bel_reject')
set()

```

## Recuperar evidência de conjuntos aninhados a partir de probabilidades de classificação {#usage-dstz.evpiece.decision.inverse_pignistic}

[`inverse_pignistic` · Ver princípio e parâmetros](../../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic)

Depois de obter as probabilidades da saída de um classificador, confirme primeiro que as classes são mutuamente exclusivas e que as probabilidades somam 1.
No exemplo, A e B têm probabilidades 0.75 e 0.25; o conjunto formado pelos dois recebe 0.5,
e o 0.5 restante vai só para A. Calcular de novo o BetP permite verificar as probabilidades originais, mas as mesmas probabilidades também podem vir de outras atribuições de massa.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.decision import inverse_pignistic
>>> inverse_pignistic({'A': 0.75, 'B': 0.25})[Element({'A', 'B'})]
0.5

```
