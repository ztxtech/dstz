# Gerar ou amostrar evidência a partir de observações

[`dstz.evpiece.sampling` API](../../../api/evpiece/sampling.md)

## Deduzir as massas dos conjuntos a partir das verosimilhanças condicionais de uma observação {#usage-dstz.evpiece.sampling.generalized_bayes}

[`generalized_bayes` · Ver princípio e parâmetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes)

Preencha a verosimilhança da observação em cada hipótese; os valores não precisam de somar 1.
No exemplo, A é certa e B tem 0.2 de probabilidade de se juntar, pelo que só o conjunto que contém A recebe 0.8.
No segundo exemplo, desativar a normalização revela 0.75 no conjunto vazio, o que é útil para verificar a possibilidade de todas as hipóteses serem rejeitadas.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import generalized_bayes
>>> generalized_bayes({'甲': 1, '乙': 0.2})[Element({'甲'})]
0.8
>>> generalized_bayes({'甲': 0.25}, normalize=False)[Element(set())]
0.75

```

## Retirar amostras válidas diretamente quando os acontecimentos não vazios são raros {#usage-dstz.evpiece.sampling.monte_carlo_bayes}

[`monte_carlo_bayes` · Ver princípio e parâmetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_bayes)

Quando só interessa o caso de pelo menos uma hipótese se verificar, mantenha a definição de normalização predefinida e registe o número de amostras e a semente.
No exemplo, A tem uma verosimilhança original extremamente pequena, mas é a única hipótese que pode ser selecionada, pelo que as dez amostragens válidas devolvem A
e a frequência condicional é 1.0. Para estimar a frequência de todas as hipóteses serem rejeitadas, desative a normalização.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import monte_carlo_bayes
>>> monte_carlo_bayes({'甲': 1e-30}, 10, seed=7)[Element({'甲'})]
1.0

```

## Gerar um lote de amostras de elementos focais nas proporções pretendidas {#usage-dstz.evpiece.sampling.sample_focals}

[`sample_focals` · Ver princípio e parâmetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.sample_focals)

Use amostragem independente para estudar flutuações aleatórias, ou repartição por contagens para criar pequenos lotes de dados de demonstração.
No primeiro exemplo só existe A, pelo que o conjunto sorteado corresponde ao esperado e a saída é True.
No segundo exemplo, A recebe três quartos da massa e exatamente três dos quatro lugares vão para A; a semente aleatória só afeta a ordem deste lote.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import sample_focals
>>> sample_focals(Evidence({Element('甲'): 1.0}), 1)[0].value == {'甲'}
True
>>> source = Evidence({Element('甲'): 0.75, Element('乙'): 0.25})
>>> sample_focals(source, 4, quantization=True, seed=1).count(Element({'甲'}))
3

```

## Estimar a interseção de dois relatórios a partir de um número finito de amostras {#usage-dstz.evpiece.sampling.monte_carlo_conjunctive}

[`monte_carlo_conjunctive` · Ver princípio e parâmetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive)

Para estimar ao mesmo tempo a proporção de conflito, use a amostragem independente predefinida e conserve o conjunto vazio.
No exemplo, ambos os relatórios suportam apenas A, e as interseções dos dois pares de amostras são todas A, pelo que a massa empírica é 1.0.
Se as amostras compatíveis forem raras e só se precisar do resultado normalizado, ative ao mesmo tempo a normalização e a amostragem de importância.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import monte_carlo_conjunctive
>>> ev = Evidence({Element('甲'): 1.0})
>>> monte_carlo_conjunctive(ev, ev, 2)[Element({'甲'})]
1.0

```

## Conservar massa indeterminada a partir de poucas observações {#usage-dstz.evpiece.sampling.from_histogram}

[`from_histogram` · Ver princípio e parâmetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram)

Escreva primeiro todas as categorias possíveis na tabela de contagens, mesmo que uma categoria ainda não tenha aparecido.
No exemplo observam-se dois dias de chuva e zero dias secos, com força de priori 2, pelo que a chuva recebe 0.5
e os restantes 0.5 ficam no conjunto completo. Se eliminar a entrada seca, a chuva funde-se com o conjunto completo e o resultado passa a 1.0.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.evpiece.sampling import from_histogram
>>> from_histogram({"rain": 2, "dry": 0}, strength=2)[Element({"rain"})]
0.5

