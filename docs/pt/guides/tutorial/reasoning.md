# 8　Avaliação com múltiplos atributos e base de regras de crença (BRB)

!!! abstract "Pontos essenciais do capítulo"
    - **Problema**: A mesma avaliação é fornecida por vários atributos, cada um com o seu peso de preferência e a sua fiabilidade dos dados; podem os dois tipos de coeficientes entrar na mesma tabela de resultados?
    - **Orientação**: Em 8.1, o resíduo após o desconto de fiabilidade é transferido para o conjunto completo; se usarmos antes a regra ER de 8.2, em que termo aparecem a fiabilidade e o peso?
    - **Método**: A fiabilidade aplica um desconto nos subconjuntos próprios de uma única fonte (8.1); o peso entra na regra ER apenas ao agregar entre atributos (8.2).
    - **Limites**: O peso da regra, o peso do atributo e o coeficiente de fiabilidade são dados externamente nos exemplos; em 8.3.3 ajusta-se ainda o consequente às classificações das encomendas (o artigo original permite ajustar os parâmetros a partir dos dados sob restrições); ao encadear atributos, as combinações de elementos focais que a tabela de massas conjunta tem de enumerar crescem exponencialmente com o número de variáveis.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Avaliação com múltiplos atributos e base de regras de crença))
    8.1 Desconto de fiabilidade
      Subconjuntos próprios multiplicados por r
      Parte reduzida transferida para o conjunto completo
      Conflito e massa do conjunto completo
    8.2 Regra ER
      Suporte ponderado v
      Caso especial de fiabilidade total
    8.3 Base de regras de crença
      Peso de ativação
      Consequente e resíduo de peso
      Treino e adição/remoção de regras
    Limites
      Parâmetros dados externamente ou aprendidos
      Encadeamento de atributos deixado para a unidade seguinte
