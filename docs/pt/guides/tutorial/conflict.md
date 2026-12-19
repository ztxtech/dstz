# 5　Conflito, fiabilidade e fontes duplicadas

!!! abstract "Pontos essenciais do capítulo"
    - **Problema**: o que significa a massa de 0,18 no conjunto vazio depois do emparelhamento e se pode chamar-se conflito; como ler a mesma tabela quando as fontes se repetem ou o quadro está incompleto.
    - **Orientação**: que destinos pode ter a massa do conjunto vazio e para onde cada um leva o conflito? O tamanho do conjunto vazio, a distância entre as duas distribuições de probabilidade de aposta (vetor BetP) e a distância de Jousselme, o que mede cada um? Pode decidir-se a existência de conflito com base em apenas um destes números? Quando o mesmo registo é reenviado duas vezes, por que não pode contar-se como fonte independente?
    - **Método**: comparar os quatro destinos da massa do conjunto vazio, medir com a distância BetP de Liu $\operatorname{difBetP}$ e com a distância de Jousselme, e deduplicar fontes repetidas com a conjunção cautelosa quando $m(\Omega)>0$.
    - **Limites**: a medição do conflito e o seu tratamento estão separados; a distribuição depende do agrupamento das fontes e o coeficiente de desconto é dado externamente; a regra de normalização de Dempster não está definida quando $K=1$, mas manter o conjunto vazio ou usar outra regra de tratamento continua a permitir o cálculo.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Conflito, fiabilidade e fontes duplicadas))
    5.1 Quatro destinos
      Manter o conjunto vazio ou passar ao conjunto completo
      Atribuir à união ou repartir proporcionalmente
    5.2 Ordem de combinação
      A combinação par a par altera a distribuição
      Várias fontes passadas de uma só vez
    5.3-5.5 Coexistência, quadro aberto e fase
      Quando os relatos coexistem, o conflito não é disputa
      O conjunto vazio indica um quadro incompleto
      A soma e o módulo de massas complexas são distintos
    5.6-5.7 Deduplicação e desconto
      A conjunção cautelosa usa o menor peso
      A entrada repetida não amplifica
      O desconto não substitui a deduplicação
```

### Revisão do material anterior

A unidade 4 multiplicou dois a dois os conjuntos candidatos de dois relatórios e agrupou os produtos pela interseção: o radar atribuiu 0,6 à chuva e 0,4 ao conjunto completo, e a estação terrestre atribuiu 0,3 a céu limpo e 0,7 ao conjunto completo. Dos quatro produtos dois a dois, o par cuja interseção era vazia deu $K=0.6\times0.3=0.18$; os outros três foram atribuídos pela interseção a chuva 0,42, céu limpo 0,12 e conjunto completo 0,28. Sob a condição de compatibilidade, os termos não vazios foram divididos por $1-K=0.82$, e a massa da chuva passou a $0.42/0.82\approx0.5122$. A unidade 4 também substituiu a interseção pela união com a regra disjuntiva, obtendo neste exemplo apenas o conjunto completo com massa 1.

A unidade 4 demonstrou apenas duas formas de tratar a massa do conjunto vazio: a conjunção não normalizada deixa-a no conjunto vazio, e a regra de Dempster exclui do numerador o termo do conjunto vazio e usa como denominador a massa total não vazia $1-K$. O que $0.18$ representa em si, se pode contar como conflito e que outras formas de a colocar existem ficaram sem resposta; além disso, a multiplicação dois a dois exige extrações independentes, e o efeito de fontes repetidas e da fiabilidade também não tinha lugar. Este capítulo compara primeiro os quatro destinos da massa do conjunto vazio e trata depois estas questões de origem.

### Limitações anteriores

- **Significado e destino do conflito por definir**: a unidade 4 mostrou apenas duas práticas, normalizar para eliminar e não normalizar para manter no conjunto vazio; não havia fundamento para saber o que representa a massa de 0,18 no conjunto vazio depois do emparelhamento, se pode chamar-se conflito, nem quando passar ao conjunto completo, atribuir à união ou repartir proporcionalmente.
- **Independência e fontes duplicadas**: a multiplicação dois a dois só é válida quando as fontes são independentes; dois dispositivos que leem o mesmo registo contam duas vezes o mesmo apoio. Quando a e b têm 0,5 cada, a distância de Jousselme (e também $\operatorname{difBetP}$, adiante) é zero, enquanto o conflito dois a dois é $2\times0.5\times0.5=0.5$.
- **A normalização amplifica afirmações**: A atribui 0,99 a a e 0,01 a c, B atribui 0,99 a b e 0,01 a c; a massa compatível é $1-K=0.0001$, e após normalização $m(\{c\})=1$; quando $K=1$, o denominador é zero e a regra não está definida (4.2, 4.3).

[![The two off-diagonal outcomes each contribute 0.25 to the conflict.](../../assets/pairing.png){ .lesson-figure }](../../assets/pairing.png)

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conflict_mass, jousselme_distance
>>> a, b, ab = Element({"a"}), Element({"b"}), Element({"a", "b"})
>>> same = Evidence({a: 0.5, b: 0.5})
>>> conflict_mass(same, same), jousselme_distance(same, same)
(0.5, 0.0)

```

