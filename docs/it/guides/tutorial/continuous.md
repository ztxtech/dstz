---
title: Teoria dell'evidenza continua · Integrazione, conflitto e fusione di intervalli casuali
description: Costruire intervalli chiusi da due estremi casuali, calcolare sul piano degli estremi le probabilità di caduta, intersezione e copertura di un intervallo, poi verificare in Python perché la massa di conflitto di due strumenti indipendenti è un terzo.
image: assets/intervals.png
---

# 19 Evidenza continua e sovrapposizione di intervalli

!!! abstract "Punti chiave del capitolo"
    - **Problema**: uno strumento riporta un intervallo chiuso $[l,r]$ con estremi a valori continui; come lo si rappresenta e lo si combina?
    - **Guida**: quando gli estremi variano con continuità, si possono ancora elencare uno per uno gli elementi focali? Un intervallo interamente in $[a,b]$, uno che interseca $[a,b]$ e uno che copre $[a,b]$ corrispondono a quali regioni del piano degli estremi? Come si confrontano gli estremi di due strumenti per misurare il conflitto?
    - **Metodo**: ordinando gli estremi si costruisce la densità $f(l,r)=2$; integrando sulle tre regioni si ottengono Bel, Pl e Q, e ordinando i quattro estremi si calcola il conflitto.
    - **Confini**: la densità degli estremi deve essere data in anticipo, e perché il conflitto sia $1/3$ occorre che i quattro estremi grezzi siano variabili casuali continue indipendenti e identicamente distribuite (estremi coincidenti con probabilità nulla); se gli estremi sono compressi su una griglia finita, la conclusione cambia con la densità della griglia e converge a $1/3$ solo con una suddivisione infinita.

**Struttura del capitolo**

```mermaid
mindmap
  root((Evidenza continua e sovrapposizione di intervalli))
    19.1 Intervalli e tre regioni
      Densità sul piano degli estremi
      Caduta, intersezione e copertura
    19.2 Conflitto di due strumenti
      Ordinamento di quattro estremi
      Infittimento della griglia e limite
    Confini
      La densità è un'ipotesi aggiuntiva
      Gli elementi focali continui non hanno indice finito
```

### Riepilogo delle unità precedenti

L'unità 1 somma le masse degli elementi focali interamente contenuti nell'evento per ottenere il limite inferiore $\operatorname{Bel}$ e somma le masse degli elementi focali che intersecano l'evento per ottenere il limite superiore $\operatorname{Pl}$; la funzione comune $Q(S)=\sum_{T\supseteq S}m(T)$ dell'unità 2 somma le masse degli elementi focali che contengono $S$. L'unità 4 moltiplica a coppie gli elementi focali di due rapporti e li aggrega per intersezione: il radar dà pioggia 0.6 e insieme completo 0.4, la stazione a terra dà sereno 0.3 e insieme completo 0.7; i quattro prodotti si raccolgono in insieme vuoto 0.18, pioggia 0.42, sereno 0.12 e insieme completo 0.28, poi in condizioni di compatibilità si divide per $1-K=0.82$. L'unità 18 usa la tabella a quattro celle dell'unità 14 (sinistra A 0.6, AB 0.4; destra B 0.5, AB 0.5; valore esatto $K=0.3$) per mostrare come sostituire l'enumerazione con il campionamento: si estrae un elemento focale per ciascuna fonte secondo la massa e si contano le intersezioni; su diecimila estrazioni si hanno 2946 conflitti, ottenendo $\hat K=0.2946$.

Questi calcoli richiedono tutti che gli elementi focali si possano elencare e numerare: Bel, Pl e Q sono somme di un numero finito di masse di elementi focali, la congiunzione abbina gli elementi focali dei due lati e anche il campionamento estrae uno per uno secondo la distribuzione di massa. Quando lo strumento riporta un intervallo chiuso con estremi a valori continui, gli elementi focali sono infiniti, non c'è un numero di riga da ordinare e nemmeno l'abbinamento si può esaurire; limite inferiore, limite superiore e massa di conflitto non si possono leggere con un numero finito di addizioni. Come definire sul piano degli estremi le probabilità di caduta, intersezione e copertura di un intervallo, e quale debba essere la massa di conflitto di due strumenti indipendenti, non era stato trattato prima.

### Limiti precedenti

- **Elenco finito di elementi focali**: nelle diciotto unità precedenti gli elementi focali sono sempre in numero finito; con diecimila per parte gli abbinamenti sono circa cento milioni, e anche il campionamento della [unità 18](sampling.md) si limita a elementi focali finiti.
- **Intervalli non numerabili**: un intervallo non ha un numero di riga per essere elencato termine per termine, gli abbinamenti sono infiniti e Bel non si può leggere con un numero finito di addizioni; prima non c'era nemmeno una regola per scrivere letture continue come densità degli estremi.
- **Regioni continue non definite**: a quale regione del piano degli estremi corrispondono un intervallo dentro $[a,b]$, uno che interseca $[a,b]$ e uno che copre $[a,b]$, e come si integra, non era stato definito prima.

