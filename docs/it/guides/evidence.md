---
title: Calcolare in Python la funzione di credenza Bel, la funzione di plausibilità Pl e la probabilità pignistica BetP
description: "La stazione meteorologica dà supporto 0.42 alla pioggia: perché il limite superiore può arrivare a 0.82? Calcolare e disegnare con DSTZ l'intervallo di credenza, poi confrontare il risultato della fusione quando due previsioni sono in conflitto."
image: assets/rain-bounds.png
---

# Capire l'evidenza da una previsione

Supponiamo che domani ci siano solo due possibilità: piove o non piove. La stazione meteorologica assegna 0.42 di supporto alla pioggia, 0.18 all'assenza di pioggia, e un altro 0.40 che si può solo dire appartenere a uno dei due casi. Come si deve usare quest'ultima parte?

## Conservare prima la parte ancora indeterminata

L'insieme di tutti i casi possibili si chiama **cornice di discernimento** e si indica con Ω. Ogni insieme che riceve massa positiva si chiama **elemento focale**. Scrivere `m(Ω) = 0.40` conserva separatamente la parte ancora indeterminata. Dividerla in parti uguali fra i due esiti meteorologici è un passo opzionale che si può fare più avanti, quando si prende una decisione.

```pycon
>>> from dstz import Element, Evidence, bel, pl, plot_evidence
>>> from dstz.evpiece import pignistic_probability_transformation
>>> rain = Element({"rain"})
>>> dry = Element({"dry"})
>>> sky = Element({"rain", "dry"})
>>> forecast = Evidence({rain: 0.42, dry: 0.18, sky: 0.40})
>>> round(bel(rain, forecast), 2), round(pl(rain, forecast), 2)
(0.42, 0.82)
>>> decision = pignistic_probability_transformation(forecast)
>>> round(decision[Element("rain")], 2)
0.62

```

`Bel` accumula solo la massa che supporta pienamente la pioggia, ottenendo 0.42. `Pl` conta anche lo 0.40 che non esclude la pioggia, ottenendo 0.82. La probabilità pignistica `BetP` divide in parti uguali quello 0.40, aggiungendo 0.20 alla pioggia. Qui `BetP` cade esattamente nel punto medio dell'intervallo, ma con tre o più atomi non è detto che sia così.

[![La pioggia ha credenza 0.42, plausibilità 0.82 e probabilità pignistica 0.62.](../assets/rain-bounds.png){ .lesson-figure }](../assets/rain-bounds.png)

Installare l'estensione grafica con `python -m pip install -e '.[plot]'`, poi eseguire la riga qui sotto.

```pycon
>>> figure = plot_evidence(forecast)
>>> len(figure.axes)
2

```

![Il pannello superiore mostra le masse dei tre elementi focali; quello inferiore mostra segmenti dal Bel al Pl, con rombi per BetP.](evidence.png)

Con `figure.savefig("forecast.svg")` si esporta un grafico vettoriale; si può anche cambiare il suffisso in `.pdf` o `.png`. Se si passa un risultato di congiunzione con conflitto, la figura mostra la massa dell'insieme vuoto e omette BetP. I valori di `Evidence` sono numeri in virgola mobile; per un'evidenza certa si scrive `1.0`.

## Quando due previsioni sono in conflitto, dove finisce la massa {#forecast-conflict}

Si prendono altre due fonti. Il radar dà massa 0.6 alla pioggia, la stazione a terra dà massa 0.3 all'assenza di pioggia, e entrambe danno la massa restante all'insieme completo. L'intersezione a coppie ha solo quattro termini.

