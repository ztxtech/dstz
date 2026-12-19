# 1　Da applicazioni multivalore a probabilità inferiore e superiore

!!! abstract "Punti chiave del capitolo"
    - **Problema**: una registrazione limita solo un insieme di candidati; come si leggono dal massimo sugli insiemi il limite inferiore e superiore di un evento.
    - **Guida**: un insieme candidato interamente contenuto in A, oppure solo intersecante con A, a quale limite di A corrisponde? Conoscendo solo questi limiti, si può capire se i limiti superiori di eventi diversi possono essere raggiunti insieme?
    - **Metodo**: la probabilità si trasferisce con $\Gamma$ all'insieme candidato; il limite inferiore prende la massa interamente contenuta nell'evento, il limite superiore la massa che lo interseca.
    - **Limiti**: l'insieme candidato deve contenere il valore vero, il quadro va fissato prima; i due limiti non sono l'intervallo di confidenza al 90% della sezione 1.5.

**Struttura del capitolo**

```mermaid
mindmap
  root((Da applicazioni multivalore a probabilità inferiore e superiore))
    1.1 Applicazioni multivalore
      La registrazione indica un insieme candidato
      Elementi focali e funzione di massa
    1.2 I due limiti
      Bel somma i sottoinsiemi
      Pl somma le intersezioni
    1.3 Raggiungere insieme i limiti superiori
      Una stessa ripartizione di massa
    1.4 Regione delle probabilità compatibili
      Quattro vertici
      Funzioni lineari
    Limiti e costi
      L'insieme candidato deve contenere il valore vero
      Nessun campionamento ripetuto
```

### Richiamo delle unità precedenti

La pagina del percorso di apprendimento apre confrontando le previsioni di pioggia di due stazioni meteorologiche, che annunciano entrambe il 50%. La probabilità ordinaria comprime ogni registrazione in un solo numero: le registrazioni si scrivono come righe, ogni riga ha valori che sommano a 1, e i tre numeri sono nell'ordine il sostegno esplicito alla pioggia, il sostegno esplicito all'assenza di pioggia e l'affermazione che entrambe sono possibili, dove l'ultima colonna si divide a metà tra pioggia e assenza di pioggia. Per la stazione A i tre numeri sono 0.5, 0.5 e 0, da cui $0.5+0/2=0.5$; per la stazione B sono 0, 0 e 1, da cui $0+1/2=0.5$. Assegnando tutta l'ultima colonna all'assenza di pioggia si ottiene il limite inferiore della probabilità di pioggia, assegnandola tutta alla pioggia si ottiene il limite superiore: per la stazione A i due estremi coincidono in $[0.5,0.5]$, per la stazione B sono $[0,1]$.

Un numero così conserva il risultato di quella divisione a metà, ma perde fino a che livello la registrazione sa distinguere, cioè la risoluzione di questa evidenza. Tra due 50%, quale sia più affidabile e se l'accordo tra i due sia conferma reciproca o solo una divisione a metà capitata sullo stesso numero, in questo numero non trova posto. In questo capitolo si mette prima il sostegno sugli insiemi candidati, poi si risponde perché un'osservazione può sostenere un insieme intero e come si leggono dagli insiemi i limiti inferiore e superiore di un evento.

### Limiti precedenti