```

O exemplo deste capítulo apresenta-se na tabela seguinte:

| Fonte | Bom | Razoável | Peso $w$ | Fiabilidade $r$ |
| --- | ---: | ---: | ---: | ---: |
| Rapidez | 0.8 | 0.2 | 0.6 | 0.8 |
| Atendimento | 0.3 | 0.7 | 0.4 | 0.5 |

### Revisão do que precede

As operações das unidades 1 a 7 atuam todas sobre uma tabela de elementos focais e ainda não têm estrutura de linhas entre atributos. Ao consultar um acontecimento $A$, somam-se as massas dos elementos focais inteiramente contidos em $A$ para obter $\operatorname{Bel}(A)$, e somam-se as massas dos elementos focais que intersetam $A$ para obter $\operatorname{Pl}(A)$ (unidade 1); a unidade 4 emparelha duas tabelas por interseção e multiplica as massas, registando a parte de interseção vazia como $K$ e dividindo os restantes termos por $1-K$; a unidade 5 aplica a uma única fonte o desconto de fiabilidade $r$, multiplicando por $r$ as massas dos subconjuntos próprios e transferindo a parte reduzida para o conjunto completo — por exemplo, 0.6 e 0.4 descontados com $r=0.8$ dão 0.48 e 0.52 (aqui 0.4 já é massa do conjunto completo, que fica $0.4\times0.8+(1-0.8)=0.52$). A unidade 7, por sua vez, procura a origem da tabela: constrói uma tabela de massas a partir de um contorno de singletons, de verosimilhanças, de descrições difusas ou de contagens de amostras.

Nenhuma destas operações cria estrutura entre atributos; todas apenas alteram os pesos ou a distribuição de massas dentro da tabela de elementos focais. A conjunção da unidade 4 é simétrica nos dois relatórios, e o desconto da unidade 5 altera apenas as massas dos elementos focais dentro de uma única fonte; nenhuma das duas produz pesos entre atributos, nem distingue fiabilidade dos dados de importância do atributo. Quando os atributos fornecem componentes de uma preferência e cada atributo tem a sua própria fiabilidade, não estava definido até agora se se desconta a fiabilidade em cada linha antes de combinar, ou se se agrega diretamente o suporte original, os pesos e os resíduos de fiabilidade numa só passagem.

### Limitações do que precede

- **Apenas uma tabela de elementos focais**: As operações das unidades 1 a 6 desenrolam-se sobre uma tabela de elementos focais (a unidade 4 funde dois relatórios, a unidade 5 trata as fontes), a unidade 7 constrói-a a partir de um contorno, e este capítulo expande-a em várias linhas, uma por atributo.
- **Nenhuma das duas operações produz pesos**: Nem a conjunção da unidade 4 nem o desconto da unidade 5 produzem pesos, e nenhuma distingue fiabilidade dos dados de importância do atributo.
- **O mesmo valor numérico**: A cotação 0.8 da rapidez e a fiabilidade 0.8 têm o mesmo valor; o peso 0.6 multiplicado pelo suporte do nível 0.8 dá 0.48, e a massa 0.6 multiplicada pela fiabilidade 0.8 também dá 0.48, pelo que o produto isolado não distingue qual dos dois foi multiplicado, embora os dois tenham significados e passos de atuação diferentes.
- **A conjunção é simétrica**: No caso especial da ER desta página, os pesos dos atributos não podem escrever-se diretamente na conjunção; entram apenas nos coeficientes lineares e no produto de 8.2.

### Intuições desta unidade

- **Duas vias**: 8.1 é o desconto de Shafer seguido da combinação de Dempster e usa apenas a fiabilidade; as fórmulas ER de 8.2 usam diretamente o $p$ original, o peso $w$ e o $(1-r)$, não usam a saída de 8.1, e colocam peso e fiabilidade em posições diferentes no mesmo passo.
- **8.1 usa apenas a fiabilidade**: Multiplicam-se por $r$ as massas de cada subconjunto próprio e transfere-se a parte reduzida para o conjunto completo; em seguida aplica-se a combinação de Dempster às duas tabelas descontadas, pelo que o conflito e a massa do conjunto completo resultam conjuntamente dos dois passos.
- **Os pesos entram em 8.2**: O suporte ponderado é $v_{ji}=w_i p_{ji}$; os dois primeiros termos correspondem ao resíduo de fiabilidade de um lado multiplicado pelo suporte do outro lado para esse nível, e o terceiro termo corresponde a ambos os lados apontarem conjuntamente para o mesmo nível.
- **Verificação do caso especial da ER**: Quando os dois relatórios são completamente fiáveis, os dois primeiros termos anulam-se, e o valor de “bom” $0.24/(0.24+0.14)\approx0.6316$ coincide com a conjunção normalizada das massas originais dos singletons.
- **Os consequentes guardam-se à parte**: Uma regra pode sustentar simultaneamente várias conclusões, e a parte indecisa não precisa de ser comprimida num singleton.

!!! important "Fórmulas centrais"
    $$t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2},\qquad p_j=\frac{t_j}{\sum_k t_k}$$

    O âmbito de aplicação apresenta-se em 8.2: duas evidências independentes, os elementos focais de cada evidência contêm apenas um único nível (não aparecem conjuntos compostos), a mesma evidência pode sustentar simultaneamente vários níveis com as linhas de suporte a somar 1, e $0\le w_i\le1$, $0\le r_i\le1$, $\sum_k t_k>0$.

### Limites e custos

- **Parâmetros dados externamente**: A secção 8.3.3 desta página ajusta apenas os consequentes (o artigo original permite ainda ajustar os pesos das regras e dos atributos sob restrições); quando as crenças de “bom” das regras rápida e lenta se tomam como 0.7 e 0.2 (vetores de consequentes $(0.3,0.7)$ e $(0.8,0.2)$, respetivamente), o erro quadrático médio (MSE) é 0.006667 e a soma dos erros quadráticos é 0.02; os pesos e os coeficientes de desconto continuam a ser dados externamente no exemplo.
- **Centenas ou mesmo milhares de regras**: É difícil determinar inteiramente por julgamento subjetivo as crenças do consequente, o peso da regra e os pesos dos atributos de cada regra (Yang et al. 2007).
- **Âmbito do caso especial**: As fórmulas de 8.2 exigem que os elementos focais de cada evidência contenham apenas um único nível (não aparecem conjuntos compostos) e que o suporte de cada linha some 1; quando um relatório só dá metade ou aparecem elementos focais compostos, há que voltar às fórmulas gerais e enumerar as interseções dos elementos focais.
- **Espaços de saída diferentes**: A combinação descontada de 8.1 inclui uma entrada para o conjunto completo, com três colunas $(0.5931,0.2739,0.1330)$; o caso especial da ER de 8.2 dá apenas $(0.6825,0.3175)$. Escalar as duas primeiras colunas de 8.1 para somarem 1 dá $(0.6840,0.3160)$, que não é igual ao resultado da ER, e forçar a escala também apaga a entrada do conjunto completo. A diferença não está só no espaço de saída: a ER normaliza separadamente os pesos e a fiabilidade e escreve-os no mesmo passo, o que não é a mesma fórmula que o desconto de Shafer de 8.1, pelo que as duas vias não se obtêm uma da outra por escalonamento.
- **Adição e remoção de regras**: Depois de acrescentar uma cópia à regra da encomenda rápida, “bom” sobe de 0.4370 para 0.5413; a dificuldade de encadear atributos fica para a unidade 9.

!!! warning "Erros frequentes"
    Misturar peso, suporte do nível e fiabilidade num único coeficiente faz perder a identificabilidade: o peso 0.6 multiplicado pelo suporte do nível 0.8 e a massa 0.6 multiplicada pela fiabilidade 0.8 dão ambos 0.48, e o produto isolado não diz se 0.8 é o suporte do nível ou a fiabilidade.

## 8.1　Calcular primeiro o desconto de fiabilidade {#_1}

Resolve-se primeiro a coluna da fiabilidade, porque o desconto se faz elemento focal a elemento focal, o que atua sobre objetos diferentes dos pesos dos atributos. O desconto de fiabilidade multiplica por $r$ as massas dos subconjuntos próprios e transfere a massa reduzida para o conjunto completo, indicando que essa parte do suporte não distingue níveis. Pela ordem “bom, razoável, conjunto completo”, o relatório de rapidez depois do desconto é $(0.64,0.16,0.20)$, e o relatório de atendimento é $(0.15,0.35,0.50)$. Suponha-se que os dois relatórios podem servir como evidências independentes sobre a mesma avaliação, e combine-se pela regra de Dempster.

[![O desconto de fiabilidade deixa 0.20 por afetar na rapidez e 0.50 no atendimento.](../../assets/discount.png){ .lesson-figure }](../../assets/discount.png)

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import shafer_discounting
>>> good, fair, all_grades = (Element(s) for s in ({"好"}, {"一般"}, {"好", "一般"}))
>>> speed = Evidence({good: 0.8, fair: 0.2})
>>> service = Evidence({good: 0.3, fair: 0.7})
>>> first = shafer_discounting(speed, 0.8)
>>> second = shafer_discounting(service, 0.5)
>>> [round(first[key], 2) for key in (good, fair, all_grades)]
[0.64, 0.16, 0.2]
>>> round(ds_rule(first, second)[all_grades], 4)
0.133

```

