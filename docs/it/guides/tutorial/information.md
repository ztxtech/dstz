---
title: La formula dell'entropia di Deng e il calcolo in Python · L'incertezza nella teoria dell'evidenza
description: Calcolare con lo stesso insieme di elementi focali l'entropia di Shannon, la non specificità di Hartley pesata e l'entropia di Deng, confrontare come le tre misure trattano la dimensione dell'insieme di candidati e derivare la distribuzione di massima entropia.
image: assets/entropy.png
---

# 12 Incertezza e quantità di informazione

!!! abstract "Punti chiave del capitolo"
    - **Problema**: quanto è incerta una funzione di massa, ovvero un solo numero che copra sia la dispersione delle etichette degli elementi focali sia il numero di candidati all'interno di ciascun elemento focale.
    - **Guida**: la dispersione delle etichette degli elementi focali e il numero di candidati al loro interno, a quali quantità si possono scrivere? Per far contare a un termine solo la dispersione delle etichette e all'altro solo la dimensione interna, cosa mettere dentro il logaritmo? Quando il numero di stati interni si conta come numero di sottoinsiemi e quando come numero di permutazioni?
    - **Metodo**: $H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$, che somma i due termini in un'unica formula, con $g(A)$ specificato da chi usa il codice.
    - **Confine**: elementi focali non vuoti, massa normalizzata, somma sugli elementi focali di massa positiva, logaritmo in base 2; anche il limite superiore dipende dalla famiglia di elementi focali.

**Struttura del capitolo**

```mermaid
mindmap
  root((Incertezza e quantità di informazione))
    12.1 Due domande casuali
      Dispersione delle etichette H
      Dimensione interna N
    12.2 Numero di stati interni
      Conteggio dei sottoinsiemi non vuoti
      Eventi ordinati con le permutazioni
    12.3-12.4 Massima entropia e limite superiore
      Massa proporzionale al numero di stati
      Il limite superiore varia con la famiglia di elementi focali
    12.5 Varianza e temperatura
      Varianza della quantità di informazione
      Trasformazione di temperatura
    Confini e costi
      Mantenere coerente il criterio di conteggio
```

### Ripasso precedente

Le prime undici unità scrivono un'evidenza come funzione di massa $m$: la massa si distribuisce tra vari insiemi candidati (elementi focali) e le masse degli elementi focali sommano a 1. Per interrogare un evento $A$ si sommano le masse degli elementi focali interamente contenuti in $A$ e si ottiene il limite inferiore $\operatorname{Bel}(A)$, mentre sommando le masse degli elementi focali che intersecano $A$ si ottiene il limite superiore $\operatorname{Pl}(A)$ (unità 1); il radar dà 0.6 alla pioggia e 0.4 all'insieme completo, da cui si legge per la pioggia un limite inferiore 0.6 e un limite superiore 1, mentre la stazione a terra dà 0.3 al sereno e 0.7 all'insieme completo. L'unità 4 moltiplica a coppie gli elementi focali dei due rapporti e aggrega per intersezione: la massa con intersezione vuota è registrata come $K=0.6\times0.3=0.18$, e ogni termine non vuoto viene diviso per $1-K=0.82$; dalle unità 7 alla 11 si costruiscono tali tabelle a partire da verosimiglianze, regole, tabelle di relazione, vicini più prossimi e output di rete.

Tutte queste letture si riferiscono a un solo evento o a una sola coppia di input: i limiti scandiscono la tabella dei sottoinsiemi per evento e la massa di conflitto misura solo la parte che, dopo l'accoppiamento, ha intersezione vuota; nessuna di esse è un numero unico per l'incertezza dell'intera evidenza. Quando la massa è sparsa su più elementi focali, è più difficile indovinare quale elemento focale sia quello giusto; quando è concentrata in un grande elemento focale, è più difficile indovinare quale candidato al suo interno sia quello giusto. Questi due tipi di incertezza prima non avevano una definizione propria, né un modo per scriverli nella stessa formula, e neppure era definito con quanti stati contare all'interno di un elemento focale.

### Limiti precedenti

