---
title: Calcular em Python a função de crença Bel, a função de verosimilhança Pl e a probabilidade pignística BetP
description: A estação meteorológica dá 0.42 de suporte à chuva; porque é que o limite superior pode chegar a 0.82? Calcule e desenhe o intervalo de crença com o DSTZ e compare depois o resultado da fusão quando duas previsões entram em conflito.
image: assets/rain-bounds.png
---

# Ler a evidência a partir de uma previsão

Suponha que amanhã só há duas possibilidades: chuva ou ausência de chuva. A estação meteorológica dá 0.42 de suporte à chuva, 0.18 à ausência de chuva, e ainda 0.40 que só se pode afirmar pertencer a um dos dois casos. Como se deve usar esta última parte?

## Conservar primeiro a parte ainda não distinguida

O conjunto de todos os casos possíveis chama-se **quadro de discernimento** e escreve-se Ω. Cada conjunto que recebe massa positiva chama-se **elemento focal**. Escrever `m(Ω) = 0.40` conserva à parte a parte ainda não distinguida. Reparti-la igualmente pelos dois estados do tempo é um passo opcional que se pode dar mais tarde, ao tomar uma decisão.

```pycon
>>> from dstz import Element, Evidence, bel, pl, plot_evidence
>>> from dstz.evpiece import pignistic_probability_transformation
>>> rain = Element({"rain"})
>>> dry = Element({"dry"})
>>> sky = Element({"rain", "dry"})
>>> forecast = Evidence({rain: 0.42, dry: 0.18, sky: 0.40})
>>> round(bel(rain, forecast), 2), round(pl(rain, forecast), 2)
(0.42, 0.82)
>>> decision = pignistic_probability_transformation(forecast)
>>> round(decision[Element("rain")], 2)
0.62

```

`Bel` acumula apenas a massa que apoia inteiramente a chuva, dando 0.42. `Pl` conta ainda os 0.40 que não excluem a chuva, dando 0.82. A probabilidade pignística `BetP` reparte igualmente esses 0.40, acrescentando 0.20 à chuva. Aqui `BetP` cai exatamente no ponto médio do intervalo, o que já pode não acontecer com três ou mais átomos.

[![Rain has belief 0.42, plausibility 0.82 and pignistic probability 0.62.](../assets/rain-bounds.png){ .lesson-figure }](../assets/rain-bounds.png)

Instale a extensão de gráficos com `python -m pip install -e '.[plot]'` e execute depois a linha seguinte.

```pycon
>>> figure = plot_evidence(forecast)
>>> len(figure.axes)
2

```

![Painel superior: as três massas dos elementos focais; painel inferior: segmentos de reta de Bel a Pl, com losangos para o BetP.](evidence.png)

Use `figure.savefig("forecast.svg")` para exportar um gráfico vetorial; a extensão também pode ser trocada por `.pdf` ou `.png`. Ao receber um resultado de conjunção com conflito, a figura mostra a massa do conjunto vazio e omite o BetP. Os valores de `Evidence` são números de vírgula flutuante; para evidência certa escreva `1.0`.

## Para onde vai a massa quando duas previsões entram em conflito {#forecast-conflict}

Tome-se duas outras fontes. O radar dá massa 0.6 à chuva, a estação terrestre dá massa 0.3 à ausência de chuva, e ambas dão a massa restante ao conjunto completo. A interseção par a par tem apenas quatro termos.

