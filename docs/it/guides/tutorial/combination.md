---
title: Regole di fusione dell'evidenza Dempster–Shafer ed esempio Python
description: Calcola a mano la massa di conflitto 0.18 dalle previsioni di radar e stazione a terra, poi usa DSTZ per confrontare la regola congiuntiva, la normalizzazione di Dempster e la regola disgiuntiva e osservare come un conflitto alto cambia il risultato della fusione.
image: assets/intersection.png
---

# 4　Come si combinano due messaggi

!!! abstract "Punti chiave del capitolo"
    - **Problema**: come due rapporti si sintetizzano in una funzione di massa e quali condizioni servono perché invertire l'ordine o combinare per passi dia lo stesso risultato.
    - **Guida**: quando i due rapporti valgono insieme, in quale insieme deve cadere il candidato? Da dove viene la probabilità che una coppia di candidati compaia insieme? Come si tratta, sotto compatibilità, la parte con intersezione vuota?
    - **Metodo**: moltiplicare le coppie → aggregare per intersezione → trattare a parte la massa di conflitto $K$; sotto compatibilità dividere per $1-K$.
    - **Confini**: l'indipendenza è un prerequisito; con $K=1$ la regola non è definita; riportare $1-K$ insieme al risultato.

**Struttura del capitolo**

```mermaid
mindmap
  root((Come si combinano due messaggi))
    4.1 Costruzione in tre passi
      Moltiplicazione a coppie
      Aggregazione per intersezione
      Termine di conflitto K
    4.2 Massa compatibile minima
      Riportare 1-K con il risultato
    4.3 Varianti
      Eliminare c e normalizzare
      K=1 non definito
    Confini
      L'indipendenza è un prerequisito
      La normalizzazione richiede K minore di 1
```

### Ripasso dei capitoli precedenti

L'unità 1 somma la probabilità di ogni registrazione all'insieme candidato che essa indica per ottenere le masse, poi somma le masse degli elementi focali interamente contenuti in un evento per ottenere il limite inferiore e quelle degli elementi focali che intersecano l'evento per ottenere il limite superiore; dalla registrazione della pioggia si leggono così il limite inferiore 0.42 e il limite superiore 0.82. L'unità 2 sostituisce la condizione della somma con «l'elemento focale $B$ contiene $A$» e definisce la funzione di comunanza $Q(A)=\sum_{B\supseteq A}m(B)$, facendo diventare la congiunzione non normalizzata una moltiplicazione termine per termine in $Q$; moltiplicando due tabelle di massa uguali e reciprocamente indipendenti e poi invertendo, dopo la congiunzione non normalizzata l'insieme vuoto ottiene 0.08 e il singolo punto a ottiene 0.56. L'unità 3 scrive un nuovo messaggio come massa unitaria $m_E(E)=1$ sull'evento $E$, lo congiunge con l'evidenza originale e normalizza dividendo per $\operatorname{Pl}(E)$.

La congiunzione dell'unità 3 aveva massa unitaria da un solo lato e rappresentava solo l'aggiunta di un'asserzione; dopo la normalizzazione la massa dell'insieme vuoto veniva divisa via senza ulteriori spiegazioni. Quando si incontrano due rapporti che portano entrambi più elementi focali, non erano ancora stati definiti il modo in cui gli insiemi candidati si accoppiano, il modo in cui i prodotti si aggregano per intersezione e la possibile destinazione della massa con intersezione vuota oltre alla cancellazione dal denominatore; la costruzione in tre passi di questo capitolo serve proprio a questo.

### Limiti precedenti

- **Media aritmetica**: facendo la media delle posizioni di radar (pioggia 0.6, insieme completo 0.4) e stazione a terra (assenza di pioggia 0.3, insieme completo 0.7) si ottengono 0.3, 0.15 e 0.55, senza confrontare gli insiemi candidati.
- **Valori conservativi**: prendendo il minimo puntuale delle plausibilità delle due fonti, la plausibilità della pioggia è $\min(1,0.7)=0.7$, come usando solo la stazione a terra; il 0.6 del radar non lascia traccia nel risultato combinato.
- **Somma termine per termine**: il totale diventa 2 e non è più una funzione di massa.
- **Intersezione voce per voce**: il condizionamento dell'unità 3 assorbe solo un vincolo; quando arriva un secondo rapporto non c'è l'operazione corrispondente.
- **Prerequisito mancante**: $m_1(B)m_2(C)$ vale solo per estrazioni indipendenti; dopo aver calcolato la massa dell'insieme vuoto non si sa dove metterla.

