---
title: Treinar modelos evidenciais de classificação e regressão com PyTorch
description: Usar o DSTZ e o PyTorch para prever chuva e precipitação, treinar uma cabeça de classificação evidencial, fundir duas vistas e estimar a incerteza preditiva a partir da saída de um modelo de regressão.
image: assets/forecast-density.png
---

# Treinar modelos evidenciais de classificação e regressão

Continuação do exemplo da [previsão do tempo](evidence.md). Agora a estação meteorológica fornece um conjunto de leituras de sensores e treinamos uma rede para prever se vai chover. O modelo deve indicar o apoio de cada classe e reservar também a parte que não consegue distinguir.

Executando `python -m pip install -e '.[edl,torch,jax]'` na raiz do repositório é possível correr todos os exemplos desta página; recomenda-se Python 3.12. Os cálculos com tensores em PyTorch só precisam de `.[torch]`. As funções especiais dos exemplos em NumPy e a leitura de dados MAT requerem SciPy; para reproduzir apenas a experiência das seis vistas, instale `.[edl,torch]`.

## A mesma probabilidade prevista pode corresponder a evidências diferentes

A rede devolve um número não negativo `e` para cada classe. Com uma taxa base uniforme, somando um priori unitário a cada uma das K classes obtém-se a concentração `α = e + 1`. A intensidade total `S = sum(α)` determina quanta massa sobra para o conjunto completo.

```pycon
>>> from dstz import Element, ds_rule, edl, use_backend
>>> from dstz.evpiece import pignistic_probability_transformation
>>> opinion = edl.dirichlet([2, 0])
>>> opinion.alpha.tolist(), opinion.probability.tolist()
([3.0, 1.0], [0.75, 0.25])
>>> opinion.belief.tolist(), opinion.uncertainty.tolist()
([0.5, 0.0], [0.5])
>>> stronger = edl.dirichlet([8, 2])
>>> stronger.probability.tolist(), round(stronger.uncertainty.item(), 3)
([0.75, 0.25], 0.167)

```

As duas previsões dão 75% de probabilidade de chuva. A primeira peça de evidência reserva metade da massa para o conjunto completo e a segunda reserva apenas um sexto. Guardar apenas a probabilidade perde esta diferença.

[![Beta(3, 1) and Beta(9, 3) have the same mean of 0.75. The second distribution is more concentrated.](../assets/forecast-density.png){ .lesson-figure }](../assets/forecast-density.png)

No caso binário, basta extrair a componente da probabilidade de chuva para desenhar a sua densidade com uma distribuição Beta. A linha tracejada marca a média comum às duas previsões.

| Quantidade | Fórmula | Onde se usa |
| --- | --- | --- |
| Massa numa única classe `belief` | `e / S` | A parte que apoia uma classe |
| Massa no conjunto completo `uncertainty` | `K / S` | A parte ainda não atribuída a nenhuma classe |
| Probabilidade prevista `probability` | `α / S` | A decisão depois de repartir por igual a massa do conjunto completo |

## Ligar ao DST clássico

Um segundo dispositivo independente devolve `[0, 2]`, inclinado para a ausência de chuva. Converta em atribuição de massa a evidência dos dois dispositivos e aplique a combinação de Dempster.

```pycon
>>> classes = ["rain", "dry"]
>>> first = edl.to_evidence([2, 0], classes)
>>> first[Element({"rain"})], first[Element(set(classes))]
(0.5, 0.5)
>>> second = edl.to_evidence([0, 2], classes)
>>> result = ds_rule(first, second)
>>> round(result[Element(set(classes))], 4)
0.3333
>>> pignistic_probability_transformation(result)[Element("rain")]
0.5

```

As duas opiniões opõem-se, pelo que a massa de conflito é `0.5 × 0.5 = 0.25`. Os restantes três elementos focais recebem um terço cada. Pode usar `plot_evidence(result)` para ver o intervalo. Se quiser que elementos focais de grafos expressem arestas causais ou caminhos, é preciso fornecer à parte operações de arestas e grafos; as pontuações de classificação não trazem essa informação.

## Treinar uma cabeça de classificação com PyTorch

`classification_loss` requer **evidência não negativa** e etiquetas one-hot da mesma forma. Use Softplus para tratar a saída crua da rede. O valor devolvido conserva a dimensão do lote; cabe ao chamador decidir como agregar.

