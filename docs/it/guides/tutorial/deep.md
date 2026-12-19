---
title: Apprendimento profondo con evidenza (Evidential Deep Learning) e stima dell'incertezza
description: Due classificatori danno le stesse probabilità; come capire quale ha un'evidenza più solida? Con DSTZ si costruisce una distribuzione di Dirichlet dall'output della rete, si confrontano le funzioni di perdita EDL, la fusione multivista e la regressione evidenziale.
image: assets/dirichlet.png
---

# 11　Apprendimento profondo con evidenza

!!! abstract "Punti chiave del capitolo"
    - **Problema**: softmax è determinato solo dalle differenze a coppie; la stessa coppia `[0.5,0.5]` può venire da ignoranza totale o da molta evidenza, e il vettore di probabilità non ha un posto per la quantità totale di evidenza.
    - **Guida**: per tenere un totale per ogni classe, quale attivazione non negativa dovrebbe sostituire softmax nell'ultimo strato? Come si ottengono da output non negativi un supporto per classe, una massa di indecisione e una concentrazione totale? Dopo l'addestramento con un'altra perdita, la stessa media predittiva preferirà una concentrazione maggiore o minore?
    - **Metodo**: a ogni classe si assegna un'evidenza non negativa $e_k$, si pongono $\alpha_k=e_k+1$ e $S=\sum_k\alpha_k$, quindi $b_k=e_k/S$ e $u=K/S$, con $K$ numero di classi.
    - **Limiti**: trattare l'output non negativo come parametro di Dirichlet è una scelta di modellazione; quanto grande debba essere $e_k$ lo sceglie l'obiettivo di addestramento, e cambiando perdita cambia la calibrazione.

**Struttura del capitolo**

```mermaid
mindmap
  root((Apprendimento profondo con evidenza e incertezza))
    11.1 Distribuzione di Dirichlet
      Output non negativi e allocazione della massa
    11.2 Perdita e calibrazione
      Errore quadratico
      Ordinamento e calibrazione
    11.3-11.5 Fusione
      Congiunzione di due riconoscitori
      Aumento di evidenza a due viste
      Cambiare regola cambia dove va il conflitto
    11.6 Elementi focali rappresentabili
      Limiti per singoletti e insieme completo
      Elementi focali insiemistici
    11.7 Due varianze nella regressione
      Rumore di osservazione e varianza della media
```

### Richiamo delle unità precedenti

Fino all'unità 10 l'evidenza è scritta come tabella di masse: la massa è agganciata agli insiemi candidati (elementi focali) e le operazioni si eseguono sulla tabella. L'unità 10 converte in supporto la distanza dal punto di interrogazione $x$ ai prototipi (punti rappresentativi) $v_i$ secondo $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$, dove $\alpha_i$ è il supporto massimo e $\gamma_i$ l'intensità di decadimento della distanza; la classe singola $k$ riceve $s_i u_{ik}$ secondo il grado di appartenenza del prototipo a essa, $u_{ik}$, e il resto $1-s_i$ rimane all'insieme completo. Quando il punto di interrogazione si trova nel punto medio 1 tra 0 e 2, i due prototipi danno 0.5 alla propria classe e lasciano 0.5 all'insieme completo; intersecando a coppie ed escludendo l'insieme vuoto come nell'unità 4, A, B e l'insieme completo ricevono $0.25/0.75=1/3$ ciascuno. L'unità 5 colloca la massa delle intersezioni vuote nell'insieme vuoto, nell'insieme completo o nell'unione, oppure la restituisce in proporzione alle due parti; la BetP dell'unità 6 divide poi equamente la massa di ogni elemento focale non vuoto tra tutti i suoi atomi (esiti singoli) e normalizza sul totale non vuoto, per esempio sommando metà di 0.40 a 0.42 per ottenere 0.62.

Queste letture presuppongono tutte una tabella di masse già scritta su un quadro fisso; nell'unità 10 il supporto è dato direttamente da una funzione di distanza e ogni parametro corrisponde a una grandezza individuabile. L'output dell'ultimo strato di una rete, invece, è un vettore di probabilità softmax le cui componenti sommano a 1; la stessa coppia `[0.5,0.5]` può venire dall'ignoranza totale come da molta evidenza, il vettore non ha un posto per la quantità totale di evidenza, e quando due reti danno ciascuna un vettore di probabilità non c'è un'operazione di congiunzione già pronta.

