# 16　Modelos de pistas, lógica epistémica e auditoria

!!! abstract "Pontos essenciais do capítulo"
    - **Problema**: a correspondência entre a leitura e o conjunto de respostas depende do estado do equipamento; como registar essa correspondência condicionada como massa.
    - **Orientação**: a que conjunto de respostas corresponde a leitura sob cada hipótese sobre o estado do equipamento? Saber que está na zona norte permite concluir que se conhece a estação concreta? Quando dois comprovativos da mesma origem são tratados como duas evidências independentes, o risco de auditoria é sobrestimado ou subestimado?
    - **Método**: registar triplos (hipótese, probabilidade, conjunto de respostas compatível) e somar as probabilidades pelo mesmo conjunto de respostas; escrever a lógica epistémica como $\operatorname{Bel}(E)=P(K(E))$.
    - **Limites**: tanto as probabilidades dos estados como a relação de compatibilidade têm de ser registadas à parte; a deduplicação de fontes faz-se pelo nome, e alterar o nome de uma fonte da mesma origem não é detetado.

**Estrutura do capítulo**

```mermaid
mindmap
  root((Modelos de pistas e auditoria))
    16.1 Modelos de pistas
      Hipóteses com relação de compatibilidade
      Soma por conjunto de respostas
    16.2 Lógica epistémica
      Saber A ou B
      Saber qual é
    16.3 Risco de auditoria
      Multiplicar comprovativos independentes
      Cópia conta só uma vez
    Limites e custos
      O registo é uma hipótese adicional
      Só se deduplica pelo mesmo nome
```

### Revisão do material anterior

A unidade 1 aplica a cada registo a correspondência multivalor $\Gamma$ que o aponta para um conjunto candidato e soma as probabilidades dos registos que caem no mesmo conjunto, obtendo a massa $m(B)=P\{s:\Gamma(s)=B\}$; somando as massas totalmente contidas no evento obtém-se o limite inferior, e somando as massas que intersectam o evento obtém-se o limite superior, lendo-se assim o registo de chuva como 0,42 e 0,82. A unidade 4 multiplica dois a dois os dois relatórios e agrupa por interseção, dividindo os termos não vazios por $1-K$. A unidade 15 escreve as observações das duas máquinas como os quatro valores equiprováveis de um mesmo número aleatório latente $U\in\{1,2,3,4\}$; após observar A conserva apenas os valores compatíveis 1, 2 e 3 e normaliza com igual probabilidade, lendo $\operatorname{Bel}(\{novo\})=2/3$ e $\operatorname{Pl}(\{novo\})=1$.

Todos estes cálculos tomam a leitura diretamente como rótulo: a massa regista-se no conjunto que se leu, e a correspondência entre a leitura e o conjunto de respostas é dada previamente. A unidade 15 assume que a leitura identifica diretamente o destino verdadeiro; quando a leitura passa por um equipamento, a mesma leitura pode corresponder a conjuntos de respostas diferentes conforme o equipamento esteja normal ou parado, e a probabilidade da parcela parada não tem lugar na tabela. Os Bel e Pl anteriores apenas somam massas e não perguntam de quantos comprovativos vem a massa; este capítulo registra primeiro os estados do equipamento e a relação de compatibilidade num modelo de pistas e trata depois a duplicação de fontes na auditoria.

### Limitações anteriores

- **Leitura tomada como evidência**: nas unidades 1 a 15, a massa regista-se no conjunto para o qual o rótulo aponta (a correspondência multivalor da unidade 1 e a interseção dois a dois da unidade 4), e a correspondência entre leitura e estado é considerada conhecida.
- **O 0.2 não tem para onde ir**: ao ler "zona norte", as probabilidades de estado normal e parado são 0,8 e 0,2; registar a leitura diretamente como massa 1 em $\{A,B\}$ sobe $\operatorname{Bel}(\text{zona norte})$ de 0,8 para 1, sem lugar separado para os 0,2 da parcela parada.
- **Dois tipos de conhecimento confundidos**: quando 0,8 se regista em $\{A,B\}$, $\operatorname{Bel}(\{A,B\})=0.8$ e $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$; se os 0,8 forem subdivididos em 0,4 para A e 0,4 para B, então $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0.4$ e $\operatorname{Bel}(\{A,B\})$ continua em 0,8. Olhando apenas para $\operatorname{Bel}(\{A,B\})$ não se distinguem estes dois registos; é preciso usar $K(E)$ para distinguir "poder determinar que está em $\{A,B\}$" de "poder determinar qual é".
- **A origem não é questionada**: $\operatorname{Bel}$ e $\operatorname{Pl}$ apenas somam massas; se dois comprovativos tiverem a mesma origem, multiplicar os mesmos 0,2 duas vezes baixa o risco de 0,2 para 0,04 sem fundamento.

### Ideias-chave desta unidade

