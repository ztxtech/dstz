# Ambiente de desenvolvimento e fluxo de trabalho

Execute os seguintes comandos a partir da raiz do repositório. Os testes básicos só precisam de NumPy e pytest. Para os testes combinados dos três backends, visualização, documentação e bibliotecas de referência independentes recomenda-se Python 3.12.

```bash
python -m pip install -e . pytest
python -m pytest
```

## Validação completa

```bash
python -m pip install -e '.[edl,plot,torch,jax]' pytest -r docs/requirements.txt
python -m pip install pybelief==0.1.0 \
  'py-dempster-shafer @ git+https://github.com/reineking/pyds.git@30d669c5826366031ae820623e18f0546a3fa3d6'
export MPLBACKEND=Agg JAX_PLATFORMS=cpu
python -m pytest -rs
python -m pytest --doctest-modules dstz mkgenerate/generate_docs.py
python -m pytest --doctest-glob='*.md' docs/guides docs/development
python mkgenerate/generate_docs.py dstz --check
python -m mkdocs build --strict
```

`-rs` lista os testes ignorados e os respetivos motivos. Com apenas o pacote básico instalado, os testes dos backends opcionais e das bibliotecas de referência são ignorados. Antes de submeter alterações que envolvam estes módulos, volte a executar num ambiente com as dependências correspondentes instaladas.

## Estender ramos de investigação a partir de artigos {#research-branches}

Ao ler a literatura incluída na biblioteca de artigos, tratar pedidos de reprodução ou consultar outros artigos, escreva primeiro numa frase a questão a que o artigo responde e compare depois com [os ramos de investigação da Teoria da Evidência na Prática](../guides/tutorial/index.md#branches). Um único artigo original pode dar origem a um novo ramo. As coletâneas clássicas, as bibliotecas de métodos e as APIs existentes são apenas pontos de entrada para encontrar o conteúdo relacionado.

Sempre que encontrar uma fórmula, algoritmo ou proposição localizável, registe-a segundo o [método de anotação a partir do original](documentation.md#paper-methods) e verifique até onde chegam a implementação atual e o tutorial.

Por exemplo, o curso existente discute que elementos existem num conjunto. Se um artigo perguntar ainda «como é que a ordem dos mesmos membros afeta o suporte», a representação original em conjuntos perde a informação necessária para responder à pergunta. Torna-se então necessário introduzir o [conjunto de permutações aleatórias](../guides/tutorial/ranking.md). Na mesma representação, mudar a regra de fusão de ordenações permite acrescentar diretamente nessa secção uma experiência comparativa.

Depois de confirmar um novo ramo, realize na mesma atualização os seguintes trabalhos.

1. Acrescente uma subsecção na unidade adequada, ou crie uma nova unidade para uma direção que exija explicação autónoma. Escreva a nova questão, as hipóteses-chave e a citação original, e apresente um [exercício de comparação](../guides/tutorial/papers.md#extend) que possa ser recalculado. Trabalho puramente teórico pode ser explicado com definições, proposições ou contraexemplos; quando as interfaces existentes são insuficientes, comece por uma demonstração manual ou em Python básico.
2. Acrescente a direção à tabela de ramos de investigação de `docs/guides/tutorial/index.md`, com ligação direta ao exercício. Em `papers.md`, liste os artigos representativos e os exercícios correspondentes. Ao acrescentar uma unidade, atualize em conjunto a ordem de autoestudo e `tutorial_navigation` em `mkgenerate/mkinfo.json`.
3. Sincronize a navegação segundo o [processo de manutenção da documentação](documentation.md), execute os exemplos do tutorial e a compilação estrita, e confirme que os leitores encontram o exercício tanto pela tabela de ramos como pelas entradas de artigos.

## Adicionar um algoritmo

Quando chegar um DOI através de uma Issue, verifique primeiro o artigo original, o patch candidato e os resultados de testes isolados segundo o [processo de reprodução de artigos](paper.md).

1. Escreva primeiro um exemplo mínimo que possa ser calculado à mão, explicando o quadro de discernimento, o significado do conjunto vazio e se as massas estão normalizadas. Acrescente testes para conflito, fronteiras e entradas inválidas.
2. Escolha o módulo segundo [Arquitetura e extensão](architecture.md). Reutilize as operações sobre elementos focais e os backends numéricos, e conserve as formas de chamada existentes.
3. Na documentação da função, escreva as entradas, os valores de retorno, as exceções, os exemplos e a origem das fórmulas. Ao comparar com outras bibliotecas, registe a versão, as convenções diferentes e o [âmbito efetivamente verificado](validation.md).
4. Demonstre uma tarefa completa na documentação de utilização. Sincronize módulos novos ou alterações de navegação segundo o [processo de manutenção da documentação](documentation.md), verifique as diferenças geradas e execute depois a validação completa.

A configuração de integração contínua está em `.github/workflows/ci.yml`. Os testes básicos cobrem Python 3.9, 3.11 e 3.13. Python 3.9 usa Ubuntu 24.04, porque `actions/setup-python` não tem pacote de instalação x64 correspondente em Ubuntu 26.04. As tarefas numéricas usam Python 3.12, e as tarefas de documentação usam 3.13. A compilação do pacote de distribuição e a publicação no PyPI usam fluxos de trabalho diferentes.
