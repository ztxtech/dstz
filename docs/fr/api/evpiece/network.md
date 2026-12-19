::: dstz.evpiece.network

## Fonctions locales

Ces fonctions ne sont disponibles qu'à l'intérieur de la fonction englobante. Les exemples les appellent par l'intermédiaire de cette fonction.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `_join.connect(rows: set, candidates: set)` {#dstz.evpiece.network._join.connect data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;_join.connect'}

Conserver les paires de lignes dont les valeurs coïncident sur les colonnes partagées.

Soient $S$ les colonnes partagées, $E$ les colonnes propres à droite, et $\Vert$ la concaténation. La table de droite est indexée par les colonnes partagées.

$$
A\bowtie B=\{u\Vert v_E:u\in A,\ v\in B,\ u_S=v_S\}
$$

[Voir l'utilisation · Trouver la raison de l'absence de lignes appariées dans les colonnes de même nom][usage-dstz.evpiece.network._join.connect]

**Arguments**

- rows (set): Ensemble de tuples de l'élément focal gauche, chaque ligne étant ordonnée selon les colonnes de la table de gauche.
- candidates (set): Ensemble de tuples de l'élément focal droit, chaque ligne étant ordonnée selon les colonnes de la table de droite.

**Retours**

set: Ensemble de lignes fusionnées, vide en l'absence d'appariement.

**Exceptions**

- IndexError: Une ligne manque une colonne partagée ou une colonne à ajouter.

**Références**

`_join` dans `dstz/evpiece/network.py @ v0.0.8` transmet les positions de colonnes des deux côtés ;
`connect` n'ajoute que les colonnes propres à droite, pour éviter de dupliquer les colonnes de même nom.

**Exemples**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()
```