### Intuizioni di questa unità

- **Costruzione in tre passi**: ① accoppiare per definire la probabilità $m_1(B)m_2(C)$ (stesso tempo e luogo, indipendenti tra loro); ② aggregare per intersezione ottenendo $m_{\cap}(A)$; ③ trattare a parte i termini dell'insieme vuoto, dividendo i termini non vuoti per $1-K$ sotto compatibilità.
- **Perché dividere per $1-K$**: sotto compatibilità la massa totale è esattamente $1-K$, i pesi relativi dei termini non vuoti restano invariati e pioggia e assenza di pioggia restano nel rapporto $0.42:0.12$.
- **Intersezione o unione**: l'intersezione corrisponde al fatto che entrambi i rapporti siano veri; l'unione corrisponde al fatto che almeno uno dei rapporti elenchi tra i candidati il valore vero; l'unione delle quattro celle è l'insieme completo.
- **Tre output**: la congiunzione risponde a «che cosa è ammesso in comune», la normalizzazione a «che cosa resta sotto compatibilità», la disgiunzione a «che cosa si può escludere quando almeno un rapporto è vero»; la disgiunzione sostituisce solo l'intersezione del secondo passo con l'unione.

!!! important "Formula centrale"
    $$m_D(A)=\frac{\sum_{B\cap C=A}m_1(B)m_2(C)}{1-K},\qquad K=\sum_{B\cap C=\varnothing}m_1(B)m_2(C)$$

### Confini e costi

- **Indipendenza**: non è nella tabella e non deriva dalla definizione; due rapporti dello stesso sensore contano due volte la stessa fonte.
- **La normalizzazione richiede $K<1$**: in 4.3, eliminando la c condivisa e normalizzando la massa rimanente, $1-K=0$ e la regola di Dempster non può normalizzare; se a e b potessero valere insieme, bisognerebbe ridefinire la cornice.
- **$1-K$ non entra nel risultato**: in 4.2 la massa compatibile è $0.01^2=0.0001$; dopo la normalizzazione $m_D(\{c\})=1$, quindi nel riportare il risultato occorre indicare anche $1-K=0.0001$.
- **In seguito**: dove va la massa di conflitto e come tenere conto di fonti ripetute e affidabilità resta all'unità 5.

!!! warning "Facili trabocchetti"
    Trattare il $1-K$ di 4.2 come un fattore di normalizzazione spostabile a piacere è sbagliato: in 4.3, dopo aver eliminato la c condivisa e normalizzato, l'accoppiamento dà $1-K=0$ e la regola non è definita.

## 4.1　Scomporre una combinazione in tre passi {#_1}

Due rapporti distribuiscono ciascuno la massa su alcuni insiemi candidati; un accoppiamento è formato dall'insieme candidato di un dispositivo e dall'insieme candidato dell'altro. Per dare un valore numerico a «entrambi valgono», bisogna prima assegnare una probabilità a ogni accoppiamento, poi decidere quali accoppiamenti entrano nel risultato e che cosa accade alla massa rimanente. Perché l'accoppiamento valga c'è anche un prerequisito: i due rapporti si riferiscono allo stesso tempo, luogo e definizione del meteo.

**Primo passo: calcolare la probabilità con cui compare ogni coppia di insiemi candidati.** Sia il radar a fornire l'insieme candidato $B$ e la stazione a terra l'insieme candidato $C$. Sotto l'ipotesi di indipendenza, la probabilità che questa coppia di insiemi candidati compaia è $m_1(B)m_2(C)$.

