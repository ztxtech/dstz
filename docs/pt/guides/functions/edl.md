# Treinar modelos de classificação e regressão

[`dstz.edl` API](../../api/edl.md)

## Distinguir as probabilidades de classificação da evidência que suporta diretamente cada classe {#usage-dstz.edl.Opinion}

[`Opinion` · Ver princípio e parâmetros](../../api/edl.md#dstz.edl.Opinion)

Ao apresentar um resultado de classificação, é possível mostrar em conjunto as probabilidades previstas e a massa não atribuída a nenhuma classe específica.
No exemplo, a primeira classe recebe diretamente massa 0.5 e outra 0.5 fica para o conjunto completo.
Depois de as duas classes repartirem essa massa por igual, a probabilidade prevista da primeira classe passa a ser 0.75.

```pycon
>>> from dstz.edl import Opinion, dirichlet
>>> opinion: Opinion = dirichlet([2, 0])
>>> opinion.belief.tolist(), opinion.uncertainty.tolist()
([0.5, 0.0], [0.5])
>>> opinion.probability.tolist()
[0.75, 0.25]

```

## Calcular o desvio-padrão da previsão para uma única observação {#usage-dstz.edl.Prediction}

[`Prediction` · Ver princípio e parâmetros](../../api/edl.md#dstz.edl.Prediction)

Para relatar o intervalo de flutuação da próxima observação, somar primeiro as duas variâncias e depois extrair a raiz quadrada.
No exemplo abaixo, o valor médio previsto é 5, a variância do ruído é 2 e a variância posterior do valor médio é 1, pelo que o desvio-padrão da previsão é cerca de 1.732.
Se interessar apenas o desvio-padrão do próprio valor médio, extrair a raiz quadrada apenas do segundo termo.

```pycon
>>> from math import sqrt
>>> from dstz.edl import Prediction, regression_prediction
>>> prediction: Prediction = regression_prediction([5, 2, 3, 4])
>>> float(prediction.mean), float(prediction.aleatoric), float(prediction.epistemic)
(5.0, 2.0, 1.0)
>>> round(sqrt(float(prediction.aleatoric + prediction.epistemic)), 3)
1.732

```

## Converter a evidência da cabeça de classificação em probabilidades previstas {#usage-dstz.edl.dirichlet}

[`dirichlet` · Ver princípio e parâmetros](../../api/edl.md#dstz.edl.dirichlet)

Colocar a evidência não negativa pela ordem das classes usada no treino, preservando a magnitude dos valores, sem começar por escalar o total para 1.
No exemplo, só a primeira classe recebe 2 unidades de evidência, e ainda assim a segunda classe tem probabilidade prevista 0.25, porque as duas classes partilham o prior uniforme.
Para escolher uma classe, tomar a coluna com maior probabilidade e procurar depois a etiqueta nessa mesma ordem.

```pycon
>>> from dstz.edl import dirichlet
>>> dirichlet([2, 0]).probability.tolist()
[0.75, 0.25]

```

## Entregar o resultado de classificação do estado do tempo às regras de fusão de evidência {#usage-dstz.edl.to_evidence}

[`to_evidence` · Ver princípio e parâmetros](../../api/edl.md#dstz.edl.to_evidence)

Retirar uma previsão do lote e preencher em sequência as duas etiquetas de chuva e sem chuva pelas colunas de saída.
O 0.5 encontrado no exemplo pertence ao conjunto completo formado pelas duas etiquetas, o que significa que ainda há metade da massa incapaz de distinguir os dois estados do tempo.
Ao fundir com o resultado de outra estação meteorológica, confirmar primeiro que as duas partes usam o mesmo conjunto de etiquetas.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.edl import to_evidence
>>> to_evidence([2, 0], ['rain', 'dry'])[Element({'rain', 'dry'})]
0.5

```

## Combinar a evidência da mesma amostra em vistas diferentes {#usage-dstz.edl.fuse_views}

[`fuse_views` · Ver princípio e parâmetros](../../api/edl.md#dstz.edl.fuse_views)

Dispor as varias vistas da mesma amostra em linhas, garantindo que a mesma coluna corresponde sempre à mesma classe.
As duas vistas dão ambas 2 unidades de evidência à primeira classe, obtendo-se 6 depois da fusão, e a outra classe, apoiada apenas pela segunda vista, obtém 1.
Estes dois números podem exceder 1; para relatar probabilidades, entregar o resultado da fusão a dirichlet.

```pycon
>>> from dstz.edl import fuse_views
>>> fuse_views([[2, 0], [2, 1]]).tolist()
[6.0, 1.0]

```

## Verificar a perda de classificação com uma amostra de evidência nula {#usage-dstz.edl.classification_loss}

[`classification_loss` · Ver princípio e parâmetros](../../api/edl.md#dstz.edl.classification_loss)

Ao depurar treino binário, começar por usar evidência nula e a etiqueta one-hot da primeira classe, mantendo o peso de regularização em zero.
O erro quadrático médio predefinido inclui a variância da probabilidade, dando 0.6667. Passando à perda logarítmica, a probabilidade da classe verdadeira é metade, o que corresponde a 0.6931.
Ao comparar perdas de épocas de treino diferentes, fixar o modo de cálculo. Antes de experimentar `kind="digamma"` ou `kl_weight` não nulo com NumPy,
instalar o SciPy correndo `python -m pip install -e '.[edl]'` na raiz do repositório.

```pycon
>>> from dstz.edl import classification_loss
>>> round(float(classification_loss([0, 0], [1, 0])), 4)
0.6667
>>> round(float(classification_loss([0, 0], [1, 0], kind="log")), 4)
0.6931

```

## Verificar a soma das perdas de um treino multi-vista {#usage-dstz.edl.multiview_loss}

[`multiview_loss` · Ver princípio e parâmetros](../../api/edl.md#dstz.edl.multiview_loss)

O exemplo abaixo calcula a função digamma com NumPy; instalar primeiro o SciPy correndo `python -m pip install -e '.[edl]'` na raiz do repositório.
As várias vistas da mesma amostra partilham uma só etiqueta one-hot, pelo que a etiqueta não precisa de mais uma dimensão de vista.
No exemplo, as duas vistas não têm evidência, cada uma gera 1 perda, e o resultado fundido contribui com mais 1, num total de 3.
Se o treino precisar da média por lote, basta calcular a média do resultado devolvido por amostra.

```pycon
>>> from dstz.edl import multiview_loss
>>> round(float(multiview_loss([[0, 0], [0, 0]], [1, 0])), 5)
3.0

```

## Transformar as pontuações brutas da cabeça de regressão em parâmetros válidos {#usage-dstz.edl.nig_parameters}

[`nig_parameters` · Ver princípio e parâmetros](../../api/edl.md#dstz.edl.nig_parameters)

A última camada da rede devolve quatro números reais para cada alvo; passar estas quatro colunas em conjunto pela conversão.
O exemplo abaixo conserva o valor médio 2 da primeira coluna. As últimas três colunas recebem todas zero; depois da conversão, o parâmetro de forma é cerca de 1.6931 e o peso de precisão e a escala são cerca de 0.6931.
Usar o mesmo conjunto de parâmetros no cálculo da variância prevista e da perda de treino evita converter duas vezes.

```pycon
>>> from dstz.edl import nig_parameters
>>> bool(nig_parameters([0, 0, 0, 0])[2] > 1)
True
>>> [round(float(value), 4) for value in nig_parameters([2, 0, 0, 0])]
[2.0, 0.6931, 1.6931, 0.6931]

```

## Ver separadamente a incerteza do ruído observado e do valor médio {#usage-dstz.edl.regression_prediction}

[`regression_prediction` · Ver princípio e parâmetros](../../api/edl.md#dstz.edl.regression_prediction)

Ao comparar dois modelos de regressão, usar o alvo nas mesmas unidades e os quatro parâmetros já convertidos, observando separadamente as duas variâncias.
No exemplo abaixo, 1.0 descreve apenas a variância posterior do valor médio, enquanto o ruído dos dados contribui ainda com 2.0.
Para avaliar o intervalo de erro de previsão de uma única observação, usar a variância de previsão que soma 3.0.

```pycon
>>> from dstz.edl import regression_prediction
>>> float(regression_prediction([0, 2, 3, 4]).epistemic)
1.0

```

## Verificar a perda de uma previsão de regressão que acerta no alvo {#usage-dstz.edl.regression_loss}

[`regression_loss` · Ver princípio e parâmetros](../../api/edl.md#dstz.edl.regression_loss)

O exemplo abaixo calcula a função log-gama com NumPy; instalar primeiro o SciPy correndo `python -m pip install -e '.[edl]'` na raiz do repositório.
Preparar um valor alvo para cada grupo de parâmetros, fazendo primeiro com que o alvo seja exatamente igual ao valor médio previsto.
No exemplo abaixo o resíduo é zero, pelo que a penalização de evidência desaparece; a distribuição preditiva continua a ter largura e a verosimilhança logarítmica negativa é 0.9808.
Para observar o efeito do coeficiente de regularização, pode mudar o alvo para 1 e comparar depois o resultado com o coeficiente zero e com o valor predefinido.

```pycon
>>> from dstz.edl import regression_loss
>>> round(float(regression_loss([0, 1, 2, 1], 0)), 4)
0.9808

```

## Implementação interna

Estas funções auxiliares são disponibilizadas para leitura do código-fonte e depuração.

### Diagnosticar erros na ordem das colunas e nos valores dos parâmetros de regressão {#usage-dstz.edl._nig_components}

[`_nig_components` · Ver princípio e parâmetros](../../api/edl.md#dstz.edl._nig_components)

Ao integrar um modelo externo, tomar primeiro uma linha de parâmetros já convertidos e verificar se a terceira coluna contém o parâmetro de forma.
No exemplo, a terceira componente separada é 2, o que satisfaz a exigência de ser maior que 1 no cálculo da variância.
Se esta coluna ainda contiver as pontuações brutas da rede, converter primeiro a linha inteira com nig_parameters.

```pycon
>>> from dstz.edl import _nig_components
>>> float(_nig_components([0, 1, 2, 1])[2])
2.0

```
