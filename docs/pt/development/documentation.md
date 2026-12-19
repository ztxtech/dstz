# Manter a documentação e publicar

## Onde fazer as alterações

| Conteúdo | Onde editar | Forma de sincronização |
| --- | --- | --- |
| Tutorial | `docs/guides/tutorial/` | Organize os capítulos por curso em `tutorial_navigation`; o primeiro item é a entrada do curso |
| Documentação de utilização | Guias em `docs/guides/` | Comece pelo problema real e apresente os passos completos. Acrescente as páginas novas a `guide_navigation` |
| Guias de utilização de funções | `Usage:` e `Examples:` em `dstz/` | Gerados automaticamente em `docs/guides/functions/`. Os títulos dos módulos configuram-se em `usage_titles` |
| API | Módulos e docstrings de funções em `dstz/` | Estilo Google; tipos, opções, valores de retorno, exceções e `Examples` coerentes com a assinatura. `docs/api/` é mantido pelo gerador |
| Documentação de desenvolvimento | `docs/development/` | Regista fronteiras entre módulos, origem dos algoritmos, métodos de verificação e processos de engenharia. Acrescente as páginas novas a `development_navigation` |

`docs/index.md` destina-se apenas à orientação. O repositório e o pacote de distribuição usam `README.md`. O ficheiro-fonte do tema do site, da navegação e das dependências da documentação é `mkgenerate/mkinfo.json`, e o resultado gerado é `mkdocs.yml`, `docs/requirements.txt`, os guias de utilização de funções e as páginas da API.

## Documentação das funções

Cada classe, função e método corresponde a uma entrada de utilização, incluindo funções privadas e locais. Os objetos reexportados partilham a entrada do local de definição. Pode comparar a [utilização](../guides/functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.conjunctive_rule) e a [API](../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule) da mesma função.

No docstring em estilo Google, acrescente `Usage:` depois da finalidade e do princípio e antes da tabela de parâmetros. A primeira linha traz um título de tarefa que se possa ler de forma autónoma; após uma linha em branco, explique quando usar, como preparar a entrada e como ler a saída real do exemplo. O código do exemplo escreve-se apenas em `Examples:` e é partilhado pelos dois locais.

```text
Usage:
    保留两台设备的分歧

    先查看合取结果中的空集质量。示例中第一台只支持 A，第二台有 0.75 的质量
    只支持 B，所以空集上的 0.75 就是两者发生冲突的份额。
```

A página de utilização extrai a descrição da tarefa de `Usage:` e junta-lhe o registo interativo de `Examples:`. A página da API converte `Usage:` num link para essa entrada através dos modelos em `docs/templates/`. Ambos os lados se localizam pelo módulo e pelo nome do objeto onde este é definido, pelo que alterar o título não altera o link.

1. A primeira frase indica a finalidade. Nos algoritmos, defina primeiro a notação e só depois apresente a fórmula coerente com a implementação. Os docstrings com LaTeX começam por `r"""`. As fórmulas em linha usam `$...$`; as fórmulas isoladas usam `$$` em linhas próprias, com uma linha em branco antes e depois e alinhadas à esquerda com o texto. Uma indentação superior a quatro espaços transforma-se em bloco de código.
2. `Args:` descreve item a item o significado dos parâmetros, o domínio de valores, o comportamento predefinido e todas as opções finitas. O tipo pode escrever-se na assinatura ou entre parênteses após o nome do parâmetro. Quando só houver `self` ou não houver parâmetros, escreva no corpo `**Args:** não são necessários argumentos.` e indique o objeto ou o contexto usado.
3. `Returns:` indica o tipo de retorno e o significado de cada item; nas operações no local, indique também que devolvem `None`. Conforme necessário, descreva a forma, a ordem dos eixos, a massa do conjunto vazio, a normalização, as unidades, o dispositivo e os efeitos secundários. O gerador completa `Yields:`; as exceções listam-se em `Raises:`.
4. `References:` apresenta o artigo, o número da fórmula, o link da documentação ou a localização do código-fonte com versão, de forma localizável. Explique as adaptações deste pacote ao método original. As funções utilitárias genéricas indicam as interfaces de que dependem e as convenções do pacote.
5. `Examples:` usa `>>>` para escrever as importações completas, entradas concretas, chamadas e saídas verificáveis. Os resultados em vírgula flutuante podem ser arredondados. As funções locais demonstram-se através da entrada exterior, e o gerador anexa a sua descrição ao fim da página do módulo.