O conflito surge quando os dois relatórios sustentam níveis opostos, com massa $K=0.64\times0.35+0.16\times0.15=0.248$. Só quando ambos os lados conservam o conjunto completo é que a interseção é o conjunto completo. Assim, após normalização, a massa do conjunto completo é $0.20\times0.50/(1-K)\approx0.1330$. Este passo usa apenas a fiabilidade; a secção seguinte introduz os pesos dos atributos.

## 8.2　Cálculo manual da regra ER de Yang e Xu {#yang-xu-er}

O valor 0.133 calculado na secção anterior é independente dos dois pesos; o 0.6 e o 0.4 da tabela só entram em jogo entre atributos. A regra ER descreve precisamente este efeito e escreve o resíduo de fiabilidade em coeficientes $(1-r_i)$. Tome-se o caso especial do artigo de 2013 com duas evidências independentes, em que os elementos focais de cada evidência contêm apenas um único nível (não aparecem conjuntos compostos) e o suporte de cada linha soma 1. ER é a abreviatura de *evidential reasoning*. O suporte que o relatório $i$ dá ao nível $j$ denota-se por $p_{ji}$, e o suporte ponderado por $v_{ji}=w_i p_{ji}$. Neste caso especial, o produto de ambos os lados apontarem para o mesmo nível e as duas contribuições em que só um lado é conservado formam a pontuação não normalizada.

$$
t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2}.
$$

$$
p_j=\frac{t_j}{\sum_k t_k}.
$$

