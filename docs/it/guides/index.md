---
title: Installare DSTZ e fondere due evidenze in Python
description: Installare DSTZ con pip ed eseguire il primo esempio di fusione di evidenze. Installare su richiesta le estensioni per grafici, addestramento con PyTorch e differenziazione automatica con JAX.
---

# Installazione e avvio rapido

Se sai già quale problema devi risolvere, puoi consultare direttamente [l'uso per attività](functions/index.md).
Per esempio, per capire quanto due dispositivi sono in disaccordo, puoi iniziare da [come calcolare il conflitto](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.conjunctive_rule),
e poi passare dall'esempio alla corrispondente API per consultare formule, parametri e valori restituiti.

## Installazione

La versione pubblicata si installa con `python -m pip install dstz`. Questa guida è allineata al codice sorgente del repository; per eseguire tutte le funzionalità nuove installa la versione corrente dalla radice del repository.

```bash
git clone https://github.com/ztxtech/dstz.git
cd dstz
python -m pip install -e .
```

Il pacchetto di base richiede Python 3.9 o superiore e NumPy. Le estensioni `plot`, `edl` e `torch` supportano anche Python 3.9 o superiore; l'estensione `jax` installa JAX 0.8.1 o superiore, che richiede Python 3.11 o superiore. Per eseguire tutti i tutorial si raccomanda Python 3.12, installando le estensioni secondo necessità.

| Uso | Python minimo | Comando di installazione |
| --- | --- | --- |
| Disegnare ed esportare grafici di evidenza | 3.9 | `python -m pip install -e '.[plot]'` |
| Calcolare perdite con funzioni speciali tramite NumPy | 3.9 | `python -m pip install -e '.[edl]'` |
| Addestramento con PyTorch e lettura dei dati MAT a sei viste | 3.9 | `python -m pip install -e '.[torch,edl]'` |
| Array JAX e differenziazione automatica | 3.11 | `python -m pip install -e '.[jax]'` |
| Eseguire tutti gli esempi di questa sezione | 3.11 | `python -m pip install -e '.[plot,edl,torch,jax]'` |

## Prima fusione

Il radar assegna massa 0.6 alla pioggia e lascia allo spazio dei due esiti il restante 0.4. La stazione a terra ha massa 0.3 a supporto del non pioggia. Per prima cosa, vediamo quanto conflitto c'è tra le due previsioni.

[![I rapporti di radar e stazione si sovrappongono in quattro modi. Pioggia e non pioggia confliggono con massa 0.18.](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

```pycon
>>> from dstz import Element, Evidence, bel, ds_rule, pl
>>> from dstz.evpiece import conflict_mass
>>> rain, dry = Element({"雨"}), Element({"晴"})
>>> sky = Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conflict_mass(radar, station), 2)
0.18
>>> forecast = ds_rule(radar, station)
>>> round(bel(rain, forecast), 4), round(pl(rain, forecast), 4)
(0.5122, 0.8537)

```

Quando le due fonti sono indipendenti, si può usare la regola di Dempster per dividere le masse non nulle per `1 − 0.18`. Dopo la fusione, la massa che supporta esplicitamente la pioggia è 0.5122. Includendo anche i casi in cui la pioggia non è ancora esclusa, il limite superiore arriva a 0.8537.

## Leggere l'API accanto all'esempio

Dall'[uso dei due rapporti indipendenti](functions/evpiece/dual.md#usage-dstz.evpiece.dual.ds_rule) si arriva all'[API di `ds_rule`](../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule), dove si può verificare voce per voce la chiamata `forecast = ds_rule(radar, station)`.

| Cosa vuoi verificare | Quale sezione leggere | Come leggere questa chiamata |
| --- | --- | --- |
| Perché ci sono solo due argomenti? | `Parameters` | `ev1` ed `ev2` ricevono rispettivamente `radar` e `station`. `curItem` costruisce gli elementi focali con `Element` per impostazione predefinita, quindi si può omettere. |
| Il risultato si può usare direttamente come probabilità di pioggia? | `Returns` | `forecast` è una nuova `Evidence`. Con `forecast[rain]` si legge la massa di un singolo elemento focale; con `bel` e `pl` si consulta l'intervallo di supporto di un evento. |
| Perché il denominatore è 0.82? | Formula e `References` | Si sostituisce la massa di conflitto `K = 0.18` in `1 − K`. Qui entrambi gli input hanno massa totale 1. |
| E se i due dispositivi fossero completamente opposti? | `Raises` | In caso di conflitto totale il denominatore è zero e `ds_rule` solleva `ValueError`. Si può verificare prima il conflitto con `conflict_mass`. |

Quando passi ai tuoi dati, esegui prima `Examples` da solo, verifica l'output atteso sotto il prompt e poi sostituisci l'input. Cliccando “Vedi uso” torni alle note d'uso della stessa funzione.

## Continuare per attività

Per capire perché le formule sono definite in questo modo, puoi leggere [Teoria dell'evidenza pratica](tutorial/index.md). Da [Come si combinano due messaggi](tutorial/combination.md) si vede da dove vengono i quattro prodotti di massa precedenti; poi prova il caso di una stessa previsione inoltrata due volte in [Conflitto e dipendenza tra le fonti](tutorial/conflict.md).

| Cosa vuoi fare | Esempio |
| --- | --- |
| Capire Bel, Pl e BetP, confrontare la gestione del conflitto e disegnare gli intervalli | [Leggere l'evidenza da una previsione](evidence.md) |
| Passare dalla tabella delle intersezioni alla moltiplicazione elemento per elemento e combinare più rapporti in blocco | [Il metodo matriciale di Smets e la combinazione rapida](matrix.md) |
| Rappresentare ordine e connessioni, cambiare libreria di array e calcolare quantità informative | [Insiemi, permutazioni, grafi e backend numerici](structure.md) |
| Inferire lo stato della strada dal meteo, o prevedere l'istante successivo | [Inferenza multivariata e previsione dello stato](network.md) |
| Costruire evidenza dagli output di rete e addestrare modelli di classificazione, regressione e multi-vista | [Addestrare modelli di classificazione e regressione evidentiali](learning.md) |
| Salvare insiemi, permutazioni, grafi e masse nulle esplicite | [Salvare e ripristinare l'evidenza con JSON](serialization.md) |
| Allineare le convenzioni di conflitto, sconto e trasformazioni con altre librerie | [Migrare da altre librerie di evidenza](coverage.md) |
| Inviare il DOI di un paper e consultare funzioni candidate ed esempi numerici | [Richiedere la riproduzione dell'algoritmo di un paper](paper.md) |