- **L'indeciso si può solo dividere a metà**: 42% di pioggia certa, 18% di assenza di pioggia certa, 40% limitato a $\{pioggia,sereno\}$, dividendo questa massa indecisa a metà 0.5 si ottiene $0.42\times1+0.18\times0+0.40\times0.5=0.62$ (sezione 1.2); dando tutta la massa indecisa alla pioggia si ottiene 0.82, tutta al sereno 0.42, mentre la probabilità ordinaria lascia solo il singolo numero 0.62.
- **Lo stesso 50%**: sia il mezzo e mezzo tra pioggia e sereno sia la divisione a metà dell'insieme candidato danno 0.5, con intervalli compatibili $[0.5,0.5]$ e $[0,1]$ (confronto tra le due stazioni all'inizio del percorso di apprendimento).
- **La risoluzione non è ispezionabile**: due fonti compresse ciascuna in un numero si possono combinare solo con operazioni sui numeri; la lacuna emerge all'unità 4.
- **Il raggiungimento simultaneo non si vede**: confrontare solo i limiti inferiore e superiore di alcuni eventi senza esaminare la struttura degli elementi focali non distingue se quei limiti derivano dalla stessa ripartizione di massa; nella sezione 1.3 il limite superiore 0.6 di A e il limite superiore 1 di B non si possono raggiungere insieme, e i sostegni di due fonti non si sommano direttamente.

### L'intuizione di questa unità

- **La massa cade sull'insieme candidato**: $\Gamma$ porta la registrazione agli esiti compatibili, $P$ si trasferisce con la registrazione su $\Gamma(s)$, senza introdurre un nuovo totale.
- **Verificare sull'insieme candidato**: la registrazione si impegna solo fino all'insieme; redistribuire la massa sugli atomi aggiungerebbe informazione che la registrazione non ha.
- **Due limiti in una sola tabella**: il limite inferiore somma la massa contenuta in $A$, il limite superiore somma la massa che interseca $A$.

!!! important "Formule chiave"
    $$\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B),\qquad \operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B)$$

### Limiti e costi

- **L'insieme candidato deve contenere il valore vero**: le sezioni 1.1–1.2 pongono questa condizione ai due limiti; se manca, entrambi decadono.
- **Il quadro va fissato prima**: gli atomi mancanti possono manifestarsi solo come massa sull'insieme vuoto (unità 5).
- **Non è un intervallo di confidenza**: i due limiti non contengono un modello di campionamento ripetuto; la sezione 1.5 usa come confronto una copertura del 90%.
- **Risponde solo a un singolo evento**: la sezione 1.2 legge prima i limiti, la 1.3 verifica poi se si possono raggiungere insieme.

!!! warning "Errori frequenti"
    Prendere 0.62 come unica probabilità cancella l'intervallo $[0.42,0.82]$; se manca il valore vero fuori dall'insieme candidato, i due limiti decadono insieme.

## 1.1　Dalla probabilità della registrazione alla massa sull'insieme {#_1}

Una registrazione con risoluzione insufficiente dà un gruppo di tempi compatibili, non un esito, e questa informazione ha bisogno prima di un oggetto che la porti. La registrazione dice solo che il valore vero cade in quell'insieme, senza dire verso quale atomo penda; dividere la massa su singoli atomi aggiungerebbe una risoluzione che la registrazione non ha. Sia $S$ l'insieme dei tipi di registrazione e $P$ la probabilità di estrarre ciascun tipo. Sia $\Omega=\{pioggia,sereno\}$ il **quadro di discernimento** del tempo, dove «sereno» in questo esempio rappresenta tutti i casi senza pioggia. Un atomo rappresenta un esito mutuamente esclusivo. L'applicazione $\Gamma$ porta ogni registrazione a un gruppo di tempi compatibili.

| Registrazione $s$ | Probabilità $P(s)$ | Insieme candidato $\Gamma(s)$ | Pioggia certa | Pioggia possibile |
| --- | ---: | --- | --- | --- |
| Si vedono gocce di pioggia | 0.42 | {pioggia} | Sì | Sì |
| Assenza di pioggia confermata | 0.18 | {sereno} | No | No |
| Risoluzione insufficiente | 0.40 | {pioggia, sereno} | No | Sì |

Un tipo di registrazione può corrispondere a più esiti del tempo, perciò $\Gamma$ si chiama **applicazione multivalore**. Quando si estrae casualmente una registrazione $s$, $\Gamma(s)$ è un insieme casuale. Sommando le probabilità di tutti i tipi di registrazione che mappano allo stesso insieme $B$ si ottiene l'**assegnazione di probabilità di base** (basic probability assignment, BPA), detta anche funzione di massa $m$.