O site usa Arithmatex para analisar a marcação matemática; o MathJax é carregado de `unpkg.com` e compõe as fórmulas em SVG. Na consulta offline e sem cache de scripts, a página mantém o texto TeX de origem. `tests/test_documentation.py` verifica parâmetros e assinaturas, valores de retorno, referências, exemplos e páginas exportadas. Os resultados calculados dos exemplos são ainda verificados por doctest.

## Documentação multilingue

O site oferece chinês simplificado, English, Français, Español, Deutsch, Português, Русский, Italiano, 日本語 e 한국어. O chinês simplificado é a língua predefinida e as páginas de origem estão diretamente em `docs/`; as restantes línguas mantêm o mesmo caminho relativo em `docs/<locale>/`. Os nomes das línguas, as informações do site e os textos da interface estão reunidos em `localization`, em `mkgenerate/mkinfo.json`.

As traduções do texto escrito à mão mantêm-se juntamente com o original. Ao traduzir títulos, descrições e texto de tabelas, conservam-se os blocos de código, fórmulas, destinos dos links, caminhos das imagens, âncoras explícitas, diretivas dos modelos e identificadores bibliográficos. As traduções dos docstrings de Python são guardadas por módulo em `docs/i18n/<locale>/docstrings/<module>.json`, com chaves que são o caminho completo do objeto: módulo, classe, método ou função. Os nomes das secções no estilo Google mantêm-se em inglês e `Examples` tem de coincidir palavra a palavra com o código-fonte, porque os testes executam os exemplos aí contidos.

As línguas não predefinidas desativam o recurso total à página original. Se faltar uma página, um catálogo de módulos, a tradução de um objeto ou um recurso da interface, a compilação estrita e os testes falham de imediato, e não se publicam páginas traduzidas com chinês intercalado. A compilação acrescenta a cada página de língua um alias de verificação para as imagens e meios partilhados, para que a tradução passe a verificação estrita de links mantendo os caminhos relativos originais. No fim da compilação, o índice de pesquisa do Material é ainda dividido por língua: a língua predefinida usa `search/search_index.json`, e as restantes usam o seu próprio `<locale>/search/search_index.json`; os pedidos XHR e fetch da página consultam apenas o índice da língua atual. Cada língua gera também a sua própria página 404; a 404 da raiz conserva o conteúdo em chinês e redireciona para a página correspondente segundo o prefixo de língua do endereço inválido.

As páginas da API e os guias de utilização de funções são escritos pelo gerador, por língua, em `docs/<locale>/api/` e `docs/<locale>/guides/functions/`, e não devem ser alterados à mão. Depois de acrescentar ou remover objetos com docstring, atualize os catálogos de cada língua e as páginas dos módulos correspondentes e execute:

```bash
python mkgenerate/generate_docs.py dstz --sync
python mkgenerate/generate_docs.py dstz --check
python -m pytest tests/test_documentation.py
python -m mkdocs build --strict
```

A parede de artigos, a biblioteca de artigos e o grafo de conhecimento geram uma página em chinês simplificado na raiz do site e uma página na língua correspondente em cada diretório de língua. Os textos da interface e as traduções de exibição de artigos, etiquetas, relações e legendas ficam em `data/i18n/gallery/<locale>/`; os identificadores estáveis, os aliases de correspondência, as fórmulas, o código e os termos de pesquisa continuam nos ficheiros-fonte em chinês. Cada página de língua tem link canónico, links cruzados entre línguas e entrada para a documentação dessa língua; ao mudar de língua conservam-se os parâmetros de consulta e a posição atual dentro do site. Ao abrir os detalhes de um método ou de um artigo, estes também ficam registados nos parâmetros de consulta, pelo que depois de mudar de língua o mesmo conteúdo reabre. Ao acrescentar texto de exibição, complete ao mesmo tempo as traduções de todas as línguas e execute `python -m pytest tests/test_gallery.py`.

