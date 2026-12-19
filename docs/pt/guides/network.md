# Inferência multivariada e previsão de estado

## Inferir o estado da estrada a partir da evidência de chuva

Uma estação meteorológica atribui massa 0.8 a “chuva”, e os 0.2 restantes indicam apenas que pode chover ou não chover.
Neste cenário simplificado, a estrada está molhada quando chove e seca quando não chove. Colocar os dois casos permitidos no mesmo elemento focal
significa que apenas se conhece esta relação e ainda não se escolheu nenhum dos casos.

[![A chuva implica uma estrada molhada. A ausência de chuva implica uma estrada seca.](../assets/wet-road.png){ .lesson-figure }](../assets/wet-road.png)

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece import infer_marginal
>>> weather = Evidence({Element({'雨'}): 0.8, Element({'雨', '晴'}): 0.2})
>>> road = Evidence({Element({('雨', '湿'), ('晴', '干')}): 1.0})
>>> factors = [(('天气',), weather), (('天气', '路面'), road)]
>>> result = infer_marginal(factors, ('路面',))
>>> result[Element({'湿'})], result[Element({'湿', '干'})]
(0.8, 0.2)
>>> joint = infer_marginal(factors, ('路面', '天气'))
>>> joint[Element({('湿', '雨')})]
0.8

```

Variáveis simples usam conjuntos de átomos, e variáveis múltiplas usam conjuntos de tuplos. A ordem das colunas em cada linha corresponde aos nomes de variáveis desse fator,
e a saída segue a ordem da consulta. Variáveis com o mesmo nome têm de usar a mesma convenção de valores. Cada peça de evidência tem massas que somam um.

## Verificar o conflito

Se um sensor da estrada afirmar que a estrada está seca, entra em conflito com a parte da evidência da estação meteorológica que suporta explicitamente a chuva.
Use primeiro `normalize=False` para inspecionar a massa do conjunto vazio, e depois decida se usa o resultado normalizado.

```pycon
>>> observed = factors + [(('路面',), Evidence({Element({'干'}): 1.0}))]
>>> raw = infer_marginal(observed, ('路面',), normalize=False)
>>> raw[Element(set())], raw[Element({'干'})]
(0.8, 0.2)
>>> infer_marginal(observed, ('路面',))[Element({'干'})]
1.0

```

O valor normalizado 1.0 reflete apenas os 0.2 restantes. O conflito de todas as componentes é contado no conjunto vazio, incluindo componentes
não ligadas às variáveis consultadas. Em conflito total só se pode inspecionar o resultado não normalizado; a chamada predefinida lança `ValueError`.

Combine apenas evidência de conjuntos finitos adequada à conjunção. Reutilizar a mesma fonte conta a evidência mais de uma vez. As relações intermédias em redes densas podem ser grandes, e a ordem dos fatores afeta a quantidade de cálculo. Produtos de massas extremamente pequenas podem ficar fora do intervalo de vírgula flutuante. Quando só se precisa do resultado normalizado, chame diretamente o modo predefinido, que calcula no domínio logarítmico.

## Prever o passo temporal seguinte

Suponha que, quando chove hoje, a massa de chuva amanhã é 0.75 e a de tempo limpo é 0.25. Quando hoje está limpo, amanhã estará certamente limpo. A previsão de hoje deixa 0.2 para os dois tipos de tempo; como calcular para onde vai esta parte amanhã?

```pycon
>>> from dstz.evpiece import markov_predict
>>> transitions = {
...     "雨": Evidence({Element({"雨"}): 0.75, Element({"晴"}): 0.25}),
...     "晴": Evidence({Element({"晴"}): 1.0}),
... }
>>> tomorrow = markov_predict(weather, transitions)
>>> [round(tomorrow[Element(key)], 2) for key in ({"雨"}, {"晴"}, {"雨", "晴"})]
[0.6, 0.25, 0.15]

```

Os 0.8 que suportam explicitamente a chuva de hoje dividem-se entre a chuva e o tempo limpo de amanhã, dando 0.6 e 0.2. Para os 0.2 que hoje não se conseguem distinguir, tira-se a união dos sucessores dos dois estados. Deste total, 0.05 provêm de duas transições que apontam ambas para o tempo limpo, e os restantes 0.15 continuam ambíguos. Obtêm-se assim 0.6, 0.25 e 0.15.

`markov_predict` aplica-se quando a evidência dos sucessores é dada para cada estado e as transições são independentes. Se o que se conhece é o conjunto de valores conjuntos permitidos entre várias variáveis, use [infer_marginal](../api/evpiece/network.md) para descrever diretamente essas restrições.