**Secondo passo: aggregare la massa per intersezione.** Il meteo che soddisfa entrambi i rapporti deve appartenere a $B\cap C$. Più coppie di insiemi candidati possono produrre la stessa intersezione $A$, quindi le masse di queste coppie vanno sommate.

$$
m_{\cap}(A)=\sum_{B\cap C=A}m_1(B)m_2(C).
$$

Qui «assenza di pioggia» indica tutti i casi senza pioggia e l'insieme completo è $\Omega$.

| Radar e stazione a terra | Assenza di pioggia, 0.3 | Insieme completo, 0.7 |
| --- | --- | --- |
| Pioggia, 0.6 | Insieme vuoto, 0.18 | Pioggia, 0.42 |
| Insieme completo, 0.4 | Assenza di pioggia, 0.12 | Insieme completo, 0.28 |

[![Le quattro intersezioni hanno masse 0.18, 0.42, 0.12 e 0.28.](../../assets/intersection.png){ .lesson-figure }](../../assets/intersection.png)

L'altezza della riga rappresenta la massa data dal radar, la larghezza della colonna la massa data dalla stazione a terra. L'area in alto a sinistra è la massa di conflitto $0.6\times0.3=0.18$.

**Terzo passo: decidere come trattare il conflitto.** Si indica con $K=m_{\cap}(\varnothing)$. Condizionando alla compatibilità dei due lati, si conserva la massa totale $1-K$ e la si riscala a 1. È la regola di Dempster normalizzata, che richiede $K<1$.

$$
m_D(A)=\frac{m_{\cap}(A)}{1-K},\qquad A\ne\varnothing.
$$

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule, disjunctive_rule
>>> empty = Element(set())
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> for rule in (conjunctive_rule, ds_rule, disjunctive_rule):
...     out = rule(radar, station)
...     print([round(out.get(key, 0.0), 4) for key in (empty, rain, dry, sky)])
[0.18, 0.42, 0.12, 0.28]
[0.0, 0.5122, 0.1463, 0.3415]
[0.0, 0.0, 0.0, 1.0]

```

Le quattro colonne dell'output corrispondono, in ordine, all'insieme vuoto, pioggia, assenza di pioggia e insieme completo. La prima riga conserva il conflitto 0.18. La seconda riga divide i termini non vuoti per $0.82$: la massa della pioggia passa da $0.42$ a $0.42/0.82\approx0.5122$. Il rapporto tra le masse di pioggia e assenza di pioggia resta $0.42:0.12$, quindi la normalizzazione conserva i pesi relativi tra i termini non vuoti.

Scambiare i due rapporti cambia solo l'ordine della somma sugli accoppiamenti, e sia la congiunzione sia la normalizzazione restano invariate; una fusione di tre o più rapporti dà la stessa tabella combinando passo per passo, purché a ogni passo $1-K>0$, oppure accoppiando tutto e normalizzando alla fine.

La terza riga usa la regola disgiuntiva. Sapendo solo che almeno un insieme candidato contiene il valore vero, prendere l'unione dei due copre il valore vero. L'unione delle quattro celle dà appunto l'insieme completo. Le tre domande a cui rispondono congiunzione, normalizzazione e disgiunzione sono, rispettivamente: che cosa è ammesso in comune dai due lati, che cosa resta sotto compatibilità e che cosa si può escludere quando almeno un rapporto è vero. [Dempster 1967](https://doi.org/10.1214/aoms/1177698950) · [Smets 1993](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 4.2　Quando la massa compatibile è minima, come interpretare il risultato normalizzato {#_2}

Il terzo passo divide tutti i termini non vuoti per $1-K$: sia che la massa compatibile valga 0.82 sia che valga 0.0001, il risultato torna a essere una funzione di massa e la grandezza di $1-K$ non si vede nel risultato. Questa sezione esamina il caso di $1-K$ estremamente piccolo, prendendo in prestito la struttura del controesempio di Zadeh. Il primo rapporto assegna 0.99 ad a e 0.01 a c, il secondo assegna 0.99 a b e 0.01 a c. Solo c e c sono compatibili. Prevedere prima il risultato normalizzato, poi eseguire il codice seguente; le ultime due query esaminano in ordine il risultato non normalizzato e quello normalizzato.

```pycon
>>> a, b, c = (Element({key}) for key in "abc")
>>> first = Evidence({a: 0.99, c: 0.01})
>>> second = Evidence({b: 0.99, c: 0.01})
>>> raw = conjunctive_rule(first, second)
>>> round(raw[empty], 4), round(raw[c], 4)
(0.9999, 0.0001)
>>> ds_rule(first, second)[c]
1.0