```

## Implementação interna

Estas funções auxiliares são disponibilizadas para leitura do código-fonte e depuração.

### Verificar valores de verosimilhança numa tabela externa {#usage-dstz.evpiece.sampling._probability}

[`_probability` · Ver princípio e parâmetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._probability)

Antes de amostrar, confirme que a entrada é um número entre zero e um; as percentagens devem primeiro ser divididas por cem.
No exemplo, o inteiro 1 converte-se no float 1.0, que significa seleção certa. Mesmo que um sinalizador booleano pareça igual a 1,
o seu significado tem de ser confirmado primeiro; não pode ser passado diretamente como probabilidade.

```pycon
>>> from dstz.evpiece.sampling import _probability
>>> _probability(1)
1.0

```

### Descobrir quais hipóteses têm de ser sorteadas aleatoriamente {#usage-dstz.evpiece.sampling._split_likelihoods}

[`_split_likelihoods` · Ver princípio e parâmetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._split_likelihoods)

Liste primeiro cada hipótese e a sua verosimilhança condicional uma vez, e depois decida se só interessam resultados não vazios.
No exemplo, A é certa e B não pode ser selecionada, pelo que o primeiro item contém apenas A e o segundo é uma lista vazia;
não é preciso sortear mais hipóteses. Se todas as verosimilhanças forem zero, só é possível continuar quando o conjunto vazio é conservado.

```pycon
>>> from dstz.evpiece.sampling import _split_likelihoods
>>> _split_likelihoods({'甲': 1, '乙': 0}, True)
({'甲'}, [])

```

### Verificar se os candidatos à amostragem correspondem aos pesos {#usage-dstz.evpiece.sampling._population}

[`_population` · Ver princípio e parâmetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._population)

Quando os resultados da amostragem parecem errados, confirme que cada elemento focal de massa positiva e o seu peso aparecem na mesma posição nas duas listas.
No exemplo só há um candidato, A, e a segunda lista contém apenas 1.0, pelo que todas as amostragens devem acertar em A.
Se reordenar os candidatos, desloque também os pesos correspondentes.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.sampling import _population
>>> _population(Evidence({Element('甲'): 1.0}))[1]
[1.0]

```

### Preparar uma fonte aleatória independente para um experimento de amostragem {#usage-dstz.evpiece.sampling._generator}

[`_generator` · Ver princípio e parâmetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._generator)

Em ensaios exploratórios pode deixar o sistema inicializar a semente automaticamente; em experiências reprodutíveis deve fixar-se uma semente inteira e a ordem dos candidatos.
No exemplo, True mostra que já se obteve um gerador independente, mas ainda não se retirou nenhuma amostra.
Reutilize este gerador para extrações consecutivas dentro de um experimento; recriá-lo com a mesma semente de cada vez repete o início da sequência.

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _generator
>>> isinstance(_generator(1, None), random.Random)
True

```

### Verificar a contribuição de cada acerto na amostragem condicional {#usage-dstz.evpiece.sampling._conditional_hits}

[`_conditional_hits` · Ver princípio e parâmetros](../../../api/evpiece/sampling.md#dstz.evpiece.sampling._conditional_hits)

Para um lote de elementos focais esquerdos já sorteados, prepare os candidatos do lado direito e os pesos correspondentes, e escolha apenas entre itens compatíveis.
No exemplo, ambos os lados contêm apenas vermelho, e a massa compatível é 1.0, pelo que a contagem ponderada de um acerto também é 1.0.
Se apenas parte da massa do lado direito for compatível com o lado esquerdo, cada acerto contribui com menos de 1 e ainda é necessária uma normalização comum no final.

```pycon
>>> import random
>>> from dstz.evpiece.sampling import _conditional_hits
>>> focal = frozenset({"red"})
>>> _conditional_hits([focal], ([focal], [1.0]), random.Random(1))[focal]
1.0

```
