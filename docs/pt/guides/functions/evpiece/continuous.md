# Representar e combinar evidência contínua com intervalos

[`dstz.evpiece.continuous` API](../../../api/evpiece/continuous.md)

## Descrever o intervalo de medição com uma distribuição dos extremos {#usage-dstz.evpiece.continuous.IntervalEvidence}

[`IntervalEvidence` · Ver princípio e parâmetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence)

Se cada medição só fornece um intervalo, determine primeiro os limites inferior e superior de todos os extremos possíveis e use depois uma função para descrever a densidade com que surgem os vários pares de extremos. O exemplo restringe os extremos a `[0, 1]`; o extremo esquerdo não pode exceder o direito, por isso a área das escolhas possíveis é `0.5` e a densidade uniforme deve ser `2`.
`bel(0, 0.5)` devolve `0.25`, o que indica que um quarto dos intervalos cai inteiramente na metade esquerda.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(0, 0.5), 6)
0.25

```

## Ajustar a precisão da integração de uma densidade suave {#usage-dstz.evpiece.continuous.IntervalEvidence.\_\_init\_\_}

[`IntervalEvidence.__init__` · Ver princípio e parâmetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.__init__)

Calcule primeiro com o valor por omissão `panels=2`, duplique depois o número de segmentos e compare se o resultado da consulta em causa se mantém estável.
Cada segmento estima o erro por Gauss–Kronrod e subdivide-se adaptativamente. Na construção verificam-se apenas os pontos de amostragem e os três vértices; picos estreitos ou valores negativos locais podem passar despercebidos.
O exemplo muda o domínio de suporte para `[0, 2]`, a área possível dos pares de extremos passa a ser `2` e a densidade constante tem de ser `0.5` para a massa total ser `1`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 2, lambda l, r: 0.5, panels=3)
>>> round(e.bel(0, 2), 8)
1.0

```

## Distinguir densidade de massa de intervalo {#usage-dstz.evpiece.continuous.IntervalEvidence.density}

[`IntervalEvidence.density` · Ver princípio e parâmetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.density)

Ao verificar uma função de densidade personalizada, passe um par de extremos. O exemplo devolve `2.0` em `(0.2, 0.8)`.
A densidade pode ser maior do que 1 e a probabilidade de um par de extremos individual continua a ser zero. Para calcular a massa que cai num determinado intervalo, use `bel`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda l, r: 2).density(0.2, 0.8)
2.0

```

## Calcular a massa inteiramente contida no intervalo alvo {#usage-dstz.evpiece.continuous.IntervalEvidence.bel}

[`IntervalEvidence.bel` · Ver princípio e parâmetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.bel)

Use `bel` quando se exige que todo o intervalo de medição esteja dentro do intervalo permitido. O exemplo consulta `[-1, 0.5]`;
os extremos só podem cair em `[0, 1]`, por isso o intervalo efetivo é `[0, 0.5]`. O valor devolvido `0.25`
só inclui os intervalos cujos dois extremos estão nesse intervalo; os intervalos que atravessam `0.5` não são incluídos.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).bel(-1, 0.5), 6)
0.25

```

## Calcular a massa que coincide com a consulta em pelo menos um ponto {#usage-dstz.evpiece.continuous.IntervalEvidence.pl}

[`IntervalEvidence.pl` · Ver princípio e parâmetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.pl)

Para saber se o intervalo de medição pode conter um valor, use esse valor ao mesmo tempo como os dois extremos da consulta.
No exemplo, metade dos intervalos cobre `0.5`, por isso `pl(0.5, 0.5)` devolve `0.5`.
Para os mesmos dados, `bel(0.5, 0.5)` é zero, porque a densidade contínua não tem massa concentrada nesse ponto.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> ranges = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(ranges.pl(0.5, 0.5), 6), ranges.bel(0.5, 0.5)
(0.5, 0.0)

```

## Consultar a massa que contém todo o intervalo alvo {#usage-dstz.evpiece.continuous.IntervalEvidence.q}

[`IntervalEvidence.q` · Ver princípio e parâmetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.q)

Use `q` quando se exige que uma única medição contenha simultaneamente todos os valores de `0.25` a `0.75`.
O extremo esquerdo só pode cair em `[0, 0.25]` e o extremo direito só pode cair em `[0.75, 1]`.
No exemplo a densidade é `2`, por isso os intervalos válidos ocupam `2 × 0.25 × 0.25 = 0.125`.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> round(IntervalEvidence(0, 1, lambda l, r: 2).q(0.25, 0.75), 6)
0.125

```

## Verificar a proporção de conflito após a fusão {#usage-dstz.evpiece.continuous.IntervalEvidence.combine}

[`IntervalEvidence.combine` · Ver princípio e parâmetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine)

Se duas fontes independentes usarem a mesma distribuição dos extremos, pode usar-se o mesmo objeto de distribuição para demonstrar a fusão. No exemplo, um terço dos
pares de intervalos não se intersecta. Com `normalize=False`, a massa não vazia em todo o domínio de suporte é cerca de `0.666667`.
Com a normalização por omissão esse valor é `1.0`, e `conflict` continua a mostrar o conflito antes da normalização.
Em conflito elevado, a precisão em vírgula flutuante pode fazer `conflict` aparecer como `1.0`. As funções comuns e as derivadas combinam-se camada a camada,
e o número de segmentos toma o maior valor das duas fontes.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> source = IntervalEvidence(0, 1, lambda left, right: 2)
>>> raw = source.combine(source, normalize=False)
>>> normalized = source.combine(source)
>>> round(raw.bel(0, 1), 6), round(normalized.bel(0, 1), 6)
(0.666667, 1.0)
>>> round(normalized.conflict, 6)
0.333333