$$
m(B)=P\{s:\Gamma(s)=B\}.
$$

Gli insiemi con massa positiva si chiamano **elementi focali**. Qui gli insiemi candidati sono tutti non vuoti, quindi $m(\varnothing)=0$ e la somma di tutte le masse è 1. Calcolando $m(\Omega)$, solo l'insieme candidato della terza riga coincide con l'insieme completo, e si ottiene 0.40. Calcolando il sostegno totale dell'evento «il tempo è nell'insieme completo», gli insiemi candidati delle tre righe sono tutti contenuti nell'insieme completo, e si ottiene 1.

## 1.2　Leggere due limiti dalla tabella {#_2}

Dopo che la massa è caduta sull'insieme candidato, resta da rispondere alla domanda «fino a che punto è sostenuto». Dato un evento $A\subseteq\Omega$, quali registrazioni possono confermare che $A$ avviene? Basta che l'insieme candidato stia tutto dentro $A$: qualsiasi esito al suo interno rende vero $A$. Sommando le masse di questi elementi focali si ottiene la credenza (belief). Se si chiede solo che $A$ sia possibile, basta che l'insieme candidato abbia intersezione con $A$. Sommando le masse di quest'ultima classe di elementi focali si ottiene la plausibilità (plausibility).

$$
\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B).
$$

$$
\operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B).
$$

Se questi 0.40 si assegnano tutti al sereno, la probabilità di pioggia è 0.42; se si assegnano tutti alla pioggia, è 0.82. Indicando con $t\in[0,1]$ la quota di questa massa indecisa che in realtà è pioggia, ogni probabilità compatibile di pioggia si scrive $0.42+0.40t$. L'intervallo descrive il grado di libertà nella scelta del tempo reale e viene dalla risoluzione della registrazione. Per dare un intervallo di confidenza all'errore di campionamento serve anche un modello di campionamento ripetuto.