## Sincronização e verificação

Execute na raiz do repositório. Depois de alterar um módulo, `Usage:`, `Examples:` ou a descrição de uma função local, sincronize e verifique as duas secções.

```bash
python -m pip install -e . pytest -r docs/requirements.txt
python mkgenerate/generate_docs.py dstz --sync
python mkgenerate/generate_docs.py dstz --check
python -m pytest tests/test_documentation.py
python -m mkdocs build --strict
```

`--sync` conserva as páginas escritas à mão. Se faltar a utilização ou a saída esperada de um objeto, ou se uma página gerada perder o módulo correspondente, o gerador indica a localização e para de escrever. `--check` verifica apenas em leitura os ficheiros gerados e confirma que, em cada língua, as páginas escritas à mão têm o mesmo caminho e o mesmo número que na língua predefinida; faltar uma página ou haver páginas a mais faz falhar. A compilação estrita verifica ainda páginas Markdown sem navegação, links das páginas e resolução de objetos Python.

Ao alterar o comportamento de uma função, atualize também os tutoriais e exemplos que a usam. Siga [Verificação completa](index.md) para executar os exemplos da API e do Markdown, para evitar que a documentação compile mas não funcione.

## Exportação independente

`-o` exporta a configuração, a página inicial, o tutorial, a documentação de utilização, a API, a documentação de desenvolvimento e as ilustrações para um diretório independente. A compilação usa o pacote atual instalado. Os comandos seguintes geram uma pré-visualização num diretório temporário, sem alterar `site/` no repositório.

```bash
preview=$(mktemp -d)
python mkgenerate/generate_docs.py dstz -o "$preview"
python -m mkdocs build --strict -f "$preview/mkdocs.yml"
```

Quando se usa `--config` para indicar outra configuração e se reaproveitam o tutorial ou a documentação de utilização deste repositório, o gerador completa os campos em falta `usage_titles`, `markdown_extensions`, `extra_css` e `extra_javascript` a partir de `mkgenerate/mkinfo.json`. Se uma configuração antiga já listar o curso em `guide_navigation`, pode mover-se toda a entrada do curso para `tutorial_navigation`, mantendo os endereços originais das páginas.

No computador, o índice longo desliza dentro da barra lateral esquerda. `docs/stylesheets/sidebar.css` subtrai à altura da janela `2.4rem` da barra superior e `1.2rem` de margem acima e abaixo da barra lateral. Ao atualizar o tema, use [Combinar conjuntos, permutações e grafos](../guides/functions/evpiece/dual.md) para verificar se se pode deslizar até ao último item do índice no fim da página e confirme que o menu lateral ainda abre em telemóvel.

## Manter o site do projeto