- **Letture evento per evento**: il radar dà 0.6 alla pioggia e 0.4 all'insieme completo; con Bel/Pl dell'unità 1 si legge per la pioggia solo un limite inferiore 0.6 e un limite superiore 1, e ogni evento richiede di scandire la tabella dei sottoinsiemi; dopo la fusione con la stazione a terra dell'unità 4 la massa dell'insieme vuoto è 0.18. Nessuna di queste letture è l'incertezza dell'intera evidenza.
- **Due termini in direzioni opposte**: quando tutta la massa va a $\{甲,乙\}$ la dispersione delle etichette è 0 e la dimensione interna è 1; dividendola in $\{甲\}$ e $\{乙\}$ con 0.5 ciascuno i due termini sono 1 e 0 (12.1). I due termini si classificano in ordini opposti e leggerli affiancati non dà comunque un numero unico.
- **Campionamenti diversi**: la dispersione delle etichette campiona le etichette degli elementi focali, mentre la dimensione interna campiona prima un elemento focale e poi guarda quanti candidati restano al suo interno; i due esperimenti campionano oggetti diversi e da una stima più fine di uno non si ricava l'altro. Nell'esempio di 12.1 le due misure si classificano in ordini opposti.
- **Nessun conteggio interno**: il testo precedente trattava l'elemento focale solo come insieme di membri e non definiva quanti stati distinguibili contenga un elemento focale di dimensione $k$; 12.2 scrive in $g(A)$ il conteggio per sottoinsiemi ($2^k-1$) oppure per permutazioni, e i due criteri danno numeri diversi.

### Intuizioni di questa unità

- **Numero di stati interni**: un insieme di dimensione $k$ ha $2^k-1$ sottoinsiemi non vuoti; scrivendo questo numero come $g(A)$ e mettendolo nel termine logaritmico di $H_g$, l'ordine di grandezza del secondo termine dipende dai $g(A)$ di ciascun elemento focale.
- **I due termini convivono**: $H(m)$ conta come si distribuiscono le etichette degli elementi focali, il termine logaritmico interno $\sum_A m(A)\log_2 g(A)$ conta quanti stati distinguibili ha ciascun elemento focale al suo interno; scritti in $H_g$, i due termini si sommano nell'unica formula, senza dover scegliere a parte una funzione di fusione. $N(m)$ è solo il termine interno per $g(A)=|A|$ e non coincide con il termine interno dell'entropia di Deng.
- **Entropia di Deng**: con $g(A)=2^{|A|}-1$; quando tutta la massa va a $\{甲,乙\}$ vale $\log_2 3\approx1.585$ bit, mentre divisa tra due punti singoli si ha $H=1$, $N=0$, con i due termini in ordini opposti.
- **Eventi ordinati**: si usa invece il numero di tutte le permutazioni parziali non vuote di un evento ordinato di lunghezza $k$, $\sum_{j=1}^k k!/(k-j)!$; 甲, 乙, 甲乙, 乙甲 sono in totale 4 stati interni, e la stessa coppia di atomi dà 2 bit.
- **Distribuzione ottima**: con $Z=\sum_A g(A)$ e $p_g(A)=g(A)/Z$ sulla famiglia di elementi focali ammessa, $H_g$ è uguale a $\log_2 Z$ meno la divergenza KL tra $m$ e $p_g$; il massimo è quindi $\log_2 Z$.

!!! important "Formula chiave"
    $$H_g(m)=H(m)+\sum_A m(A)\log_2 g(A)$$

    L'entropia di Deng prende $g(A)=2^{|A|}-1$; l'entropia RPS prende il numero di permutazioni parziali non vuote.

### Confini e costi

- **Convenzioni**: si somma solo sugli elementi focali di massa positiva; l'entropia di Shannon, la non specificità e l'entropia degli insiemi di permutazioni saltano da sole i termini a massa zero, mentre `deng_entropy` e `information_var` richiedono di rimuovere prima i termini segnaposto a massa zero, altrimenti sollevano `ValueError`; i logaritmi sono in base 2 e l'unità è il bit; $g(A)$ è dato da chi usa il codice.
- **Criterio**: lo stesso elemento focale binario, quando tutta la massa è concentrata su di esso, vale 1.585 bit contando i sottoinsiemi e 2 bit contando le permutazioni; due evidenze si possono confrontare solo con lo stesso criterio.
- **Il limite superiore dipende dalla famiglia di elementi focali**: per tre atomi, sul lato insiemistico si contano in totale 19 stati interni e sul lato permutazionale 117, con limiti superiori 4.2479 bit e 6.8704 bit; usando solo il singolo insieme di tre elementi si ottiene $\log_2 7$, che è 1.4406 bit in meno del limite insiemistico $\log_2 19$; quando compaiono effettivamente solo alcuni elementi focali, si ricalcola $Z$ sugli elementi focali ammessi.
- **Le tre misure hanno accenti diversi**: non sono tre approssimazioni dello stesso numero; nell'esempio di 12.1 dispersione delle etichette e dimensione interna si classificano in ordini opposti, e dopo il passaggio degli eventi ordinati al conteggio per permutazioni l'entropia dello stesso elemento focale binario passa da 1.585 bit a 2 bit (12.2). La fusione tra permutazioni e gli elementi focali grafo restano all'unità successiva.