```pycon
>>> import torch
>>> from torch.nn.functional import softplus
>>> readings = torch.tensor([[1.0], [-1.0]], dtype=torch.float64)
>>> labels = torch.tensor([[1, 0], [0, 1]])
>>> head = torch.nn.Linear(1, 2, bias=False, dtype=torch.float64)
>>> _ = torch.nn.init.zeros_(head.weight)
>>> optimizer = torch.optim.SGD(head.parameters(), lr=0.1)
>>> with use_backend("torch"):
...     optimizer.zero_grad()
...     loss = edl.classification_loss(softplus(head(readings)), labels, kl_weight=0.1).mean()
...     loss.backward()
...     optimizer.step()
...     updated = edl.classification_loss(softplus(head(readings)), labels, kl_weight=0.1).mean()
...     print(updated.item() < loss.item())
True

```

`kind="mse"` é o erro quadrático esperado com variância preditiva, `"log"` é o logaritmo negativo da verosimilhança marginal e `"digamma"` é a entropia cruzada esperada. Escolha uma das três. `kl_weight` vale 0 por omissão. Passar `min(1.0, epoch / 10)` permite aumentar gradualmente ao longo das dez primeiras épocas a penalização da evidência nas classes erradas. Verificar que a perda desce num passo valida a ligação dos gradientes; o desempenho de generalização tem de ser medido com dados de validação à parte.

## Treinar as duas vistas em conjunto

Empilhe as evidências de sensores diferentes com a forma `(..., número de vistas, número de classes)`; a ordem das classes tem de ser igual em todas as vistas. `fuse_views` usa apenas a classe única e o conjunto completo, evitando a enumeração do conjunto de potências. No caso de duas vistas, calcula para cada classe `e₁ + e₂ + e₁ e₂ / K`, o que se pode deduzir da razão entre a massa de classe única e a massa do conjunto completo depois da combinação de Dempster.

```pycon
>>> views = [[2, 0], [0, 2]]
>>> fused = edl.fuse_views(views)
>>> fused.tolist(), edl.dirichlet(fused).probability.tolist()
([2.0, 2.0], [0.5, 0.5])
>>> edl.to_evidence(fused, classes) == result
True
>>> with use_backend("torch"):
...     batch = torch.tensor([views], dtype=torch.float64, requires_grad=True)
...     objective = edl.multiview_loss(batch, [[1, 0]], kl_weight=0.2)
...     objective.mean().backward()
...     print(batch.grad.shape == batch.shape)
True

```

`multiview_loss` soma o risco `digamma` de cada vista e do resultado da fusão com a regularização KL. A entrada deve ser a medição de uma mesma amostra em vistas diferentes. Se a saída de um mesmo dispositivo for copiada duas vezes, a combinação de Dempster conta o apoio duas vezes. Para fontes que podem sobrepor-se, pode confrontar na fase de inferência a [conjunção cautelosa](evidence.md).

### Correr um treino nos dígitos manuscritos de seis vistas