### Intuizioni di questa unità

- **Intervallo casuale**: si estraggono indipendentemente due numeri uniformi da $[0,1]$; il minore è $L$, il maggiore è $R$, e l'intervallo chiuso $[L,R]$ è l'elemento focale.
- **Densità degli estremi**: per $l<r$ la coppia grezza $(l,r)$ e $(r,l)$ dà dopo l'ordinamento la stessa coppia di estremi, quindi $f(l,r)=2$, dominio di supporto $0\le l\le r\le1$, area $1/2$.
- **Tre regioni** ($0\le a\le b\le1$): $a\le l\le r\le b$ integra $(b-a)^2$; $l\le b,\ r\ge a$ integra $1-a^2-(1-b)^2$; $l\le a,\ r\ge b$ integra $2a(1-b)$.
- **Massa di conflitto**: dopo aver ordinato i quattro valori estratti, la posizione del primo strumento ha $\binom{4}{2}=6$ combinazioni equiprobabili; solo con i primi due o gli ultimi due separati c'è conflitto, pari a $2/6=1/3$.
- **La griglia cambia il risultato**: comprimendo gli estremi su una griglia finita gli estremi possono coincidere e il contatto conta come intersezione; la massa di conflitto si sposta con la densità della griglia (19.2).
- **Condizioni di validità**: ciascuno strumento ottiene l'intervallo ordinando due letture grezze continue indipendenti e identicamente distribuite, le due fonti sono indipendenti e usano la stessa distribuzione continua (così i quattro valori grezzi sono indipendenti e identicamente distribuiti); in queste condizioni il conflitto dipende solo dalla struttura d'ordine e vale $1/3$. Se si dà invece una densità di intervallo continua qualsiasi (per esempio $f(l,r)=6(1-r)$), anche con due fonti indipendenti e identicamente distribuite il conflitto può non essere $1/3$.

!!! important "Formula centrale"
    $$f(l,r)=2,\quad 0\le l\le r\le1;\qquad \operatorname{Bel}=(b-a)^2,\ \operatorname{Pl}=1-a^2-(1-b)^2,\ Q=2a(1-b),\quad 0\le a\le b\le1$$

### Confini e costi