!!! warning "Facili trabocchetti"
    Prendere il numero di sottoinsiemi o di permutazioni cambia l'entropia: lo stesso elemento focale binario, quando tutta la massa è concentrata su di esso, vale 1.585 bit contando gli insiemi e 2 bit contando le permutazioni; prima di confrontare si deve unificare il criterio di conteggio.
## 12.1　Due diversi problemi casuali {#_1}

Le due misure corrispondono ciascuna a un esperimento casuale, e questa sezione le separa innanzitutto: uno campiona l'etichetta dell'elemento focale, l'altro prima campiona un elemento focale e poi guarda quanti candidati restano al suo interno. Si suppone che gli elementi focali siano non vuoti e che la massa sia normalizzata. I logaritmi sono in base 2 e l'unità è il bit. Si somma solo sugli elementi focali di massa positiva. Considerando l'etichetta dell'elemento focale stesso come esito di un campionamento, l'entropia di Shannon misura la dispersione delle etichette.

$$
H(m)=-\sum_A m(A)\log_2 m(A).
$$

La non specificità di Hartley pesata calcola invece la dimensione logaritmica necessaria per distinguere i candidati all'interno di un elemento focale una volta ottenuto quell'elemento focale.

$$
N(m)=\sum_A m(A)\log_2 |A|.
$$

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.stat.moment import shannon_entropy, nonspecificity, deng_entropy, rps_entropy
>>> pair = Evidence({Element({"甲", "乙"}): 1.0})
>>> split = Evidence({Element({"甲"}): 0.5, Element({"乙"}): 0.5})
>>> for item in (pair, split):
...     print([round(float(f(item)), 3) for f in (shannon_entropy, nonspecificity, deng_entropy)])
[0.0, 1.0, 1.585]
[1.0, 0.0, 1.0]

```

La prima riga ha un solo elemento focale, quindi $H=0$. Questo elemento focale contiene due atomi, quindi $N=\log_2 2=1$. Nella seconda riga i due elementi focali compaiono con uguale probabilità, quindi $H=1$. Ogni elemento focale contiene un solo atomo, quindi $N=0$. La terza colonna è l'entropia di Deng della sezione successiva. [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) · [Dubois e Prade 1987](https://doi.org/10.1016/0165-0114%2887%2990088-1)

[![L'entropia di Shannon e la non specificità ordinano in modo opposto la coppia e i due punti singoli.](../../assets/entropy.png){ .lesson-figure }](../../assets/entropy.png)

## 12.2　Mettere la struttura interna nella formula {#_2}

Se i due termini sono separati, per valutare un'evidenza bisogna ancora scegliere un esperimento; per scriverli nella stessa formula occorre prima dire da dove viene il numero di stati interni. Un insieme di dimensione $k$ ha $2^k-1$ sottoinsiemi non vuoti. L'entropia di Deng mette questo numero nella definizione della quantità di informazione. Indicando con $g(A)$ il numero scelto di stati interni, sviluppando la formula qui sotto si vedono il termine di Shannon e i logaritmi, pesati con la massa, del numero di stati interni: qui il termine interno $\sum_A m(A)\log_2 g(A)$ è uguale a $N(m)$ quando $g(A)=|A|$; l'entropia di Deng prende $g(A)=2^{|A|}-1$, il cui termine interno è diverso da $N(m)$.

$$
H_g(m)=-\sum_A m(A)\log_2\frac{m(A)}{g(A)}
=H(m)+\sum_A m(A)\log_2 g(A).
$$

Con $g(A)=2^{|A|}-1$, i tre sottoinsiemi non vuoti di un insieme binario sono i due punti singoli 甲 e 乙 e l'insieme stesso. Quando tutta la massa è concentrata su quell'insieme, l'entropia di Deng è $\log_2 3\approx1.585$ bit. Per un evento ordinato senza atomi ripetuti, se si contano tutte le permutazioni parziali non vuote, un evento di lunghezza $k$ dà $\sum_{j=1}^k k!/(k-j)!$ stati. 甲, 乙, 甲乙, 乙甲 sono quattro in tutto, quindi 2 bit. Questa scelta esprime come la misura vede la struttura interna di un elemento focale. [Deng 2016](https://doi.org/10.1016/j.chaos.2016.07.014) · [L'entropia degli insiemi di permutazioni di Chen e Deng](https://doi.org/10.1080/03610926.2023.2173975)

```pycon
>>> ordered = Evidence({Element(("甲", "乙")): 1.0})
>>> round(rps_entropy(ordered), 3)
2.0
>>> from dstz.math.stat.distribution import max_deng_entropy_distribution, max_rps_entropy_distribution
>>> unordered_max = max_deng_entropy_distribution(2)
>>> ordered_max = max_rps_entropy_distribution(2)
>>> sorted(round(v, 3) for v in unordered_max.values())
[0.2, 0.2, 0.6]
>>> sorted(round(v, 3) for v in ordered_max.values())
[0.1, 0.1, 0.4, 0.4]

