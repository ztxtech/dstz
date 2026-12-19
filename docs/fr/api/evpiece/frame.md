::: dstz.evpiece.frame

## Fonctions locales

Ces fonctions ne sont disponibles qu'à l'intérieur de la fonction englobante. Les exemples les appellent par l'intermédiaire de cette fonction.

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `refinement.expand(atoms: set)` {#dstz.evpiece.frame.refinement.expand data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;refinement.expand'}

Fusionne les blocs fins sélectionnés par un élément focal grossier.

$$
R(A)=\bigcup_{a\in A}R(a)
$$

[Voir l'utilisation · Vérifier quelles sous-classes contient un élément focal grossier une fois développé][usage-dstz.evpiece.frame.refinement.expand]

**Arguments**

- atoms (set): Ensemble d'atomes grossiers, éventuellement vide. Chaque atome doit être une clé de l'application `mapping` externe.

**Retours**

set: Ensemble d'atomes fins.

**Exceptions**

- ValueError: Si l'application ne couvre pas un atome grossier de l'élément focal.

**Références**

Shafer (1976), DOI 10.1515/9780691214696-008.
Dans ce paquet, `refinement` de `dstz/evpiece/frame.py @ v0.0.8` transmet `expand` à `_transform`.

**Exemples**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import refinement
>>> source = Evidence({Element({'a'}): 1.0})
>>> next(iter(refinement(source, {'a': {1, 2}}))).value == {1, 2}
True
```

### <code class="doc-symbol doc-symbol-heading doc-symbol-function"></code> `marginalization.project(atoms: set)` {#dstz.evpiece.frame.marginalization.project data-toc-label='<code class="doc-symbol doc-symbol-toc doc-symbol-function"></code>&nbsp;marginalization.project'}

Extrait la composante indiquée par `axis` dans les couples.

$$
\pi_i(A)=\{x_i:(x_0,x_1)\in A\}
$$

[Voir l'utilisation · Vérifier que la projection de plusieurs lignes dédoublonne correctement][usage-dstz.evpiece.frame.marginalization.project]

**Arguments**

- atoms (set): Ensemble de couples de l'espace produit, éventuellement vide.

**Retours**

set: Ensemble des valeurs de coordonnée sans doublon.

**Exceptions**

- TypeError: Si un atome n'est pas un couple.

**Références**

Dans ce paquet, `marginalization` de `dstz/evpiece/frame.py @ v0.0.8` utilise `project`
pour vérifier la largeur des lignes, puis `_transform` pour additionner les masses projetées.

**Exemples**

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.frame import marginalization
>>> source = Evidence({Element({('a', 1), ('a', 2)}): 1.0})
>>> next(iter(marginalization(source, axis=0))).value == {'a'}
True
```