```

## Implementação interna

Estas funções auxiliares são disponibilizadas para leitura do código-fonte e depuração.

### Verificar os tipos dos dados de intervalo {#usage-dstz.evpiece.continuous._finite}

[`_finite` · Ver princípio e parâmetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._finite)

Ao investigar erros de extremos ou densidade, verifique primeiro os valores lidos isoladamente. O exemplo converte o inteiro `2` em `2.0`.
Se a entrada for um indicador booleano ou infinito, volte ao registo original para descobrir a causa.

```pycon
>>> from dstz.evpiece.continuous import _finite
>>> _finite(2)
2.0

```

### Integrar um único extremo {#usage-dstz.evpiece.continuous.IntervalEvidence._integrate}

[`IntervalEvidence._integrate` · Ver princípio e parâmetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._integrate)

Ao depurar a integração de extremos, verifique primeiro os limites com uma função univariada que se possa calcular à mão. O exemplo integra `x` de 0 a 1 e o valor devolvido `0.5` é igual à área do triângulo formado pela reta e pelo eixo horizontal.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda l, r: 2)
>>> round(e._integrate(lambda x: x, 0, 1), 8)
0.5

```

### Verificar a densidade nos nós de integração {#usage-dstz.evpiece.continuous.IntervalEvidence._value}

[`IntervalEvidence._value` · Ver princípio e parâmetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._value)

O integrador já fixou a ordem dos extremos esquerdo e direito; basta verificar o valor devolvido pela função de retorno.

```pycon
>>> from dstz import IntervalEvidence
>>> IntervalEvidence(0, 1, lambda x, y: 6 * x)._value(0.5, 0.8)
3.0

```

### Tratar intervalos pequenos afastados de zero {#usage-dstz.evpiece.continuous.IntervalEvidence._sample}

[`IntervalEvidence._sample` · Ver princípio e parâmetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._sample)

Suponha que a origem é um instante temporal muito grande. Se, ao somar o desvio de medição, os bits de ordem inferior forem arredondados, recupera-se a variação linear com as densidades nas coordenadas adjacentes. A grelha divide-se ao longo da diagonal do canto inferior esquerdo para o superior direito, de modo que a amostra satisfaz sempre extremo esquerdo menor ou igual ao extremo direito.
Para densidades com grande curvatura, é aconselhável converter primeiro o instante em segundos relativamente ao ponto de partida.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(1e9, 1e9 + 1, lambda x, y: 6 * (x - 1e9))
>>> round(e._sample(1e9, 0.1, 1e9, 0.2), 10)
0.6

```

### Integrar o extremo esquerdo da interseção {#usage-dstz.evpiece.continuous.IntervalEvidence._left_mass}

[`IntervalEvidence._left_mass` · Ver princípio e parâmetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._left_mass)

Usa-se `a` como origem local. O comprimento do intervalo de integração é dado diretamente pela diferença dos extremos; só se soma de novo a origem quando se passa a função de densidade.
Assim, mesmo que `a` seja muito grande, conserva-se a distância entre os nós dos segmentos.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._left_mass(0, 0.5, None), 6)
0.75

```

### Verificar a massa de um intervalo de consulta estreito {#usage-dstz.evpiece.continuous.IntervalEvidence._slice}

[`IntervalEvidence._slice` · Ver princípio e parâmetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._slice)

Integra-se diretamente o primeiro grupo, evitando subtrair duas funções comuns aproximadamente iguais. No exemplo fixa-se o extremo esquerdo em
`0.25` e integra-se o extremo direito de `0.25` a `0.75`, obtendo-se a densidade de fronteira `1`.

```pycon
>>> from dstz import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda x, y: 2)
>>> round(e._slice(0, 0.25, 0.75)[1], 6)
1.0

```

### Verificar a densidade local de fusões sucessivas {#usage-dstz.evpiece.continuous.IntervalEvidence._terms}

[`IntervalEvidence._terms` · Ver princípio e parâmetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence._terms)

Escolha extremos no domínio de suporte da interseção e leia o último termo com `density`. A densidade não normalizada de
duas fontes uniformes é $16x(1-y)$ e vale 1 em $(0.25,0.75)$.

```pycon
>>> from dstz.evpiece.continuous import IntervalEvidence
>>> e = IntervalEvidence(0, 1, lambda left, right: 2)
>>> round(e.combine(e, False).density(0.25, 0.75), 6)
1.0

```

### Verificar uma consulta pontual {#usage-dstz.evpiece.continuous._interval}

[`_interval` · Ver princípio e parâmetros](../../../api/evpiece/continuous.md#dstz.evpiece.continuous._interval)

Ao verificar uma consulta pontual, passa-se o mesmo valor aos dois extremos. No exemplo, os dois `1` passam a `1.0`,
e o intervalo continua válido. Só quando o extremo esquerdo é maior do que o direito se dá o erro de ordem.

```pycon
>>> from dstz.evpiece.continuous import _interval
>>> _interval(1, 1)
(1.0, 1.0)

```