```

## 12.3　Alla massima entropia, come varia la massa degli elementi focali con il numero di stati interni {#_3}

Oltre a confrontare due evidenze, questo capitolo ha ancora un problema di ottimizzazione in sospeso: una volta fissata la famiglia di elementi focali, quale distribuzione di massa è la più incerta. Si fissano la famiglia finita di elementi focali ammessi e numeri positivi $g(A)$. Si ponga $Z=\sum_A g(A)$ e $p_g(A)=g(A)/Z$. Sostituendo $g(A)=Zp_g(A)$ si ottiene

$$
H_g(m)=\log_2 Z-D_{\mathrm{KL}}(m\Vert p_g).
$$

dove

$$
D_{\mathrm{KL}}(m\Vert p_g)=\sum_{A:\,m(A)>0}m(A)\log_2\frac{m(A)}{p_g(A)}.
$$

Qui la divergenza KL è in base 2, non negativa e nulla solo quando le due distribuzioni coincidono. Il massimo è quindi $\log_2 Z$, e la massa ottima è proporzionale al numero di stati. Con due atomi, per i tre elementi focali insiemistici non vuoti i valori di $g$ sono nell'ordine $1$, $1$, $3$, con $Z=5$; i pesi delle permutazioni sono $1$, $1$, $4$, $4$, con $Z=10$. Il denominatore di normalizzazione della distribuzione insiemistica è quindi 5, quello della distribuzione di permutazioni è 10. [Massima entropia dell'insieme di permutazioni casuali](https://arxiv.org/abs/2203.11941) · [Studio di Zhan et al. su entropia informativa generalizzata e dimensione informativa](https://doi.org/10.1016/j.chaos.2024.114976)

## 12.4　L'entropia di un elemento focale e il limite superiore dell'intera cornice {#maximum}

La distribuzione ottima della sezione precedente presuppone fissata la famiglia di elementi focali; allargando la famiglia, il limite superiore diventa una funzione della dimensione della cornice. Tre atomi formano un solo elemento focale con massa 1. Questo elemento focale ha 7 sottoinsiemi non vuoti e l'entropia di Deng è $\log_2 7$. Se fosse possibile distribuire la massa tra qualsiasi sottoinsieme non vuoto della cornice, di quanto si potrebbe alzare il limite superiore?

| Dimensione dell'elemento focale | Numero di insiemi × stati per insieme | Numero di permutazioni × stati per permutazione |
| --- | ---: | ---: |
| 1 | 3 × 1 | 3 × 1 |
| 2 | 3 × 3 | 6 × 4 |
| 3 | 1 × 7 | 6 × 15 |
| Totale | 19 | 117 |

La colonna insiemistica si può contare anche in un altro modo. Si sceglie un elemento focale $S$ e poi un $T$ non vuoto al suo interno. Ogni atomo ha tre destinazioni possibili: fuori da $S$, dentro $S$ ma fuori da $T$, dentro $T$. Togliendo i casi in cui $T$ è vuoto si ottiene $3^n-2^n$. Indicando con $-1$ (falso) l'essere fuori da $S$, con $1$ (vero) l'essere dentro $S$ ma fuori da $T$, e con $0$ (semivero) l'essere dentro $T$, si capisce perché la [codifica ternaria della massima entropia di Deng](../structure.md) abbia almeno uno 0 in ogni riga. Questo vincolo deriva dal problema di conteggio qui esposto; registrando osservazioni quotidiane si possono comunque conservare giudizi completamente veri o completamente falsi.

Confrontiamo tre modi di verificare. Prima si prendono i logaritmi dei totali in tabella, poi si passa solo il numero di atomi per ottenere il limite superiore, infine si generano le distribuzioni che raggiungono il limite e si calcola l'entropia termine per termine.

```pycon
>>> import math
>>> from dstz.math.stat.moment import max_deng_entropy, max_rps_entropy
>>> [round(math.log2(count), 4) for count in (19, 117)]
[4.2479, 6.8704]
>>> round(max_deng_entropy(3), 4), round(max_rps_entropy(3), 4)
(4.2479, 6.8704)
>>> math.isclose(deng_entropy(max_deng_entropy_distribution(3)), max_deng_entropy(3))
True
>>> math.isclose(rps_entropy(max_rps_entropy_distribution(3)), max_rps_entropy(3))
True
>>> round(max_deng_entropy(3) - math.log2(7), 4)
1.4406

