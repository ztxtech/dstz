# 14 Descomposição canónica, conflito interno e retração de evidência

!!! abstract "Pontos-chave do capítulo"
    - **Problema**: Uma tabela combinada pode decompor-se num único conjunto de fatores simples, e em que termo fica a massa de conflito removida pela normalização.
    - **Orientação**: Depois de multiplicar as funções de comunalidade de dois fatores simples, como se recuperam os pesos de cada um a partir da tabela combinada? Quando só se sabe que pelo menos uma fonte é fiável, como se troca a direção disjuntiva através dos complementos? Depois de tomar logaritmos para transformar o produto em soma, como se separa cada peso termo a termo?
    - **Método**: Tomar o logaritmo da função de comunalidade e resolver termo a termo $w(S)$ por inversão de Möbius sobre superconjuntos; na direção disjuntiva trocam-se os subconjuntos pelos seus complementos.
    - **Fronteiras**: a conjunção exige $m(\Omega)>0$ e a disjunção exige que a massa do conjunto vazio da tabela original seja positiva; os pesos podem exceder 1; a retração exige ainda guardar a tabela conjuntiva não normalizada e a função de comunalidade.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Descomposição canónica e retração de evidência))
    14.1 Funções de suporte simples
      Subconjuntos com peso
      O fator dá w ao conjunto completo
    14.2-14.3 Dualidade e inversão
      Trocar o subconjunto pelo complemento
      Tomar logaritmos para separar termo a termo
    14.4 Vestígios da normalização
      Peso do conjunto vazio 1/0.7
    14.5-14.6 Pesos e retração
      Peso do subconjunto não vazio 4/3
      Dividir pela função de comunalidade e inverter
    Fronteiras
      Exigir massa de Ω maior que 0
      Guardar a tabela não normalizada