A [biblioteca de métodos](https://ztxtech.github.io/dstz/pt/) e a documentação da API são compiladas a partir do mesmo commit. Em `example/gallery.yml`, preencha por método a referência bibliográfica, a interface, as definições das variáveis, as fórmulas LaTeX e a dedução. Os exemplos e os testes importam cada um as funções de que precisam e dependem apenas do pacote base. Os testes usam `assert` para verificar um exemplo de cálculo independente, e os dois blocos de código imprimem os resultados esperados. Na compilação extrai-se a implementação da função a partir do mesmo commit e convertem-se as fórmulas para MathML.

Em `assets/gallery/figures/index.yml`, registe o número de figura, a versão, a página, a proveniência e a interpretação verificados. Quando for possível mostrar a figura original, preencha `image`; quando só existir o título ou o número de página, mantenha a ligação ao original. Os cartões de métodos sem fonte de figura mostram a fórmula.

A primeira página (parede de artigos) reúne os 200 artigos mais citados das referências atualmente recolhidas, os artigos efetivamente citados na documentação MkDocs, em `data/paper_methods.yml` e em `example/gallery.yml`, e os artigos de regras: a união das três categorias, ordenada por número de citações. Os cartões e os filtros indicam apenas o nível de citações: Top 10, Top 20, Top 50 e Top 200; os níveis são cumulativos, pelo que um artigo Top 10 pertence também ao Top 20, ao Top 50 e ao Top 200. A parte visual do cartão segue, por ordem, a figura original da biblioteca de métodos, a figura do artigo e a fórmula do artigo; se não existir nenhuma das três, gera-se na compilação uma capa SVG reproduzível. Se a figura original não carregar, o cartão recua para a fórmula no navegador e, sem fórmula, para a capa. As fórmulas dos artigos estão em `data/paper_visuals.yml`, com chave igual ao `citation` do registo principal (DOI ou número arXiv); cada registo indica `formula` (LaTeX completo), `preview_formula` opcional (fórmula compacta para o cartão), a localização no original `note` e a proveniência verificada `source`; quando existir uma figura original redistribuível, preencha ainda `image`, `label`, `caption`, `source_url` e `credit`. A compilação verifica as chaves, a conversão de LaTeX para MathML, os links HTTPS e os caminhos das imagens locais.

### Manter as etiquetas de investigação e o mapa de artigos

O [mapa de artigos](https://ztxtech.github.io/dstz/pt/#map) mostra por omissão o grafo de conhecimento de investigação completo: todas as etiquetas de investigação (atualmente 27) e os nós de artigos da primeira página aparecem em simultâneo, e os artigos ainda não atribuídos a uma direção ficam reunidos no grupo «Artigos não classificados». As etiquetas ligam-se por relações de precedência, sucessão e semelhança, e os nós de artigos ligam-se à direção a que pertencem. A página não exige escolher primeiro um artigo ou uma direção: permite arrastar, ampliar, pesquisar, filtrar pela origem do artigo, mudar o tipo de ligação e o layout; ao selecionar uma etiqueta veem-se artigos clássicos, os artigos mais recentes da biblioteca e outros artigos da mesma direção, e ao selecionar um artigo veem-se a pré-visualização visual, a direção de investigação e artigos relacionados, além de abrir os detalhes do método ou do artigo. A vista cronológica das etiquetas permite percorrer todas as direções por ano. Os dados das etiquetas vêm de `data/labels.yml`, os nós de artigos vêm da parede de artigos da primeira página e as descrições das citações vêm de `data/relations.yml`; a implementação está em `assets/gallery/graph.js`, e a compilação incorpora os dados com o identificador `#graph-index`.

Basta alterar `data/labels.yml` para atualizar o mapa. O identificador de cada item é usado nos links e `name` é o nome apresentado.

| Campo | Como manter |
| --- | --- |
| `classic` | Escolha um artigo representativo que ilustre o método central da direção. Indique o identificador do método ou um DOI de `data/papers.jsonl`. O ano no mapa usa preferencialmente o ano de publicação indicado na página do método; nos restantes casos usa o ano da referência. |
| `methods` | Identificadores de métodos que pertencem claramente a esta direção. Um método pode pertencer a várias direções; o método do artigo clássico também se indica aqui. |
| `include` | Opcional. Para artigos difíceis de classificar apenas pelo título, indique depois de verificar a lista de DOI da biblioteca-semente. |
| `aliases` | Nomes e siglas da mesma técnica noutras línguas, por exemplo `EDL` e `evidential deep learning`. Os aliases completos usam-se na pesquisa e na anotação. |
| `terms` | Frases usadas para corresponder ao título. A compilação ignora maiúsculas, acentos e hífenes, e a correspondência limita-se a frases separadas por vírgulas ou pontos e vírgulas. Basta acertar numa das frases para ser incluído. As referências novas de cada dia seguem a mesma regra. |
| `previous` | Etiqueta imediatamente anterior, que representa o trabalho inicial a conhecer antes de ler esta direção. O ano do artigo clássico anterior tem de ser anterior, e o sucessor é completado automaticamente pelo script de compilação. |
| `similar` | Direções relacionadas. Basta preencher um dos lados; a compilação gera os links bidirecionais. |

Os artigos mais recentes da biblioteca são escolhidos por `published` em ordem decrescente, com a precisão da data dada pela fonte. Um preprint pode ser anterior à data de publicação formal. Entre os artigos da mesma etiqueta, têm prioridade as referências que partilham mais etiquetas com o artigo selecionado, ordenadas depois por data. Depois de acrescentar uma direção, verifique os resultados de correspondência, sobretudo as frases partilhadas por várias áreas.

As citações reais e a correspondência de métodos estão em `data/relations.yml`. A citação aponta do artigo citado para o artigo que o cita, com `reference` e `url`. A correspondência de métodos usa o campo `note`. Na página do método, ao abrir «Citações e correspondência de métodos» vê-se a origem no original. As referências ainda sem etiqueta correspondente aparecem como «Por classificar» e podem ser pesquisadas na biblioteca de artigos.

### Consultar artigos por técnica e problema de investigação

A [biblioteca de artigos](https://ztxtech.github.io/dstz/pt/#papers) permite filtrar simultaneamente por técnica, problema de investigação e ano. Por exemplo, escolha [aprendizagem profunda evidencial e diagnóstico de avarias](https://ztxtech.github.io/dstz/pt/#papers/edl/faults); clique numa etiqueta azul de direção de investigação para entrar no mapa, ou numa etiqueta verde de problema para ver tarefas semelhantes. Pesquisar `EDL`, `deep evidential learning` ou «证据深度学习» encontra o mesmo identificador `edl`.

As direções de investigação existentes usam os identificadores de `data/labels.yml`. Outras técnicas e problemas escrevem-se em `data/tags.yml`, cada linha com o identificador, a categoria (`technique` ou `problem`), o nome apresentado e as frases de correspondência, por esta ordem. Antes de acrescentar, consulte os nomes e aliases existentes; os sinónimos acrescentam-se à entrada original. A compilação verifica identificadores repetidos e conflitos de nomes entre etiquetas, ignorando maiúsculas, acentos, espaços e pontuação na comparação. Em cada compilação toda a biblioteca é reanotada, e a revisão do vocabulário atualiza também os artigos antigos.

A anotação baseia-se em métodos verificados, artigos indicados, frases do título, palavras-chave da fonte e termos do resumo. Quando não houver base para o problema de investigação, pode deixar-se vazio. No `papers.json` transferido, `tags` no nível superior é o vocabulário, e `tags` de cada artigo associa cada identificador à base da anotação. `labels` guarda os identificadores de técnicas que podem entrar no mapa.

A recolha incremental extrai dos resumos fornecidos por arXiv, OpenAlex e Crossref as frases de várias palavras do vocabulário. `abstract_terms` guarda as frases encontradas, e `abstract:` indica que o resumo menciona o conceito, o que pode acontecer no enquadramento ou em experiências de comparação. Para confirmar que algoritmo o artigo propõe ou adota, consulte a localização no original indicada em `paper:`.

Depois de verificar o link de código indicado pelos autores no artigo ou na página do projeto, escreva a página principal do repositório GitHub no campo `repository` da referência. A biblioteca de artigos permite pesquisar pelo nome do repositório. As entradas ainda sem associação podem encontrar-se em SQLite com `WHERE repository IS NULL`.

`papers.sqlite` associa referências e etiquetas por `citation`. A chave primária composta de `paper_tags` garante que a mesma etiqueta aparece uma única vez por artigo. `tags` regista o nome apresentado e a categoria, `tag_aliases` guarda os aliases de pesquisa e `sources` guarda a data da última recolha bem-sucedida. A consulta seguinte lista os artigos que usam EDL para estudar diagnóstico de avarias e a base da decisão.

```sql
SELECT p.title, p.published, p.url, tech.evidence, task.evidence
FROM papers AS p
JOIN paper_tags AS tech ON tech.citation = p.citation
JOIN paper_tags AS task ON task.citation = p.citation
WHERE tech.tag_id = 'edl' AND task.tag_id = 'faults'
ORDER BY p.published DESC;
```

A referência guarda, segundo o que a fonte fornece, o tipo de documento, a editora, a língua, o volume e número, as páginas, o número de artigo, o identificador OpenAlex e a entrada do método. `keywords`, `issn`, `isbn` e `authors` usam matrizes JSON. `keywords` conserva as categorias ou palavras-chave da fonte, e as etiquetas normalizadas consultam-se através de `paper_tags`.

### Anotar métodos a partir do texto original {#paper-methods}

O título e as palavras-chave ajudam a escolher o artigo. Depois de ler no original um passo que se possa recalcular, escreva o método em `data/paper_methods.yml`. Por exemplo, o artigo de Yang et al. de 2007 usa ativação de regras e discute vários objetivos de treino. Pesquisar `brb-activation` encontra os dois artigos que partilham este passo, e pesquisar `brb-numerical-training` localiza o modelo de otimização com saída numérica.

1. Confirme o DOI ou o número arXiv e a versão em `data/papers.jsonl`. Para um artigo novo, acrescente primeiro a referência, conservando os dois números do mesmo trabalho. Quando o capítulo e a revista original tiverem DOI diferentes, cite a versão efetivamente lida.
2. Em `data/paper_methods.yml`, reutilize o `id` de um método existente e acrescente a `sources` `[número da referência, localização no original e conteúdo calculado]`. Os preprints escrevem-se como `1806.01768v3`. Para um método novo, crie uma nova entrada com `id`, `name` únicos e o `branch` de `data/labels.yml`. O mesmo artigo pode sustentar vários métodos. Trabalhos puramente teóricos podem registar definições, proposições ou contraexemplos. Ao encontrar uma direção nova, acrescente também [ramos e exercícios](index.md#research-branches).
3. `api` recebe o nome completo da função que implementa este passo. `tutorial` aponta para a secção do curso que demonstra o método, por exemplo `reasoning.md#activation`. Quando só se demonstra um caso particular ou um passo parcial, usa-se `exercise`. Se não houver entrada correspondente, omita o campo. Use `python -m pytest tests/test_gallery.py tests/test_documentation.py` para verificar anotações e exemplos.

Execute `python -m scripts.paper_coverage` para verificar localmente as citações e as entradas de métodos. `--site` permite indicar o diretório de pré-visualização com `papers.json`, e `--resume-pages` pode ler o instantâneo já publicado. As referências e as anotações combinam-se por identificador. Depois de mudar a versão de um preprint, releia os parágrafos correspondentes antes de atualizar o número. Ao compilar o site do projeto, `papers.json` e o `paper_tags.evidence` do SQLite conservam as localizações no original que começam por `paper:`, que se podem filtrar pelo identificador do método. Cada anotação indica apenas a origem dos passos nela listados.

### Compilação e recolha diária

Execute os comandos seguintes na raiz do repositório. Abra `index.html` no diretório temporário para ver a página inicial. Omitir `--refresh` permite compilar a biblioteca de métodos offline.

```bash
python -m pytest tests/test_gallery.py
preview=$(mktemp -d)
python -m mkdocs build --strict --site-dir "$preview/docs"
python -m scripts.build_gallery "$preview" --refresh
```

`.github/workflows/pages.yml` publica quando `main` é atualizado, todos os dias às 02:17 UTC ou quando é executado manualmente a partir de `main`. O processo executa cada exemplo e teste das páginas e verifica as saídas e os links da API. `--resume-pages` lê o `papers.json` publicado; localmente, lê por omissão o instantâneo do diretório de pré-visualização. Ambos são combinados com `data/papers.jsonl` e, a partir da última data de sucesso de cada fonte, volta a verificar os últimos sete dias.

O arXiv é consultado primeiro pela data de revisão e, quando o serviço está ocupado, as entradas são acrescentadas em lotes pela data de primeira submissão. O Crossref procura DOI recentemente registados, e o OpenAlex procura frases do título pela data de publicação. Os termos de pesquisa estão em `scripts/paper_library.py`. A deduplicação usa o DOI, o número arXiv, o link do original e o título com o apelido do primeiro autor: a versão publicada fica como registo principal, e as reimpressões de capítulos e os outros números de preprints escrevem-se em `versions`; os preprints com título reescrito e autores e conjunto de palavras muito sobrepostos são fundidos por `library.consolidate`. `published` conserva a precisão original da data.

O Semantic Scholar completa as contagens de citações em lotes, e quando falta um número consulta-se o Crossref item a item; `citation_source` e `cited_at` registam a fonte e a data das estatísticas. Os artigos de conferência sem DOI ou ainda não indexados podem não ter número por agora, e a entrada mostra apenas o nome da publicação. A biblioteca de artigos ordena por omissão as citações da maior para a menor, com a opção de ordenar por data de publicação; quando a interface limita o ritmo, pode executar-se de novo, e `.agents/local/citation-cache.json` regista os DOI já consultados.

`ccf`, `ccf_type` e `venue_short` vêm de `data/venues.yml`, ficheiro gerado a partir do [catálogo de recomendação CCF 2026](https://ccf.atom.im/):

```bash
python -m scripts.paper_venues --update
```

A correspondência usa o nome completo da revista, o nome completo da conferência, a sigla e os aliases. Para revistas só se faz correspondência exata e por alias, para evitar tomar «Journal of Advanced Computational Intelligence and Intelligent Informatics» por «Computational Intelligence»; nos nomes de conferências admite-se o prefixo «Proceedings of» e o ano. Os níveis mudam com a versão do catálogo; basta recompilar depois de atualizar.

As atas de conferências sem DOI (NeurIPS, ICML, ICLR, UAI, etc.) são acrescentadas na compilação diária através do filtro de conferências do Semantic Scholar. O UAI e o AISTATS publicados pela PMLR só oferecem página web, e a referência guarda a página do original em `link`, que o site usa como entrada «Original»; as restantes conferências têm DOI no Crossref e entram com os novos DOI. Para completar e organizar de uma só vez:

```bash
python -m scripts.paper_curate --conferences --enrich --merge --rank --write --report
```

O comando pesquisa por ordem as conferências CCF de classe A e B, completa citações, funde títulos iguais, atribui níveis e depois escreve em `data/papers.jsonl` e atualiza `.agents/local/paper-duplicates.md`. `--enrich` consulta o Semantic Scholar em lotes; quando um lote é limitado, salta-se e o restante é completado item a item pelo Crossref.

Quando uma fonte falha, conservam-se os seus registos antigos e a data de recolha. Quando todas as fontes falham ou a verificação do instantâneo histórico falha, a publicação para. Pode transferir-se o arquivo do site a partir da última execução bem-sucedida do fluxo Pages, extrair `papers.json` para o diretório de pré-visualização e voltar a executar os comandos de compilação acima para recuperar. Novas referências podem pedir uma implementação através do [formulário de reprodução](../guides/paper.md).

## Verificações antes da publicação

O Read the Docs usa o ambiente Python indicado em `.readthedocs.yaml`, `docs/requirements.txt` e o `mkdocs.yml` já confirmado no repositório. Os ficheiros gerados devem ser confirmados juntamente com o código-fonte. Antes de publicar o pacote Python, verifique a versão em `pyproject.toml`, o conteúdo do pacote de distribuição e a instalação num ambiente limpo.

```bash
python -m pip install build twine
python -m build
python -m twine check --strict dist/*
```

Os comandos acima apenas compilam e verificam localmente. A publicação por etiqueta e o ensaio no TestPyPI são tratados por `.github/workflows/publish.yml`; consulte as [instruções de publicação do README](https://github.com/ztxtech/dstz#发布) do repositório.
