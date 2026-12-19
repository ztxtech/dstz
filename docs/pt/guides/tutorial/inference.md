# 15 Inferir parâmetros a partir de amostras

!!! abstract "Pontos-chave do capítulo"
    - **Problema**: Quando os parâmetros são desconhecidos e só existe uma observação, como dar um grau de apoio sem introduzir uma distribuição a priori adicional?
    - **Motivação**: Com que números aleatórios uma máquina produz a observação vista? Que máquinas são compatíveis com a mesma observação? Sem a priori, como se distribuem os pesos entre essas possibilidades compatíveis?
    - **Abordagem**: Escrever o mecanismo como uma aplicação do número aleatório latente $U$ nas observações, conservar apenas os valores de $U$ compatíveis com a observação, normalizá-los por igual e agregá-los em conjuntos de parâmetros.
    - **Limites**: A equiprobabilidade continua a ser uma entrada do modelo; a saída é uma massa sobre conjuntos de parâmetros e, lida para um único parâmetro, torna-se um intervalo; entre a leitura e o estado há ainda uma camada intermédia.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Inferir parâmetros a partir de amostras))
    15.1 Conjuntos de parâmetros compatíveis
      Filtrar linha a linha as compatíveis
      Diferença entre Bel e Pl
    15.2 Mudar o mecanismo gerador
      Números aleatórios mutuamente exclusivos e independentes
      Três conjuntos diferentes de massas
    15.3 Acrescentar uma distribuição a priori
      A priori determina a posterior
    Limites e custos
      A uniformidade é uma hipótese
      O mecanismo também é uma entrada
      A leitura está idealizada