```

### Revisão das unidades anteriores

A unidade 1 soma as massas dos elementos focais totalmente contidos no acontecimento para obter o limite inferior Bel, e soma as massas dos elementos focais que intersectam o acontecimento para obter o limite superior Pl. A unidade 2 substitui a massa pela função de comunalidade $Q(S)=\sum_{T\supseteq S}m(T)$, que soma as massas dos elementos focais que contêm $S$, faz com que a conjunção não normalizada se multiplique termo a termo sobre $Q$ e dá os passos para inverter dos limites de volta às massas. A unidade 4 multiplica par a par os dois relatórios e agrega por interseção: o radar dá 0,6 à chuva e 0,4 ao conjunto completo, a estação terrestre dá 0,3 ao céu limpo e 0,7 ao conjunto completo; depois do emparelhamento, o conjunto vazio fica com 0,18, a chuva com 0,42, o céu limpo com 0,12 e o conjunto completo com 0,28; sob condições de compatibilidade, os termos não vazios dividem-se por $1-K=0.82$, e a massa da chuva passa a $0.5122$. A unidade 5 compara o destino da massa do conjunto vazio e, na secção 5.6, decompõe fontes repetidas em fatores de suporte simples, tomando o peso mais pequeno para o mesmo fator.

Estas unidades ou somam/invertem uma única peça de evidência, ou calculam a tabela combinada no sentido direto. Na tabela combinada, os produtos de pares diferentes de elementos focais já estão somados na mesma célula, e a normalização eliminou ainda do quadro a massa do conjunto vazio; a partir da tabela não se distingue a contribuição de cada relatório nem se vê de quantos relatórios resulta. Para resolver termo a termo cada fator e retirar um deles é preciso também uma coordenada em que a conjunção se faça termo a termo e a operação inversa esteja definida.

### Limitações do tratamento anterior

- **Coordenadas de massa**: A conjunção faz-se por pares, e as contribuições de fatores diferentes para a mesma célula somam-se, sem se poder separar cada parcela da soma.
- **Não se vê o número de fontes**: Um relatório que dá 0,6 a A e 0,4 ao conjunto completo gera a mesma tabela que dois relatórios com a mesma orientação que reservem $\sqrt{0.4}$ cada um ao conjunto completo; a partir da tabela não se vê de que relatórios resulta, logo não se pode decidir qual retirar.
- **Conflito sem rasto**: A unidade 4 divide a parte que não coincide pela constante de normalização e regista a massa do conjunto vazio como $K$, e a unidade 5 compara os quatro destinos da massa do conjunto vazio; no exemplo do radar e da estação terrestre, o conjunto vazio com 0,18, a chuva com 0,42, o céu limpo com 0,12 e o conjunto completo com 0,28 divididos por 0,82 dão chuva 0,5122, e a tabela normalizada já não tem massa no conjunto vazio, restando o conflito apenas no escalonamento das outras três células.
- **Só se calculou o sentido direto**: O produto das funções de comunalidade da unidade 2 e a agregação por interseção da unidade 4 calculam a tabela combinada a partir de relatórios conhecidos no sentido direto; deduzir da tabela combinada os fatores de cada relatório ainda não estava definido; retirar um relatório antigo exige dividir primeiro pelo fator correspondente e inverter depois (14.6), passo que antes não existia.

### As ideias desta unidade

- **Função de comunalidade**: $Q(S)=\sum_{T\supseteq S}m(T)$ representa a probabilidade de o elemento focal aleatório conter $S$; a interseção contém $S$ se e só se os dois elementos focais contêm $S$, e a conjunção independente faz a função de comunalidade multiplicar-se termo a termo.
- **Porque se toma o logaritmo**: Um fator simples que suporta $T$ contribui com 1 para $Q(S)$ quando $S\subseteq T$ e com $w(T)$ caso contrário; tomar logaritmos transforma o produto em soma, e a inversão de Möbius sobre superconjuntos separa os termos, cada um correspondendo a um único subconjunto (14.3).
- **Disjunção**: Tomar complementos troca a conjunção pela disjunção, o que exige que a massa do conjunto vazio da tabela disjuntiva original seja positiva; depois de tomar complementos, essa massa passa a ser a massa do conjunto completo da tabela conjuntiva (14.2).
- **Vestígios da normalização**: Dividir por 0,7 os $S$ não vazios apenas amplia $Q(S)$ na mesma proporção, e $Q(\Omega)/Q(S)$ mantém-se; só $Q(\varnothing)$, que é sempre 1, não muda, e a decomposição ganha assim um peso generalizado, que a secção 14.4 confere com $K=0.3$.

!!! important "Fórmula central"
    $$\log w(S)=-\sum_{T\supseteq S}(-1)^{|T|-|S|}\log Q(T),\qquad S\subsetneq\Omega$$

### Fronteiras e custos

- **O logaritmo tem de estar definido**: A conjunção exige $m(\Omega)>0$ e a disjunção exige que a massa do conjunto vazio da tabela original seja positiva; quando só se distribui massa pelos dois conjuntos unitários A e B tem-se $Q(\Omega)=0$, e o algoritmo de pesos finitos da secção 14.3 fica por aí.
- **Pesos maiores que 1**: A parte $1-w$ atribuída ao subconjunto fica negativa, e o fator deixa de corresponder a um relatório; o peso do conjunto vazio da secção 14.4 é $w(\varnothing)=1/0.7\approx1.4286$, e na secção 14.5, depois de acrescentar a estação C, tem-se $w(A)=4/3$; o fator generalizado serve apenas para escalar.
- **A retração exige arquivo**: É preciso guardar a tabela conjuntiva não normalizada e a função de comunalidade do relatório retirado; cada $Q_2(S)$ do relatório retirado tem de ser positivo, caso contrário a divisão termo a termo produz $0/0$ (14.6). Na secção 14.6, dois relatórios com a mesma orientação que reservem $\sqrt{0.4}$ cada um ao conjunto completo e um único relatório dão a mesma tabela, e localizar o registo antigo obriga ainda a consultar o número da fonte.
- **Valores pontuais**: Todo o conjunto de pesos é um valor pontual calculado a partir de uma tabela; não se diz quão exatos são quando os relatórios vêm de amostras, e a unidade 15 assume como dar limites quando os parâmetros são determinados pela amostra.

!!! warning "Erro frequente"
    Truncar $w(\varnothing)=1.4286$ ou escrevê-lo à parte como um relatório comum dá erro: o conjunto vazio fica com massa negativa; este peso é o responsável pelo escalonamento na reconstrução, e truncá-lo traz de volta o conflito original (14.4).

## 14.1 Duas funções de suporte simples juntas {#_1}

Na retração é preciso dividir por um único relatório, por isso veja-se primeiro que tabela dá a conjunção de dois relatórios desse tipo. O objeto está num de dois locais, A ou B, e o conjunto completo escreve-se $\Omega$. O primeiro classificador dá apoio de 0,6 a A e deixa o resto ao conjunto completo. O segundo dá apoio de 0,5 a B e também deixa o resto ao conjunto completo. Um relatório que só distribui massa por um subconjunto próprio não vazio e pelo conjunto completo chama-se **função de suporte simples**. Escreva-se $w$ para a massa que fica no conjunto completo; os dois fatores têm $w$ iguais a 0,4 e 0,5.

[![The two supports assign 0.30 to conflict, 0.30 to A, 0.20 to B and 0.20 to the full frame.](../../assets/factors.png){ .lesson-figure }](../../assets/factors.png)

```pycon
>>> import numpy as np
>>> from dstz import Element, Evidence, ds_rule, mass_vector
>>> from dstz.evpiece import conjunctive_rule, canonical_weights, from_canonical_weights
>>> empty, a, b, whole = [Element(set(s)) for s in ('', 'A', 'B', 'AB')]
>>> first = Evidence({a: 0.6, whole: 0.4})
>>> second = Evidence({b: 0.5, whole: 0.5})
>>> raw = conjunctive_rule(first, second)
>>> m = mass_vector(raw, 'AB')
>>> m.round(4).tolist()
[0.3, 0.3, 0.2, 0.2]