- **Registo**: o modelo de pistas (16.1) escreve uma evidência como um conjunto de hipóteses com probabilidade, cada uma com uma relação de compatibilidade $\Gamma$ que a aplica nos conjuntos de respostas permitidos.
- **A massa obtém-se por soma**: a massa deixa de ser a quantidade original registada e passa a ser a soma das probabilidades das hipóteses que correspondem ao mesmo conjunto de respostas; o estado normal 0,8 corresponde a $\{A,B\}$ e o estado parado 0,2 corresponde a $\{A,B,C\}$. A leitura decide primeiro que estados se registam; concluído o registo, a massa agrega-se pelo conjunto de respostas compatível, e deixa de se tomar diretamente como elemento focal o conjunto que corresponde à leitura.
- **Leitura**: $K(E)=\{s:\Gamma(s)\subseteq E\}$ é o conjunto de hipóteses que permitem determinar $E$, pelo que $\operatorname{Bel}(E)=P(K(E))$; $\Gamma(\text{normal})=\{A,B\}$ está contido na zona norte, dando $\operatorname{Bel}(\text{zona norte})=0.8$, e não está contido em $\{A\}$ nem em $\{B\}$, dando $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$.
- **Registo subdividido**: em 16.2 atribuem-se todos os 0,8 da zona norte a A, e `bel(a)` sobe de 0 para 0,8; este acréscimo vem inteiramente da hipótese adicional feita no registo.
- **Auditoria**: olhe-se apenas à origem da massa, sem passar por $\Gamma$; dois comprovativos independentes reservam cada um 0,2 para o conjunto completo, e a parte ainda compatível depois da interseção é $0.2\times0.2=0.04$; a cópia sobrepõe-se na origem e conta só uma vez, deixando o indicador em 0,2 (16.3).

!!! important "Fórmula central"
    $$\operatorname{Bel}(E)=P(K(E)),\qquad K(E)=\{s:\Gamma(s)\subseteq E\}$$

### Limites e custos

- **Custo do registo**: para calcular 0,8 é preciso saber que proporção ocupa cada estado e indicar que respostas cada estado permite; as probabilidades dos estados por si sós não bastam (16.1).
- **Cada registo é uma hipótese**: se, em vez disso, os 0,8 da zona norte forem forçados a subdividir-se por estações individuais, $\operatorname{Bel}(\text{zona norte})$ é 0,8 nos dois registos, mas $\operatorname{Bel}(A)$ passa de 0 a 0,8 (16.2).
- **Origem**: a deduplicação de 16.3 é feita pelo nome da fonte, e nomes iguais são tratados como a mesma fonte; comprovativos com nomes diferentes mas da mesma origem, como uma folha de inventário copiada de um recibo, continuam a exigir rastreio manual.
- **Escala**: quando se acrescentam dispositivos um a um, os estados combinam-se com os conjuntos de respostas, e os elementos focais crescem rapidamente com o número de variáveis; o capítulo seguinte comprime esse crescimento com hipóteses hierárquicas.

!!! warning "Erros frequentes"
    Tomar a leitura "zona norte" diretamente como evidência da estação equivale a assumir primeiro que o equipamento está normal, e $\operatorname{Bel}(\text{zona norte})$ sobe de 0,8 para 1; a massa 0,2 da parcela parada tem de ter lugar na tabela.
## 16.1　Deduzir a massa do conjunto de estações a partir do estado do equipamento {#_1}