```

La massa con cui entrambi i rapporti supportano c è $0.01^2=0.0001$. Dopo la normalizzazione $m_D(\{c\})=1$, perché c è l'unico candidato compatibile. Riportando questo risultato occorre indicare insieme $1-K=0.0001$. Così il lettore può giudicare quanto è piccola la massa compatibile da cui dipende la conclusione e verificare di conseguenza se la cornice di discernimento è completa e se le due fonti descrivono lo stesso oggetto. [La discussione di Zadeh](https://doi.org/10.1142/9789814261302_0033) · [L'analisi di Smets sul conflitto](https://doi.org/10.1016/j.inffus.2006.04.003)

## 4.3　Variante: se entrambi i lati eliminano c e normalizzano {#c}

La normalizzazione di 4.2 avviene dopo l'accoppiamento: la massa di conflitto viene prima calcolata e poi divisa via. Se prima della fusione si tratta la piccola massa c condivisa dai due rapporti come rumore, la si elimina e si rinormalizza a 1 la massa rimanente di ciascun lato, i due rapporti diventano $m_1'(\{a\})=1$ e $m_2'(\{b\})=1$. A questo punto l'unico accoppiamento rimasto è quello tra a e b, con intersezione vuota: il conflitto diventa tutta la massa, $K=1$, $1-K=0$, e la regola di Dempster non può normalizzare. Questa variante mostra che conservare o eliminare piccole masse e il punto in cui si colloca la normalizzazione influenzano entrambi la conclusione.

```pycon
>>> left, right = Evidence({a: 1.0}), Evidence({b: 1.0})
>>> conjunctive_rule(left, right)[empty]
1.0
>>> try:
...     ds_rule(left, right)
... except ValueError:
...     print("相容质量为零")
相容质量为零

```

**Spiegazione.** In conflitto completo il denominatore è zero. Se si aggiunge solo un numero positivo al denominatore, i numeratori di tutti i termini non vuoti restano zero e anche la massa totale dopo la normalizzazione è zero. Se a e b possono valere insieme nel problema reale, si deve ridefinire la cornice in modo che includa lo stato in cui entrambi valgono contemporaneamente.

Da [uso della congiunzione](../functions/evpiece/dual.md#usage-dstz.evpiece.dual.conjunctive_rule) si entra in [combine_focals](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals) e si individuano i due passi di moltiplicazione a coppie e accumulo per chiave uguale. Poi si guarda [ds_rule](../../api/evpiece/dual.md#dstz.evpiece.dual.ds_rule). DSTZ somma direttamente la massa non vuota, riducendo quando il conflitto è vicino a 1 la perdita di precisione dovuta alla sottrazione.

Dove è finito $K$, che fare quando lo stesso sensore comune conta due volte la stessa fonte, come comportarsi quando l'affidabilità delle fonti non è garantita in modo assoluto: tutto questo è lasciato all'unità successiva.

## 4.4　Risorse correlate {#resources}

[BFTA 2025 Lezione 3 · Fusione di funzioni di credenza](https://www.bfasociety.org/BFTA2025/index.html#programme) offre appunti pubblici. Usando la stessa tabella di accoppiamento, confrontare congiunzione e disgiunzione e trovare le celle in cui le due regole iniziano a divergere.

## 4.5　Riferimenti (References) {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
3. Lotfi A. Zadeh (1996). [A Simple View of the Dempster-Shafer Theory of Evidence and its Implication for the Rule of Combination](https://doi.org/10.1142/9789814261302_0033). *Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems*, 674–679.
4. Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.

[Unità successiva　Conflitto, affidabilità e fonti ripetute](conflict.md) · [Percorso di apprendimento](index.md)