```

As quatro células são, pela ordem, o conjunto vazio, A, B e o conjunto completo. Suponha-se que os dois relatórios são independentes e tome-se par a par a interseção, multiplicando as massas correspondentes. A vem do primeiro relatório, que apoia A, e do segundo, que guarda o conjunto completo, com massa $0.6\times0.5=0.3$. Quando os dois relatórios apoiam respetivamente A e B, a interseção é vazia e a massa de conflito também é $0.6\times0.5=0.3$.

## 14.2 As duas direções de decomposição, conjunção e disjunção {#dual}

A decomposição conjuntiva assume que os dois relatórios se verificam; quando só se sabe que pelo menos um deles é fiável, a combinação passa a ser a regra disjuntiva e os fatores têm de ser recalculados na direção disjuntiva. A regra disjuntiva toma a união de cada par de elementos focais, e as duas direções trocam-se tomando complementos. Para verificar a dualidade entre disjunção e conjunção, tome primeiro os complementos dos elementos focais das duas funções de suporte simples do exemplo, e o conjunto completo passa a ser o conjunto vazio. Os novos fatores só distribuem massa por um subconjunto próprio e pelo conjunto vazio. Pela lei de De Morgan, conjungir e depois tomar complementos é o mesmo que tomar complementos e depois disjungir. É preciso conservar o termo do conjunto vazio para verificar isto.

```pycon
>>> from dstz.evpiece import disjunctive_rule
>>> dual_first = Evidence({b: 0.6, empty: 0.4})
>>> dual_second = Evidence({a: 0.5, empty: 0.5})
>>> union = disjunctive_rule(dual_first, dual_second)
>>> mass_vector(union, 'AB').round(4).tolist()
[0.2, 0.2, 0.3, 0.3]
>>> np.testing.assert_allclose(mass_vector(union, 'AB'), m[::-1], atol=1e-12)