Cada um dos dois estados do equipamento dá um conjunto de respostas; a seguir é preciso decidir quanta massa recebe cada relação de compatibilidade e em que conjunto a massa acaba por ser registada. O modelo de pistas de Kohlas e Monney descreve a evidência com um conjunto de hipóteses com probabilidade e uma relação de compatibilidade. Aqui, quando o equipamento está normal só restam A e B, e quando está parado os três postos são possíveis. Somando as probabilidades dos estados que correspondem ao mesmo conjunto de respostas obtém-se a atribuição de crença básica. [Capítulo 26 da antologia](https://doi.org/10.1007/978-3-540-44792-4_26)

[![A working scanner permits A or B. A stuck scanner also permits C.](../../assets/scanner.png){ .lesson-figure }](../../assets/scanner.png)

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> states = [('正常', 0.8, set('AB')), ('停滞', 0.2, set('ABC'))]
>>> report = Evidence()
>>> for name, probability, answers in states:
...     key = Element(answers)
...     report[key] = report.get(key, 0.0) + probability
>>> north, a, b = (Element(set(s)) for s in ('AB', 'A', 'B'))
>>> bel(north, report), pl(north, report), bel(a, report), bel(b, report)
(0.8, 1.0, 0, 0)

```

## 16.2　Saber A ou B permite concluir que se sabe qual deles é {#knowledge}

Os 0,8 de massa em $\{A,B\}$ ainda não dizem se A ou B estão determinados; só se vê isso convertendo a massa de novo em estados. Denote-se por $\Gamma(s)$ o conjunto de respostas que o estado $s$ permite. Neste modelo finito, $K(E)=\{s:\Gamma(s)\subseteq E\}$ representa todos os estados que permitem determinar que o evento $E$ se verifica, e portanto $\operatorname{Bel}(E)=P(K(E))$. No estado normal, $\{A,B\}$ cai inteiramente na zona norte, mas não está contido no conjunto singular $\{A\}$ nem no conjunto $\{B\}$. No estado parado também C é possível, pelo que nenhum dos dois estados permite determinar a estação concreta. [Capítulo 17 da antologia](https://doi.org/10.1007/978-3-540-44792-4_17)

```pycon
>>> known = {s for s, p, choices in states if choices <= set('AB')}
>>> specific = {s for s, p, choices in states if choices <= {'A'} or choices <= {'B'}}
>>> sorted(known), sorted(specific)
(['正常'], [])
>>> sum(p for s, p, choices in states if s in known)
0.8

```

Portanto, a probabilidade dos estados que permitem determinar "na zona norte" é 0,8, e a probabilidade dos estados que permitem determinar "em A" ou "em B" é 0 em ambos os casos. Se no registo se forçar apenas o item "zona norte" a subdividir-se por estações individuais, por exemplo atribuindo todos os 0,8 da zona norte a A e conservando os 0,2 do conjunto completo, o recálculo de `bel(a, report)` sobe de 0 para 0,8; também se pode dividir os 0,8 em 0,4 para A e 0,4 para B, caso em que `bel(a)` e `bel(b)` sobem ambos para 0,4, e a alteração vem igualmente da hipótese de subdivisão acrescentada no registo. Este acréscimo vem inteiramente da hipótese adicional feita no registo. [Capítulo 6 da antologia](https://doi.org/10.1007/978-3-540-44792-4_6) · [Capítulo 13](https://doi.org/10.1007/978-3-540-44792-4_13)

## 16.3　Risco de auditoria de dois comprovativos {#audit}

$\operatorname{Bel}$ e $\operatorname{Pl}$ apenas somam massas e não perguntam de quantos documentos vem a massa; se dois comprovativos tiverem a mesma origem, a fusão multiplica os mesmos 0,2 duas vezes e baixa o risco em vez de o manter. Ao verificar que "a mercadoria deu realmente entrada no armazém", este exemplo mede o risco de auditoria com $\operatorname{Pl}(\text{não armazenado})$, ou seja, a massa total ainda compatível com a não entrada. Um recibo de entrada atribui 0,8 a "armazenado" e reserva os restantes 0,2 para o conjunto completo. O segundo comprovativo pode ser uma cópia do recibo ou uma folha de contagem feita independentemente que dá a mesma distribuição de massa. O código deduplica pelo nome da fonte.

```pycon
>>> from dstz import ds_rule
>>> stored, missing, either = (Element(set(s)) for s in ('有', '无', '有无'))
>>> receipt = Evidence({stored: 0.8, either: 0.2})
>>> for origins in [('签收', '签收'), ('签收', '盘点')]:
...     records = dict.fromkeys(origins, receipt)
...     result = Evidence({either: 1.0})
...     for source in records.values():
...         result = ds_rule(result, source)
...     print(len(records), round(pl(missing, result), 2), bel(missing, result))
1 0.2 0
2 0.04 0

```

Basta que um dos comprovativos tenha "armazenado" como elemento focal para que a interseção exclua "não armazenado". Nos dois comprovativos independentes a massa do conjunto completo é $0.2\times0.2=0.04$, que é o indicador de risco depois da fusão. A cópia conta só uma vez, e o indicador de risco continua em 0,2. Em nenhum dos dois casos há um elemento focal que apoie isoladamente "não armazenado", pelo que o seu Bel é 0 em ambos. Se o contador copiar o recibo, mesmo com um número de formulário diferente, também se deve rastrear até à mesma origem. Este exemplo examina apenas uma afirmação; o caso de vários programas controlados por contas partilhadas pode ser lido em [sistemas de raciocínio do capítulo 16](https://doi.org/10.1007/978-3-540-44792-4_16), [risco de auditoria do capítulo 23](https://doi.org/10.1007/978-3-540-44792-4_23) e [experiência de entrega com origem incerta](lab.md#uncertain-source).

O que fica é a escala: neste exemplo, dois estados e três postos dão apenas dois elementos focais; quando se acrescentam dispositivos um a um, os estados combinam-se com os conjuntos de respostas e os elementos focais crescem rapidamente com o número de variáveis. O capítulo seguinte comprime este crescimento com hipóteses hierárquicas.

## 16.4　Recursos relacionados {#resources}

A [lição 1 da BFTA 2025](https://www.bfasociety.org/BFTA2025/index.html#programme) apresenta as funções de crença. Liste em conjuntos as respostas possíveis para cada estado do equipamento e calcule depois o grau de apoio com as definições das notas.

## 16.5　Referências (References) {#references}

1. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
2. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
3. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
4. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
5. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
6. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.

[Unidade seguinte　Hipóteses hierárquicas e fusão esparsa](hierarchy.md) · [Percurso de aprendizagem](index.md)