[![L'area di ogni cella è uguale al prodotto delle masse delle due fonti.](../assets/intersection.png){ .lesson-figure }](../assets/intersection.png)

| Radar | Stazione a terra | Intersezione | Prodotto delle masse |
| --- | --- | --- | ---: |
| Pioggia | Assenza di pioggia | Insieme vuoto | 0.18 |
| Pioggia | Ω | Pioggia | 0.42 |
| Ω | Assenza di pioggia | Assenza di pioggia | 0.12 |
| Ω | Ω | Ω | 0.28 |

```pycon
>>> from dstz.evpiece import conjunctive_rule, ds_rule, yager_rule, pcr5_rule
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> round(conjunctive_rule(radar, station)[Element(set())], 2)
0.18
>>> for rule in (ds_rule, yager_rule, pcr5_rule):
...     fused = rule(radar, station)
...     print([round(fused[key], 4) for key in (rain, dry, sky)])
[0.5122, 0.1463, 0.3415]
[0.42, 0.12, 0.46]
[0.54, 0.18, 0.28]

```

- La regola di Dempster divide le masse non nulle per 0.82. In caso di conflitto completo non c'è massa da normalizzare e la funzione solleva `ValueError`.
- Yager assegna all'insieme completo lo 0.18 in conflitto. Se la cornice comprende anche la neve, occorre passare esplicitamente `frame={"rain", "dry", "snow"}`.
- Dubois–Prade assegna ogni coppia in conflitto all'unione di quei due elementi focali. Anche quando la cornice comprende la neve, questa coppia in conflitto va comunque solo a `{rain, dry}`.
- La PCR5 a due fonti divide 0.18 in 0.12 e 0.06 nel rapporto fra 0.6 e 0.3, e li aggiunge di nuovo ai due lati.

Se ogni rapporto ha migliaia di elementi focali, occorre ancora elencare tutte le coppie? Il [metodo matriciale e la combinazione rapida di Smets](matrix.md) usa la stessa previsione per mostrare come riscrivere l'intersezione come moltiplicazione elemento per elemento e come recuperare dal risultato questo conflitto di 0.18.

## Se in realtà le due previsioni provengono dallo stesso radar

Quando lo stesso messaggio viene inoltrato due volte, fondere direttamente come evidenze indipendenti gonfia il supporto alla pioggia da 0.6 a 0.84. La congiunzione prudente scompone prima l'evidenza in fattori di supporto semplici, poi prende il peso minore di ciascun fattore. Fondendo di nuovo lo stesso input, il risultato resta invariato.

```pycon
>>> from dstz.evpiece import canonical_weights, cautious_rule, from_canonical_weights
>>> weights = canonical_weights(radar)
>>> round(weights[rain], 2)
0.4
>>> restored = from_canonical_weights(weights, sky.value)
>>> [round(source[rain], 2) for source in (restored, ds_rule(radar, radar), cautious_rule(radar, radar))]
[0.6, 0.84, 0.6]

```

Qui il peso 0.4 indica la massa che questo fattore lascia all'insieme completo. In generale i pesi canonici possono superare 1. L'implementazione attuale richiede che i due lati siano nella stessa cornice e che entrambe le masse dell'insieme completo siano strettamente positive. La congiunzione prudente conserva il conflitto dell'insieme vuoto.

## Cambiare cornice

Se la previsione conosce solo il tempo e non ha osservato la forza del vento, si abbina ogni atomo meteorologico a tutti i livelli di vento. Questa operazione si chiama **estensione vacua**. Proiettando di nuovo sulla coordinata meteorologica si recupera la distribuzione originale.

```pycon
>>> from dstz.evpiece import vacuous_extension, marginalization, refinement, coarsening
>>> joint = vacuous_extension(forecast, {"calm", "windy"})
>>> marginalization(joint) == forecast
True
>>> mapping = {"rain": {"drizzle", "shower"}, "dry": {"dry"}}
>>> coarsening(refinement(forecast, mapping), mapping) == forecast
True

```

Nella cornice prodotto, `Element({("rain", "calm")})` indica un insieme composto da un solo atomo che è una coppia. Scrivere direttamente `Element(("rain", "calm"))` indica una permutazione ordinata, che ha un significato diverso.

## Quando si dispone solo di verosimiglianze

Supponiamo che la verosimiglianza condizionata della stessa osservazione sia 0.6 in un giorno di pioggia e 0.3 in un giorno sereno. Il teorema di Bayes generalizzato dà al singolo della pioggia la massa non normalizzata `0.6 × (1 − 0.3) = 0.42`, e all'insieme vuoto la massa `0.4 × 0.7 = 0.28`. Dopo aver conservato i termini non nulli e normalizzato, la massa del singolo della pioggia è `0.42 / 0.72`.

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> likelihoods = {"rain": 0.6, "dry": 0.3}
>>> exact = generalized_bayes(likelihoods)
>>> estimate = monte_carlo_bayes(likelihoods, 10000, seed=42)
>>> round(exact[rain], 4), round(estimate[rain], 4)
(0.5833, 0.5874)

```

Il metodo esatto enumera tutte le combinazioni di ipotesi incerte. Con una cornice grande si può campionare direttamente. Per default si estraggono solo insiemi non vuoti; passando `normalize=False` l'insieme vuoto entra anch'esso nelle frequenze. Fissare `seed` rende riproducibile un'estrazione, ma non elimina l'errore di campionamento.

## Integrazione e fusione di osservazioni su intervalli {#interval-evidence}

Supponiamo che la previsione dia un intervallo di precipitazioni possibili $[l,r]$, in millimetri. Anche gli estremi sinistro e destro sono incerti. Sia $f(l,r)$ la densità congiunta dei due estremi, in unità di per millimetro quadrato. Sul triangolo $0\leq l\leq r\leq 1$, la densità costante 2 ha integrale esattamente 1.

Per un intervallo obiettivo $[a,b]$, la credenza `bel` accumula gli intervalli interamente contenuti in esso. La formula seguente suppone che l'obiettivo si trovi nel dominio di supporto.

$$
\operatorname{Bel}([a,b])=\int_a^b\int_l^b f(l,r)\,dr\,dl.
$$

La plausibilità `pl` accumula gli intervalli con almeno un punto in comune con l'obiettivo, e la funzione comune `q` accumula gli intervalli che coprono tutto l'obiettivo. Sotto lo stesso modello di previsione, due osservazioni indipendenti si possono vedere come estrazione di una coppia di estremi ciascuna dal triangolo. Nella fusione si prende l'intersezione dei due intervalli.

```pycon
>>> from dstz import IntervalEvidence
>>> rain_range = IntervalEvidence(0, 1, lambda left, right: 2.0)
>>> round(rain_range.bel(0.25, 0.75), 7), round(rain_range.q(0.25, 0.75), 7)
(0.25, 0.125)
>>> raw = rain_range.combine(rain_range, normalize=False)
>>> round(raw.conflict, 6), round(raw.bel(0, 1), 6)
(0.333333, 0.666667)
>>> fused = rain_range.combine(rain_range)
>>> round(fused.bel(0.25, 0.75), 7), round(fused.pl(0.25, 0.75), 7)
(0.5, 0.8984375)

```

Per due osservazioni, `1/3` della massa cade sull'intersezione vuota. Per default si normalizza solo sulle intersezioni non vuote, e `conflict` registra la massa di conflitto prima della normalizzazione. In caso di conflitto completo si può passare `normalize=False` per vedere il risultato grezzo.

Si aggiunga ora una terza osservazione indipendente. I tre intervalli hanno un'intersezione comune se e solo se tutti e tre gli estremi sinistri precedono tutti e tre gli estremi destri; la probabilità di estremi uguali è nulla. Ordinando i sei estremi dal più piccolo al più grande, la probabilità che i primi tre provengano da osservazioni diverse è $(4/5)(2/4)=2/5$. Per ottenere il conflitto totale di tre osservazioni, si conservano a ogni passo le masse grezze.

```pycon
>>> triple = raw.combine(rain_range, normalize=False)
>>> round(triple.bel(0, 1), 6), round(triple.conflict, 6)
(0.4, 0.6)
>>> round(fused.combine(rain_range).conflict, 6)
0.4

```

L'ultima riga normalizza prima il risultato non vuoto delle prime due osservazioni. Quando si aggiunge la terza, la probabilità condizionata di compatibilità è $(2/5)/(2/3)=3/5$, e il conflitto di questo passo è $2/5$.

Qui si adotta la [teoria delle funzioni di credenza sull'asse reale di Smets](https://doi.org/10.1016/j.ijar.2005.04.001). `IntervalEvidence` si applica a densità degli estremi lisce su un intervallo finito. La massa concentrata su un punto o su tutta la diagonale richiede una modellazione separata. L'integrazione numerica parte per default con due pannelli per dimensione, confronta le stime delle formule di Gauss a 7 punti e di Kronrod a 15 punti, e dimezza quando lo scarto è grande. Un picco stretto può comunque cadere fra i punti di campionamento; si può aumentare il numero iniziale di pannelli con `panels` per controllare se il risultato è stabile.

Quando si trattano istanti di tempo, conviene sottrarre prima un istante iniziale comune e esprimere gli estremi in secondi trascorsi. L'integratore suddivide in coordinate locali. Se sommando di nuovo l'origine lo scostamento viene arrotondato, interpola linearmente la densità nelle coordinate in virgola mobile adiacenti. Se un picco è più stretto della distanza fra numeri in virgola mobile adiacenti, la funzione di richiamata fatica a descrivere quel picco.

Si può proseguire con la [struttura degli elementi focali e i backend numerici](structure.md), oppure usare questa previsione per [inferire le condizioni stradali](network.md).
