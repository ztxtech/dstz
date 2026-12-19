# Construire et fusionner des graphes orientés

[`dstz.element.graph` API](../../../api/element/graph.md)

## Consigner par des arêtes orientées les relations entre candidats {#usage-dstz.element.graph.Graph}

[`Graph` · Voir le principe et les paramètres](../../../api/element/graph.md#dstz.element.graph.Graph)

Si l'observation comporte à la fois des relations d'ordre et des candidats sans lien, collectez séparément tous les sommets et les arêtes orientées connues.
Dans l'exemple, il n'y a qu'une arête mais les trois sommets sont dans le graphe.
Après avoir emballé le graphe dans un élément, on peut attribuer une masse à tout le graphe.

```pycon
>>> from dstz.element.graph import Graph
>>> graph = Graph(['a', 'b', 'c'], [('a', 'b')])
>>> len(graph.edges), sorted(graph.vertices)
(1, ['a', 'b', 'c'])

```

## Vérifier que les sommets sans arête sont conservés {#usage-dstz.element.graph.Graph.\_\_init\_\_}

[`Graph.__init__` · Voir le principe et les paramètres](../../../api/element/graph.md#dstz.element.graph.Graph.__init__)

Avant de construire un graphe à partir d'une liste d'arêtes, préparez la liste complète des sommets, en particulier les nœuds absents de la liste d'arêtes.
L'exemple ne relie que a à b ; la vérification de l'ensemble des sommets renvoie tout de même `True`, ce qui montre que c est aussi conservé.
On peut également consigner séparément le jugement des sommets avec `features`. Lors de la seconde construction, A vaut `0`,
B vaut `0.25` et C n'est pas consigné. Lire A donne `0`, ce qui permet de le distinguer du C manquant.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('abc', [('a', 'b')]).vertices == frozenset('abc')
True
>>> dict(Graph('ABC', features={'A': 0, 'B': 0.25}).features)['A']
0

```

## Transformer des étapes d'opération en dépendances entre étapes adjacentes {#usage-dstz.element.graph.Graph.from_order}

[`Graph.from_order` · Voir le principe et les paramètres](../../../api/element/graph.md#dstz.element.graph.Graph.from_order)

Lorsque l'ordre des étapes est connu, passez les noms d'étapes sans répétition dans l'ordre d'exécution.
L'exemple confirme que a avant b équivaut à une arête de a vers b.
Lorsque les noms d'étapes comportent plusieurs caractères, passez-les dans une liste pour éviter un découpage caractère par caractère.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab') == Graph('ab', [('a', 'b')])
True

```

## Trouver les directions concordantes de deux processus {#usage-dstz.element.graph.Graph.intersection}

[`Graph.intersection` · Voir le principe et les paramètres](../../../api/element/graph.md#dstz.element.graph.Graph.intersection)

Avant de comparer des processus, unifiez les noms d'étapes, puis prenez l'intersection des deux graphes.
Dans l'exemple, les deux côtés ont a et b, mais la direction du lien est opposée ; le résultat est donc égal à un graphe sans arête ayant seulement ces deux sommets.
Pour juger s'il n'y a aucune étape commune, vérifiez l'ensemble des sommets.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph.from_order('ab').intersection(Graph.from_order('ba')) == Graph('ab')
True

```

## Rassembler les étapes apparues dans plusieurs relevés {#usage-dstz.element.graph.Graph.union}

[`Graph.union` · Voir le principe et les paramètres](../../../api/element/graph.md#dstz.element.graph.Graph.union)

Pour organiser deux processus partiels, placez dans des graphes distincts les sommets et les arêtes observés de chaque côté, puis prenez l'union.
Dans l'exemple, les deux sommets isolés sont conservés ; le résultat est égal au graphe contenant seulement a et b.
S'il faut encore inférer une relation d'ordre, des évidences supplémentaires sont nécessaires pour compléter les arêtes.

```pycon
>>> from dstz.element.graph import Graph
>>> Graph('a').union(Graph('b')) == Graph('ab')
True

```

## Implémentation interne

Ces fonctions auxiliaires sont fournies pour la lecture du code source et le débogage.

### Comparer deux jugements de deux graphes sur un même sommet {#usage-dstz.element.graph.Graph._merge_features}

[`Graph._merge_features` · Voir le principe et les paramètres](../../../api/element/graph.md#dstz.element.graph.Graph._merge_features)

Passez une règle de traitement des valeurs des deux côtés lors d'un appel à l'intersection ou à l'union de graphes. Une valeur présente d'un seul côté est conservée telle quelle ;
un sommet non renseigné des deux côtés reste absent.

```pycon
>>> from dstz import Graph
>>> a = Graph('x', features={'x': 1})
>>> b = Graph('x', features={'x': 0})
>>> dict(a.intersection(b, feature_rule=lambda node, x, y: min(x, y)).features)
{'x': 0}

```