```

No quadro binário, o complemento troca os índices 0 e 3, 1 e 2. Para encontrar os fatores desta tabela disjuntiva, pode primeiro trocar cada elemento focal pelo seu complemento, fazer a decomposição conjuntiva da secção seguinte e tomar depois os complementos dos conjuntos dos fatores. Aqui exige-se que a massa do conjunto vazio da tabela disjuntiva original seja positiva, pois ela torna-se exatamente a massa do conjunto completo da tabela conjuntiva. [Regra disjuntiva de Smets](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 14.3 Deduzir os fatores canónicos do resultado da conjunção {#_2}

A secção anterior só mostrou que as duas direções se podem trocar; ainda não há algoritmo para resolver os pesos a partir de uma tabela. Passe-se para as coordenadas da [função de comunalidade](transforms.md). O conjunto completo escreve-se $\Omega$. Aqui usa-se a soma sobre superconjuntos que inclui a massa do conjunto vazio, $Q(\varnothing)=1$. A função de comunalidade $Q(S)=\sum_{T\supseteq S}m(T)$ representa a probabilidade de o elemento focal aleatório conter $S$. A interseção contém $S$ se e só se os dois elementos focais contêm $S$, pelo que a conjunção independente faz a função de comunalidade multiplicar-se termo a termo. Neste exemplo $Q(A)=m(A)+m(AB)=0.5$, e de igual modo $Q(B)=0.4$.

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform(m).round(4).tolist()
[1.0, 0.5, 0.4, 0.2]
>>> weights = canonical_weights(raw, 'AB')
>>> [round(weights.get(key, 1.0), 4) for key in (empty, a, b)]
[1.0, 0.4, 0.5]
>>> restored = from_canonical_weights(weights, 'AB')
>>> np.testing.assert_allclose(mass_vector(restored, 'AB'), m, atol=1e-12)

```

Porque é que o fator de A usa $Q(A)$ como denominador? Nas duas coordenadas do conjunto completo e de A, o fator que suporta B contribui com 0,5 em ambas, pelo que ao dividir se elimina. O fator que suporta A contribui com 0,4 e 1 nas duas, logo $w(A)=Q(\Omega)/Q(A)=0.2/0.5$. Do mesmo modo $w(B)=0.2/0.4$. Um fator de peso 1 guarda toda a massa no conjunto completo e pode omitir-se da tabela devolvida.

Em geral, um fator simples que suporta $T$ contribui com 1 para $Q(S)$ quando $S\subseteq T$ e com $w(T)$ caso contrário. $Q(S)$ é, portanto, o produto dos pesos de todos os fatores cujo conjunto de suporte $T$ não contém $S$ (isto é, $S\not\subseteq T$). Tomar logaritmos transforma o produto em soma, e a inversão de Möbius sobre superconjuntos separa então os termos. Para cada subconjunto próprio $S$ (incluindo o conjunto vazio; tomando $S=\varnothing$ obtém-se $w(\varnothing)$) tem-se

$$
\log w(S)=-\sum_{T\supseteq S}(-1)^{|T|-|S|}\log Q(T).
$$