```

Usare solo un insieme di tre elementi è circa 1.44 bit sotto il limite insiemistico. Confronta [max_deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_deng_entropy) e [max_rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.max_rps_entropy) per vedere quale usa la differenza di potenze e quale la ricorrenza per lunghezza. Se in pratica possono comparire solo alcuni elementi focali della tabella, si ricalcola $Z$ sugli elementi focali ammessi.

## 12.5　Varianza della quantità di informazione e trasformazione di temperatura {#temperature}

L'entropia di Deng è la media della quantità di informazione di ciascun elemento focale pesata con la massa, e una stessa media può derivare da valori termine per termine molto diversi. A e AB hanno ciascuno metà della massa. Ripartendo in parti uguali sui sottoinsiemi non vuoti, la massa unitaria di A è $1/2$, quella di AB è $1/6$. Prendendo i logaritmi negativi dei due si ottiene una differenza di informazione di $\log_2 3$ bit. Con pesi uguali, la varianza della quantità di informazione è esattamente il quadrato di questa differenza diviso quattro.

```pycon
>>> from dstz.math.stat.moment import information_var
>>> from dstz.evpiece import temperature_transformation
>>> single, pair = Element({'A'}), Element({'A', 'B'})
>>> source = Evidence({single: 0.5, pair: 0.5})
>>> round(information_var(source), 4)
0.628
>>> for exponent in (0, 1, 2):
...     changed = temperature_transformation(source, exponent)
...     print(exponent, round(changed[single], 3), round(information_var(changed), 4))
0 0.25 0.0
1 0.5 0.628
2 0.75 1.8841

```

`temperature_transformation` eleva prima alla potenza $t$ la massa di ogni stato interno, poi moltiplica per il numero di stati e normalizza. In questo caso quindi

$$
m_t(\{A\})=\frac{(1/2)^t}{(1/2)^t+3(1/6)^t}=\frac{3^t}{3^t+3}.
$$

Per $t=2$ le masse dei due elementi focali sono 0.75 e 0.25, e il rapporto tra le masse unitarie è $0.75/(0.25/3)=9$. La varianza della quantità di informazione è $0.75\times0.25\times(\log_2 9)^2\approx1.8841$. Per $t=0$ le quattro scelte interne hanno ugual peso e la varianza della quantità di informazione scende a zero. Per ritrovare la distribuzione di massima entropia dell'intera cornice binaria precedente occorre aggiungere anche l'elemento focale singolo $\{B\}$. Prova ad aggiungerlo all'input con massa positiva e a elevare poi alla potenza zero. [Paper sulla trasformazione di temperatura](https://doi.org/10.1016/j.physa.2026.131662) · [Codice della varianza della quantità di informazione](../../api/math/stat/moment.md#dstz.math.stat.moment.information_var)

## 12.6　Esercizio: cosa si ottiene massimizzando l'entropia e poi dimenticando l'ordine {#forget-order}

Come si contano gli stati interni determina $g(A)$ e determina anche i limiti superiori calcolati sopra; proiettare una distribuzione ordinata sugli insiemi verifica esattamente se i due conteggi diano lo stesso numero. Torniamo a due atomi. Si converte ogni permutazione di `ordered_max` qui sopra in un insieme. Quando due ordini si convertono nello stesso insieme, si sommano prima le loro masse e poi si calcola l'entropia di Deng. Ti aspetti che il risultato sia uguale all'entropia di `unordered_max`?

```pycon
>>> projected = Evidence()
>>> for order, weight in ordered_max.items():
...     key = Element(set(order.value))
...     projected[key] = projected.get(key, 0.0) + weight
>>> sorted(round(weight, 3) for weight in projected.values())
[0.1, 0.1, 0.8]
>>> round(deng_entropy(projected), 4), round(deng_entropy(unordered_max), 4)
(2.1899, 2.3219)

