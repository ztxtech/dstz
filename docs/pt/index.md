---
title: Documentação e tutoriais da biblioteca Python
image: assets/weather.png
---

# ![ZTX Tech](assets/dstz.png) DSTZ Teoria da Evidência {#dstz .dstz-title}

[![Python 3.9+](assets/python.png)](guides/index.md)
[![Package on PyPI](assets/package.png)](https://pypi.org/project/dstz/)
[![MIT License](assets/license.png)](https://github.com/ztxtech/dstz/blob/main/LICENSE)
[![Source on GitHub](assets/source.png)](https://github.com/ztxtech/dstz)
{: .dstz-badges }

Uma estação meteorológica tem 0,42 de evidência a favor de chuva e 0,18 a favor de não chover; os restantes 0,40 ainda não permitem distinguir entre os dois casos. Como se deve conservar esta informação? Quando outro dispositivo dá o julgamento oposto, como se calcula o conflito?

[![Weather station with 0.42 for rain, 0.40 for either outcome and 0.18 for no rain](assets/weather.png){ .lesson-figure }](assets/weather.png)

Comece por [uma previsão do tempo](guides/evidence.md), use o DSTZ em Python para calcular o intervalo de crença, compare [a regra de combinação de evidências de Dempster–Shafer](guides/tutorial/combination.md) e desenhe o resultado. Também pode usar [conjuntos de permutações aleatórias e conjuntos de grafos aleatórios](guides/tutorial/graphset.md) para conservar ordem e conectividade, ou [aprendizagem profunda evidencial](guides/tutorial/deep.md) para estimar a incerteza preditiva.

Para um estudo sistemático, comece por [Aprender Teoria da Evidência com a Prática](guides/tutorial/index.md). Explique primeiro a diferença entre dois registos que indicam ambos uma probabilidade de chuva de 50% e siga depois os exemplos até à implementação das funções. Por fim, encontre na [experiência de entrega](guides/tutorial/lab.md) uma mensagem duplicada que altera a decisão.

Na [biblioteca de métodos de teoria da evidência](https://ztxtech.github.io/dstz/pt/) pode procurar algoritmos por artigo ou por nome de função, consultar figuras e tabelas dos textos originais, derivações matemáticas e implementações das funções, e copiar exemplos e testes em Python. Experimente começar pela [classificação por aprendizagem profunda evidencial](https://ztxtech.github.io/dstz/pt/#method/edl), selecionar no [grafo de linhas de investigação](https://ztxtech.github.io/dstz/pt/#map/edl) etiquetas de antecessores, sucessores e semelhantes, e comparar artigos clássicos e recentes em cada direção. Também pode navegar pela [cronologia por etiqueta](https://ztxtech.github.io/dstz/pt/#map/all) ou pesquisar na [biblioteca de artigos atualizada diariamente](https://ztxtech.github.io/dstz/pt/#papers).

| Entrada | O que se encontra aqui |
| --- | --- |
| [Tutoriais](guides/tutorial/index.md) | Fazer os exercícios de *Aprender Teoria da Evidência com a Prática*, percorrer as [linhas de investigação](guides/tutorial/traditions.md), consultar os [30 capítulos da antologia clássica](guides/tutorial/classics.md) e os [artigos temáticos](guides/tutorial/papers.md) |
| [Documentação de utilização](guides/index.md) | Instalação e início rápido, ou [procura de funções por tarefa](guides/functions/index.md) para ver como preparar entradas, escolher opções e ler saídas |
| [API](api/index.md) | Consulta por módulo de assinaturas de funções, parâmetros, valores de retorno, exceções e exemplos de chamada |
| [Documentação de desenvolvimento](development/index.md) | Camadas do código, extensão de backends, origem dos algoritmos, experiências de reprodução, testes e manutenção da documentação |
