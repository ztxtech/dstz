---
title: Addestrare modelli di classificazione e regressione evidentiali con PyTorch
description: Usare DSTZ e PyTorch per prevedere se piove e la quantità di pioggia, addestrare una testa di classificazione evidentiale, fondere due viste e stimare l'incertezza di previsione dall'output del modello di regressione.
image: assets/forecast-density.png
---

# Addestrare modelli di classificazione e regressione evidentiali

Continuando l'esempio delle [previsioni meteo](evidence.md). Ora la stazione meteorologica fornisce un insieme di letture dei sensori e addestriamo una rete a prevedere se pioverà. Il modello deve indicare il supporto per ciascuna classe e anche lasciare spazio a ciò che non riesce a distinguere.

Eseguendo `python -m pip install -e '.[edl,torch,jax]'` dalla radice del repository si possono eseguire tutti gli esempi di questa pagina; si consiglia Python 3.12. Il calcolo con tensori PyTorch richiede solo `.[torch]`. Le funzioni speciali negli esempi NumPy e la lettura dei dati MAT richiedono SciPy; per riprodurre da solo l'esperimento a sei viste installa `.[edl,torch]`.

## Una stessa probabilità prevista può corrispondere a evidenze diverse

La rete restituisce un numero non negativo `e` per ogni classe. Con un tasso di base uniforme, aggiungendo a ciascuna delle K classi un prior unitario si ottiene la concentrazione `α = e + 1`. L'intensità totale `S = sum(α)` determina quanta massa resta all'insieme completo.

```pycon
>>> from dstz import Element, ds_rule, edl, use_backend
>>> from dstz.evpiece import pignistic_probability_transformation
>>> opinion = edl.dirichlet([2, 0])
>>> opinion.alpha.tolist(), opinion.probability.tolist()
([3.0, 1.0], [0.75, 0.25])
>>> opinion.belief.tolist(), opinion.uncertainty.tolist()
([0.5, 0.0], [0.5])
>>> stronger = edl.dirichlet([8, 2])
>>> stronger.probability.tolist(), round(stronger.uncertainty.item(), 3)
([0.75, 0.25], 0.167)

```

Entrambe le previsioni danno una probabilità del 75% di pioggia. La prima evidenza lascia metà della sua massa all'insieme completo, la seconda solo un sesto. Conservare solo la probabilità perde questa distinzione.

[![Beta(3, 1) e Beta(9, 3) hanno la stessa media 0.75. La seconda distribuzione è più concentrata.](../assets/forecast-density.png){ .lesson-figure }](../assets/forecast-density.png)

Nel caso binario, prendendo l'unica componente della probabilità di pioggia se ne può disegnare la densità con una distribuzione Beta. La linea tratteggiata indica la media comune alle due previsioni.

| Quantità | Formula | Dove si usa |
| --- | --- | --- |
| Massa su una singola classe `belief` | `e / S` | La parte che supporta una classe |
| Massa sull'insieme completo `uncertainty` | `K / S` | La parte non ancora assegnata a nessuna classe |
| Probabilità prevista `probability` | `α / S` | La decisione dopo aver ripartito uniformemente la massa dell'insieme completo |

## Collegarsi alla DST classica

Un secondo dispositivo indipendente restituisce `[0, 2]` e propende per il non pioggia. Si convertono le evidenze dei due dispositivi in assegnazioni di massa e poi si applica la combinazione di Dempster.

```pycon
>>> classes = ["rain", "dry"]
>>> first = edl.to_evidence([2, 0], classes)
>>> first[Element({"rain"})], first[Element(set(classes))]
(0.5, 0.5)
>>> second = edl.to_evidence([0, 2], classes)
>>> result = ds_rule(first, second)
>>> round(result[Element(set(classes))], 4)
0.3333
>>> pignistic_probability_transformation(result)[Element("rain")]
0.5

```

Le due opinioni sono opposte e la massa di conflitto è `0.5 × 0.5 = 0.25`. Gli altri tre elementi focali ricevono un terzo ciascuno. Si possono visualizzare gli intervalli con `plot_evidence(result)`. Se vuoi che elementi focali grafo esprimano archi o percorsi causali, devi fornire a parte gli archi e le operazioni sui grafi; i punteggi di classificazione non contengono queste informazioni.

## Addestrare una testa di classificazione con PyTorch

