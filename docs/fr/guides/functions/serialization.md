# Enregistrer et charger des preuves

[`dstz.serialization` API](../../api/serialization.md)

## Enregistrer une distribution vide sous forme de texte lisible {#usage-dstz.serialization.dumps}

[`dumps` · Voir le principe et les paramètres](../../api/serialization.md#dstz.serialization.dumps)

Avant de recevoir des observations, on peut enregistrer une distribution vide pour continuer à ajouter des enregistrements à la lecture suivante.
Dans l'exemple, le numéro de version vaut 1 et le tableau d'enregistrements est vide, ce qui indique qu'aucun élément focal n'a été écrit.
Pour enregistrer dans un fichier, écrivez la chaîne renvoyée en UTF-8.

```pycon
>>> from dstz.core.distribution import Evidence
>>> from dstz.serialization import dumps
>>> dumps(Evidence())
'{"version":1,"records":[]}'

```

## Lire une évidence externe et vérifier le poids d'une entrée {#usage-dstz.serialization.loads}

[`loads` · Voir le principe et les paramètres](../../api/serialization.md#dstz.serialization.loads)

Après réception d'un fichier d'évidence, lisez d'abord tout le texte en UTF-8, puis passez-le à l'analyseur.
L'exemple retrouve 0.5 pour l'étiquette chaîne 甲, ce qui montre que le poids d'origine est conservé.
Pour l'utiliser comme allocation de probabilité complète, il faut encore vérifier la moitié de masse manquante.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.serialization import loads
>>> loads('{"version":1,"records":[["甲",0.5]]}')[Element('甲')]
0.5

```

## Implémentation interne

Ces fonctions auxiliaires sont fournies pour la lecture du code source et le débogage.

### Restaurer une étiquette composée utilisable comme clé de dictionnaire {#usage-dstz.serialization._label}

[`_label` · Voir le principe et les paramètres](../../api/serialization.md#dstz.serialization._label)

Lorsque l'on lit dans JSON une étiquette formée d'une région et d'un numéro, activez l'option de décodage pour accepter les tableaux.
L'exemple conserve l'ordre de 甲 puis du nombre 2, et le tuple obtenu peut être placé directement dans un ensemble.
Pour l'écriture en sens inverse, passez un tuple et conservez l'option par défaut.

```pycon
>>> from dstz.serialization import _label
>>> _label(['甲', 2], decoding=True)
('甲', 2)

```

### Vérifier la représentation d'un élément focal non ordonné avant l'écriture {#usage-dstz.serialization._encode}

[`_encode` · Voir le principe et les paramètres](../../api/serialization.md#dstz.serialization._encode)

Pour comparer deux enregistrements exportés, on peut d'abord vérifier comment un ensemble devient un objet à marqueur de type.
Dans l'exemple, les deux nombres saisis apparaissent sous le champ set, triés en 1, 2 selon le texte encodé.
Le tri textuel de nombres à plusieurs chiffres peut différer du tri numérique.

```pycon
>>> from dstz.serialization import _encode
>>> _encode({2, 1})
{'set': [1, 2]}

```

### Détecter les noms de champs répétés pendant l'analyse {#usage-dstz.serialization._object}

[`_object` · Voir le principe et les paramètres](../../api/serialization.md#dstz.serialization._object)

Pour examiner un JSON externe, demandez d'abord à l'analyseur de conserver les paires de champs d'origine, pour éviter qu'un champ homonyme soit écrasé par la valeur suivante.
Dans l'exemple, le champ version n'apparaît qu'une fois, il peut donc être restauré en dictionnaire.
En cas de répétition, une erreur est levée même si les deux occurrences valent 1.

```pycon
>>> from dstz.serialization import _object
>>> _object([('version', 1)])
{'version': 1}

```

### Restaurer des membres d'ensemble à partir de tableaux imbriqués {#usage-dstz.serialization._members}

[`_members` · Voir le principe et les paramètres](../../api/serialization.md#dstz.serialization._members)

Lors de la lecture d'étiquettes d'un espace produit, le tableau externe énumère les membres et le tableau interne représente une étiquette composée.
L'exemple ne restaure qu'un seul tuple composé de 1 et 2.
Pour représenter deux atomes indépendants, placez-les côte à côte dans le tableau externe.

```pycon
>>> from dstz.serialization import _members
>>> _members([[1, 2]])
{(1, 2)}

```