`conflict_mass` mede a massa com interseção vazia na conjunção não normalizada (soma dos produtos dois a dois das duas tabelas); se a independência se verifica tem de ser avaliado à parte. A distância de Jousselme compara primeiro os dois vetores de massa e usa depois a razão entre interseção e união para atribuir semelhança aos elementos focais sobrepostos. Weiru Liu estuda os dois quantitativos em conjunto: a massa do conjunto vazio e a distância entre as duas distribuições de probabilidade de aposta (BetP, definida na unidade 6)

$$
\operatorname{difBetP}(m_1,m_2)=\max_{A\subseteq\Omega}\left|\operatorname{BetP}_1(A)-\operatorname{BetP}_2(A)\right|,
$$

onde $\operatorname{BetP}_i(A)=\sum_{x\in A}\operatorname{BetP}_i(\{x\})$; só se declara conflito quando ambos ultrapassam um limiar dado. Neste exemplo as duas distribuições BetP são iguais, $\operatorname{difBetP}=0$, e a distância de Jousselme calculada à parte também é zero. Como contraste, em 4.1 o radar e a estação terrestre têm BetP de chuva 0,8/céu limpo 0,2 e de chuva 0,35/céu limpo 0,65, respetivamente, $\operatorname{difBetP}=0.45$, enquanto $K=0.18$; os dois números observam aspetos diferentes. [Liu 2006](https://doi.org/10.1016/j.artint.2006.05.002) · [Jousselme, Grenier e Bossé 2001](https://doi.org/10.1016/S1566-2535%2801%2900026-4)

### Ideias-chave desta unidade

- **A massa do conjunto vazio pode ser colocada**: 5.1 compara quatro destinos com duas evidências que apoiam pontos singulares mutuamente exclusivos e cuja interseção é vazia: a conjunção não normalizada mantém-na no conjunto vazio, Yager atribui-a ao conjunto completo, Dubois–Prade atribui-a à união e PCR5 reparte-a proporcionalmente.
- **O Pl de c só é 1 com Yager**: nas outras três regras é 0; a medição do conflito e o seu tratamento estão separados, e o tratamento altera a conclusão por si só.
- **A independência trata-se à parte**: o reenvio e a cópia destroem a independência; a conjunção cautelosa de Denœux decompõe primeiro as duas fontes no mesmo conjunto de funções de suporte simples, toma o menor peso para cada fator comum e a entrada repetida não amplifica (5.6).
- **Três camadas distintas**: medição, deduplicação e desconto têm cada uma o seu lugar e não podem ser assumidas por um único coeficiente.

!!! important "Conclusão essencial"
    As três definições são distintas: para o mesmo par de relatórios $K=0.5$, enquanto a distância entre as duas distribuições BetP e a distância de Jousselme são ambas 0.

### Limites e custos

- **Mesmo quadro**: a massa do conjunto vazio e $\operatorname{difBetP}$ têm de ser calculadas no mesmo quadro; com fontes repetidas a massa do conjunto vazio é amplificada, as duas distribuições de probabilidade de aposta são iguais e $\operatorname{difBetP}=0$, pelo que $K=0.5$ é apenas a saída do emparelhamento e, segundo Liu 2006, não constitui conflito.
- **Todas as fontes dadas de uma vez**: PCR6 e PCR5 aplicado par a par não dão o mesmo resultado; com três fontes, o seu agrupamento altera para que lado o conflito regressa (5.2).
- **Condições da conjunção cautelosa**: a decomposição exige o mesmo quadro e massa estritamente positiva no conjunto completo; os pesos canónicos podem ser maiores que 1, e a interpretação direta como probabilidade só se aplica a funções de suporte simples ordinárias (5.6).
- **Desconto e conjunto vazio**: o coeficiente de desconto não é deduzido dos dados; o conjunto vazio também pode significar que o quadro omite possibilidades (secção 5.4). Que total usar na normalização é tratado na secção 6.1, que calcula BetP pelo total não vazio e conserva a tabela original para consultar conflitos.
- **Fronteira entregue**: esta unidade entrega limites, destinos e critérios; a ordenação de ações fica para a unidade 6.

!!! warning "Erros frequentes"
    Quando o mesmo registo é reenviado duas vezes, o $K=0.5$ do conflito dois a dois para a e b com 0,5 cada reflete apenas a exclusão mútua entre a e b e a contagem duplicada, e não pode ser tomado como conflito entre duas fontes independentes; neste exemplo $m(\Omega)=0$, e esta implementação não pode decompor diretamente de forma canónica, pelo que esta evidência só pode ser conservada uma vez ou tratada com outra regra específica. Se se usar desconto para tornar $m(\Omega)>0$, é preciso declarar que a evidência foi alterada e indicar os parâmetros, e não apresentá-lo como uma comparação neutra.

## 5.1　Um conflito, quatro destinos {#_1}

Para colocar a massa de conflito num conjunto, comecemos pelo exemplo mais extremo. Suponha-se um quadro com três átomos mutuamente exclusivos, a, b e c. Duas evidências afirmam, respetivamente, a e b. A interseção dos dois elementos focais é vazia e a massa de conflito é 1. Compare-se as quatro regras seguintes e veja-se qual delas mantém c como possibilidade.

```pycon
>>> from dstz.evpiece import conjunctive_rule, yager_rule, dubois_prade_rule, pcr5_rule
>>> x, y = Evidence({a: 1.0}), Evidence({b: 1.0})
>>> frame = {"a", "b", "c"}
>>> conjunctive_rule(x, y)[Element(set())]
1.0
>>> yager_rule(x, y, frame=frame)[Element(frame)]
1.0
>>> dubois_prade_rule(x, y)[ab]
1.0
>>> split = pcr5_rule(x, y)
>>> split[a], split[b]
(0.5, 0.5)

```

| Regra | Interpretação deste par em conflito | Quando o conflito é parcial |
| --- | --- | --- |
| Conjunção não normalizada | Regista explicitamente que os dois não podem valer simultaneamente | O conjunto vazio acumula todos os produtos de conflito |
| Yager | Retira a decisão e deixa tudo indeterminado no conjunto completo | Entrega ao conjunto completo explícito o conflito total |
| Regra mista de Dubois–Prade | Conserva pelo menos os candidatos mencionados por ambos os lados do conflito | Cada par em conflito vai para a sua própria união; os pares compatíveis continuam a ser intersetados |
| PCR5 | As massas disputadas por ambos regressam a ambos os lados | Se as duas massas são $x,y>0$, do produto $xy$ regressa $x^2y/(x+y)$ ao primeiro termo |

Destes quatro resultados, só a regra de Yager atribui o conflito ao conjunto completo, que contém c; portanto, o Pl de c é 1. A regra de Dubois–Prade atribui este par em conflito a {a,b}, pelo que o Pl de c é 0.

A regra disjuntiva toma a união de **todos** os pares. Substituindo um lado por {a,b} e mantendo o outro em {a}, distingue-se a disjunção da regra mista de Dubois–Prade. O PCR6 para várias fontes exige que todas as fontes sejam passadas de uma só vez, pois repartir uma parte do conflito a meio pode alterar o resultado. [Yager 1987](https://doi.org/10.1016/0020-0255%2887%2990007-7) · [Dubois e Prade 1988](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) · [PCR5](https://arxiv.org/abs/cs/0408064) · [PCR6](https://arxiv.org/abs/0806.1797)

## 5.2　Porque é que combinar de uma vez e combinar par a par dá resultados diferentes {#redistribution}

Quando o conflito é repartido pelos dois lados, quanto cabe a cada um depende de quantas fontes participam no conflito, e a ordem de combinação altera esse número. Três fontes independentes atribuem toda a massa a a, a e b, respetivamente. O PCR6 reparte o produto de conflito na proporção da massa com que cada fonte participa no conflito. As três massas são 1, cada fonte recebe $1/3$, e duas delas correspondem a a, totalizando $2/3$. Se se combinar primeiro os dois relatórios que apoiam a, o resultado intermédio conserva apenas a massa 1 em a e não traduz o número original de fontes; ao combinar depois com b, cada lado recebe $1/2$. Para duas fontes, PCR6 e PCR5 são equivalentes, pelo que abaixo se demonstra a combinação par a par com dois PCR5.

```pycon
>>> from dstz.evpiece import pcr6_rule, mean_rule, disjunctive_rule, florea_rule
>>> round(pcr6_rule(x, x, y)[a], 4), pcr5_rule(pcr5_rule(x, x), y)[a]
(0.6667, 0.5)
>>> uncertain = Evidence({ab: 1.0})
>>> for rule in (conjunctive_rule, disjunctive_rule, mean_rule, florea_rule):
...     result = rule(x, uncertain)
...     print([result.get(k, 0.0) for k in (a, ab)])
[1.0, 0.0]
[0.0, 1.0]
[0.5, 0.5]
[1.0, 0.0]

```

As últimas quatro linhas usam a e ab, que são compatíveis. A interseção deixa a, a união conserva ab, e a média equivale a escolher um dos relatórios com igual probabilidade. Os pesos simétricos de Florea dão a interseção quando não há conflito e aumentam o peso da união à medida que o conflito sobe; a regra pondera a interseção e a união por $m(C)=[(1-K)m_\cap(C)+K m_\vee(C)]/(1-K+K^2)$. Se o segundo relatório for alterado para apoiar b em metade e reservar metade para ab, o conflito é 0,5 e a massa de a é $(1-0.5)\times0.5/(1-0.5+0.5^2)=1/3$. [Florea et al.](https://doi.org/10.1016/j.inffus.2008.08.007) · [Convenções sobre pesos](../coverage.md)

```pycon
>>> partial = Evidence({b: 0.5, ab: 0.5})
>>> round(florea_rule(x, partial)[a], 4)
0.3333
>>> round(jousselme_distance(x, uncertain), 4), jousselme_distance(x, y)
(0.7071, 1.0)

```

A última linha compara dois relatórios com um único elemento focal cada. Nesse caso, o quadrado da distância é 1 menos a razão entre interseção e união. A razão entre interseção e união de a com ab é metade, e a de a com b é zero. Dois conjuntos distintos que partilham algum membro manifestam-se na distância.

## 5.3　Quando as duas descrições podem coexistir {#overlap}

Os quatro destinos acima assumem que a e b são mutuamente exclusivos. Se as duas descrições podem coexistir, a premissa de interseção vazia deixa de valer e a massa de conflito também não aponta para uma disputa real. Substitua-se a e b por "frágil" e "requer refrigeração". Dois sensores confirmam, cada um, uma das descrições. Nesse caso, a afirmação de interseção vazia ainda se mantém?

O DSmT de Dezert e Smarandache parte das proposições e permite conservar expressões formadas por interseções e uniões. O modelo livre conserva a interseção das duas proposições, e o modelo misto pode excluir certas situações segundo restrições do domínio. Ao ler o texto original, comece por identificar quais interseções o modelo declara vazias e só depois veja a regra de combinação. [Introdução ao DSmT](https://arxiv.org/abs/0903.0279) O exemplo seguinte refina primeiro as proposições em estados de embalagem mutuamente exclusivos e calcula depois no quadro refinado com interseção de conjuntos comum e a regra de Dempster; as fórmulas de combinação dos modelos livre e misto do DSmT não são desenvolvidas nesta página.

Neste pequeno exemplo pode-se entender o problema através de quatro estados de embalagem mutuamente exclusivos: três têm apoio, e o quarto, "nenhuma das duas", é excluído pelas duas sondas em simultâneo e tem massa zero. Cada átomo é uma descrição completa, e cada sonda conserva dois deles. Assim se pode fazer a comparação com operações de conjuntos comuns.

```pycon
>>> fragile = Element({"只易碎", "两者兼有"})
>>> chilled = Element({"只需冷藏", "两者兼有"})
>>> sensor_one = Evidence({fragile: 1.0})
>>> sensor_two = Evidence({chilled: 1.0})
>>> conflict_mass(sensor_one, sensor_two)
0.0
>>> ds_rule(sensor_one, sensor_two)[Element({"两者兼有"})]
1.0

```

O quarto estado, "nenhuma das duas", não aparece no quadro do código, o que equivale a massa zero. Se uma regra de negócio proibir de facto "ambas as condições", elimine-se essa descrição e o conflito volta a 1. Neste exemplo, o que altera o resultado são os estados que se permite que ocorram. O PCR5 anterior, em contrapartida, distribui um conflito já produzido dentro de um quadro dado.

## 5.4　O que significa o conjunto vazio quando o candidato pode estar omisso {#open-world}

A massa no conjunto vazio tem outra origem possível: não indica impossibilidade, mas sim que o quadro não enumerou tudo. Dois triadores escolhem estações entre a e b, mas existe na realidade uma estação ainda não registada. Considere-se duas tabelas com total 1. A primeira tem uma única fonte, que reservou 0,2 para possibilidades fora do quadro. A segunda vem de duas fontes de mundo fechado: uma só apoia a, e a outra atribui 0,2 a b e reserva o resto. Pode a conjunção distinguir estas duas origens?

```pycon
>>> empty = Element(set())
>>> outside = Evidence({empty: 0.2, a: 0.8})
>>> disagreement = conjunctive_rule(x, Evidence({b: 0.2, ab: 0.8}))
>>> outside == disagreement
True

```

Na interpretação de mundo aberto da [teoria generalizada da evidência](https://doi.org/10.1007/s10489-015-0661-2), o termo do conjunto vazio da primeira tabela exprime que o quadro é incompleto. O 0,2 da segunda tabela pode ser atribuído a um relatório mutuamente exclusivo. As duas tabelas têm os mesmos termos de massa positiva, mas o seu tratamento depende do processo de recolha. Se uma estação adicional c estiver confirmada, pode-se expandir explicitamente o quadro, atribuir-lhe esse termo e consultar o limite superior de "estar em a ou b". Este exemplo compara apenas representação e semântica. `conflict_mass` e a distância de Jousselme exigem entradas de mundo fechado; para calcular estes dois quantitativos numa tabela de mundo aberto é preciso expandir primeiro o quadro ou tratar à parte o termo do conjunto vazio. [Unidade 6](decisions.md) normaliza pelo total não vazio para calcular BetP na tabela que conserva o termo do conjunto vazio, e apresenta à parte o valor 0,56 com denominador 1 como contraste.

```pycon
>>> from dstz import pl
>>> expanded = Evidence({Element({'c'}): 0.2, a: 0.8})
>>> pl(ab, expanded), pl(Element({'c'}), expanded)
(0.8, 0.2)

```

### 5.4.1　Como os números D conservam a parte ainda não atribuída {#d-numbers}

Dois grupos de avaliadores dão 60 e 90 pontos na mesma escala percentual. O grupo A atribui às duas notas apoios de 0,4 e 0,4, com 0,2 por atribuir. O grupo B atribui 0,5 a cada uma das duas notas. Calculando a média ponderada apenas com os apoios já dados, os dois grupos dão 75 pontos. É possível ver a partir desta média qual dos grupos conservou opinião?

A [definição 9 do artigo original sobre números D](https://arxiv.org/abs/1405.3175v1) permite total inferior a 1, e as descrições candidatas também podem sobrepor-se. Aqui toma-se o caso numérico de ponto único da equação (16), com o termo do conjunto vazio igual a zero. A representação integral da equação (17) é $I(D)=\sum_i b_i v_i$, onde $b_i$ é a pontuação e $v_i$ é o apoio dessa pontuação.

```pycon
>>> for votes in ([(60, 0.4), (90, 0.4)], [(60, 0.5), (90, 0.5)]):
...     total = sum(weight for score, weight in votes)
...     value = sum(score * weight for score, weight in votes)
...     print(round(1 - total, 1), value, value / total)
0.2 60.0 75.0
0.0 75.0 75.0

```

As três colunas são, pela ordem, a parte não atribuída, o valor da integral e a média calculada sobre a parte atribuída. O valor da integral do grupo A é 15 pontos inferior aos 75 pontos do grupo B; esta é apenas uma relação aritmética com o grupo B e é também exatamente $0.2\times75$; a parte não atribuída não recebeu pontuação própria. Só conservando as duas primeiras colunas se distingue "todos deram 60 pontos" de "foi atribuído apenas oitenta por cento do apoio, com média 75 pontos na parte atribuída".

## 5.5　Quando a própria massa tem fase {#complex}

As secções anteriores assumem que a massa é real e pode ser somada termo a termo. A [atribuição de crença complexa](https://doi.org/10.1007/s10489-019-01617-y) escreve a massa como número complexo com amplitude e fase. Construa-se um exemplo binário com complexos de Python, com massa nula no conjunto vazio e partes imaginárias dos dois pontos singulares que se cancelam. Compare-se "somar primeiro e tomar o módulo" com "tomar primeiro o módulo e somar".

```pycon
>>> masses = [0.5 + 0.5j, 0.5 - 0.5j]
>>> sum(masses), abs(sum(masses)), round(sum(map(abs, masses)), 4)
((1+0j), 1.0, 1.4142)

```

Os módulos das duas massas complexas são ambos menores que 1, mas a soma dos seus módulos é $1.4142>1$, pelo que não se podem somar diretamente os módulos como probabilidades. Substituindo por dois reais 0,5, a diferença de fase desaparece e as duas ordens coincidem. Aqui usa-se Python para calcular as restrições das massas complexas. O `Evidence` do DSTZ armazena massas reais. Os complexos que aparecem na [transformada de Fourier](spectral.md#fourier) resultam de multiplicar massas reais por fatores de frequência.

## 5.6　Quanto aumenta a confiança com um reenvio {#_2}

As fontes repetidas revelam aqui as suas consequências: a conjunção exige que os dois relatórios sejam independentes, e o reenvio e a cópia quebram exatamente esta condição. Um novo relatório atribui 0,6 a a e reserva o resto para o conjunto completo. Se duas fontes independentes relatarem isto, só quando ambas ficarem no conjunto completo é que a não pode ser confirmada; portanto, a massa que apoia explicitamente a é $1-0.4^2=0.84$. Se for apenas a mesma mensagem reenviada duas vezes, o registo das fontes já chega para deduplicar.

Quando as fontes podem sobrepor-se parcialmente, a conjunção cautelosa de Denœux decompõe primeiro ambos os lados no mesmo conjunto de funções de suporte simples. Para este exemplo basta um fator. Esse fator dá massa $w=0.4$ ao conjunto completo e $1-w=0.6$ a $\{a\}$. A conjunção independente multiplica os dois pesos, enquanto a conjunção cautelosa toma o menor peso para o mesmo fator. Ao repetir a mesma entrada de peso, o mínimo continua a ser ele próprio.

```pycon
>>> from dstz.evpiece import cautious_rule, canonical_weights, shafer_discounting
>>> report = Evidence({a: 0.6, ab: 0.4})
>>> round(canonical_weights(report)[a], 2)
0.4
>>> [round(m[a], 2) for m in (ds_rule(report, report), cautious_rule(report, report))]
[0.84, 0.6]
>>> discounted = shafer_discounting(report, 0.8)
>>> round(discounted[a], 2), round(discounted[ab], 2)
(0.48, 0.52)

```

A última linha demonstra o desconto de fiabilidade. Suponha-se que a probabilidade de a fonte ser fiável é 0,8 e que, quando não é fiável, só apoia o conjunto completo. Após desconto, a massa de a é $0.8\times0.6=0.48$ e a massa do conjunto completo é $0.8\times0.4+0.2=0.52$. O desconto descreve a fiabilidade de uma fonte individual. A conjunção cautelosa trata a sobreposição de informação entre várias fontes. Em geral, os pesos canónicos podem ser maiores que 1, e a interpretação direta como probabilidade só se aplica a funções de suporte simples ordinárias. A decomposição atual do DSTZ exige o mesmo quadro e massa estritamente positiva no conjunto completo. [Combinação de fontes não independentes de Denœux](https://doi.org/10.1016/j.artint.2007.05.008)

Para recuperar vários suportes simples a partir de um resultado de conjunção, continue com a [decomposição canónica, conflito interno e retirada de evidência](decomposition.md).

## 5.7　Variante: substituir a deduplicação por desconto de fiabilidade numa cópia {#_3}

Pode substituir-se a deduplicação por conjunção do original com uma cópia de fiabilidade 0,8 tratada como fonte independente?

**Resposta.** O desconto trata da fiabilidade, a deduplicação trata da repetição, e as duas coisas não são intercambiáveis. Se o original e uma cópia de fiabilidade 0,8 forem combinados como fontes independentes, a massa de a é $1-0.4\times0.52=0.792$, ainda superior à 0,6 do original. Consulte [como aplicar desconto](../functions/evpiece/single.md#usage-dstz.evpiece.single.shafer_discounting) e o [código da conjunção cautelosa](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule), para localizar respetivamente a multiplicação pela fiabilidade e a escolha do menor peso. Volte ao radar 0,6 e à estação terrestre 0,3 de 4.1: o conflito 0,18 reparte-se na proporção das massas dos dois lados, a chuva recebe $0.18\times0.6/0.9=0.12$ e o céu limpo recebe 0,06; somando os termos compatíveis obtêm-se 0,54 e 0,18, respetivamente, e o conjunto completo continua em 0,28. [Código do PCR5](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

Nenhum destes resultados serve ainda para ordenar ações: com a regra de Yager o Pl de c é 1, o PCR5 reparte massa e não faz escolhas, e o coeficiente de desconto tem de ser dado externamente. A unidade 6 parte destes limites para os converter em números comparáveis.

## 5.8　Recursos relacionados {#resources}

A [lição 2 da BFTA 2025 · Medição da inconsistência](https://www.bfasociety.org/BFTA2025/index.html#programme) disponibiliza notas públicas. Com os dois relatórios completamente idênticos deste capítulo, verifique item a item que indicadores são nulos e quais não são, e explique as diferenças.

## 5.9　Referências (References) {#references}

1. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
2. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
3. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
4. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
5. Florentin Smarandache, Jean Dezert (2004). [Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064). *arXiv*, cs/0408064.
6. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
7. Mihai Cristian Florea et al. (2009). [Robust combination rules for evidence theory](https://doi.org/10.1016/j.inffus.2008.08.007). *Information Fusion*, 10(2), 183–197.
8. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
9. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
10. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
11. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
12. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
13. Deng, Y. (2014). [D numbers theory: a generalization of Dempster-Shafer evidence theory](https://arxiv.org/abs/1405.3175v1). *arXiv*, 1405.3175v1.

[Unidade seguinte　Da crença à ação](decisions.md) · [Percurso de aprendizagem](index.md)