[![La massa irrisolta copre l'intervallo da 0.42 a 0.82. Dividendola a metà si ottiene 0.62.](../../assets/rain-bounds.png){ .lesson-figure }](../../assets/rain-bounds.png)

La BetP nella figura corrisponde a $t=0.5$, cioè a dividere in parti uguali tra giorno di pioggia e giorno senza pioggia la registrazione con risoluzione insufficiente.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> records = [(rain, 0.42), (dry, 0.18), (sky, 0.25), (sky, 0.15)]
>>> m = Evidence()
>>> for candidates, probability in records:
...     m[candidates] = m.get(candidates, 0.0) + probability
>>> round(m[sky], 2), round(bel(sky, m), 2)
(0.4, 1.0)
>>> round(bel(rain, m), 2), round(pl(rain, m), 2)
(0.42, 0.82)
>>> round(1 - bel(dry, m), 2)
0.82

```

Il codice scompone la registrazione con risoluzione insufficiente in due voci, con quote 0.25 e 0.15. Le due puntano allo stesso insieme, quindi prima si sommano. Se si scrivesse due volte la stessa chiave, il dizionario Python conserverebbe solo l'ultimo assegnamento.

## 1.3　Le probabilità di eventi diversi possono raggiungere insieme il limite superiore? {#_3}

Che i due limiti si leggano ciascuno non significa che si possano ottenere insieme. Passiamo a tre luoghi candidati. Si sa solo che la massa di probabilità che il pacco sia in A o in B è 0.6, e in B o in C è 0.4. Il limite superiore di A è 0.6, quello di B è 1. Possono raggiungere insieme i rispettivi limiti superiori?

```pycon
>>> shipment = Evidence({Element({"甲", "乙"}): 0.6, Element({"乙", "丙"}): 0.4})
>>> [pl(Element({x}), shipment) for x in "甲乙丙"]
[0.6, 1.0, 0.4]
>>> bel(Element({"甲", "乙"}), shipment)
0.6

```

**Soluzione.** Se la probabilità di A raggiunge 0.6, tutta la massa dell'elemento focale {A, B} va ad A. In quel caso B può ottenere al massimo 0.4 da {B, C}. I due limiti superiori dipendono da ripartizioni diverse della stessa massa e non si possono raggiungere insieme. Tutte le distribuzioni di probabilità che soddisfano $P(A)\geq\operatorname{Bel}(A)$ (per ogni evento $A$) formano l'**insieme credale** (credal set).

## 1.4　Disegnare le probabilità compatibili come regione {#credal-set}

Il fatto che i limiti superiori non si possano raggiungere insieme mostra che dietro questi limiti c'è più di una probabilità compatibile. Indichiamo con $x$ la parte della prima massa assegnata ad A e con $z$ la parte della seconda assegnata a C. Nell'ordine A, B, C, il risultato della ripartizione è

$$
p=(x,1-x-z,z),\qquad 0\le x\le0.6,\quad 0\le z\le0.4.
$$

Guardando solo l'asse orizzontale $x$ e l'asse verticale $z$, è un rettangolo. Scrivendo anche la probabilità di B, i quattro vertici stanno tutti sul piano in cui la somma delle tre probabilità è 1. Si provi a dare tutta la massa di ogni elemento focale a uno dei luoghi ed elencare queste quattro ripartizioni estreme.

[![I quattro vertici mostrano le ripartizioni estreme verso A, B e C. In alto a destra B riceve zero.](../../assets/corners.png){ .lesson-figure }](../../assets/corners.png)

```pycon
>>> corners = [(x, round(1 - x - z, 2), z) for x in (0.0, 0.6) for z in (0.0, 0.4)]
>>> corners
[(0.0, 1.0, 0.0), (0.0, 0.6, 0.4), (0.6, 0.4, 0.0), (0.6, 0.0, 0.4)]
>>> event = Element({"甲", "丙"})
>>> totals = [x + z for x, y, z in corners]
>>> (min(totals), max(totals)) == (bel(event, shipment), pl(event, shipment))
True

```

Perché basta guardare i quattro vertici? La probabilità di un evento è una funzione lineare delle coordinate, e ogni punto interno si scrive come media pesata dei quattro vertici. Si provi ancora, fissando i costi di invio ad A, B, C rispettivamente a 2, 5, 1. Il costo atteso è $5-3x-4z$, il minimo 1.6, il massimo 5. Calcolando solo i limiti inferiore e superiore di ogni luogo è facile sostituire insieme i tre limiti inferiori e ottenere una ripartizione con probabilità totale nulla. [Cuzzolin, La geometria delle funzioni di credenza](https://doi.org/10.1007/978-3-030-63153-6_7)

## 1.5　Lettura facoltativa: quando si può parlare di copertura del 90% {#calibration}

Torniamo alle registrazioni di pioggia. 0.42 e 0.82 sono i due limiti di probabilità dello stesso evento. Danno l'intervallo dei valori compatibili, senza un modello di campionamento ripetuto. Per disegnare un intervallo di un parametro sconosciuto bisogna anche dire come cambiano i dati nelle misure ripetute. Si legga l'esempio gaussiano di Martin e Liu. Si suppone che il valore misurato $X$ segua una normale di media $\theta$ e varianza 1, e si osserva $x=5$. Sia $\Phi$ la funzione di ripartizione della normale standard.

Al parametro vero, $U=\Phi(X-\theta)$ è uniforme tra 0 e 1. Si estrae a parte un numero uniforme indipendente $V$, e si usa un intervallo casuale centrato in 0.5 e di raggio $|V-0.5|$ per coprire l'ignoto $U$. Sostituendo il valore candidato $t$, la probabilità che l'intervallo contenga $\Phi(x-t)$ è la sua Pl puntuale. [Equazioni originali (2.7), (2.12), (3.4)](https://arxiv.org/abs/1206.4091)

$$
\operatorname{Pl}_x(t)=1-|2\Phi(x-t)-1|.
$$

```pycon
>>> from statistics import NormalDist
>>> normal = NormalDist()
>>> observed = 5.0
>>> [round(1 - abs(2 * normal.cdf(observed - t) - 1), 4) for t in (3, 5, 7)]
[0.0455, 1.0, 0.0455]
>>> radius = normal.inv_cdf(0.95)
>>> round(observed - radius, 4), round(observed + radius, 4)
(3.3551, 6.6449)

```

Tenendo i candidati con Pl maggiore di 0.1 si ottiene l'intervallo aperto tra i due estremi di sopra. Perché la copertura è esattamente del 90%? Al parametro vero la condizione si semplifica in $0.05<U<0.95$, e le misure ripetute cadono in questo segmento con probabilità 0.9. Qui i due estremi sono nelle unità del valore misurato, e il 90% descrive la frequenza con cui gli intervalli costruiti in modo ripetuto coprono il parametro fisso.

## 1.6　Testi originali e implementazione {#_4}

I due limiti nascono in realtà dalla stessa costruzione. Dempster deriva le probabilità inferiore e superiore da uno spazio di probabilità preesistente e da un'applicazione multivalore. Shafer descrive direttamente con la massa sugli insiemi il sostegno dell'evidenza e discute come fondere evidenze di fonti diverse. Nguyen studia a parte il rapporto tra insiemi casuali e funzioni di credenza. Leggendoli a confronto, si cerchi prima in ogni articolo qual è l'oggetto che porta la probabilità, poi da dove viene l'insieme. [Dempster 1967](https://doi.org/10.1214/aoms/1177698950) · [Shafer 1976](https://doi.org/10.1515/9780691214696) · [Nguyen, capitolo 5 dell'antologia](https://doi.org/10.1007/978-3-540-44792-4_5)

Aprire l'[implementazione di bel](../../api/math/func.md#dstz.math.func.bel), trovare `focal.issubset(hypothesis)`. Poi leggere l'[implementazione di pl](../../api/math/func.md#dstz.math.func.pl) e vedere come `isdisjoint` scarta gli insiemi disgiunti. Verificare i due estremi con la [figura del tempo](../evidence.md).

Bel e Pl sono entrambe somme cumulative sui sottoinsiemi, lette in una sola direzione: data la massa si calcolano i due limiti, ma per ricavare dai limiti quanto si è assegnato un insieme stesso bisogna invertire la cumulazione. L'unità successiva inverte questa cumulazione e ricava da Bel e Pl la massa di ciascun elemento focale.

## 1.7　Risorse correlate {#resources}

Il calcolo a mano dei quattro vertici è fattibile solo con due variabili; con più variabili bisogna passare a un risolutore. Si usi il [risolutore di programmazione lineare di SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html) per verificare i limiti inferiore e superiore del costo di spedizione. Con le variabili $(x,z)$, si ponga `bounds=[(0, 0.6), (0, 0.4)]`, i coefficienti obiettivo `[-3, -4]` e si aggiunga la costante 5 al minimo. Per il massimo si nega il vettore dei coefficienti obiettivo e si sottrae dal 5 il minimo ottenuto.

## 1.8　Riferimenti bibliografici (References) {#references}

1. Fabio Cuzzolin (2021). [The geometry of belief functions](https://doi.org/10.1007/978-3-030-63153-6_7). *The Geometry of Uncertainty*, 323–349.
2. Ryan Martin, Chuanhai Liu (2012). [Inferential models: A framework for prior-free posterior probabilistic inference](https://arxiv.org/abs/1206.4091). *arXiv*, 1206.4091.
3. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
4. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
5. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.

[Unità successiva　Ricavare la massa dalla credenza](transforms.md) · [Percorso di apprendimento](index.md)
