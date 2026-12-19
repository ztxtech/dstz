# Clustering evidenziale

[`dstz.clustering` API](../../api/clustering.md)

## Individuare campioni esattamente a metà tra due centri di cluster {#usage-dstz.clustering.ECMResult}

[`ECMResult` · Vedi principio e parametri](../../api/clustering.md#dstz.clustering.ECMResult)

Verifica prima che il clustering sia convergito, poi esamina le masse di ogni riga per sottoinsieme di cluster.
Nell'esempio seguente il campione intermedio cade esattamente nella posizione media dei due centri; l'ultima colonna vale 1, indicando che tutta la massa va all'insieme formato da questi due cluster.
Quando si deve conservare questa appartenenza ambigua, salva anche la colonna combinata, senza prendere solo il massimo delle prime due colonne di singolo cluster.

```pycon
>>> from dstz.clustering import ECMResult, evidential_cmeans
>>> result: ECMResult = evidential_cmeans([[0], [1], [2]], [[0], [2]])
>>> result.converged, result.centers.tolist()
(True, [[0.0], [2.0]])
>>> result.masses[1].tolist()
[0.0, 0.0, 0.0, 1.0]

```

## Controllare l'assegnazione del clustering con due centri noti {#usage-dstz.clustering.evidential_cmeans}

[`evidential_cmeans` · Vedi principio e parametri](../../api/clustering.md#dstz.clustering.evidential_cmeans)

Organizza prima campioni e centri iniziali in matrici con un punto per riga e una caratteristica per colonna, e scegli la distanza degli outlier in base alla scala delle caratteristiche.
Nell'esempio i due campioni coincidono ciascuno con un centro, quindi ogni riga ha massa 1 solo per il singolo cluster corrispondente.
Il primo aggiornamento non ha spostamento, l'obiettivo è zero e il flag di convergenza è vero. Se nei dati reali la massa dell'insieme vuoto è grande, controlla se la distanza degli outlier è impostata troppo piccola.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> result = evidential_cmeans([[0], [2]], [[0], [2]])
>>> result.masses.tolist()
[[0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0]]
>>> result.objective, result.iterations, result.converged
(0.0, 1, True)

```