### Limiti precedenti

- **Risponde solo in modo relativo tra le classi**: l'output softmax dà solo proporzioni relative, senza un termine di totale, e non distingue l'ignoranza totale da molta evidenza (i due casi possono corrispondere a $u=1$ e $u=0.1$).
- **La lettura dell'unità 10 dipende dai prototipi**: lo strato dei prototipi ricava il supporto dalla posizione e dal grado di appartenenza dei prototipi, e non è utilizzabile direttamente per una rete che emette solo probabilità softmax.
- **Nessuna scala comune per due reti**: quando due reti danno ciascuna un vettore di probabilità, `[0.5, 0.5]` non rivela quanto sia forte il supporto dell'una e dell'altra, e tra vettori di probabilità non esiste un'operazione di congiunzione; le sezioni 11.3 e 11.4 leggono ogni rapporto come massa prima di fonderli.

### L'intuizione di questa unità

- **Punto di partenza**: la sezione 11.1 elimina softmax dall'ultimo strato e usa un'attivazione non negativa, emettendo per ogni classe un numero non negativo $e_k$, e prende $\alpha_k=e_k+1$ e $S=\sum_k\alpha_k$ come parametri di Dirichlet.
- **Tre grandezze dallo stesso insieme di output**: $b_k=e_k/S$ registra il supporto relativo, $u=K/S$ registra ciò che non è ancora impegnato, $S$ registra il totale.
- **Riparto equo tra le classi**: con tasso base uniforme e concentrazione iniziale 1, dividere equamente la massa dell'insieme completo dà la media di Dirichlet: $b_k+u/K=(e_k+1)/S$.
- **Leggibile voce per voce**: $b_k$ e $u$ si riscrivono direttamente in Bel/Pl, le regole di congiunzione valgono come sempre e anche la massa di conflitto si può calcolare.
- **Il cambio di scala non cambia la scala**: softmax perde la scala su cui vive il totale, e una trasformazione che dipende solo dalle differenze a coppie non può recuperarla.

!!! important "Formule chiave"
    $$b_k=\frac{e_k}{S},\qquad u=\frac{K}{S},\qquad S=\sum_k\alpha_k,\quad \alpha_k=e_k+1$$

### Limiti e costi

- **Perdita sulle due serie di evidenza**: la sezione 11.2 calcola la perdita a errore quadratico per i due output di evidenza $(0,0)$ e $(9,9)$ (entrambi con probabilità predette `[0.5,0.5]`), ottenendo rispettivamente 0.6667 e 0.5238.
- **Un $u$ più piccolo non è ancora stabilito**: se un $u$ più piccolo sia più affidabile va verificato a parte su un insieme di validazione, con ordinamento e calibrazione (sezione 11.2).
- **Preferenza dell'errore quadratico**: a parità di media, la perdita a errore quadratico premia concentrazioni maggiori; la regolarizzazione in addestramento, la funzione di attivazione dell'evidenza e lo spostamento del test set influiscono tutti sul $u$ osservato (sezione 11.2).
- **Ambito e addestramento**: quando la testa di classificazione accetta solo singoletti e l'insieme completo, non può dare direttamente massa a $\{A,B\}$; se si vogliono conservare le stesse probabilità predette, la massa si può solo ricondurre ai singoletti, e allora i limiti inferiore e superiore dei singoletti si restringono (sezione 11.6); quando l'estrattore di caratteristiche è condiviso, l'aumento richiede supporto nei dati (sezione 11.4).

!!! warning "Errori frequenti"
    La stessa coppia `[0.5,0.5]` può venire da $u=1$ o da $u=0.1$; prima di chiedere una revisione ordinando per $u$, confermare che il tasso di errore sull'insieme di validazione varia davvero con $u$.

## 11.1　Da output non negativi alla distribuzione di Dirichlet {#dirichlet}

