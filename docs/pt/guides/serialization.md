# Guardar e recuperar evidência com JSON

## Guardar um juízo

Suponha que se quer passar a outro programa dois juízos sobre o tempo. `dumps` devolve uma string, e o recetor usa `loads` para recuperar a evidência. As etiquetas em chinês podem ler-se diretamente.

```pycon
>>> import json
>>> from dstz import Element, Evidence
>>> from dstz.serialization import dumps, loads
>>> weather = Evidence({Element({'晴'}): 0.6, Element({'晴', '雨'}): 0.3, Element(set()): 0.0})
>>> text = dumps(weather)
>>> json.loads(text)['version']
1
>>> restored = loads(text)
>>> restored[Element({'晴', '雨'})]
0.3
>>> restored[Element(set())]
0.0
>>> restored == weather
True

```

Cada registo guarda apenas os elementos focais já indicados e pesos de vírgula flutuante finitos. Os pesos nulos, negativos e maiores que 1 conservam-se tal como estão; não se preenchem itens em falta nem se normaliza. Antes de usar o resultado como atribuição de probabilidade, verifique o intervalo e a soma segundo os requisitos da aplicação.

## Escrever num ficheiro e ler de novo

Guarde o texto em UTF-8. O diretório temporário abaixo é eliminado automaticamente ao sair do bloco `with`.

```pycon
>>> from pathlib import Path
>>> from tempfile import TemporaryDirectory
>>> with TemporaryDirectory() as folder:
...     path = Path(folder) / 'weather.json'
...     written = path.write_text(text, encoding='utf-8')
...     saved = loads(path.read_text(encoding='utf-8'))
>>> saved == weather
True

```

## Distinguir escalares, conjuntos, permutações e grafos

Na versão 1, `records` é um vetor de registos `[elemento focal, peso]`. Um escalar pode ser uma string, um inteiro ou um número de vírgula flutuante finito. Os vetores representam tuplos ordenados, os objetos com o campo `set` representam conjuntos, e os vetores dentro de um conjunto representam átomos em tuplo de um quadro produto. `set` e `frozenset` são ambos lidos como `set`. Os grafos guardam separadamente os vértices `vertices` e as arestas dirigidas `edges`, pelo que os vértices isolados também se conservam. Os grafos com características guardam ainda um vetor `features`, cada entrada `[vértice, valor]`. Inteiros de três valores e medições contínuas podem ser lidos em conjunto.

```pycon
>>> from dstz import Graph
>>> route = Graph(['甲', '乙', '丙'], [('乙', '甲')])
>>> choices = Evidence({Element('甲'): 0.1, Element({'甲'}): 0.2, Element(('乙', '甲')): 0.3, Element(route): 0.4})
>>> loads(dumps(choices)) == choices
True

```

A leitura lança `ValueError` quando encontra uma versão desconhecida, elementos focais repetidos, valores não finitos ou um grafo inválido. As etiquetas de texto têm de ser codificáveis em UTF-8. Ao escrever JSON à mão, use pesos de vírgula flutuante como `1.0`. Os detalhes do formato estão em [serialization](../api/serialization.md).
