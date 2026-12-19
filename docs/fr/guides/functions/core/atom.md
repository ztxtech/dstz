# Définir et comparer les éléments focaux

[`dstz.core.atom` API](../../../api/core/atom.md)

## Choisir les champs d'identité d'un élément focal personnalisé {#usage-dstz.core.atom.Item}

[`Item` · Voir le principe et les paramètres](../../../api/core/atom.md#dstz.core.atom.Item)

Lorsqu'un élément focal personnalisé doit servir de clé de dictionnaire, choisissez d'abord les attributs qui déterminent s'il est identique à un autre, puis déclarez ces noms dans la sous-classe.
Dans l'exemple, deux éléments de même nom sont créés à partir d'une sous-classe concrète ; il n'en reste qu'un dans l'ensemble, ce qui montre qu'ils sont traités comme la même clé.

```pycon
>>> from dstz.core.atom import Element, Item
>>> labels = [Element('A'), Element('A')]
>>> isinstance(labels[0], Item), len(set(labels))
(True, 1)

```

## Vérifier qu'une sous-classe a bien exécuté l'initialisation de la classe de base {#usage-dstz.core.atom.Item.\_\_init\_\_}

[`Item.__init__` · Voir le principe et les paramètres](../../../api/core/atom.md#dstz.core.atom.Item.__init__)

Lors du débogage d'un élément personnalisé auquel il manque un attribut interne, vérifiez d'abord que le constructeur de la sous-classe appelle l'initialiseur de la classe de base.
Dans l'exemple, True signifie que l'attribut réservé a été vidé ; l'étiquette réelle A doit toujours être lue dans l'attribut public value.

```pycon
>>> from dstz.core.atom import Element
>>> Element('A')._value is None
True

```

## Confirmer quels champs d'identité la sous-classe déclare {#usage-dstz.core.atom.Item.idattr}

[`Item.idattr` · Voir le principe et les paramètres](../../../api/core/atom.md#dstz.core.atom.Item.idattr)

Lors de la conception d'un nouveau type, listez les attributs nécessaires à la comparaison et au hachage, sans y inclure d'informations mutables comme le nom d'affichage.
L'exemple lit directement l'implémentation par défaut de la propriété abstraite pour obtenir un tuple vide, tandis qu'un élément concret renvoie une liste contenant value, ce qui montre que la sous-classe a précisé la base de comparaison.

```pycon
>>> from dstz.core.atom import Element, Item
>>> Item.idattr.fget(Element('A'))
()
>>> Element('A').idattr
['value']

```

## Déterminer si deux enregistrements peuvent partager un élément focal {#usage-dstz.core.atom.Item.\_\_eq\_\_}

[`Item.__eq__` · Voir le principe et les paramètres](../../../api/core/atom.md#dstz.core.atom.Item.__eq__)

Avant de fusionner des enregistrements de sources différentes, normalisez d'abord les étiquettes des deux côtés vers une même forme de valeur.
Dans l'exemple, deux éléments focaux ensemblistes créés indépendamment sont égaux, ce qui permet d'utiliser l'un pour rechercher les enregistrements écrits avec l'autre.
Si un côté utilise la chaîne A et l'autre un ensemble contenant seulement A, normalisez d'abord la représentation.

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A'}) == Element({'A'})
True

```

## Vérifier les clés de dictionnaire dans différents ordres de saisie {#usage-dstz.core.atom.Item.\_\_hash\_\_}

[`Item.__hash__` · Voir le principe et les paramètres](../../../api/core/atom.md#dstz.core.atom.Item.__hash__)

Deux enregistrements peuvent lister les mêmes candidats dans des ordres différents ; lors de la construction d'un index, enveloppez-les en éléments focaux ensemblistes.
L'exemple renvoie True, ce qui montre que l'inversion de l'ordre de saisie donne le même hachage.
Deux hachages égaux peuvent encore entrer en collision ; pour décider de l'égalité d'éléments focaux, utilisez la comparaison d'égalité.

```pycon
>>> from dstz.core.atom import Element
>>> hash(Element({'A', 'B'})) == hash(Element({'B', 'A'}))
True

```

## Distinguer un ensemble de candidats d'une liste ordonnée de candidats {#usage-dstz.core.atom.Element}

[`Element` · Voir le principe et les paramètres](../../../api/core/atom.md#dstz.core.atom.Element)

Utilisez un ensemble lorsque l'on sait seulement que la réponse est entre A et B, et un tuple lorsqu'il faut enregistrer l'ordre des candidats.
Dans l'exemple, échanger les membres laisse égaux les éléments focaux ensemblistes mais rend différents les éléments focaux de permutation.
Avant de construire une distribution, déterminez si la tâche doit conserver l'ordre.

```pycon
>>> from dstz.core.atom import Element
>>> Element({'A', 'B'}) == Element({'B', 'A'})
True
>>> Element(('A', 'B')) == Element(('B', 'A'))
False

```

## Enregistrer un classement existant comme élément focal de permutation {#usage-dstz.core.atom.Element.\_\_init\_\_}

[`Element.__init__` · Voir le principe et les paramètres](../../../api/core/atom.md#dstz.core.atom.Element.__init__)

Disposez le classement en tuple dans l'ordre avant de le passer au constructeur, pour qu'un ensemble ne perde pas les rangs.
Le tuple relu place encore B avant A.
Si un ensemble mutable est utilisé, ne modifiez jamais l'ensemble en place après avoir utilisé l'élément comme clé.

```pycon
>>> from dstz.core.atom import Element
>>> Element(('B', 'A')).value
('B', 'A')

```

## Diagnostiquer pourquoi des informations supplémentaires n'affectent pas la déduplication {#usage-dstz.core.atom.Element.idattr}

[`Element.idattr` · Voir le principe et les paramètres](../../../api/core/atom.md#dstz.core.atom.Element.idattr)

Après avoir attaché une remarque à un élément, si deux enregistrements fusionnent encore dans la même clé, consultez les champs utilisés pour la comparaison.
La liste de l'exemple ne contient que value, ce qui montre que deux éléments de même type restent égaux quand leur valeur est identique, même si leurs remarques diffèrent.

```pycon
>>> from dstz.core.atom import Element
>>> Element(1).idattr
['value']

```

## Afficher une étiquette météo dans une légende {#usage-dstz.core.atom.Element.\_\_str\_\_}

[`Element.__str__` · Voir le principe et les paramètres](../../../api/core/atom.md#dstz.core.atom.Element.__str__)

Pour afficher une classe prédite, convertissez l'élément en texte avant de le passer à la légende.
L'exemple donne rain, sans le nom de la classe d'enveloppe.
Un texte de même nom peut provenir de types différents ; conservez l'élément d'origine lors d'une recherche de poids ultérieure.

```pycon
>>> from dstz.core.atom import Element
>>> str(Element('rain'))
'rain'

```

## Reconnaître l'ordre d'une permutation dans la sortie de débogage {#usage-dstz.core.atom.Element.\_\_repr\_\_}

[`Element.__repr__` · Voir le principe et les paramètres](../../../api/core/atom.md#dstz.core.atom.Element.__repr__)

Pour inspecter un lot de permutations, regardez d'abord comment un élément isolé s'affiche dans un conteneur.
Les parenthèses et la virgule de l'exemple montrent que le tuple sous-jacent place 2 avant 1.
Pour reconstruire des objets à partir d'enregistrements, utilisez une interface de sérialisation des preuves pour conserver le type.

```pycon
>>> from dstz.core.atom import Element
>>> repr(Element((2, 1)))
'(2, 1)'

```

## Compter combien de candidats contient un élément focal ensembliste {#usage-dstz.core.atom.Element.\_\_len\_\_}

[`Element.__len__` · Voir le principe et les paramètres](../../../api/core/atom.md#dstz.core.atom.Element.__len__)

Si vous vous apprêtez à répartir une masse également entre les candidats, représentez d'abord les candidats par un ensemble puis vérifiez la longueur de l'élément.
Le 2 de l'exemple indique que rouge et bleu occupent chacun une place.
La longueur de l'ensemble vide est nulle ; traitez le conflit avant la répartition égale.

```pycon
>>> from dstz.core.atom import Element
>>> len(Element({'red', 'blue'}))
2

```

## Lire les étiquettes d'une permutation une à une dans leur ordre d'origine {#usage-dstz.core.atom.Element.\_\_iter\_\_}

[`Element.__iter__` · Voir le principe et les paramètres](../../../api/core/atom.md#dstz.core.atom.Element.__iter__)

Pour traiter successivement un classement de couleurs, placez les couleurs dans un tuple puis parcourez l'élément.
L'exemple lit red puis blue dans l'ordre d'origine, tandis qu'une chaîne et un entier donnent une liste vide.
Pour lire une étiquette isolée, accédez directement à value, afin de ne pas prendre par erreur un scalaire pour un élément focal vide.

```pycon
>>> from dstz.core.atom import Element
>>> list(Element(('red', 'blue')))
['red', 'blue']
>>> list(Element('AB')), list(Element(3))
([], [])

```

## Compter les atomes distincts couverts par des étiquettes {#usage-dstz.core.atom.atom_set}

[`atom_set` · Voir le principe et les paramètres](../../../api/core/atom.md#dstz.core.atom.atom_set)

Pour savoir quelles catégories apparaissent dans plusieurs enregistrements, extrayez d'abord les atomes de chaque valeur, puis prenez l'union.
L'exemple renvoie True, ce qui montre que red participe comme étiquette complète.
Si les rangs doivent aussi être comparés, conservez en plus la permutation d'origine, car la conversion perd l'ordre.

```pycon
>>> from dstz.core.atom import atom_set
>>> atom_set('red') == {'red'}
True

```