Poiché un vettore di probabilità non ha un totale, l'ultimo strato elimina softmax e usa un'attivazione non negativa come ReLU o Softplus, emettendo un numero non negativo per classe. Nel modello di classificazione di Sensoy et al., la rete emette per ciascuna delle $K$ classi un numero non negativo $e_k$. Qui $K$ indica il numero di classi. Con tasso base uniforme e concentrazione iniziale unitaria, il parametro di Dirichlet di ogni classe è $\alpha_k=e_k+1$ e la concentrazione totale è $S=\sum_k\alpha_k$. La distribuzione di Dirichlet descrive la distribuzione dell'intero vettore di probabilità delle classi. La sua media è

$$
\mathbb{E}[p_k]=\frac{\alpha_k}{S}.
$$

Scrivendo la massa del singoletto come $b_k=e_k/S$ e la massa dell'insieme completo come $u=K/S$, dividere equamente la massa dell'insieme completo dà esattamente la stessa media.

$$
b_k+\frac{u}{K}=\frac{e_k+1}{S}.
$$

```pycon
>>> from dstz import Element, edl
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> opinions = edl.dirichlet([[0, 0], [9, 9]])
>>> opinions.probability.tolist(), opinions.uncertainty.tolist()
([[0.5, 0.5], [0.5, 0.5]], [[1.0], [0.1]])
>>> m = edl.to_evidence([9, 9], ["甲", "乙"])
>>> m[Element({"甲"})], m[Element({"甲", "乙"})], betp(m)[Element("甲")]
(0.45, 0.1, 0.5)

```