```

### Revisão dos capítulos anteriores

A unidade 1 soma as massas dos elementos focais inteiramente contidos num evento para obter o limite inferior $\operatorname{Bel}(A)$ e soma as massas dos elementos focais que intersectam o evento para obter o limite superior $\operatorname{Pl}(A)$; por isso o registo de chuva se lê como 0.42 e 0.82. A unidade 4 combina duas tabelas de massas por interseção, em que $K$ é a massa com interseção vazia e os termos não vazios são divididos por $1-K$; a unidade 7 constrói uma tabela a partir de apenas probabilidades de observação condicionais $p_x$ com o produto $m(B)=\prod_{x\in B}p_x\prod_{x\notin B}(1-p_x)$; as entradas 1, 0.6 e 0.2 dão uma verosimilhança de 0.68 para $\{b,c\}$. A unidade 10 calcula, a partir das posições dos protótipos $v_i$, do apoio máximo $\alpha_i$ e da intensidade de decaimento $\gamma_i$, o apoio $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$ pela distância, deixando a diferença para o conjunto completo; a unidade 14 inverte a tabela combinada para obter o peso que cada fator de apoio simples deixa no conjunto completo, obtendo apenas um valor pontual.

Todos estes passos partem de uma tabela de massas já determinada: a tabela é escrita de antemão ou calculada a partir de um mecanismo, regra ou parâmetros dados, e a amostra só decide os números da tabela. Quando só resta a verosimilhança, esta dá a probabilidade de observar os dados sob cada parâmetro candidato, mas não indica que parâmetros podem produzir essa observação no mesmo sorteio aleatório nem dá uma regra para repartir pesos sobre conjuntos de parâmetros após a observação; o modelo do produto da unidade 7 é apenas uma dessas convenções geradoras. Este capítulo responde a como construir, sem uma distribuição a priori adicional, uma massa sobre conjuntos de parâmetros a partir de uma observação e ler dela os limites inferior e superior.

### Limitações anteriores

- **Só se opera dentro de uma tabela**: As operações das unidades 1 a 14 partem todas de uma tabela de massas já determinada; a tabela é calculada a partir de relatórios, regras, amostras ou parâmetros dados (a unidade 7 a partir de verosimilhanças e contagens, a unidade 10 a partir de distâncias). Que os parâmetros em si sejam desconhecidos é o problema novo deste capítulo.
- **Parâmetros desconhecidos**: Na inferência de parâmetros, nem sequer se sabe se a máquina que hoje funciona é antiga ou nova; a máquina antiga envia a encomenda para A com probabilidade 0.25 e a nova com probabilidade 0.75, hoje só funciona uma das duas, e a observação é que a primeira encomenda foi para A.
- **A priori determina a resposta**: Com a priori de 0.8 para a máquina antiga e 0.2 para a nova, a posterior da nova é $3/7$; com metade para cada máquina, a mesma observação dá $3/4$. A informação adicional não está na observação.
- **Falta uma aplicação**: Só com a verosimilhança não se pode escrever uma tabela de massas única; a secção 15.2 passa a mesma verosimilhança por três mecanismos geradores e obtém três conjuntos de massas distintos: a escolha do mecanismo não está na verosimilhança.

### Ideias-chave desta unidade

- **Registar o mecanismo**: Seja o número aleatório latente $U$ com quatro valores equiprováveis, e que o mecanismo especifique para cada $U$ para que local cada uma das duas máquinas envia. Depois de observar A, enumere para cada $U$ o conjunto de parâmetros que podem produzir A sob esse $U$; o conjunto de cada linha é o conjunto compatível desse $U$, e as linhas não vazias agregam-se por peso em massas.
- **Distribuir massa por conjunto compatível**: Quando $U=4$, ambas as máquinas enviam para B, pelo que essa linha é excluída. Os outros três valores eram originalmente equiprováveis; condicionando a que o conjunto compatível seja não vazio, cada valor tem peso $(1/4)/(3/4)=1/3$.
- **Duas entradas**: A equiprobabilidade própria do mecanismo e a filtragem fornecida pela observação; a filtragem só elimina as linhas incompatíveis, e os pesos restantes são renormalizados pela equiprobabilidade.
- **Leitura**: 2 e 3 só permitem a máquina nova, logo $\operatorname{Bel}(\{新\})=2/3$; os três valores permitem a máquina nova, logo $\operatorname{Pl}(\{新\})=1$. A diferença é a massa do conjunto de parâmetros ainda indeterminado, aqui igual a $m(\{旧,新\})=1/3$.
- **Mudar o mecanismo**: O modelo de $U$ partilhado de 15.1, o modelo mutuamente exclusivo de 15.2 e o modelo de números aleatórios independentes preservam as verosimilhanças por máquina 0.25 e 0.75, mas dão três conjuntos distintos de massas; no modelo independente, dos 16 pares equiprováveis excluem-se os 3 pares em que ambas as máquinas enviam para B, e as massas dos três conjuntos não vazios $\{旧\}$, $\{新\}$ e $\{旧,新\}$ são $1/13$, $9/13$ e $3/13$, respetivamente.

!!! important "Conclusão-chave"
    Conservar apenas os valores aleatórios latentes compatíveis com a observação, renormalizá-los por igual e agregá-los em conjuntos de parâmetros: $\operatorname{Bel}(\{新\})=2/3$, $\operatorname{Pl}(\{新\})=1$; mudar o mecanismo dá três conjuntos distintos de massas para a mesma verosimilhança.

### Limites e custos

- **A uniformidade é uma hipótese**: Que $U$ tome quatro valores equiprováveis é uma entrada alheia à observação, tal como uma distribuição a priori; alterar os pesos relativos entre as linhas compatíveis restantes não altera os conjuntos compatíveis, mas $\operatorname{Bel}(\{新\})$ e $\operatorname{Pl}(\{旧\})$ mudam, enquanto $\operatorname{Bel}(\{旧\})=0$ e $\operatorname{Pl}(\{新\})=1$ não mudam.
- **O mecanismo também é uma entrada**: Os três mecanismos de 15.1–15.2 usam átomos equiprováveis e só alteram a estrutura conjunta, e também dão três conjuntos de massas; o que se omite é o passo da a priori, não o passo do mecanismo.
- **Dentro e fora do intervalo**: Acrescentando a priori em 15.3, a posterior $3/7$ da máquina nova fica fora de $[\operatorname{Bel}(\{新\}),\operatorname{Pl}(\{新\})]=[2/3,1]$ de 15.1, enquanto $3/4$ com a priori igual para as duas fica dentro do intervalo. Multiplicar a priori pela observação serve apenas de comparação; a construção deste capítulo não inclui a priori.
- **Leituras idealizadas**: Este capítulo assume que a leitura é o destino real. Na prática, a leitura passa por instrumentos; o ecrã pode ficar parado ou repetir apenas o valor anterior, o que é o ponto de entrada da unidade 16.

!!! warning "Armadilhas comuns"
    A mesma verosimilhança dá três conjuntos de massas sob os três mecanismos de 15.1–15.2; se o mecanismo não se puder escrever, não há resposta única. Os átomos equiprováveis são igualmente uma entrada que não foi omitida.
## 15.1 Inferir a partir da observação as máquinas compatíveis {#_1}

Para responder, é preciso converter «quanto apoio» numa forma que se possa verificar item a item: que valores de parâmetros podem produzir a observação já vista no mesmo sorteio. Descreva as saídas possíveis das duas máquinas com o mesmo número aleatório uniforme $U\in\{1,2,3,4\}$. A máquina antiga só envia para A quando $U=1$; a máquina nova envia para A quando $U=1,2,3$. Depois de observar A, enumere para cada $U$ que máquinas podem produzir essa observação.

| Número sorteado | Máquina antiga | Máquina nova | Parâmetros compatíveis com a observação |
| --- | --- | --- | --- |
| 1 | A | A | antiga, nova |
| 2, 3 | B | A | nova |
| 4 | B | B | conjunto vazio |

[![O sorteio 1 permite ambas as máquinas, os sorteios 2 e 3 permitem apenas a máquina nova e o sorteio 4 é incompatível com A.](../../assets/machines.png){ .lesson-figure }](../../assets/machines.png)

Quando $U=4$, ambas as máquinas enviam para B, pelo que esta linha é excluída. Os outros três valores eram originalmente equiprováveis; condicionando ao conjunto compatível ser não vazio, cada valor tem peso $(1/4)/(3/4)=1/3$. Entre eles, 2 e 3 só permitem a máquina nova, logo $\operatorname{Bel}(\{新\})=2/3$. Os três valores permitem a máquina nova, logo $\operatorname{Pl}(\{新\})=1$. Os [capítulos 2](https://doi.org/10.1007/978-3-540-44792-4_2), [10](https://doi.org/10.1007/978-3-540-44792-4_10) e [30](https://doi.org/10.1007/978-3-540-44792-4_30) da antologia discutem a inferência de parâmetros a partir de amostras.

```pycon
>>> from collections import Counter
>>> from dstz import Element, Evidence, bel, pl, ds_rule
>>> hits = {'旧': {1}, '新': {1, 2, 3}}
>>> worlds = [Element({k for k in hits if u in hits[k]}) for u in range(1, 5)]
>>> counts = Counter(w for w in worlds if w.value)
>>> model = Evidence({w: n / sum(counts.values()) for w, n in counts.items()})
>>> new = Element({'新'})
>>> round(bel(new, model), 4), pl(new, model)
(0.6667, 1.0)