`classification_loss` richiede **evidenza non negativa** ed etichette one-hot della stessa forma. Si applica Softplus all'output grezzo della rete. Il valore restituito conserva la dimensione del batch; è chi chiama a decidere come aggregarlo.

```pycon
>>> import torch
>>> from torch.nn.functional import softplus
>>> readings = torch.tensor([[1.0], [-1.0]], dtype=torch.float64)
>>> labels = torch.tensor([[1, 0], [0, 1]])
>>> head = torch.nn.Linear(1, 2, bias=False, dtype=torch.float64)
>>> _ = torch.nn.init.zeros_(head.weight)
>>> optimizer = torch.optim.SGD(head.parameters(), lr=0.1)
>>> with use_backend("torch"):
...     optimizer.zero_grad()
...     loss = edl.classification_loss(softplus(head(readings)), labels, kl_weight=0.1).mean()
...     loss.backward()
...     optimizer.step()
...     updated = edl.classification_loss(softplus(head(readings)), labels, kl_weight=0.1).mean()
...     print(updated.item() < loss.item())
True

```

`kind="mse"` è l'errore quadratico atteso che include la varianza di previsione, `"log"` è la log-verosimiglianza marginale negativa, `"digamma"` è l'entropia incrociata attesa. Se ne sceglie uno dei tre. `kl_weight` vale 0 per impostazione predefinita. Passando `min(1.0, epoch / 10)` si aumenta gradualmente la penalità sull'evidenza per la classe sbagliata nei primi dieci cicli. Verificare che la perdita diminuisca in un passo controlla il collegamento dei gradienti; la capacità di generalizzare va misurata separatamente su dati tenuti fuori.

## Addestrare due viste insieme

Si impilano le evidenze di sensori diversi come `(..., viste, classi)`, con lo stesso ordine di classi in tutte le viste. `fuse_views` usa solo le singole classi e l'insieme completo, evitando l'enumerazione dell'insieme delle parti. Con due viste calcola per ogni classe `e₁ + e₂ + e₁ e₂ / K`, che si ricava dal rapporto tra la massa delle classi singole e quella dell'insieme completo dopo la combinazione di Dempster.

```pycon
>>> views = [[2, 0], [0, 2]]
>>> fused = edl.fuse_views(views)
>>> fused.tolist(), edl.dirichlet(fused).probability.tolist()
([2.0, 2.0], [0.5, 0.5])
>>> edl.to_evidence(fused, classes) == result
True
>>> with use_backend("torch"):
...     batch = torch.tensor([views], dtype=torch.float64, requires_grad=True)
...     objective = edl.multiview_loss(batch, [[1, 0]], kl_weight=0.2)
...     objective.mean().backward()
...     print(batch.grad.shape == batch.shape)
True

```

`multiview_loss` somma il rischio `digamma` di ciascuna vista e del risultato fuso con una regolarizzazione KL. L'input dovrebbe essere costituito da misure diverse sugli stessi campioni. Se si duplica due volte l'output di uno stesso dispositivo, la combinazione di Dempster conta due volte il supporto. Per fonti che possono sovrapporsi, in fase di inferenza si può confrontare la [congiunzione cauta](evidence.md).

### Eseguire un addestramento sulle cifre manoscritte a sei viste

