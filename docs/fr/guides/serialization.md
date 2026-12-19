# Enregistrer et restaurer une preuve avec JSON

## Enregistrer un jugement

Supposons qu'il faille transmettre deux jugements sur la météo à un autre programme. `dumps` renvoie une chaîne, et le destinataire restaure la preuve avec `loads`. Les étiquettes chinoises restent directement lisibles.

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

Chaque enregistrement ne stocke que les éléments focaux déjà donnés et des poids flottants finis. Les poids nuls, négatifs ou supérieurs à 1 sont conservés tels quels ; les entrées manquantes ne sont pas complétées et aucune normalisation n'est effectuée. Avant d'utiliser le résultat comme affectation de probabilité, vérifiez la plage et la somme selon les besoins de l'application.

## Écrire dans un fichier puis relire

Enregistrez le texte en UTF-8. Le répertoire temporaire ci-dessous est supprimé automatiquement à la sortie du bloc `with`.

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

## Distinguer scalaires, ensembles, permutations et graphes

En version 1, `records` est un tableau d'enregistrements `[élément focal, poids]`. Un scalaire peut être une chaîne, un entier ou un flottant fini. Un tableau représente un tuple ordonné, un objet avec un champ `set` représente un ensemble, et un tableau à l'intérieur d'un ensemble représente un atome tuple d'un cadre produit. `set` et `frozenset` se relisent tous deux comme `set`. Un graphe stocke séparément ses sommets `vertices` et ses arêtes orientées `edges`, ce qui conserve aussi les sommets isolés. Un graphe avec caractéristiques stocke en plus un tableau `features`, dont chaque entrée est `[sommet, valeur]`. Entiers à trois valeurs et mesures continues peuvent être relus ensemble.

```pycon
>>> from dstz import Graph
>>> route = Graph(['甲', '乙', '丙'], [('乙', '甲')])
>>> choices = Evidence({Element('甲'): 0.1, Element({'甲'}): 0.2, Element(('乙', '甲')): 0.3, Element(route): 0.4})
>>> loads(dumps(choices)) == choices
True

```

À la lecture, une version inconnue, des éléments focaux en double, des valeurs non finies ou un graphe invalide lèvent `ValueError`. Les étiquettes de chaîne doivent être encodables en UTF-8. Pour écrire du JSON à la main, utilisez des poids flottants comme `1.0`. Pour les détails du format, voir [serialization](../api/serialization.md).