```

## 15.2 A mesma verosimilhança, outro mecanismo gerador {#coupling}

O Bel e o Pl acima resultam ambos da convenção «um número aleatório controla as duas máquinas ao mesmo tempo»; partilhar $U$ é apenas uma forma de acoplamento para comparar as duas verosimilhanças individuais sob o mesmo sorteio e, como hoje só funciona uma máquina, esta estrutura conjunta não tem significado observacional; alterá-la altera as massas. Se a máquina antiga passar a enviar para A apenas quando sair 4, depois de observar A cada valor corresponde a uma única máquina. Considere-se ainda o modelo em que cada máquina usa um número aleatório independente. Dos 16 pares equiprováveis, os pares em que só a máquina antiga envia para A são $1\times1=1$ (1 valor da antiga em A × 1 valor da nova fora de A), os pares em que só a máquina nova envia para A são $3\times3=9$ (3 valores da antiga fora de A × 3 valores da nova em A) e os pares em que ambas enviam para A são $1\times3=3$. Excluindo os 3 pares em que ambas enviam para B, as massas dos três conjuntos não vazios são, por ordem, $1/13$, $9/13$ e $3/13$. `generalized_bayes` usa este modelo de inclusão independente.

```pycon
>>> from dstz.evpiece import generalized_bayes
>>> old, both = Element({'旧'}), Element({'旧', '新'})
>>> exclusive = Evidence({old: 0.25, new: 0.75})
>>> independent = generalized_bayes({'旧': 0.25, '新': 0.75})
>>> for source in (model, exclusive, independent):
...     print([round(source.get(k, 0.0), 4) for k in (old, new, both)])
[0.0, 0.6667, 0.3333]
[0.25, 0.75, 0.0]
[0.0769, 0.6923, 0.2308]

