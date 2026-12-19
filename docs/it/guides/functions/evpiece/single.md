# Sconto e conversione in probabilità

[`dstz.evpiece.single` API](../../../api/evpiece/single.md)

## Distribuire il supporto di eventi compositi tra singole classi {#usage-dstz.evpiece.single.pignistic_probability_transformation}

[`pignistic_probability_transformation` · Vedi principio e parametri](../../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation)

Quando si deve calcolare il guadagno atteso per ogni classe, si può prima dividere equamente la massa degli elementi focali compositi tra i membri.
Nel primo esempio A ha già 0.4 e riceve altri 0.3, quindi A e B ottengono rispettivamente 0.7 e 0.3.
Il secondo esempio esclude prima il conflitto di 0.8; A occupa 1.0 della parte restante. Nel riportare il risultato bisogna indicare anche quanto conflitto è stato escluso.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import pignistic_probability_transformation
>>> ev = Evidence({Element({'A'}): 0.4, Element({'A', 'B'}): 0.6})
>>> {str(k): round(v, 2) for k, v in pignistic_probability_transformation(ev).items()}
{'A': 0.7, 'B': 0.3}
>>> source = Evidence({Element(set()): 0.8, Element('A'): 0.2})
>>> pignistic_probability_transformation(source, normalize_conflict=True)[Element('A')]
1.0

```

## Riordinare le classi comparse nei rapporti esistenti {#usage-dstz.evpiece.single.get_fod}

[`get_fod` · Vedi principio e parametri](../../../api/evpiece/single.md#dstz.evpiece.single.get_fod)

Al momento dell'importazione dei dati, controlla prima se le classi composite sono rappresentate con insiemi. Nell'esempio l'insieme fornisce due classi A e B, mentre la stringa AB fornisce una sola classe. Se il catalogo applicativo ha classi mai comparse, le operazioni successive che richiedono la cornice completa devono usare direttamente il catalogo.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import get_fod
>>> sorted(get_fod(Evidence({Element({'A', 'B'}): 1.0})))
['A', 'B']
>>> sorted(get_fod(Evidence({Element('AB'): 1.0})))
['AB']

```

## Ridurre il supporto puntuale in base all'affidabilità della fonte {#usage-dstz.evpiece.single.shafer_discounting}

[`shafer_discounting` · Vedi principio e parametri](../../../api/evpiece/single.md#dstz.evpiece.single.shafer_discounting)

Se si decide di conservare l'ottanta percento del supporto di una fonte, si imposta l'affidabilità a 0.8 e si controlla che l'insieme completo contenga tutte le classi possibili.
Nell'esempio A scende da 0.6 a 0.48; la massa preesistente dell'insieme completo, scalata, più 0.2 dà infine 0.52.
La parte aggiunta indica che la classe non è ancora determinata e non può essere attribuita tutta a B.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import shafer_discounting
>>> ev = Evidence({Element({'A'}): 0.6, Element({'A', 'B'}): 0.4})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in shafer_discounting(ev, 0.8).items())
[(['A'], 0.48), (['A', 'B'], 0.52)]

```

## Vedere quanto supporto compatibile riceve ogni classe {#usage-dstz.evpiece.single.contour_transformation}

[`contour_transformation` · Vedi principio e parametri](../../../api/evpiece/single.md#dstz.evpiece.single.contour_transformation)

Per scartare le classi già escluse da un rapporto si può esaminare la plausibilità puntuale una per una.
Nell'esempio il rapporto supporta solo il rosso; interrogando l'insieme singleton contenente red si ottiene 1.0.
Se più classi compaiono nello stesso elemento focale, le letture possono essere alte contemporaneamente e non vanno sommate come probabilità totale.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import contour_transformation
>>> contour_transformation(Evidence({Element('red'): 1.0}))[Element({'red'})]
1.0

```

## Ripartire la probabilità in proporzione al supporto compatibile di ciascuna classe {#usage-dstz.evpiece.single.plausibility_transformation}

[`plausibility_transformation` · Vedi principio e parametri](../../../api/evpiece/single.md#dstz.evpiece.single.plausibility_transformation)

Quando si vuole che un elemento focale composito contribuisca con pieno supporto a ogni membro, si calcolano prima le plausibilità puntuali e poi si normalizza tutto insieme.
Nell'esempio la plausibilità di A è 1 e quella di B è 0.5, quindi la probabilità di A è circa 0.667.
Nell'accesso si usa la chiave con lo scalare A incapsulato, diversa dalla chiave a insieme usata per interrogare la funzione di contorno.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import plausibility_transformation
>>> source = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> round(plausibility_transformation(source)[Element('A')], 3)
0.667

```

## Confrontare i pesi dopo la trasformazione di elementi focali di dimensioni diverse {#usage-dstz.evpiece.single.temperature_transformation}

[`temperature_transformation` · Vedi principio e parametri](../../../api/evpiece/single.md#dstz.evpiece.single.temperature_transformation)

Quando la massa di un elemento singolo e quella di un elemento composito sono uguali e si vuole valorizzare l'elemento focale con supporto più concentrato dopo la ripartizione sul numero di sottoinsiemi, si può scegliere un esponente maggiore di 1.
Nell'esempio i due elementi focali occupano inizialmente metà ciascuno; con esponente 2 il singolo A occupa 0.75 e l'elemento composito 0.25.
Qui 0.75 è ancora una massa di elemento focale; per una probabilità di classificazione serve ancora una trasformazione di probabilità.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.single import temperature_transformation
>>> ev = Evidence({Element({'A'}): 0.5, Element({'A', 'B'}): 0.5})
>>> sorted((sorted(k.value), round(v, 2)) for k, v in temperature_transformation(ev, 2.0).items())
[(['A'], 0.75), (['A', 'B'], 0.25)]

```

## Calcolare la plausibilità di una proposizione da registrazioni a tre valori {#usage-dstz.evpiece.single.ternary_mass}

[`ternary_mass` · Vedi principio e parametri](../../../api/evpiece/single.md#dstz.evpiece.single.ternary_mass)

Ogni registrazione usa lo stesso insieme di vertici e assegna a ciascuno vero, falso o semivero. Prima si proiettano queste registrazioni su insiemi,
poi si cumula con `pl` la massa che interseca la proposizione bersaglio. Entrambe le righe seguenti non escludono A.

```pycon
>>> from dstz import Element, Evidence, Graph, pl
>>> from dstz.evpiece import ternary_mass
>>> both = Graph('AB', features={'A': 1, 'B': 1})
>>> missing = Graph('AB', features={'A': 0, 'B': 1})
>>> projected = ternary_mass(Evidence({Element(both): 0.4, Element(missing): 0.6}))
>>> pl(Element('A'), projected)
1.0

```
