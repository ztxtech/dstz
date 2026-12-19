::: dstz.element.permutation

## Fonctions locales

Ces fonctions ne sont disponibles qu'à l'intérieur de la fonction englobante. Les exemples les appellent par l'intermédiaire de cette fonction.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `order_code_intersection.swap_key_value(input_dict)` {#dstz.element.permutation.order_code_intersection.swap_key_value data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;order_code_intersection.swap_key_value'}

Renverse un dictionnaire « élément -> code de position » en « code de position -> liste d'éléments ».

Lorsque plusieurs éléments partagent un code de position, ils sont ajoutés à la liste dans leur ordre d'insertion dans le dictionnaire d'origine,
afin que l'appelant puisse les regrouper en conséquence.

[Voir l'utilisation · Retrouver les résultats multiples produits par des positions ex æquo][usage-dstz.element.permutation.order_code_intersection.swap_key_value]

**Arguments**

- input_dict (dict): Correspondance d'éléments communs vers des codes de position entiers non négatifs ; peut être vide.

**Retours**

dict: Nouveau dictionnaire dont les clés sont les valeurs du dictionnaire d'origine et les valeurs sont des listes de ses clés.

**Exceptions**

- TypeError: Un code de position n'est pas hachable.

**Références**

Étape de regroupement de `order_code_intersection` dans `dstz/element/permutation.py @ v0.0.8`.
L'observation via la fonction externe montre les ordres candidats lorsque deux éléments partagent le code de position 1.

**Exemples**

```pycon
>>> from dstz.element.permutation import order_code_intersection
>>> order_code_intersection(('red', 'blue'), ('blue', 'red'))
[('red',), ('blue',)]
```
