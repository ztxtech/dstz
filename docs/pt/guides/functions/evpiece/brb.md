# Inferir distribuições de graus com uma base de regras de crença

[`dstz.evpiece.brb` API](../../../api/evpiece/brb.md)

## Converter um valor medido em graus de correspondência para cada nível {#usage-dstz.evpiece.brb.reference_matching}

[`reference_matching` · Ver princípio e parâmetros](../../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching)

Cada atributo usa os seus próprios valores de referência em ordem crescente. No exemplo, 70 está entre 60 e 100,
com graus de correspondência de 0.75 e 0.25 para os níveis médio e alto, respetivamente. Escolha a coluna correspondente segundo o antecedente da regra.

```pycon
>>> from dstz.evpiece import reference_matching
>>> reference_matching([60, 70], [0, 60, 100]).tolist()
[[0.0, 1.0, 0.0], [0.0, 0.75, 0.25]]

```

## Verificar quais regras são ativadas pela entrada atual {#usage-dstz.evpiece.brb.rule_activation}

[`rule_activation` · Ver princípio e parâmetros](../../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation)

Cada linha é uma regra e cada coluna é o grau de correspondência de uma entrada com um antecedente dessa regra.
No exemplo, o peso da segunda regra é reduzido para metade, passando a razão de ativação de 3 para 2 a 3 para 1.

```pycon
>>> from dstz.evpiece import rule_activation
>>> rule_activation([[0.6], [0.4]], rule_weights=[1, 0.5]).round(4).tolist()
[0.75, 0.25]

```

## Inferir uma distribuição de graus a partir de várias regras de crença {#usage-dstz.evpiece.brb.brb_inference}

[`brb_inference` · Ver princípio e parâmetros](../../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference)

Alinhe as regras por linha e preencha as colunas dos consequentes pela mesma ordem de graus. No exemplo, as duas regras têm a mesma ativação,
e metade da crença da primeira regra está por atribuir. A última entrada da saída é a parte que continua sem ser atribuída a nenhum grau depois da combinação.

```pycon
>>> from dstz.evpiece import brb_inference
>>> result = brb_inference([[1], [1]], [[0.5, 0], [0, 1]])
>>> result.round(4).tolist()
[0.2, 0.6, 0.2]

```