[![The area of each cell equals the product of the two source masses.](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

| Radar | Estação terrestre | Interseção | Produto das massas |
| --- | --- | --- | ---: |
| Chuva | Ausência de chuva | Conjunto vazio | 0.18 |
| Chuva | Ω | Chuva | 0.42 |
| Ω | Ausência de chuva | Ausência de chuva | 0.12 |
| Ω | Ω | Ω | 0.28 |

```pycon
>>> from dstz.evpiece import conjunctive_rule, ds_rule, yager_rule, pcr5_rule
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conjunctive_rule(radar, station)[Element(set())], 2)
0.18
>>> for rule in (ds_rule, yager_rule, pcr5_rule):
...     fused = rule(radar, station)
...     print([round(fused[key], 4) for key in (rain, dry, sky)])
[0.5122, 0.1463, 0.3415]
[0.42, 0.12, 0.46]
[0.54, 0.18, 0.28]

```

- A regra de Dempster divide as massas não vazias por 0.82. Em conflito total não há massa para normalizar, e a função lança `ValueError`.
- Yager atribui ao conjunto completo os 0.18 em conflito. Se o quadro incluir também neve, passe `frame={"rain", "dry", "snow"}` explicitamente.
- Dubois–Prade atribui cada par em conflito à união desses dois elementos focais. Mesmo quando o quadro inclui neve, este par em conflito continua a ir apenas para `{rain, dry}`.
- O PCR5 de duas fontes reparte 0.18 em 0.12 e 0.06 na razão de 0.6 para 0.3, e soma-os de novo a cada um dos lados.

Se cada relatório tiver milhares de elementos focais, ainda é preciso listar todos os pares? O [método matricial e a combinação rápida de Smets](matrix.md) usa a mesma previsão para mostrar como reescrever a interseção como multiplicação elemento a elemento e recuperar do resultado esses 0.18 de conflito.

## E se as duas previsões vierem afinal do mesmo radar

Quando a mesma mensagem é reencaminhada duas vezes, combiná-la como evidência independente aumenta o suporte à chuva de 0.6 para 0.84. A conjunção cautelosa decompõe primeiro a evidência em fatores de suporte simples e toma depois o menor peso de cada fator. Combinar de novo a mesma entrada mantém o resultado inalterado.

```pycon
>>> from dstz.evpiece import canonical_weights, cautious_rule, from_canonical_weights
>>> weights = canonical_weights(radar)
>>> round(weights[rain], 2)
0.4
>>> restored = from_canonical_weights(weights, sky.value)
>>> [round(source[rain], 2) for source in (restored, ds_rule(radar, radar), cautious_rule(radar, radar))]
[0.6, 0.84, 0.6]

```

Aqui o peso 0.4 representa a massa que este fator deixa no conjunto completo. Em geral, os pesos canónicos podem exceder 1. A implementação atual exige que os dois lados estejam no mesmo quadro e que as massas de ambos os conjuntos completos sejam estritamente positivas. A conjunção cautelosa conserva o conflito no conjunto vazio.

## Trocar de quadro

Se a previsão só conhece o estado do tempo e ainda não observou a força do vento, emparelhe cada átomo de estado do tempo com todos os níveis de vento. Isto chama-se **extensão vacuosa**. Projetar de novo sobre a coordenada do estado do tempo recupera a distribuição original.

```pycon
>>> from dstz.evpiece import vacuous_extension, marginalization, refinement, coarsening
>>> joint = vacuous_extension(forecast, {"calm", "windy"})
>>> marginalization(joint) == forecast
True
>>> mapping = {"rain": {"drizzle", "shower"}, "dry": {"dry"}}
>>> coarsening(refinement(forecast, mapping), mapping) == forecast
True

```

No quadro produto, `Element({("rain", "calm")})` representa um conjunto formado por um único átomo que é um par. Escrever diretamente `Element(("rain", "calm"))` representa uma permutação ordenada, que tem significado diferente.

## Quando só se dispõe de verosimilhanças

Suponha que a verosimilhança condicional da mesma observação é 0.6 num dia de chuva e 0.3 num dia de céu limpo. O teorema de Bayes generalizada dá à massa não normalizada do ponto isolado chuva o valor `0.6 × (1 − 0.3) = 0.42`, e ao conjunto vazio a massa `0.4 × 0.7 = 0.28`. Depois de conservar os termos não vazios e normalizar, a massa do ponto isolado chuva é `0.42 / 0.72`.

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> likelihoods = {"rain": 0.6, "dry": 0.3}
>>> exact = generalized_bayes(likelihoods)
>>> estimate = monte_carlo_bayes(likelihoods, 10000, seed=42)
>>> round(exact[rain], 4), round(estimate[rain], 4)
(0.5833, 0.5874)

```

O método exato enumera todas as combinações de hipóteses incertas. Com um quadro grande, pode usar-se diretamente a amostragem. Por omissão só se amostram conjuntos não vazios; passar `normalize=False` também conta o conjunto vazio nas frequências. Fixar `seed` reproduz uma amostragem, mas não elimina o erro de amostragem.

## Integração e fusão de observações por intervalos {#interval-evidence}

Suponha que a previsão dá um intervalo de precipitação possível $[l,r]$, em milímetros. Os extremos esquerdo e direito também são incertos. Seja $f(l,r)$ a densidade conjunta dos dois extremos, em unidades de por milímetro quadrado. No triângulo $0\leq l\leq r\leq 1$, a densidade constante 2 integra exatamente 1.

Para um intervalo alvo $[a,b]$, a crença `bel` acumula os intervalos inteiramente contidos nele. A fórmula seguinte assume que o alvo está dentro do domínio de suporte.

$$
\operatorname{Bel}([a,b])=\int_a^b\int_l^b f(l,r)\,dr\,dl.
$$

A verosimilhança `pl` acumula os intervalos com interseção não vazia com o alvo, e a comunalidade `q` acumula os intervalos que cobrem todo o alvo. Sob o mesmo modelo de previsão, duas observações independentes podem ver-se como retirar um par de extremos cada uma do triângulo. Na fusão toma-se a interseção dos dois intervalos.

```pycon
>>> from dstz import IntervalEvidence
>>> rain_range = IntervalEvidence(0, 1, lambda left, right: 2.0)
>>> round(rain_range.bel(0.25, 0.75), 7), round(rain_range.q(0.25, 0.75), 7)
(0.25, 0.125)
>>> raw = rain_range.combine(rain_range, normalize=False)
>>> round(raw.conflict, 6), round(raw.bel(0, 1), 6)
(0.333333, 0.666667)
>>> fused = rain_range.combine(rain_range)
>>> round(fused.bel(0.25, 0.75), 7), round(fused.pl(0.25, 0.75), 7)
(0.5, 0.8984375)

```

Duas observações têm `1/3` da massa na interseção vazia. Por omissão só se normaliza sobre interseções não vazias, e `conflict` registra a massa de conflito antes dessa normalização. Em conflito total, pode passar-se `normalize=False` para ver o resultado original.

Acrescente-se agora uma terceira observação independente. Os três intervalos têm interseção comum se e só se os três extremos esquerdos estiverem todos antes dos três extremos direitos; a probabilidade de extremos iguais é nula. Ordenando os seis extremos do menor ao maior, a probabilidade de os três primeiros virem de observações diferentes é $(4/5)(2/4)=2/5$. Para obter o conflito total de três observações, conserva-se a massa original em cada passo.

```pycon
>>> triple = raw.combine(rain_range, normalize=False)
>>> round(triple.bel(0, 1), 6), round(triple.conflict, 6)
(0.4, 0.6)
>>> round(fused.combine(rain_range).conflict, 6)
0.4

```

A última linha normaliza primeiro o resultado não vazio das duas primeiras observações. Ao acrescentar a terceira, a probabilidade de compatibilidade condicional é $(2/5)/(2/3)=3/5$, e o conflito deste passo é $2/5$.

Aqui usa-se a [teoria da crença nos reais de Smets](https://doi.org/10.1016/j.ijar.2005.04.001). `IntervalEvidence` aplica-se a densidades de extremos suaves num intervalo finito. Massa concentrada num ponto ou em toda a diagonal precisa de modelação à parte. A integração numérica começa por omissão com dois painéis por dimensão, compara as estimativas das fórmulas de Gauss de 7 pontos e de Kronrod de 15 pontos e bissecciona quando a diferença é grande. Um pico estreito pode ainda cair entre pontos de amostragem; aumente o número inicial de painéis com `panels` para verificar se o resultado é estável.

Ao tratar marcas temporais, subtraia primeiro um instante inicial comum e exprima os extremos em segundos decorridos. O integrador particiona em coordenadas locais. Se somar de novo o início arredondar o deslocamento, interpola linearmente a densidade nas coordenadas de vírgula flutuante vizinhas. Se um pico for mais estreito do que o espaçamento entre números de vírgula flutuante adjacentes, a função de retorno dificilmente consegue descrever esse pico.

A seguir pode conhecer a [estrutura dos elementos focais e os backends numéricos](structure.md), ou usar esta previsão para [inferir o estado da estrada](network.md).
