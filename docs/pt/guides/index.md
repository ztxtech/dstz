---
title: Instalar o DSTZ e fundir duas peças de evidência em Python
description: Instalar o DSTZ com pip e executar o primeiro exemplo de fusão de evidência. Instalar, conforme necessário, as extensões de desenho de gráficos, treino com PyTorch e diferenciação automática com JAX.
---

# Instalação e primeiros passos

Se já sabe qual é o problema que quer resolver, pode ir diretamente para [a pesquisa de uso por tarefa](functions/index.md).
Por exemplo, para saber quão divergentes são dois dispositivos, comece por [como calcular o conflito](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.conjunctive_rule)
e depois salte do exemplo para a API correspondente para consultar a fórmula, os parâmetros e o valor devolvido.

## Instalação

A versão publicada instala-se com `python -m pip install dstz`. Este guia acompanha o código-fonte do repositório; para executar todas as funcionalidades novas, instale a versão atual a partir da raiz do repositório.

```bash
git clone https://github.com/ztxtech/dstz.git
cd dstz
python -m pip install -e .
```

O pacote base requer Python 3.9 ou superior e NumPy. As extensões `plot`, `edl` e `torch` também suportam Python 3.9 ou superior; a extensão `jax` instala JAX 0.8.1 ou superior, que requer Python 3.11 ou superior. Para executar todos os tutoriais, recomenda-se Python 3.12 e a instalação das extensões conforme necessário.

| Utilização | Python mínimo | Comando de instalação |
| --- | --- | --- |
| Desenhar e exportar gráficos de evidência | 3.9 | `python -m pip install -e '.[plot]'` |
| Calcular perdas com funções especiais em NumPy | 3.9 | `python -m pip install -e '.[edl]'` |
| Treino com PyTorch e leitura de dados MAT de seis vistas | 3.9 | `python -m pip install -e '.[torch,edl]'` |
| Vetores e diferenciação automática em JAX | 3.11 | `python -m pip install -e '.[jax]'` |
| Executar todos os exemplos desta secção | 3.11 | `python -m pip install -e '.[plot,edl,torch,jax]'` |

## Primeira fusão

O radar atribui 0,6 de massa à chuva e deixa os restantes 0,4 para os dois estados de tempo. A estação terrestre tem 0,3 de massa a apoiar a ausência de chuva. Veja primeiro quanto conflito existe entre os dois relatórios.

[![Radar and station reports overlap in four ways. Rain and no rain conflict with mass 0.18.](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

```pycon
>>> from dstz import Element, Evidence, bel, ds_rule, pl
>>> from dstz.evpiece import conflict_mass
>>> rain, dry = Element({"雨"}), Element({"晴"})
>>> sky = Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conflict_mass(radar, station), 2)
0.18
>>> forecast = ds_rule(radar, station)
>>> round(bel(rain, forecast), 4), round(pl(rain, forecast), 4)
(0.5122, 0.8537)

```

Quando as duas fontes são independentes, pode usar a regra de Dempster para dividir as massas não vazias por `1 − 0.18`. Depois da fusão, a massa que apoia explicitamente a chuva é 0,5122. Contando também os casos em que a chuva ainda não foi excluída, o limite superior chega a 0,8537.

## Ler a API em conjunto com o exemplo

A partir de [como usar dois relatórios independentes](functions/evpiece/dual.md#usage-dstz.evpiece.dual.ds_rule), siga para a [API de `ds_rule`](../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule) e confira item a item `forecast = ds_rule(radar, station)`.

| O que quer confirmar | Que secção consultar | Como ler esta chamada |
| --- | --- | --- |
| Porque é que só se passam dois parâmetros? | `Parameters` | `ev1` e `ev2` recebem `radar` e `station`, respetivamente. `curItem` constrói os elementos focais com `Element` por omissão, pelo que pode omitir-se. |
| O resultado pode usar-se diretamente como probabilidade de chuva? | `Returns` | `forecast` é uma nova `Evidence`. Use `forecast[rain]` para ler a massa de um único elemento focal e `bel` e `pl` para consultar o intervalo de apoio de um acontecimento. |
| Porque é que o denominador é 0,82? | Fórmula e `References` | Substitua a massa de conflito `K = 0.18` em `1 − K`. Aqui as duas entradas têm massa total 1. |
| E se os dois dispositivos forem completamente opostos? | `Raises` | Com conflito total o denominador é zero e `ds_rule` levanta `ValueError`. Pode primeiro verificar o conflito com `conflict_mass`. |

Ao passar para os seus próprios dados, execute primeiro `Examples` isoladamente, confira a saída esperada indicada abaixo do pedido e só depois substitua a entrada. Clique em “Ver utilização” para voltar às notas de utilização da mesma função.

## Continuar por tarefa

Para perceber porque é que as fórmulas são definidas assim, leia [Aprender teoria da evidência com exemplos](tutorial/index.md). Em [Como duas mensagens se combinam](tutorial/combination.md) vê-se de onde vêm os quatro produtos de massa acima; a seguir experimente em [Conflito e dependência de fontes](tutorial/conflict.md) o caso de um mesmo relatório reencaminhado duas vezes.

| O que quer fazer | Exemplo |
| --- | --- |
| Perceber Bel, Pl e BetP, comparar o tratamento do conflito e desenhar intervalos | [Ler evidência a partir de um relatório](evidence.md) |
| Passar da tabela de interseção à multiplicação termo a termo e fundir vários relatórios em lote | [O método matricial de Smets e a combinação rápida](matrix.md) |
| Representar ordem e ligações, mudar de biblioteca de vetores e calcular quantidades de informação | [Conjuntos, permutações, grafos e backends numéricos](structure.md) |
| Inferir o estado da estrada a partir do tempo ou prever o instante seguinte | [Inferência multivariada e previsão de estados](network.md) |
| Construir evidência a partir de saídas de rede e treinar modelos de classificação, regressão e múltiplas vistas | [Treinar modelos de classificação e regressão com evidência](learning.md) |
| Guardar conjuntos, permutações, grafos e massas nulas explícitas | [Guardar e recuperar evidência com JSON](serialization.md) |
| Alinhar convenções de conflito, desconto e transformações com outras bibliotecas | [Migrar de outras bibliotecas de evidência](coverage.md) |
| Submeter um DOI de artigo e ver funções candidatas e exemplos numéricos | [Pedir a reprodução do algoritmo de um artigo](paper.md) |