Tome-se “bom” como exemplo: os suportes ponderados dados pela rapidez e pelo atendimento são 0.48 e 0.12, respetivamente. Substituindo, obtém-se $0.5\times0.48+0.2\times0.12+0.48\times0.12=0.3216$. Para “razoável”, os suportes ponderados são 0.12 e 0.28, dando a pontuação $0.5\times0.12+0.2\times0.28+0.12\times0.28=0.1496$. Depois de obter estas duas pontuações pela equação (40) do corolário 3 do artigo original, divide-se pela pontuação total 0.4712 segundo a equação (29). O fator de escala comum aos níveis cancela-se na divisão. [Yang e Xu 2013, regra ER de duas fontes](https://doi.org/10.1016/j.artint.2013.09.003)

```pycon
>>> left = [0.6 * p for p in (0.8, 0.2)]
>>> right = [0.4 * p for p in (0.3, 0.7)]
>>> scores = [(1 - 0.5) * x + (1 - 0.8) * y + x * y for x, y in zip(left, right)]
>>> [round(score, 4) for score in scores]
[0.3216, 0.1496]
>>> [round(score / sum(scores), 4) for score in scores]
[0.6825, 0.3175]

```

Este caso especial da ER atribui apenas suporte final aos níveis de avaliação. A combinação descontada do passo anterior também devolve o conjunto completo, pelo que os dois têm espaços de saída diferentes. Se o próprio relatório tiver uma entrada “bom ou razoável”, há que enumerar as interseções dos elementos focais nas fórmulas gerais e distinguir a parte sem avaliação dada do resíduo de fiabilidade. Forçar as duas primeiras colunas a somar 1 apaga esta informação.

**Variante.** Tome-se os dois relatórios completamente fiáveis, mantendo os pesos positivos. Os dois primeiros termos da fórmula anulam-se, e o produto comum dos pesos cancela-se no numerador e no denominador. O resultado para “bom” é $0.24/(0.24+0.14)\approx0.6316$. Nesse caso, coincide com a conjunção normalizada das duas massas originais dos singletons. Se a soma das pontuações dos dois lados para cada nível for zero (por exemplo, ambos completamente fiáveis e os níveis que sustentam não se intersetam), o denominador também é zero.

```pycon
>>> round(ds_rule(speed, service)[good], 4)
0.6316

```

## 8.3　Como uma base de regras de crença produz uma avaliação {#brb}

As fórmulas de 8.2 exigem que os elementos focais de cada evidência contenham apenas um único nível e que o suporte de cada linha some 1 (não aparecem conjuntos compostos); quando um relatório só dá metade ou aparecem elementos focais compostos, há que voltar às fórmulas gerais para enumerar as interseções dos elementos focais. Uma base de regras de crença (Belief Rule Base, BRB) escreve esta agregação como uma tabela de regras, guarda os consequentes à parte e permite que uma regra sustente simultaneamente várias conclusões. Por exemplo, quando o especialista considera a entrega rápida, a crença de que a avaliação é “bom” é 0.8 e a de que é “razoável” é 0.2. Juntando regras deste tipo, pode introduzir-se um registo concreto de rapidez e usar o RIMER para inferir a avaliação final. Vejamos primeiro estas duas regras.

| Antecedente da regra | Peso da regra | Consequente: bom | Consequente: razoável |
| --- | ---: | ---: | ---: |
| Rápida | 1 | 0.8 | 0.2 |
| Lenta | 0.5 | 0.1 | 0.9 |

Converte-se a rapidez numa pontuação de 0 a 100, em que valores mais altos são mais rápidos. Tomam-se 0 e 100 como valores de referência para lenta e rápida. A pontuação 60 situa-se entre ambos, e a interpolação linear dá lenta 0.4 e rápida 0.6. Note-se que os valores de referência são dados por ordem crescente, mas a tabela de regras coloca a regra rápida na primeira linha.

```pycon
>>> from dstz.evpiece import reference_matching, rule_activation, brb_inference
>>> slow, fast = reference_matching(60, [0, 100]).tolist()
>>> matches = [[fast], [slow]]
>>> matches
[[0.6], [0.4]]

```

### 8.3.1　Como duas regras repartem os pesos de ativação {#activation}

Fixe-se um único antecedente, “rapidez”, com as duas regras a corresponder a rápida e lenta. Os graus de correspondência de entrada são 0.6 e 0.4, e os pesos das regras são 1 e 0.5. Com um único atributo e peso relativo do atributo igual a 1, divide-se cada produto pela soma dos produtos para obter os pesos de ativação.

```pycon
>>> matching, weights = [0.6, 0.4], [1.0, 0.5]
>>> products = [degree * weight for degree, weight in zip(matching, weights)]
>>> activation = [value / sum(products) for value in products]
>>> [round(value, 3) for value in activation]
[0.75, 0.25]

```

As forças das duas regras são $1\times0.6=0.6$ e $0.5\times0.4=0.2$, respetivamente. O peso de ativação da primeira regra é $0.6/0.8=0.75$, pelo que a massa que atribui a “bom” é $0.75\times0.8=0.6$. Se os graus de correspondência das duas regras forem simultaneamente zero, é necessário acrescentar uma regra que cubra esta entrada; a divisão direta depararia com um denominador zero.

Se cada regra exigir que vários atributos se verifiquem simultaneamente, eleva-se cada grau de correspondência do antecedente $\alpha_{ki}$ da regra $k$ ao expoente normalizado $\delta_i/\max_j\delta_j$ e multiplica-se pelo peso da regra $\theta_k$. Calcula-se primeiro a força relativa $s_k$ e depois normaliza-se pela soma das forças de todas as regras. [Yang et al. 2006, RIMER](https://doi.org/10.1109/TSMCA.2005.851270) · [Yang et al. 2007, equação (5)](https://doi.org/10.1109/TSMCA.2007.897606)

$$
s_k=\theta_k\prod_{i:\,\delta_i>0} \alpha_{ki}^{\delta_i/\max_j \delta_j},\qquad
w_k=\frac{s_k}{\sum_l s_l}.
$$

Aqui, o intervalo de $\delta_i/\max_j\delta_j$ é calculado sobre os atributos dos antecedentes usados por essa regra; o DSTZ usa pesos de atributos partilhados, pelo que todas as regras partilham o mesmo conjunto de $\delta_i$.

Os pesos dos atributos têm de ser não negativos, com pelo menos um positivo. Os atributos de peso zero não entram no produto, pelo que a regra ainda pode ativar-se mesmo que o grau de correspondência desse atributo seja zero. Se qualquer atributo de peso positivo tiver grau de correspondência zero, a força da regra inteira é zero. A normalização exige ainda que pelo menos uma regra tenha força positiva.

```pycon
>>> rule_activation(matches, rule_weights=weights).round(4).tolist()
[0.75, 0.25]
>>> beliefs = [[0.8, 0.2], [0.1, 0.9]]
>>> result = brb_inference(matches, beliefs, rule_weights=weights)
>>> result.round(4).tolist()
[0.6994, 0.3006, 0.0]

```

Porque é que “bom” recebeu 0.6994? As massas que cada uma das duas regras atribui a “bom”, “razoável” e ao resíduo de peso são $(0.6,0.15,0.25)$ e $(0.025,0.225,0.75)$. Quando as duas regras sustentam “bom”, ou uma sustenta “bom” enquanto a outra conserva apenas o resíduo de peso, a interseção é “bom”. Somando estes três termos obtém-se 0.47125. Analogamente, “razoável” recebe 0.2025. Os consequentes das duas regras estão completos, pelo que a massa indecisa é zero. A normalização exclui o conflito e a parte que ambos os lados conservam por causa dos pesos, dando o denominador $0.47125+0.2025=0.67375$.

```pycon
>>> good_mass = 0.6 * 0.025 + 0.6 * 0.75 + 0.25 * 0.025
>>> fair_mass = 0.15 * 0.225 + 0.15 * 0.75 + 0.25 * 0.225
>>> round(good_mass / (good_mass + fair_mass), 4)
0.6994

```

### 8.3.2　O consequente só está escrito pela metade: para onde foi o resto do suporte? {#incomplete}

Altere-se a rapidez para 50 pontos e torne-se as duas regras igualmente ponderadas. A primeira regra dá apenas 0.5 a “bom”, deixando metade indecisa. A segunda regra sustenta plenamente “razoável”. Aqui é necessário distinguir duas quantidades que permanecem no conjunto completo.

| Regra | Bom | Razoável | Consequente indeciso | Conservado pelo peso |
| --- | ---: | ---: | ---: | ---: |
| Rápida | 0.25 | 0 | 0.25 | 0.5 |
| Lenta | 0 | 0.5 | 0 | 0.5 |

A massa com interseção vazia é $0.25\times0.5=0.125$, e a massa que ambas as regras conservam por causa dos pesos é $0.5^2=0.25$. Retirando estes dois termos, o denominador é 0.625. O produto da massa indecisa da primeira regra pelo resíduo de peso da segunda deixa ainda $0.25\times0.5=0.125$ sem nível determinado. Assim, a última entrada do vetor devolvido é $0.125/0.625=0.2$.

```pycon
>>> uncertain = brb_inference([[0.5], [0.5]], [[0.5, 0], [0, 1]])
>>> uncertain.round(4).tolist()
[0.2, 0.6, 0.2]

```

**Exercício.** Acrescente-se outro antecedente, “atendimento célere”, exigido em ambas as regras. Fixe-se o seu grau de correspondência em 1 e o seu peso de atributo no dobro do da rapidez. Alterem-se os graus de correspondência de rápida e lenta da rapidez para 0.2 e 0.8, e torne-se as duas regras igualmente ponderadas. O grau de correspondência do atendimento é 1, contribuindo por igual para a força das duas regras. O expoente da rapidez é 0.5: sem contar com o peso do atributo, a razão rápida-lenta é 1 para 4; com o peso, passa a 1 para 2 (a razão é $\sqrt{0.2}/\sqrt{0.8}=1/2$). Ao calcular a avaliação final, retome-se os consequentes completos `beliefs` de 8.3.1.

```pycon
>>> two_inputs = [[0.2, 1.0], [0.8, 1.0]]
>>> rule_activation(two_inputs, attribute_weights=[1, 2]).round(4).tolist()
[0.3333, 0.6667]
>>> brb_inference(two_inputs, beliefs, attribute_weights=[1, 2]).round(4).tolist()
[0.2464, 0.7536, 0.0]

```

### 8.3.3　Recuperar os consequentes a partir das classificações das encomendas {#training}

Temos as classificações reais de três encomendas. Duas encomendas rápidas receberam 0.6 e 0.8, e uma encomenda lenta recebeu 0.2. Tomem-se as utilidades de “razoável” e “bom” como 0 e 1, respetivamente, escreva-se o consequente como $[1-p,p]$, e a classificação prevista é então $p$. Quando cada encomenda ativa apenas uma regra, as duas regras podem ser ajustadas separadamente.

A soma dos erros quadráticos das encomendas rápidas é $(p-0.6)^2+(p-0.8)^2=2(p-0.7)^2+0.02$, que é mínima em $p=0.7$. A encomenda lenta tem uma única observação, pelo que o seu valor ótimo é 0.2. Verifiquem-se estes dois consequentes com a inferência direta; note-se que aqui a ordem dos níveis é “razoável, bom”.

```pycon
>>> from statistics import mean
>>> scores = [0.6, 0.8, 0.2]
>>> fitted = [[1-p, p] for p in (mean(scores[:2]), scores[2])]
>>> inputs = [[[1], [0]], [[1], [0]], [[0], [1]]]
>>> predictions = brb_inference(inputs, fitted)[:, 1].tolist()
>>> predictions
[0.7, 0.7, 0.2]
>>> round(mean((y - p)**2 for y, p in zip(scores, predictions)), 6)
0.006667

```

Este é um caso especial do modelo de treino numérico de [Yang et al. 2007, §III-B](https://doi.org/10.1109/TSMCA.2007.897606). Quando as duas regras se ativam simultaneamente, o erro de uma encomenda é afetado pelos dois consequentes. O artigo original permite ainda ajustar os pesos das regras e dos atributos sob restrições.

### 8.3.4　Mesma classificação, mesmo erro por nível? {#distribution-training}

Altere-se os níveis para mau, razoável e bom, com utilidades 0, 0.5 e 1, respetivamente. O primeiro cliente dá apenas uma classificação razoável, enquanto outro grupo de clientes dá metade classificações más e metade boas. Se a regra previr uma classificação razoável para ambos, que retorno dão a pontuação média e o erro por nível?

```pycon
>>> utility = [0, 0.5, 1]
>>> predicted = [0, 1, 0]
>>> for observed in ([0, 1, 0], [0.5, 0, 0.5]):
...     score = sum(u*b for u, b in zip(utility, observed))
...     print(score, [(p-b)**2 for p, b in zip(predicted, observed)])
0.5 [0, 0, 0]
0.5 [0.25, 1, 0.25]

```

Quando apenas se regista a classificação, os erros das duas previsões são zero. Quando se regista a distribuição pelos níveis, o erro quadrático da entrada “razoável” passa de 0 para 1. [Yang et al. 2007, §§III-C e D](https://doi.org/10.1109/TSMCA.2007.897606) discutem, respetivamente, o treino com saídas de distribuição e com saídas mistas. Se a primeira observação tiver apenas classificação e a segunda tiver distribuição, podem calcular-se separadamente o erro de classificação da primeira e os três erros por nível da segunda. Este exercício obtém os componentes do objetivo de otimização; para o compromisso entre objetivos diferentes, vejam-se as equações (13)–(22) do artigo original.

### 8.3.5　Como duas camadas de regras transmitem os juízos {#hierarchical}

A primeira camada produz, a partir da rapidez, uma distribuição sobre “razoável, bom”, e a segunda camada usa-a para prever se o cliente volta a encomendar. Faça-se corresponder as duas regras da segunda camada a “razoável” e “bom”, com crenças de nova compra de 0.1 e 0.9, respetivamente. Comparem-se duas formas de entrada: conservar primeiro o juízo completo da primeira camada e depois conservar apenas o nível com maior pontuação.

```pycon
>>> repeat = [[0.9, 0.1], [0.1, 0.9]]
>>> lower = brb_inference([[1], [0]], fitted)
>>> for degrees in (lower[:2], [0, 1]):
...     upper = brb_inference([[d] for d in degrees], repeat)
...     print(round(float(upper[1]), 4))
0.759
0.9

```

A primeira camada dá $(0.3,0.7)$, e as duas regras igualmente ponderadas da camada superior usam-no como pesos de ativação; as duas colunas de cada linha de `repeat` são “não reencomenda, reencomenda”. A massa não normalizada de reencomenda combina-se termo a termo como em 8.3.2: $0.03\times0.63+0.03\times0.3+0.7\times0.63=0.4689$, enquanto a de não reencomenda é 0.1489, pelo que após normalização a crença de reencomenda é cerca de 0.759. O segundo cálculo conserva apenas “bom”, pelo que a regra correspondente a “razoável” perde o peso de ativação original de 0.3. Se os dados de treino contiverem apenas o resultado de reencomenda, os parâmetros das duas camadas podem ser ajustados em conjunto segundo o erro de previsão do nível superior. [Yang et al. 2007, §IV equações (30)–(34)](https://doi.org/10.1109/TSMCA.2007.897606) discutem este treino conjunto. O exemplo anterior fixa os parâmetros e demonstra a transmissão camada a camada.

### 8.3.6　Quando chega uma nova encomenda, é necessário acrescentar uma regra? {#online}

O que acontece se um novo registo tiver exatamente o mesmo antecedente que uma regra existente e acrescentarmos uma regra duplicada? Reutilizando os consequentes aprendidos acima, acrescente-se uma cópia à regra da encomenda rápida e compare-se uma encomenda situada a meio entre rápida e lenta.

```pycon
>>> middle = [[0.5], [0.5]]
>>> rule_activation(middle).tolist()
[0.5, 0.5]
>>> copied = middle + [middle[0]]
>>> round(float(sum(rule_activation(copied)[::2])), 4)
0.6667
>>> round(float(brb_inference(middle, fitted)[1]), 4)
0.437
>>> round(float(brb_inference(copied, fitted + [fitted[0]])[1]), 4)
0.5413

```

Após a duplicação, as três regras ocupam cada uma um terço, e o peso de ativação total da regra rápida sobe de metade para dois terços. A crença de “bom” sobe assim de 0.4370 para 0.5413, embora a cópia não forneça nova informação de avaliação. [Zhou et al. 2010](https://doi.org/10.1016/j.eswa.2009.07.067) usam a utilidade estatística na §4 para decidir sobre a adição e remoção de regras e atualizam os parâmetros encomenda a encomenda. Tomando a equação (9) como exemplo, suponha-se que as somas das forças de correspondência não normalizadas das duas regras nas encomendas históricas são 8 e 2, e que as classificações médias dos consequentes são 0.7 e 0.2. Multiplicando a classificação de cada regra pela sua fração da força acumulada obtém-se a sua contribuição.

```pycon
>>> strengths = [8, 2]
>>> [round(row[1]*s/sum(strengths), 2) for row, s in zip(fitted, strengths)]
[0.56, 0.04]

```

Se a fração das encomendas lentas aumentar no futuro, a contribuição da segunda regra também aumentará. Experimente alterar as forças para `[2, 8]` e ver de novo a ordenação das contribuições das duas regras. Uma atualização online completa tem ainda de verificar as condições para acrescentar regras e os limiares de poda.

### 8.3.7　Quando é necessário estender a base de regras de crença? {#extended}

A BRB tradicional acima atribui um único nível de referência a cada antecedente. Se um registo histórico de encomenda for “rápida 0.7, lenta 0.3”, conservar apenas a “rápida” com maior correspondência perde o 0.3 que pertence a “lenta”. A base de regras de crença estendida (EBRB) permite guardar uma distribuição no antecedente da regra. Os dois registos históricos abaixo selecionam o mesmo máximo; só conservando a linha inteira se vê a diferença entre eles. [Liu et al. 2013, representação e geração de regras estendidas](https://doi.org/10.1016/j.knosys.2013.08.019)

```pycon
>>> history = [[0.7, 0.3], [1.0, 0.0]]
>>> [row.index(max(row)) for row in history]
[0, 0]
>>> [row[1] for row in history]
[0.3, 0.0]

```

Este passo compara apenas a representação do antecedente. A atual [interface BRB](../functions/evpiece/brb.md) trata entradas completas, regras conjuntivas com pesos de atributos partilhados e correspondência de antecedentes com um único nível de referência (uma regra dá um grau de correspondência por atributo); o consequente pode ser uma distribuição por vários níveis e também pode conservar massa indecisa. Siga o [código-fonte de brb_inference](../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference) para ver como `unknown` e `unused` se propagam respetivamente. Para aprender pesos a partir de amostras ou gerar regras com distribuições, continue com os [artigos sobre treino de parâmetros e regras estendidas](papers.md#rule-papers).

Os exemplos deste capítulo e o ajuste de 8.3.3 tratam o peso da regra, o peso do atributo e o coeficiente de fiabilidade (desconto) apenas como dados externos; o artigo original e trabalhos posteriores permitem ajustar ou estimar estes parâmetros a partir dos dados sob restrições, como se pode ver nos artigos sobre treino de parâmetros e regras estendidas. Fica ainda um ponto por tratar: aqui os atributos são paralelos, mas numa avaliação real a saída de um atributo é frequentemente a entrada do seguinte; com muitas variáveis, as combinações de elementos focais que a tabela de massas conjunta tem de enumerar crescem exponencialmente com o número de variáveis. A unidade 9 trata este encadeamento.

## 8.4　Recursos relacionados {#resources}

Os exemplos deste capítulo têm apenas dois ou três atributos e algumas regras; à escala maior é preciso mudar de implementação e confirmar com uma referência externa. A [lição 3 da BFTA 2025](https://www.bfasociety.org/BFTA2025/index.html#programme) apresenta a combinação de funções de crença. Use as duas avaliações completas deste capítulo como comparação: fixe primeiro todos os pesos e fiabilidades em 1 e depois baixe um único peso.

## 8.5　Referências {#references}

1. Jian-Bo Yang, Dong-Ling Xu (2013). [Evidential reasoning rule for evidence combination](https://doi.org/10.1016/j.artint.2013.09.003). *Artificial Intelligence*, 205, 1–29.
2. Jian-Bo Yang et al. (2006). [Belief rule-base inference methodology using the evidential reasoning approach—RIMER](https://doi.org/10.1109/TSMCA.2005.851270). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 36(2), 266–285.
3. Jian-Bo Yang et al. (2007). [Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 37(4), 569–585.
4. Zhi-Jie Zhou et al. (2010). [A sequential learning algorithm for online constructing belief-rule-based systems](https://doi.org/10.1016/j.eswa.2009.07.067). *Expert Systems with Applications*, 37(2), 1790–1799.
5. Jun Liu et al. (2013). [A novel belief rule base representation, generation and its inference methodology](https://doi.org/10.1016/j.knosys.2013.08.019). *Knowledge-Based Systems*, 53, 129–141.
6. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
7. Leilei Chang et al. (2013). [Structure learning for belief rule base expert system: A comparative study](https://doi.org/10.1016/j.knosys.2012.10.016). *Knowledge-Based Systems*, 39, 159–172.

[Unidade seguinte　Propagação multivariada e previsão de estados](networks.md) · [Percurso de aprendizagem](index.md)