Descarregue o [ficheiro MAT original do repositório dos autores do TMC](https://github.com/hanmenghan/TMC/blob/a3272b8746861c76a3461943b5eee51df5b5a8fe/TMC%20ICLR/datasets/handwritten_6views.mat) e execute na raiz do repositório o comando abaixo, substituindo o último argumento pelo caminho do ficheiro. O script verifica o resumo dos dados; os dados não são distribuídos com o pacote.

```bash
OMP_NUM_THREADS=1 python -m example.multiview /path/to/handwritten_6views.mat
```

Os seis grupos de características vêm do mesmo dígito. Cada grupo gera evidência para dez classes através de uma camada linear e de Softplus. No fim da execução, `accuracy` indica a proporção de previsões corretas, `uncertainty` é a massa média do conjunto completo e `brier` mede o erro quadrático entre a probabilidade prevista e a etiqueta verdadeira. A divisão dos dados, o pré-processamento e um conjunto de resultados comparáveis estão em [Validação e reprodução de algoritmos](../development/validation.md).

## A cabeça de regressão prevê a precipitação

Substitua a cabeça de classificação por quatro saídas e passe-as por `nig_parameters` para obter os `(γ, ν, α, β)` de uma distribuição normal-inversa-gama. `γ` é a média prevista, `ν` representa o peso de precisão dessa média e `α` e `β` são a forma e a escala da inversa-gama. Exige-se `ν > 0`, `α > 1` e `β > 0`.

```pycon
>>> params = [0, 1, 2, 1]
>>> estimate = edl.regression_prediction(params)
>>> float(estimate.mean), float(estimate.aleatoric), float(estimate.epistemic)
(0.0, 1.0, 1.0)
>>> round(float(edl.regression_loss(params, 0)), 6)
0.980829
>>> regression = torch.nn.Linear(1, 4, bias=False, dtype=torch.float64)
>>> _ = torch.nn.init.constant_(regression.weight, 0.2)
>>> optimizer = torch.optim.SGD(regression.parameters(), lr=0.01)
>>> with use_backend("torch"):
...     optimizer.zero_grad()
...     parameters = edl.nig_parameters(regression(readings))
...     loss = edl.regression_loss(parameters, [1.0, 0.0], regularization=0.1).mean()
...     loss.backward()
...     optimizer.step()
...     print(bool(torch.isfinite(regression.weight.grad).all()))
True

```

No primeiro exemplo o alvo coincide com a média, a regularização do erro é zero e o logaritmo negativo da verosimilhança da Student t é `ln(8/3)`. Se a unidade for o milímetro, a variância do ruído dos dados `β / (α − 1)` e a variância a posteriori da média `β / (ν (α − 1))` valem ambas 1 milímetro quadrado, e a variância preditiva é 2 milímetros quadrados. A mesma densidade preditiva pode vir de combinações diferentes de parâmetros. Numa aplicação real deve também verificar-se a cobertura do intervalo de previsão; não basta olhar para estes dois valores para concluir que o modelo está calibrado.

## Passar para JAX ou substituir a cabeça de classificação por protótipos

```pycon
>>> import jax
>>> import jax.numpy as jnp
>>> with use_backend("jax"):
...     gradient = jax.jit(jax.grad(lambda values: edl.classification_loss(values, [1, 0])))
...     derivative = gradient(jnp.array([0.3, 0.7]))
...     print(derivative.shape, bool(jnp.isfinite(derivative).all()))
(2,) True
>>> from dstz.enn import prototype_masses
>>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
[0.5, 0.0, 0.5]

```

`prototype_masses` atenua o apoio conforme a distância entre a amostra e cada protótipo e funde depois com a regra de Dempster. A saída acima já é massa: os dois primeiros termos vão para as duas classes e o último para o conjunto completo. O comprimento do eixo final desse vetor é `K + 1`, com um significado diferente dos `K` valores de evidência de uma cabeça de classificação e dos `2**K` componentes do conjunto de potências completo.

Durante o treino mantenha a forma de tensor. `to_evidence` converte uma única amostra em números de vírgula flutuante do Python, o que convém à explicação e à decisão depois de terminado o treino. Na compilação em JAX, valores inválidos propagam-se como `NaN`; verifique as entradas na fonte de dados. Em [Algoritmos e proveniência](../development/validation.md) encontram-se os artigos, o código dos autores e o âmbito de implementação deste pacote.

## Quando não há etiquetas de classe

O agrupamento evidencial C-means (ECM) permite atribuir uma amostra ao conjunto formado por vários agrupamentos. Coloque dois centros iniciais em 0 e em 2; a amostra intermédia 1 fica exatamente na média dos dois centros.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> fit = evidential_cmeans([[0], [1], [2]], [[0], [2]])
>>> fit.converged, fit.masses[1].tolist()
(True, [0.0, 0.0, 0.0, 1.0])
>>> middle = from_mass_vector(fit.masses[1], ["left", "right"])
>>> middle[Element({"left", "right"})]
1.0

```

Nesta amostra toda a massa está no elemento focal composto. A primeira coluna corresponde ao conjunto vazio e representa a parte atípica. Quanto maior for `delta`, mais custa entregar massa ao conjunto vazio. O ECM de conjunto de potências completo armazena `2**número de agrupamentos` valores por amostra, pelo que serve para poucos agrupamentos. Em dados reais deve comparar-se com vários centros iniciais e julgar o resultado com `objective` e `converged`.