- **La densità è una scelta**: l'uniformità è solo la scelta di questa pagina; se la distribuzione degli estremi dello strumento ha un'altra origine, prima occorre ricavare la densità dal modello delle letture. Cambiando densità sullo stesso dominio di supporto, le condizioni di appartenenza alle regioni di 19.1 non cambiano, cambia solo la funzione da integrare; se la nuova densità non si può fattorizzare come $2g(l)g(r)$ (cioè non proviene dall'ordinamento di due letture indipendenti della stessa distribuzione continua), la probabilità di conflitto di 19.2 in genere cambia.
- **Massa esatta su un punto**: se lo strumento riporta un punto esatto con probabilità positiva, la massa sulla diagonale va contata separatamente.
- **Lettura di un singolo punto**: in un modello senza massa esatta sui punti, con $a=b=0.5$ si ha $\operatorname{Pl}=Q=0.5$ e la probabilità di caduta completa è nulla.
- **Non è una distribuzione di dimensione**: la densità descrive quali intervalli riporta lo strumento, non la distribuzione della dimensione dentro l'intervallo; confonderle porta a leggere male Bel e Pl.
- **Abilitazione senza indice finito**: questa pagina in 19.2 deduce solo il conflitto di due osservazioni indipendenti dello stesso modello e la Pl di un singolo punto; la densità di fusione della congiunzione continua generale deriva dal prodotto di commonality e dalla derivata parziale mista, come si vede nell'implementazione e nella documentazione API, e qui non si sviluppa; per applicare i metodi matriciali o spettrali della cornice finita occorre prima discretizzare gli estremi.

!!! warning "Errore frequente"
    Con una griglia di 101 punti il conflitto è ancora circa 0.327 e non $1/3$; contare il contatto come intersezione abbassa il conflitto, e solo una suddivisione infinita converge.

## 19.1 Inclusione, intersezione e copertura di intervalli {#_1}

Questa pagina usa come elementi focali gli intervalli chiusi riportati da due strumenti sulla stessa quantità. Ogni strumento estrae ogni volta indipendentemente due numeri uniformi da $[0,1]$, il minore è $L$, il maggiore è $R$, e l'intervallo $[L,R]$ è una lettura. La densità congiunta degli estremi è $f(l,r)=2$ ($0\le l\le r\le1$), l'area del triangolo del dominio di supporto è $1/2$, e dopo l'integrazione la massa totale è 1.

Gli intervalli non si possono elencare uno per uno; quello che si può elencare sono le regioni del piano degli estremi: per giudicare se l'intervallo riportato cade interamente in $[a,b]$, se interseca $[a,b]$ e se copre $[a,b]$, si tracciano prima tre regioni. Si prendono $0\le a\le b\le1$, con variabili di integrazione l'estremo sinistro $l$ e l'estremo destro $r$.

| Domanda | Condizione | Risultato |
| --- | --- | --- |
| Tutto il segmento è dentro, Bel | $a\le l\le r\le b$ | $(b-a)^2$ |
| Almeno un punto è in comune, Pl | $l\le b,\ r\ge a$ | $1-a^2-(1-b)^2$ |
| Copre tutto l'obiettivo, Q | $l\le a,\ r\ge b$ | $2a(1-b)$ |

Bel richiede che entrambe le estrazioni cadano in $[a,b]$, con probabilità $(b-a)^2$. Per Pl, solo quando entrambi i numeri sono minori di $a$ o maggiori di $b$ non c'è intersezione, quindi si sottraggono $a^2$ e $(1-b)^2$ da 1. La funzione comune $Q$ richiede che l'estremo sinistro non superi $a$ e l'estremo destro non sia minore di $b$; integrando sul rettangolo si ottiene $\int_0^a\int_b^1 2\,dr\,dl=2a(1-b)$. Con un'altra densità degli estremi si integra sempre sulle regioni corrispondenti della tabella. [Smets 2005, eq. (5)–(7)](https://doi.org/10.1016/j.ijar.2005.04.001)

[![Per l'intervallo da 0.25 a 0.75 le tre regioni ombreggiate danno Bel 0.25, Pl 0.875 e Q 0.125.](../../assets/intervals.png){ .lesson-figure }](../../assets/intervals.png)

Nella figura si prendono $a=0.25$, $b=0.75$. L'asse orizzontale è l'estremo sinistro, l'asse verticale l'estremo destro. Dentro il triangolo del dominio di supporto la densità vale ovunque 2, quindi moltiplicando per 2 l'area della parte scura si ottengono i valori della figura.

```pycon
>>> from dstz import IntervalEvidence
>>> sensor = IntervalEvidence(0, 1, lambda l, r: 2.0)
>>> for a, b in [(0.25, 0.75), (0.5, 0.5), (0, 1)]:
...     print([round(f(a, b), 6) for f in (sensor.bel, sensor.pl, sensor.q)])
[0.25, 0.875, 0.125]
[0.0, 0.5, 0.5]
[1.0, 1.0, 0.0]

```

Quando $a=b=0.5$, sia l'intersezione sia la copertura richiedono che l'intervallo contenga il punto medio, quindi $\operatorname{Pl}=Q=0.5$. La caduta completa nel singolo punto richiede invece $L=R=0.5$, con probabilità nulla. Se l'obiettivo si allarga a $[0,1]$, ogni intervallo vi cade dentro; nel dominio di supporto $[0,1]$ solo $L=0,R=1$ può coprirlo, evento di probabilità nulla, quindi $Q=0$. Se lo strumento riporta punti esatti con probabilità positiva, sulla diagonale del piano degli estremi c'è massa di probabilità che va contata separatamente, oltre l'integrale bidimensionale della densità.

## 19.2 Quando due strumenti indipendenti sono in conflitto {#_2}

Le tre regioni di cui sopra rispondono solo a dove cade la lettura di un singolo strumento; quando si combinano due letture, il conflitto nasce dal fatto che i due intervalli non si intersecano, e bisogna estrarre insieme due coppie di estremi. Si supponga che i due strumenti producano ciascuno indipendentemente le letture secondo il modello di 19.1 (due fonti con la stessa distribuzione e indipendenti). Siano $L_{\ast}=\max(L_1,L_2)$ e $R_{\ast}=\min(R_1,R_2)$. Se $L_{\ast}\le R_{\ast}$, l'intersezione è l'intervallo chiuso $[L_{\ast},R_{\ast}]$, altrimenti c'è conflitto. Anche il semplice contatto conta come intersezione, ma in questo modello ha probabilità nulla.

I quattro valori grezzi estratti sono indipendenti e identicamente distribuiti; dopo l'ordinamento, le posizioni occupate dai due numeri del primo strumento hanno $\binom{4}{2}=6$ combinazioni equiprobabili. I due intervalli sono separati solo quando occupano le prime due o le ultime due posizioni, quindi la massa di conflitto è $2/6=1/3$. Comprimendo gli estremi su $n$ punti di griglia equidistanti (numerati $0,\ldots,n-1$), ciascuno strumento estrae indipendentemente con reimmissione due estremi fra questi $n$ punti di griglia (ammettendo che i due estremi dello stesso strumento coincidano) e poi li ordina; il contatto conta ancora come intersezione. Fra i risultati di due estrazioni ordinate, quelli con numero massimo $k$ sono $(k+1)^2-k^2=2k+1$; per l'altro intervallo, le due estrazioni ordinate con entrambi gli estremi strettamente maggiori di $k$ sono $(n-1-k)^2$; il fattore 2 scambia le due fonti sopra e sotto, quindi la probabilità di conflitto dopo l'ordinamento dei quattro estremi è $\frac{2}{n^4}\sum_{k=0}^{n-1}(2k+1)(n-1-k)^2$. Per $n=11$ vale $370/1331\approx0.278$, per $n=101$ circa 0.327, per $n=1001$ circa 0.333; solo con una suddivisione infinita si ottiene $1/3$. `raw.bel(0, 1)` somma le masse di tutte le intersezioni non vuote e dà $1-1/3=2/3$. Passare due volte lo stesso oggetto `sensor` significa solo che due strumenti indipendenti hanno la stessa densità, non che la stessa lettura sia stata inoltrata due volte; l'implementazione calcola moltiplicando due fonti indipendenti.

```pycon
>>> raw = sensor.combine(sensor, normalize=False)
>>> normalized = sensor.combine(sensor)
>>> round(raw.conflict, 6), round(raw.bel(0, 1), 6)
(0.333333, 0.666667)
>>> for source in (sensor, raw, normalized):
...     print(round(source.pl(0.5, 0.5), 6))
0.5
0.25
0.375

```

L'intersezione contiene il punto medio se e solo se entrambi gli intervalli contengono il punto medio. Per indipendenza, la Pl del singolo punto prima della normalizzazione è $0.5^2=0.25$. Contenere il punto medio garantisce già che l'intersezione non sia vuota, quindi condizionando all'intersezione non vuota basta dividere per la probabilità di compatibilità $2/3$, ottenendo 0.375.

**Variante.** Sostituendo il punto medio con $x\in[0,1]$, la probabilità che un singolo strumento lo copra è $2x(1-x)$. La Pl del singolo punto dopo la normalizzazione è $[2x(1-x)]^2/(2/3)$; agli estremi $x=0,1$ vale 0, al punto medio $x=0.5$ vale $0.375$. Si prenda $x=0.25$ per verificare questo risultato.

```pycon
>>> x = 0.25
>>> expected = (2*x*(1-x))**2 / (2/3)
>>> expected, abs(normalized.pl(x, x) - expected) < 1e-12
(0.2109375, True)

```

Se una delle due è solo una trascrizione inoltrata della prima lettura, i due record sono completamente correlati e non sono una seconda fonte indipendente; in tal caso l'intersezione è l'intervallo originale, la Pl del singolo strumento è $\operatorname{Pl}(0.5)=0.5$, e non si può applicare la formula di `combine` per fonti indipendenti (altrimenti si otterrebbe 0.375); si veda la fonte duplicata dell'unità 5. Si continua con il [conflitto condizionato di un terzo strumento](../evidence.md#interval-evidence) e con il [codice sorgente della fusione di intervalli](../../api/evpiece/continuous.md#dstz.evpiece.continuous.IntervalEvidence.combine).

Ciò che resta irrisolto è la struttura della combinazione: l'intersezione di elementi focali continui è ancora un intervallo; questa pagina in 19.2 deduce solo il conflitto di due osservazioni indipendenti dello stesso modello e la Pl di un singolo punto; la densità di fusione della congiunzione continua generale deriva dal prodotto di commonality e dalla derivata parziale mista, non ha un indice finito da ordinare, e qui non si sviluppa; per applicare i metodi matriciali o spettrali della cornice finita occorre prima discretizzare gli estremi.

## 19.3 Risorse correlate {#resources}

Con l'[integrale doppio di SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.dblquad.html) si verifica la funzione comune. L'integrale esterno è rispetto all'estremo sinistro, quello interno rispetto all'estremo destro. `dblquad(lambda r, l: 2, 0, 0.25, 0.75, 1)[0]` dà 0.125. Si noti che l'integrando riceve per primo la variabile interna `r`.

## 19.4 Riferimenti bibliografici (References) {#references}

1. Philippe Smets (2005). [Belief functions on real numbers](https://doi.org/10.1016/j.ijar.2005.04.001). *International Journal of Approximate Reasoning*, 40(3), 181–223.

[Unità successiva　I due spettri del vettore di masse](spectral.md) · [Percorso di studio](index.md)