Scarica il [file MAT originale dal repository degli autori TMC](https://github.com/hanmenghan/TMC/blob/a3272b8746861c76a3461943b5eee51df5b5a8fe/TMC%20ICLR/datasets/handwritten_6views.mat), poi esegui dalla radice del repository il comando qui sotto, sostituendo l'ultimo argomento con il percorso del file. Lo script verifica il digest dei dati; i dati non sono distribuiti con il pacchetto.

```bash
OMP_NUM_THREADS=1 python -m example.multiview /path/to/handwritten_6views.mat
```

I sei gruppi di caratteristiche provengono dalla stessa cifra. Ogni gruppo usa un livello lineare e Softplus per produrre l'evidenza per dieci classi. Al termine dell'esecuzione, `accuracy` è la frazione di previsioni corrette, `uncertainty` è la massa media dell'insieme completo e `brier` misura l'errore quadratico tra probabilità previste ed etichette vere. La suddivisione dei dati, il preprocessing e una serie di risultati di confronto sono in [Validazione degli algoritmi e riproduzione](../development/validation.md).

## Una testa di regressione prevede la pioggia caduta

Si sostituisce la testa di classificazione con quattro output e si passano per `nig_parameters` per ottenere i parametri della normale-inversa-gamma `(γ, ν, α, β)`. `γ` è la media prevista, `ν` è il peso di precisione di quella media, mentre `α` e `β` sono rispettivamente la forma e la scala della distribuzione inversa gamma. Si richiede `ν > 0`, `α > 1` e `β > 0`.

```pycon
>>> params = [0, 1, 2, 1]
>>> estimate = edl.regression_prediction(params)
>>> float(estimate.mean), float(estimate.aleatoric), float(estimate.epistemic)
(0.0, 1.0, 1.0)
>>> round(float(edl.regression_loss(params, 0)), 6)
0.980829
>>> regression = torch.nn.Linear(1, 4, bias=False, dtype=torch.float64)
>>> _ = torch.nn.init.constant_(regression.weight, 0.2)
>>> optimizer = torch.optim.SGD(regression.parameters(), lr=0.01)
>>> with use_backend("torch"):
...     optimizer.zero_grad()
...     parameters = edl.nig_parameters(regression(readings))
...     loss = edl.regression_loss(parameters, [1.0, 0.0], regularization=0.1).mean()
...     loss.backward()
...     optimizer.step()
...     print(bool(torch.isfinite(regression.weight.grad).all()))
True

```

Nel primo esempio l'obiettivo coincide esattamente con la media, la regolarizzazione dell'errore è zero e la log-verosimiglianza negativa di Student t è `ln(8/3)`. Se l'unità è il millimetro, la varianza del rumore dei dati `β / (α − 1)` e la varianza a posteriori della media `β / (ν (α − 1))` valgono entrambe 1 millimetro quadro, e la varianza di previsione è 2 millimetri quadri. Una stessa densità di previsione può derivare da combinazioni diverse di parametri. In un'applicazione reale si deve anche verificare la copertura degli intervalli di previsione; non basta che questi due valori dicano che il modello è calibrato.

## Passare a JAX, o sostituire la testa di classificazione con prototipi

```pycon
>>> import jax
>>> import jax.numpy as jnp
>>> with use_backend("jax"):
...     gradient = jax.jit(jax.grad(lambda values: edl.classification_loss(values, [1, 0])))
...     derivative = gradient(jnp.array([0.3, 0.7]))
...     print(derivative.shape, bool(jnp.isfinite(derivative).all()))
(2,) True
>>> from dstz.enn import prototype_masses
>>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
[0.5, 0.0, 0.5]

```

`prototype_masses` attenua il supporto in base alla distanza tra ogni campione e ogni prototipo, poi fonde il tutto con la regola di Dempster. L'output qui sopra è già una massa: i primi due elementi vanno alle due classi, l'ultimo all'insieme completo. L'ultimo asse dell'array ha lunghezza `K + 1`, con un significato diverso rispetto ai `K` valori di evidenza della testa di classificazione e ai `2**K` componenti dell'insieme delle parti completo.

Durante l'addestramento si mantengono i tensori. `to_evidence` converte un singolo campione in float Python, adatto all'interpretazione e alla decisione dopo l'addestramento. Con la compilazione JAX i valori non validi si propagano come `NaN`, quindi conviene controllare gli input al punto di ingresso dei dati. Per i paper, il codice degli autori e l'ambito di implementazione di questo pacchetto vedi [Algoritmi e fonti](../development/validation.md).

## Quando non ci sono etichette di classe

Il clustering C-means evidentiale (ECM) permette di assegnare un campione a un insieme formato da più cluster. Mettendo i due centri iniziali in 0 e 2, il campione intermedio 1 si trova esattamente sulla media dei due centri.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> fit = evidential_cmeans([[0], [1], [2]], [[0], [2]])
>>> fit.converged, fit.masses[1].tolist()
(True, [0.0, 0.0, 0.0, 1.0])
>>> middle = from_mass_vector(fit.masses[1], ["left", "right"])
>>> middle[Element({"left", "right"})]
1.0

```

Tutta la massa di questo campione sta sull'elemento focale composto. La prima colonna è l'insieme vuoto e rappresenta la parte di outlier. Più `delta` è grande, più alto è il costo di assegnare massa all'insieme vuoto. L'ECM sull'insieme delle parti completo memorizza `2**numero di cluster` valori per campione e si adatta a pochi cluster. Su dati reali si dovrebbero confrontare più centri iniziali e giudicare il risultato insieme a `objective` e `converged`.
