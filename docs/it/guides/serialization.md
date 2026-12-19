# Salvare e recuperare l'evidenza con JSON

## Salvare una valutazione

Supponiamo di dover passare a un altro programma i due giudizi sul tempo meteorologico. `dumps` restituisce una stringa e il destinatario usa `loads` per recuperare l'evidenza. Le etichette cinesi sono direttamente leggibili.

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

Ogni record salva solo gli elementi focali già forniti e pesi in virgola mobile finiti. I pesi nulli, negativi e maggiori di 1 si conservano così come sono; le voci mancanti non vengono aggiunte e non si esegue alcuna normalizzazione. Prima di usarli come assegnazione di probabilità, verificare intervallo e somma secondo i requisiti dell'applicazione.

## Scrivere su file e poi rileggere

Salvare il testo in UTF-8. La directory temporanea seguente viene rimossa automaticamente all'uscita dal blocco `with`.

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

## Distinguere scalari, insiemi, permutazioni e grafi

Nella versione 1 `records` è un vettore di record `[elemento focale, peso]`. Uno scalare può essere una stringa, un intero o un numero in virgola mobile finito. I vettori rappresentano tuple ordinate, gli oggetti con campo `set` rappresentano insiemi, e i vettori dentro un insieme rappresentano atomi tupla di una cornice prodotto. `set` e `frozenset` vengono riletti entrambi come `set`. I grafi salvano separatamente i vertici `vertices` e gli archi diretti `edges`, così anche i vertici isolati vengono conservati. I grafi con caratteristiche salvano anche un vettore `features`, con voci `[vertice, valore]`. Interi a tre valori e misure continue si rileggono insieme.

```pycon
>>> from dstz import Graph
>>> route = Graph(['甲', '乙', '丙'], [('乙', '甲')])
>>> choices = Evidence({Element('甲'): 0.1, Element({'甲'}): 0.2, Element(('乙', '甲')): 0.3, Element(route): 0.4})
>>> loads(dumps(choices)) == choices
True

```

In lettura, una versione sconosciuta, elementi focali duplicati, valori non finiti o un grafo illegale generano `ValueError`. Le etichette stringa devono essere codificabili in UTF-8. Nel JSON scritto a mano, usare pesi in virgola mobile come `1.0`. Per i dettagli del formato vedere [serialization](../api/serialization.md).