```

**Soluzione.** Insieme, i due ordini hanno quattro stati interni e dopo la fusione l'insieme a due elementi detiene $8/10$. Contando direttamente gli insiemi, ne detiene solo $3/5$. La differenza di 0.1320 bit è esattamente la divergenza KL della distribuzione proiettata rispetto alla distribuzione insiemistica ottima. Per estendere questa idea ai grafi occorre prima stabilire se le etichette dei vertici si distinguono, se gli archi sono orientati e se i grafi isomorfi si fondono. Convenzioni diverse cambiano $g(A)$.

Dall'[uso delle quantità informative](../functions/math/stat/moment.md) a [deng_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.deng_entropy) e [rps_entropy](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy), confronta il conteggio degli stati interni. Poi leggi [max_entropy_distribution](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_entropy_distribution) per scoprire come il generatore di eventi determina i pesi.

L'entropia di Shannon, la non specificità, l'entropia di Deng e l'entropia RPS qui si possono confrontare ma non sostituire una con l'altra. Il problema lasciato riguarda gli elementi focali stessi: il conteggio insiemistico tratta ancora l'elemento focale come insieme, i cui membri non hanno ordine né relazioni di connessione; il conteggio per permutazioni serve solo agli stati interni e all'entropia, mentre la fusione tra permutazioni e gli elementi focali grafo sono rimandati all'unità successiva.

## 12.7　Risorse correlate {#resources}

- **Corso aperto**　[Appunti del corso MIT 6.441 Information Theory](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/pages/lecture-notes/) Il capitolo 1 passa dall'entropia alla divergenza. Dopo aver letto la disuguaglianza della sezione 2.1, torna alla derivazione della massima entropia e trova la condizione di uguaglianza.
- **Libro gratuito**　Il capitolo 2 di [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html) di MacKay parte dalla probabilità. Considera le due evidenze iniziali come due sorgenti e chiediti quanti bit servano a ciascuna per registrare l'etichetta dell'elemento focale ottenuta in un campionamento.
- **Manuale**　Leggi il capitolo 2, «Entropy, Relative Entropy, and Mutual Information», del [manuale di teoria dell'informazione di Cover e Thomas](https://doi.org/10.1002/047174882X.ch2). Prima si campiona un elemento focale secondo la massa, poi si campiona uniformemente uno dei suoi stati interni. Ripercorri la derivazione con la regola della catena dell'entropia e osserva a quale termine di $H_g$ corrispondono i due campionamenti.
- **Controllo in Python**　Usa [entropy di SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.entropy.html) per controllare l'ultimo esercizio. Disponi le due distribuzioni nell'ordine 甲, 乙, 甲乙, passando prima la distribuzione proiettata e poi quella di massima entropia. Specificando `base=2`, il risultato è in bit.

```python
from scipy.stats import entropy

print(entropy([0.5, 0.5], base=2))  # 1.0
print(round(entropy([0.1, 0.1, 0.8], [0.2, 0.2, 0.6], base=2), 4))  # 0.132
```

## 12.8　Riferimenti bibliografici (References) {#references}

1. C. E. Shannon (1948). [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal*, 27(3), 379–423.
2. Didier Dubois, Henri Prade (1987). [Properties of measures of information in evidence and possibility theories](https://doi.org/10.1016/0165-0114%2887%2990088-1). *Fuzzy Sets and Systems*, 24(2), 161–182.
3. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
4. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
5. Jixiang Deng, Yong Deng (2022). [Maximum entropy of random permutation set](https://doi.org/10.1007/s00500-022-07351-x). *Soft Computing*, 26(21), 11265–11275. [arXiv:2203.11941v1](https://arxiv.org/abs/2203.11941v1).
6. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
7. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
8. Xingyuan Chen, Tianxiang Zhan, Yong Deng (2026). [Temperature-controlled power normalization of belief function](https://doi.org/10.1016/j.physa.2026.131662). *Physica A: Statistical Mechanics and its Applications*, 696, 131662.
9. David J. C. MacKay (2003). [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/Book.html). *Cambridge University Press*, 22–40.
10. Thomas M. Cover, Joy A. Thomas (2005). [Entropy, Relative Entropy, and Mutual Information](https://doi.org/10.1002/047174882X.ch2). *Wiley*, 13–55.

[Unità successiva: dagli insiemi alle permutazioni e agli insiemi di grafi](graphset.md) · [Percorso di studio](index.md)