Le due righe di evidenza in ingresso sono $(0,0)$ e $(9,9)$; aggiungendo la concentrazione iniziale unitaria si ottengono $(1,1)$ e $(10,10)$. Le concentrazioni totali delle due righe sono 2 e 20, quindi le masse dell'insieme completo sono $2/2=1$ e $2/20=0.1$. Il vettore di probabilità della prima riga è distribuito uniformemente sul segmento della classificazione binaria, il secondo è concentrato vicino al punto medio. Entrambi danno ad A una probabilità predetta del 50%. Se si dispone solo di un'etichetta di classe, valutando queste due previsioni con la verosimiglianza marginale $p(y\mid\alpha)=\alpha_y/S$ si ottiene $1/2$ in entrambi i casi, lo stesso punteggio. Interpretare un $u$ più piccolo come più affidabile richiede comunque una verifica indipendente. [Sensoy, Kaplan e Kandemir 2018, equazioni (1)–(5)](https://arxiv.org/abs/1806.01768v3)

[![Beta(1, 1) è uniforme. Beta(10, 10) si concentra attorno alla stessa media 0.5.](../../assets/dirichlet.png){ .lesson-figure }](../../assets/dirichlet.png)

L'asse orizzontale mostra la probabilità che il modello assegna alla classe A, l'asse verticale la densità di probabilità. In classificazione binaria, la distribuzione marginale della probabilità della classe A è la distribuzione Beta mostrata in figura.

### 11.1.1　I tassi di base nella logica soggettiva {#opinion}

Un'opinione binaria scrive supporto, opposizione e massa indecisa come $(b,d,u)$, la cui somma è 1. Se la parte indecisa si assegna ad A secondo il tasso di base $a$, la probabilità proiettata è $b+au$. Confrontiamo due opinioni che, divise equamente, danno entrambe 0.5 ad A. Se il tasso di base di A passa da 0.5 a 0.8, quale delle due è più influenzata? [Jøsang, Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1)

```pycon
>>> for support, unknown in [(0.0, 1.0), (0.45, 0.1)]:
...     print([round(support + base * unknown, 2) for base in (0.5, 0.8)])
[0.5, 0.8]
[0.5, 0.53]

```

La variazione della probabilità proiettata è $(0.8-0.5)u$. Le masse indecise delle due opinioni sono 1 e 0.1, quindi le variazioni sono 0.3 e 0.03. Qui l'opinione è fissata e cambia solo la convenzione di proiezione. La chiamata `edl.dirichlet` qui sopra usa una concentrazione iniziale uniforme che aggiunge 1 a ogni classe ($\alpha_k=e_k+1$).

## 11.2　Cosa succede cambiando la perdita {#loss}

La sezione 11.1 legge $u$ come grado di evidenza insufficiente, ma quanto grande debba essere $e_k$ lo decide l'obiettivo di addestramento, e cambiando perdita cambia la calibrazione; conviene quindi confrontarlo con un'altra funzione obiettivo. Supponiamo che la classe vera sia A, con vettore di etichette $y=(1,0)$. Nel calcolare l'errore quadratico atteso della probabilità predetta, il contributo di ogni classe contiene il quadrato dello scostamento della media e la varianza di Dirichlet. Poniamo $\mu_k=\alpha_k/S$.

$$
\mathcal L=\sum_k (y_k-\mu_k)^2+\sum_k\frac{\mu_k(1-\mu_k)}{S+1}.
$$

Per entrambe le previsioni il primo termine è 0.5, mentre il secondo termine è $0.5/3$ e $0.5/21$. Qui si usa `mse` con la regolarizzazione KL disattivata.

```pycon
>>> outputs = [[0, 0], [9, 9]]
>>> labels = [[1, 0], [1, 0]]
>>> edl.classification_loss(outputs, labels, kind="mse", kl_weight=0).round(4).tolist()
[0.6667, 0.5238]

```

A parità di media, questo obiettivo premia concentrazioni maggiori. Quale regolarizzazione si aggiunge in addestramento, come si sceglie la funzione di attivazione dell'evidenza e come si sposta il test set possono influire tutti sul $u$ osservato. Per verificare se riesce a individuare gli errori, si fissano insieme di addestramento e modello, si ordina per $u$ dal più basso al più alto, si traccia sull'insieme di validazione la quota di campioni trattenuti in funzione del tasso di errore, e si confronta con l'ordinamento per probabilità predetta massima dal più alto al più basso. La calibrazione delle probabilità richiede invece un controllo a parte dell'accuratezza dentro lo stesso intervallo di probabilità. [L'analisi di Shen et al. su EDL](https://arxiv.org/abs/2402.06160) · [L'analisi di Juergens et al. sulle perdite del secondo ordine](https://proceedings.mlr.press/v235/juergens24a.html)

## 11.3　Come due riconoscitori danno un solo giudizio {#classifiers}

Avendo l'evidenza di un singolo modello, i due rapporti vanno comunque uniti in uno, e tra vettori di probabilità non esiste un'operazione di congiunzione. [Il capitolo 27 dell'antologia](https://doi.org/10.1007/978-3-540-44792-4_27) discute la combinazione di classificatori nel riconoscimento di caratteri. Supponiamo che entrambi i riconoscitori leggano il carattere A e che i due rapporti siano rappresentati da funzioni di supporto semplici con supporto 0.8 e 0.6. Se le fonti sono indipendenti, entrambi i rapporti lasciano all'insieme completo una massa di $0.2\times0.4=0.08$. Le altre tre intersezioni sono tutte A, quindi la massa di A è $1-0.08=0.92$.

```pycon
>>> from dstz import Evidence, ds_rule
>>> character, alphabet = Element({'甲'}), Element({'甲', '乙'})
>>> reader1 = Evidence({character: 0.8, alphabet: 0.2})
>>> reader2 = Evidence({character: 0.6, alphabet: 0.4})
>>> round(ds_rule(reader1, reader2)[character], 2)
0.92

```

Se i due riconoscitori condividono lo stesso risultato di preelaborazione, una macchia può farli sbagliare entrambi insieme. Prima si confronta la frequenza di errore congiunta con il prodotto delle due frequenze di errore individuali sui campioni macchiati, poi si giudica se l'ipotesi di indipendenza sia ragionevole. La sezione successiva usa un modello multivista moderno che costruisce le masse direttamente dalle quantità di evidenza di ciascuna vista.

## 11.4　Come si fondono due viste {#tmc}

Anche l'intersezione a coppie può fonderle, al prezzo di un numero di abbinamenti pari al prodotto del numero di elementi focali dei due lati, sicché con molte classi bisogna enumerare tutto. Se si tengono solo i singoletti e l'insieme completo, l'evidenza fusa si può calcolare direttamente nei tensori. Siano $e_k$ e $f_k$ le evidenze della classe $k$ nelle due viste. La massa del singoletto dopo la congiunzione proviene da tre termini: «singoletto con lo stesso singoletto», «singoletto con l'insieme completo» e «insieme completo con singoletto». Da $b_k=e_k/S$ e $u=K/S$ si sa che la quantità di evidenza si recupera dal rapporto di massa $K b_k/u$. Dividendo la somma di questi tre termini per il prodotto delle due masse dell'insieme completo, il fattore di normalizzazione si cancella. Moltiplicando poi per il numero di classi si ottiene

$$
e_k^{\mathrm{fused}}=e_k+f_k+\frac{e_k f_k}{K}.
$$

```pycon
>>> views, classes = [[2, 0], [0, 2]], ["甲", "乙"]
>>> fused = edl.fuse_views(views)
>>> fused.tolist()
[2.0, 2.0]
>>> first, second = (edl.to_evidence(v, classes) for v in views)
>>> edl.to_evidence(fused, classes) == ds_rule(first, second)
True
>>> edl.fuse_views([[2, 0], [2, 0]]).tolist()
[6.0, 0.0]

```

Quando le due viste supportano rispettivamente A e B, il termine incrociato $e_k f_k/K$ è nullo per entrambe le classi, e l'evidenza fusa è $(2,2)$. L'ultima riga ripete in input la stessa vista, e l'evidenza di A sale a $2+2+2\times2/2=6$. Se le due viste condividono l'estrattore di caratteristiche, occorre verificare che questo aumento abbia una base nei dati. Si può usare una vista duplicata come controllo, per confrontare il guadagno portato da una vera seconda vista. [TMC di Han et al.](https://arxiv.org/abs/2102.02051) · [Dati a sei viste e implementazione dell'addestramento](../learning.md)

### 11.4.1　Cosa si perde guardando solo la perdita di fusione durante l'addestramento {#joint-loss}

Le due opinioni precedenti supportano rispettivamente A e B. Aggiungendo 1 a ciascun vettore di evidenza $[2,0]$ e $[0,2]$ della sezione precedente, i vettori di concentrazione delle due viste sono $\alpha=[3,1]$ e $[1,3]$; aggiungendo 1 all'evidenza fusa $[2,2]$ si ottiene $\alpha=[3,3]$. Supponendo che il valore vero sia A e seguendo [Han et al., equazioni (8)–(11)](https://arxiv.org/abs/2102.02051v1), si disattiva per ora la regolarizzazione KL. La perdita di ogni opinione è $\psi(S)-\psi(\alpha_{\text{A}})$. Per parametri interi positivi, usando $\psi(i+1)-\psi(i)=1/i$, basta sommare i reciproci da $\alpha_{\text{A}}$ a $S-1$.

```pycon
>>> alphas = [[3, 1], [1, 3], [3, 3]]
>>> losses = [sum(1/i for i in range(a, a+b)) for a, b in alphas]
>>> [round(value, 4) for value in losses]
[0.3333, 1.8333, 0.7833]
>>> round(sum(losses), 4)
2.95

```

Guardando solo la perdita di fusione 0.7833 non si distingue quale vista abbia dato evidenza alla classe sbagliata. L'addestramento congiunto conta tutte e tre le perdite, e la seconda vista contribuisce di più. Nell'[esempio di addestramento multivista](../learning.md) si può rimettere la regolarizzazione KL con `multiview_loss`.

## 11.5　Se si cambia la regola di fusione, cambia la probabilità di classificazione? {#view-conflict}

Cambiare la regola di fusione sposta dove cade la massa di conflitto, mentre la probabilità di decisione che si ottiene dividendo equamente l'insieme completo può non risentirne. Torniamo alle due viste con opinioni opposte. Ogni vista dà metà della propria massa alla classe che supporta e lascia l'altra metà all'insieme completo. Delle quattro coppie di intersezioni una è vuota, e la massa di conflitto è 0.25. Se si usa la regola di Yager e si trasferisce questa parte all'insieme completo, si guardano gli output dei due modelli.

```pycon
>>> from dstz.evpiece import yager_rule
>>> normalized = ds_rule(first, second)
>>> transferred = yager_rule(first, second, frame=set(classes))
>>> for result in (normalized, transferred):
...     print(betp(result)[Element("甲")], round(result[Element(set(classes))], 4))
0.5 0.3333
0.5 0.5

```

La regola di Dempster divide ciascuna delle tre masse non nulle per 0.75, dando massa dell'insieme completo $0.25/0.75=1/3$. La regola di Yager somma il conflitto all'insieme completo, dando massa dell'insieme completo $0.25+0.25=0.5$. In entrambi i risultati le masse di A e B sono simmetriche, e dopo aver diviso equamente la massa dell'insieme completo la probabilità di decisione di A è 0.5 in tutti e due. Se il sistema chiede una revisione umana quando la massa dell'insieme completo supera 0.4, solo il secondo risultato va in revisione. Questa soglia è un'ipotesi dell'esercizio. Si guardino di nuovo le [regole di combinazione dell'unità 5](conflict.md) e si trovi dove è finito il conflitto di 0.25 in ciascun caso.

## 11.6　In una classificazione a tre classi, la rete può esprimere da sola «A o B»? {#power-set}

Con un'evidenza per classe più l'insieme completo, i soli posti dove mettere massa sono i singoletti e l'insieme completo; dare massa ad «A o B» richiede di ammettere elementi focali che non sono singoletti. Aggiunta la terza classe C, supponiamo di voler dare ad «A o B» una massa di 0.6 e lasciare il restante 0.4 all'insieme completo. Passando a una testa di classificazione che ammette solo classi singole e l'insieme completo, si possono conservare i limiti inferiore e superiore originali tenendo anche le probabilità predette?

```pycon
>>> from dstz import Evidence, bel, pl
>>> pair = Element({"甲", "乙"})
>>> group = Evidence({pair: 0.6, Element({"甲", "乙", "丙"}): 0.4})
>>> restricted = edl.to_evidence([2.25, 2.25, 0], ["甲", "乙", "丙"])
>>> class_a = Element({"甲"})
>>> for result in (group, restricted):
...     print([round(betp(result)[Element(k)], 4) for k in "甲乙丙"])
...     print(round(float(bel(class_a, result)), 2), round(float(pl(class_a, result)), 2))
[0.4333, 0.4333, 0.1333]
0.0 1.0
[0.4333, 0.4333, 0.1333]
0.3 0.7

```

La seconda assegnazione divide 0.6 in parti uguali tra A e B, mantenendo la massa dell'insieme completo a 0.4. Invertendo $e_k=K b_k/u$, la quantità di evidenza di entrambe le classi è $3\times0.3/0.4=2.25$. La probabilità di decisione di A resta $0.3+0.4/3\approx0.4333$, ma il limite inferiore di A sale a 0.3 e il limite superiore scende a $0.3+0.4=0.7$. Se si conservano i tre limiti inferiori dei singoletti della prima assegnazione, le tre masse dei singoletti della seconda devono essere tutte nulle, e il totale 1 può solo andare all'insieme completo, spingendo così la probabilità predetta di C a un terzo. Questa contraddizione viene dagli elementi focali ammessi nell'output. Con questo esempio in mente, si legga la Power-Set Network proposta da Zhou et al. a BELIEF 2026, si verifichi come il canale di classificazione corrisponda a elementi focali che possono intersecarsi e come gli autori valutino lo screening dell'incertezza. [Abstract e testo integrale](https://doi.org/10.1007/978-3-032-41960-6_9)

## 11.7　Variante per la regressione: una stessa distribuzione predittiva si può dividere in due varianze? {#regression}

Un output continuo non ha classi a cui assegnare evidenza, e la varianza predittiva mescola il rumore di osservazione con l'incertezza sulla media. Nel modello normale-inversa-gamma i parametri sono, in ordine, la posizione $\gamma$, il peso di precisione della media $\nu$, la forma $\alpha$ e la scala $\beta$. La distribuzione predittiva è una Student t con $2\alpha$ gradi di libertà, posizione $\gamma$ e scala al quadrato $\beta(1+\nu)/(\nu\alpha)$. Si pongono $\gamma=0,\alpha=2$ e si provano due coppie diverse di $\nu,\beta$.

```pycon
>>> for params in ([0, 1, 2, 1], [0, 3, 2, 1.5]):
...     prediction = edl.regression_prediction(params)
...     print(float(prediction.aleatoric), float(prediction.epistemic))
1.0 1.0
1.5 0.5

```

**Soluzione.** Entrambe le coppie hanno 4 gradi di libertà e scala al quadrato 1. Con $d>2$ gradi di libertà, la varianza di una Student t è la scala al quadrato moltiplicata per $d/(d-2)$, quindi in questo esempio la varianza totale è 2 in tutti e due i casi. La scomposizione in varianza del rumore dei dati $\beta/(\alpha-1)$ e varianza della media $\beta/[\nu(\alpha-1)]$ è invece diversa. Le due coppie di parametri danno una distribuzione predittiva identica ma scomposizioni diverse: questo mostra che né la sola distribuzione predittiva né la verosimiglianza della stessa osservazione possono determinare univocamente la decomposizione della varianza; servono misure ripetute, variazioni della numerosità del campione di addestramento o ipotesi aggiuntive. Per mettere alla prova la scomposizione si possono fare misure ripetute su un input fisso e poi variare la numerosità del campione di addestramento, osservando come rispondono i due termini. [Amini et al. 2020](https://arxiv.org/abs/1910.02600)

### 11.7.1　Stessa distribuzione predittiva, stessa perdita di regressione? {#der-loss}

Si riprendono le due coppie di parametri di sopra. Le densità predittive sono identiche, e anche le verosimiglianze negative per la stessa osservazione sono uguali. [Amini et al., equazioni (8)–(10)](https://arxiv.org/abs/1910.02600v2) aggiungono anche $\lambda |y-\gamma|(2\nu+\alpha)$. Ponendo $\lambda=1$, si vede se il termine di regolarizzazione riesce a distinguerle.

```pycon
>>> for y in (0, 1):
...     print([abs(y - gamma)*(2*nu + alpha)
...            for gamma, nu, alpha, beta in ([0, 1, 2, 1], [0, 3, 2, 1.5])])
[0, 0]
[4, 8]

```

Quando la previsione cade esattamente, le perdite delle due coppie sono uguali. Con scostamento assoluto 1, i termini di regolarizzazione sono 4 e 8, e la perdita totale della seconda coppia è maggiore di 4. Nell'[esempio di addestramento della regressione](../learning.md) si può confrontare con `regression_loss` la perdita totale con coefficiente di regolarizzazione 0 e 1.

Dall'[uso dell'output di classificazione](../functions/edl.md#usage-dstz.edl.dirichlet) si entra in [dirichlet](../../api/edl.md#dstz.edl.dirichlet), [classification_loss](../../api/edl.md#dstz.edl.classification_loss) e [fuse_views](../../api/edl.md#dstz.edl.fuse_views). Durante l'addestramento si conservano i tensori del backend. `to_evidence` converte un singolo campione in float Python ed è adatto alle interrogazioni dopo l'inferenza. Le due varianze corrispondenti ai parametri di regressione si possono verificare in [regression_prediction](../../api/edl.md#dstz.edl.regression_prediction).

Restano due costi: l'ordine di grandezza dell'evidenza lo fissa la perdita, e $u$ va verificato su un insieme di validazione con ordinamento e calibrazione; quando la testa di classificazione accetta solo singoletti e l'insieme completo, non può rappresentare direttamente «A o B», e a parità di probabilità predette i limiti inferiore e superiore dei singoletti si restringono. Il capitolo successivo tratta le misure: come la dispersione della massa sulle etichette degli elementi focali e il numero di candidati dentro ciascun elemento focale si combinano in un unico numero di incertezza.

## 11.8　Risorse correlate {#resources}

Si esegue un confronto con la [distribuzione di Dirichlet di PyTorch](https://docs.pytorch.org/docs/stable/distributions.html#dirichlet). Si passano a `Dirichlet` un vettore di concentrazione e il suo decuplo, e si confrontano `mean` e `variance` dei due oggetti. A parità di media, quale insieme di campioni è più concentrato?

## 11.9　Riferimenti bibliografici (References) {#references}

1. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
2. Audun Jøsang (2016). [Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1). *Springer*.
3. Maohao Shen et al. (2024). [Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160). *arXiv*, 2402.06160.
4. Mira Juergens et al. (2024). [Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html). *Proceedings of Machine Learning Research*, 235, 22624–22642.
5. Galina Rogova (2008). [Combining the Results of Several Neural Network Classifiers](https://doi.org/10.1007/978-3-540-44792-4_27). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 683–692.
6. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
7. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
8. Alexander Amini et al. (2020). [Deep Evidential Regression](https://arxiv.org/abs/1910.02600v2). *arXiv*, 1910.02600v2.
9. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
10. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.

[Unità successiva　Incertezza e quantità di informazione](information.md) · [Percorso di apprendimento](index.md)