```

Nos três modelos, a probabilidade de a máquina antiga e a máquina nova enviarem para A é sempre 0.25 e 0.75. Já a probabilidade de ambas as máquinas satisfazerem a observação varia com a distribuição conjunta das saídas latentes: $1/4$ com $U$ partilhado (eventos aninhados), 0 com eventos mutuamente exclusivos e $3/16$ com independência. O terceiro número de cada linha acima é a probabilidade de ambas satisfazerem a observação dividida pela probabilidade de pelo menos uma a satisfazer. [Teorema de Bayes generalizado](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 15.3 Acrescentar uma a priori e ver a segunda encomenda {#_2}

Acima não se usou deliberadamente a priori; o que se lê é apenas o intervalo permitido pela observação. Para a comparar com a posterior, é preciso acrescentar primeiro a priori. O registo de arranque dá como probabilidades a priori 0.8 para a máquina antiga e 0.2 para a nova. Os elementos focais da a priori são todos singulares; ao intersetar cada singular com os elementos focais da observação, só os elementos focais da observação que contêm essa máquina mantêm o singular, pelo que, antes da normalização, a massa de cada singular é igual à probabilidade a priori multiplicada pelo seu Pl. No modelo de $U$ partilhado de 15.1, o Pl da máquina antiga e da nova é $1/3$ e 1, respetivamente, exatamente a verosimilhança de cada uma dividida pela probabilidade comum de compatibilidade $3/4$. Na normalização, este fator comum cancela-se, e a probabilidade posterior da máquina nova é

$$
\frac{0.2\times0.75}{0.8\times0.25+0.2\times0.75}=\frac{3}{7}.
$$

Se a priori dividir igualmente as duas máquinas, substituindo a verosimilhança na fórmula pelo Pl (o fator comum cancela-se), a mesma expressão dá $0.5\times1/(0.5\times1+0.5\times1/3)=3/4$.

Se as duas encomendas forem tratadas pela mesma máquina e, dada a máquina, os dois sorteios forem independentes, o facto de a segunda ir também para A faz a razão de probabilidades posterior entre a nova e a antiga passar de $3:4$ para $9:4$. A probabilidade posterior da máquina nova sobe então para $9/13$.

```pycon
>>> prior = Evidence({old: 0.8, new: 0.2})
>>> once = ds_rule(prior, model)
>>> twice = ds_rule(once, model)
>>> round(once[new], 4), round(twice[new], 4)
(0.4286, 0.6923)

```

**Exercício.** Se a segunda encomenda tiver ido para B, que números da primeira tabela são compatíveis com a observação? 2 e 3 só permitem a máquina antiga e 4 permite as duas máquinas, pelo que a segunda evidência dá $2/3$ à máquina antiga e $1/3$ ao conjunto completo. Ambas as máquinas produzem primeiro A e depois B com probabilidade $3/16$, pelo que a posterior deve voltar à priori.

```pycon
>>> observed_b = Evidence({old: 2 / 3, both: 1 / 3})
>>> round(ds_rule(once, observed_b)[new], 4)
0.2

```

Se a questão passar a ser «para onde vai a próxima encomenda», as respostas candidatas passam a ser os locais. Compare [Previsão por contagem](possibility.md) e [A implementação de amostras para massas](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes) e verifique que tipo de objeto são as chaves da saída.

Fica ainda por responder o lado da observação: aqui assume-se que a leitura é o destino real, mas na prática a leitura passa por instrumentos; o ecrã pode ficar parado ou repetir apenas o valor anterior, e entre a leitura e o estado há mais uma camada — o ponto de entrada do capítulo seguinte.

## 15.4 Recursos relacionados {#resources}

[BFTA 2025, lição 5 · Inferência estatística e funções de crença](https://www.bfasociety.org/BFTA2025/index.html#programme) disponibiliza materiais públicos. Com o exemplo das duas máquinas deste capítulo, escreva o conjunto de parâmetros que ainda podem ocorrer depois de dada a observação.

## 15.5 Referências {#references}

1. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
2. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
3. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.
4. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.

[Próxima unidade — Modelos de indicação, lógica epistémica e auditoria](hints.md) · [Percurso de aprendizagem](index.md)