Fixado o quadro, $m(\Omega)>0$ garante que todos os logaritmos estão definidos. A base do logaritmo fixa-se arbitrariamente; mudá-la só altera as quantidades intermédias, sem alterar $w$; o código e o texto abaixo usam o logaritmo natural $\ln$. Os pesos ficam determinados de forma única por $Q(S)$ (ignorando os fatores neutros de peso 1); isto é, os fatores canónicos são únicos, mas o número de relatórios originais continua a não se poder determinar pela tabela (14.6). Se só se distribuir massa pelos dois conjuntos unitários A e B, tem-se $Q(\Omega)=0$ e este algoritmo de pesos finitos chega à fronteira. Confronte o `log` e o `inverse=True` em [Código-fonte de canonical_weights](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights). [Denœux, combinação de evidência não independente](https://doi.org/10.1016/j.artint.2007.05.008)

## 14.4 Depois da normalização, para onde foi o conflito interno {#internal}

A inversão da secção 14.3 usa a tabela conjuntiva da secção 14.1, que ainda tem o conjunto vazio com 0,3, mas o sistema guarda a versão normalizada: o termo do conjunto vazio é eliminado e as restantes três células divididas por 0,7. Depois de dividir assim, os pesos resolvidos mudam?

```pycon
>>> import math
>>> normalized = ds_rule(first, second)
>>> mass_vector(normalized, 'AB').round(4).tolist()
[0.0, 0.4286, 0.2857, 0.2857]
>>> factors = canonical_weights(normalized, 'AB')
>>> [round(factors[key], 4) for key in (empty, a, b)]
[1.4286, 0.4, 0.5]
>>> round(math.log(factors[empty]), 6), round(-math.log1p(-raw[empty]), 6)
(0.356675, 0.356675)

```

Para $S$ não vazio, $Q(S)$ é ampliado na mesma proporção $1/0.7$, pelo que $Q(\Omega)/Q(A)$ e $Q(\Omega)/Q(B)$ se mantêm. $Q(\varnothing)$ continua a ser 1, e a decomposição ganha então um fator generalizado $w(\varnothing)=1/0.7$. Se este fator fosse escrito à parte como um relatório comum, o conjunto vazio ficaria com massa negativa. Este peso maior do que 1 é o responsável pelo escalonamento na reconstrução, e truncá-lo traz de volta o conflito original.

Para a função de suporte separável (função de suporte composta por vários fatores de suporte simples) construída aqui pela conjunção de duas funções de suporte simples comuns, com a normalização da regra de Dempster, o logaritmo do peso do fator do conjunto vazio é $\ln w(\varnothing)=-\ln(1-K)$ (frequentemente chamado na literatura peso do conflito), com $K=0.3$ vindo dos dois fatores que a constroem. Se as duas cópias do resultado normalizado forem tratadas como relatórios independentes, só os dois emparelhamentos cruzados de A com B produzem conflito, e a massa do conjunto vazio é $2\times(3/7)\times(2/7)=12/49\approx0.244898$. Ao ler [o capítulo 15 da antologia, de Zhang](https://doi.org/10.1007/978-3-540-44792-4_15), note que condições são necessárias para generalizar esta definição a funções de suporte gerais.

```pycon
>>> from dstz.evpiece import conflict_mass
>>> round(conflict_mass(normalized, normalized), 6)
0.244898
>>> rebuilt = from_canonical_weights(factors, 'AB')
>>> np.testing.assert_allclose(mass_vector(rebuilt, 'AB'), mass_vector(normalized, 'AB'), atol=1e-12)

```

## 14.5 Sem massa no conjunto vazio, os pesos também podem exceder 1? {#1}

Na secção anterior o peso maior que 1 caiu no conjunto vazio e ainda se pode ler como o destino do conflito. Quando a tabela não tem massa no conjunto vazio, os pesos continuam a poder exceder 1? Acrescente-se a estação C, com a massa repartida em três partes iguais por AB, AC e ABC. Todos os elementos focais contêm A e intersectam-se entre si. Experimente explicá-la só com fatores comuns que suportam AB e AC. Se dois fatores suportarem respetivamente AB e AC, alguma massa cairá no conjunto unitário A, mas na tabela original o elemento focal unitário $\{A\}$ tem massa $m(\{A\})=0$ (embora os três elementos focais contenham A, $\operatorname{Pl}(\{A\})=1$ e $\operatorname{Bel}(\{A\})=0$).

```pycon
>>> crossing = Evidence({Element(set(s)): 1 / 3 for s in ('AB', 'AC', 'ABC')})
>>> parts = canonical_weights(crossing, 'ABC')
>>> [round(parts[Element(set(s))], 4) for s in ('AB', 'AC', 'A')]
[0.5, 0.5, 1.3333]
>>> original = from_canonical_weights(parts, 'ABC')
>>> np.testing.assert_allclose(mass_vector(original, 'ABC'), mass_vector(crossing, 'ABC'), atol=1e-12)

```

Substituindo na fórmula de inversão obtém-se $w(A)=Q(AB)Q(AC)/(Q(A)Q(ABC))=4/3$. Tomando os dois fatores comuns da secção 14.5, de peso $1/2$ cada, que suportam respetivamente AB e AC, a conjunção deixa $1/4$ em A; se se multiplicar pela função de comunalidade o fator generalizado que suporta A com peso $w(A)=4/3$, todos os $Q(S)$ com $S\not\subseteq A$ ficam multiplicados por $4/3$ (incluindo $Q(B)$, $Q(C)$, $Q(BC)$ e os $Q(AB)$, $Q(AC)$, $Q(ABC)$ que a inversão realmente usa). Depois da inversão, as massas de $AB$, $AC$ e $ABC$ passam de $1/4$ a $1/3$, a de $A$ desce de $1/4$ a 0, e $B$, $C$, $BC$ e o conjunto vazio continuam a valer 0. Neste exemplo, um peso maior que 1 aparece diretamente num subconjunto não vazio.

## 14.6 Retirar um relatório conhecido e experimentar uma cópia {#_3}

Retirar um relatório antigo equivale a dividir o resultado da combinação pelo seu fator, o que exige ainda ter em mãos a tabela conjuntiva não normalizada. Guardando a conjunção original, pode dividir-se termo a termo pela função de comunalidade do relatório conhecido e inverter depois. O segundo classificador tem massa 0,5 no conjunto completo, pelo que todos os divisores são positivos. Por exemplo, depois de retirar o segundo relatório, $Q_1(A)=0.5/0.5=1$ e $Q_1(AB)=0.2/0.5=0.4$, logo $m_1(A)=1-0.4=0.6$. Se o segundo relatório fosse alterado para atribuir toda a massa a B, então $Q_2(A)=Q_2(AB)=0$: o A do primeiro intersecta o B do segundo no vazio, e o AB do primeiro intersecta B em B; se o primeiro contivesse ainda massa que suporta B, ela cairia também na célula B, pelo que só pela tabela conjuntiva não se podem distinguir as parcelas originais de B e de AB. Neste exemplo extremo aparecem dois $0/0$, e o código, tomando 0, não devolve o primeiro relatório. O código abaixo usa ainda a tabela original `raw` e o segundo relatório `second` (massa 0,5 no conjunto completo) da secção 14.1, pelo que se pode retirar normalmente o segundo relatório e recuperar o primeiro.

```pycon
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> from dstz.evpiece import cautious_rule
>>> remaining = de_conjunctive_rule(raw, second)
>>> mass_vector(remaining, 'AB').round(4).tolist()
[0.0, 0.6, 0.0, 0.4]
>>> repeated = cautious_rule(raw, first)
>>> np.testing.assert_allclose(mass_vector(repeated, 'AB'), m, atol=1e-12)
>>> round(conjunctive_rule(raw, first)[empty], 4)
0.42

```

A conjunção cautelosa toma o menor peso para o mesmo fator, portanto o 0,4 existente continua 0,4 quando encontra outro 0,4. Se o primeiro relatório fosse contado duas vezes pela conjunção independente, de entre a massa que antes suportava B, $0.2\times0.6=0.12$ passariam para o conjunto vazio, e a massa de conflito subiria para $0.3+0.12=0.42$. **É possível identificar pela decomposição qual é o registo repetido?** Dois relatórios com a mesma orientação que reservem $\sqrt{0.4}$ cada um ao conjunto completo também deixam 0,4 depois da conjunção. Para localizar qual registo está desatualizado ainda é preciso consultar o número da fonte.

Ficam duas lacunas: não se reconhece quais foram os relatórios combinados, tendo de se consultar o número da fonte; e os pesos são um valor pontual calculado a partir de uma tabela, sem se dizer quão exatos são se os relatórios vierem de amostras. A forma de dar limites quando os parâmetros são determinados pela amostra fica para o capítulo seguinte.

## 14.7 Recursos relacionados {#resources}

[Aula 3 da BFTA 2025 · combinando funções de crença](https://www.bfasociety.org/BFTA2025/index.html#programme) disponibiliza apontamentos públicos. Compare a conjunção cautelosa e a conjunção independente usando duas cópias do mesmo relatório.

## 14.8 Referências (References) {#references}

1. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
2. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
3. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
4. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.

[Implementação matricial da retração](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule) · [Próxima unidade: inferir parâmetros a partir de amostras](inference.md) · [Percurso de aprendizagem](index.md)
