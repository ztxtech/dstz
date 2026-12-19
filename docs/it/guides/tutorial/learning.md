# 10　Vicini, prototipi e clustering

!!! abstract "Punti chiave del capitolo"
    - **Problema**: la tavola delle masse non esiste in anticipo e va calcolata al momento dalla relazione tra il punto di query e i campioni; le etichette possono essere complete o mancare.
    - **Guida**: quanto più un campione è lontano dal punto di query, quanto supporto può ancora fornire? Come si divide il supporto dei vicini in una parte per la classe e una per l'insieme completo? Senza etichette, in quali insiemi si possono ancora raggruppare i campioni?
    - **Metodo**: un singolo vicino dà solo parte del supporto alla propria classe e lascia la differenza all'insieme completo; sostituendo i rappresentanti con prototipi addestrabili, i parametri si apprendono dai campioni; senza etichette si produce una partizione credale a valori insiemistici.
    - **Confini**: l'esponenziale gaussiano è una scelta di progetto; il numero di vicini e la scala di distanza si scelgono sul training set e vanno scelti di nuovo con un altro dataset.

**Struttura del capitolo**

```mermaid
mindmap
  root((Vicini, prototipi e clustering))
    10.1 Evidenza dai vicini
      Supporto alla singola classe
      La differenza all'insieme completo
      Prototipi addestrabili
    10.1.1 Il punto di query sceglie i vicini
      Decadimento con la distanza
      Cambiare vicini cambia la lettura
    10.2 ECM e partizione credale
      Rappresentanti dei sottoinsiemi
      Ripartizione equa della massa a costo zero
    10.3 Variante
      Confronto tra 8 e 4 colonne
    Confini
      Forma della funzione e alcuni parametri fissati in anticipo
```

### Ripasso del materiale precedente

I calcoli delle prime otto unità si svolgono tutti su una tavola delle masse scritta su un quadro fisso, con la massa distribuita su alcuni insiemi candidati (elementi focali). L'unità 1 somma le masse degli elementi focali interamente contenuti nell'evento $A$ per ottenere il limite inferiore $\operatorname{Bel}(A)$ e somma quelle degli elementi focali che intersecano $A$ per ottenere il limite superiore $\operatorname{Pl}(A)$; il record di una sola stazione dà 0.42 e 0.82. L'unità 4 interseca due tavole a coppie, registra come $K$ la massa dei termini di intersezione vuota e divide i termini non vuoti per $1-K$. L'unità 6 divide la massa di ogni elemento focale non vuoto in parti uguali tra ciascun esito singolo (atomo) che lo compone, poi normalizza sul totale non vuoto e comprime l'intera tavola nelle probabilità decisionali degli atomi (in questo esempio la probabilità decisionale della pioggia è $0.42+0.40/2=0.62$). La tavola stessa è fornita da rapporti, regole o dalla costruzione dell'unità 7; l'unità 9 scrive inoltre ogni relazione come riga ammessa, le collega per variabili condivise, elimina le variabili e ottiene $m(\{\text{lento}\})=0.8$, $m(\{\text{veloce},\text{lento}\})=0.2$.

Questi metodi richiedono prima di tutto un record di quali insiemi candidati portano massa; la distanza tra campioni e punto di query non vi entra. Quando si hanno solo campioni, occorre prima decidere in base alla distanza quanto supporto dà ogni vicino e lasciare la differenza all'insieme completo, per arrivare a una tavola; senza etichette non si può nemmeno scrivere il grado di appartenenza $u_{ik}$ di ogni classe, né parlare di «a quali cluster appartiene il punto» come oggetto complessivo dell'assegnazione di massa.

### Limiti precedenti

- **La tavola deve esistere in anticipo**: le prime otto unità scrivono prima la massa in una tavola, fornita da rapporti, regole o dalla costruzione dell'unità 7 (7.3, 7.4); l'unità 9 la scrive come tavola di relazioni che dichiara solo le variabili coinvolte, ma l'operazione ha ancora la tavola come input.
- **La normalizzazione perde due cose**: la probabilità puntuale normalizza a 1 le somiglianze dei vicini, e non si vede quanto è forte il supporto né quanto supporto resta indeterminato.
- **Due situazioni con gli stessi numeri**: campioni in 0 e 2 con etichette A e B, punto di query in 1: i due lati danno 0.5 ciascuno e dopo la normalizzazione ancora 0.5, lo stesso valore che si ottiene con due classi a metà e ignoranza totale.
- **Quanto impegnarsi lo decide l'uomo**: se decadimento con la distanza, supporto massimo, posizione dei rappresentanti e gradi di appartenenza sono tutti dati dall'uomo, la formula è solo una formula empirica tarata a mano.
- **Senza etichette manca un livello**: i prototipi richiedono di scrivere $u_{ik}$ per ogni classe, ma senza etichette non si può, e il livello «a quali cluster appartiene il punto» non era ancora stato costruito.

### L'intuizione di questa unità

- **Il supporto resta all'insieme completo**: lo strato dei prototipi calcola $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$; la singola classe riceve $s_i u_{ik}$ e il resto $1-s_i$ va all'insieme completo.
- **Intersezione a metà strada**: nel punto intermedio i due prototipi supportano mezzo ciascuno; intersecando a coppie si ottengono insieme vuoto, A, B e insieme completo con 0.25 ciascuno; escluso l'insieme vuoto, i tre termini valgono tutti $0.25/0.75=1/3$.
- **La normalizzazione toglie l'insieme vuoto**: ciò che questa normalizzazione toglie è lo 0.25 dell'insieme vuoto; solo la normalizzazione della probabilità puntuale ripartisce tra le classi il termine dell'insieme completo.
- **Parametri addestrabili**: $\alpha_i$, $\gamma_i$, $v_i$ e $u_{ik}$ possono tutti diventare parametri del modello appresi dai campioni; questa pagina mostra solo il calcolo in avanti con parametri dati. Alla posizione 12 il supporto dei due prototipi è $2^{-144}$ e $2^{-100}$, e la massa dell'insieme completo a quattro decimali è 1.
- **Senza etichette**: ECM assegna a ogni sottoinsieme non vuoto $A$ un rappresentante $\bar v_A$; nel punto intermedio il rappresentante del cluster composto cade esattamente in 1, il costo è zero e tutta la massa va a $\{A,B\}$.

!!! important "Formula centrale"
    $$s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$$

### Confini e costi

- **La forma è una scelta di progetto**: l'esponenziale gaussiano è una scelta di progetto; la scala di distanza e il numero di vicini si scelgono sul training set. Spostando il punto di query a 4, in 10.1.1 i vicini diventano 5 e 2 e la massa della classe B è 0.53125 (0.5312 a quattro cifre).
- **Altre tre convenzioni**: $\alpha$, $\beta$ e $\delta$ di ECM sono fissati in anticipo; $\beta>1$ controlla la dispersione della massa, $\delta$ determina l'ordine di grandezza del costo degli outlier.
- **La ripartizione equa è una convenzione**: dividere la massa in parti uguali tra i termini a costo zero è una convenzione dell'algoritmo; il numero e l'ordine delle colonne d'uscita non coincidono tra le due sezioni, quindi prima di confrontare occorre verificare il numero di classi.
- **Servono etichette note**: lo strato dei prototipi richiede etichette note per scrivere $u_{ik}$; senza etichette si passa a ECM (10.2).

!!! warning "Facile sbagliare"
    La probabilità puntuale normalizza a 1 le somiglianze dei vicini: il supporto dei due lati a 0.5 nel punto intermedio dà la stessa serie di numeri dell'ignoranza totale; escludendo l'insieme vuoto viene tolto quello 0.25.

## 10.1　Ottenere un'evidenza dai vicini {#_1}

La probabilità puntuale trasforma prima la distanza in un numero e poi lo normalizza a 1: in questo passo si perdono la forza del supporto e l'ignoranza residua. Per conservarle, ogni vicino deve fornire solo una parte del supporto e il resto va all'insieme completo. Nel 1995 Denœux propose un metodo di classificazione dei vicini. Ogni vicino etichettato selezionato fornisce un supporto finito alla propria classe; quanto più è lontano dal punto di query, tanto più debole è di solito il supporto. La massa residua resta nell'insieme completo. Combinando più supporti si vede quanto valore hanno l'evidenza per le classi e l'ignoranza conservata; qui ogni vicino (o prototipo) è trattato come fonte indipendente e si combina con la regola congiuntiva dell'unità 4; se condividono record di addestramento o estrattori di caratteristiche, la dipendenza va gestita a parte. Sostituendo i vicini con rappresentanti addestrabili, posizione dei prototipi, affidabilità e gradi di appartenenza alle classi possono diventare parametri del modello. [Lavoro originale sui vicini](https://doi.org/10.1109/21.376493) · [Rete di prototipi](https://doi.org/10.1109/3468.833094)

Si indichino con $x$ le caratteristiche di input, con $v_i$ la posizione del prototipo, con $\alpha_i\in[0,1]$ il supporto massimo e con $\gamma_i\ge0$ l'intensità del decadimento con la distanza. Lo strato dei prototipi di DSTZ calcola

$$
s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2).
$$

Si indichi con $u_{ik}$ il grado di appartenenza del prototipo $i$ alla classe $k$, con somma 1 tra le classi. La singola classe riceve $s_i u_{ik}$, l'insieme completo riceve $1-s_i$. Si ponga il supporto massimo uguale a 1 su entrambi i lati e l'intensità di decadimento pari a $\ln 2$. Il punto intermedio dista 1 da entrambi i lati, quindi ogni prototipo dà metà della propria massa alla propria classe.

[![The two prototype support curves meet at position 1 with support 0.5 each.](../../assets/prototypes.png){ .lesson-figure }](../../assets/prototypes.png)

```pycon
>>> from math import log
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.enn import prototype_masses
>>> centers = [[0], [2]]
>>> labels = [[1, 0], [0, 1]]
>>> out = prototype_masses([[1], [12]], centers, labels, [1, 1], [log(2), log(2)])
>>> out.round(4).tolist()
[[0.3333, 0.3333, 0.3333], [0.0, 0.0, 1.0]]
>>> left, right, both = Element({"甲"}), Element({"乙"}), Element({"甲", "乙"})
>>> a = Evidence({left: 0.5, both: 0.5})
>>> b = Evidence({right: 0.5, both: 0.5})
>>> merged = ds_rule(a, b)
>>> [round(merged[key], 4) for key in (left, right, both)]
[0.3333, 0.3333, 0.3333]

```

Le tre colonne d'uscita sono, nell'ordine, A, B e l'insieme completo. Nel punto intermedio le due evidenze hanno ciascuna due elementi focali di massa 0.5. Intersecando a coppie si ottengono insieme vuoto, A, B e insieme completo, ciascuno con massa 0.25. Escluso l'insieme vuoto, ogni termine ha massa $0.25/0.75=1/3$. Alla posizione 12 i supporti dei due prototipi sono $2^{-144}$ e $2^{-100}$, e la massa dell'insieme completo a quattro decimali è 1. Qui i prototipi sono dati; per riprodurre un esperimento di classificazione dei vicini occorre anche scegliere i vicini dal training set, stimare la scala di distanza e fissare il numero di vicini.

### 10.1.1　Lasciare che sia il punto di query a scegliere i vicini {#knn}

Si ponga il terzo punto di addestramento in 5, con etichetta B. Con il punto di query in 1, i due punti di addestramento più vicini restano 0 e 2. Spostandolo a destra fino a 4, i vicini diventano 5 e 2. Mantenendo il decadimento con la distanza precedente, si combinano ogni volta solo i due supporti semplici selezionati.

```pycon
>>> samples = [(0, left), (2, right), (5, right)]
>>> for query in (1, 4):
...     neighbors = sorted(samples, key=lambda row: abs(row[0] - query))[:2]
...     result = Evidence({both: 1.0})
...     for position, label in neighbors:
...         support = 2.0 ** (-(position - query)**2)
...         result = ds_rule(result, Evidence({label: support, both: 1 - support}))
...     print([row[0] for row in neighbors], round(result[right], 4))
[0, 2] 0.3333
[5, 2] 0.5312

```

Con il punto di query in 4, i due vicini della classe B distano 1 e 2 e i supporti sono $2^{-1}=0.5$ e $2^{-4}=1/16$. Tra i due non c'è conflitto, la massa dell'insieme completo è $(1-0.5)(1-1/16)=0.46875$, quindi la massa di B vale 0.53125. Il voto di maggioranza registra solo che entrambi i voti sono di B, mentre il decadimento con la distanza riflette anche quanto i due vicini sono lontani dal punto di query. [Capitolo 29 della raccolta](https://doi.org/10.1007/978-3-540-44792-4_29)

## 10.2　Trattare come candidati anche gli insiemi di cluster {#_2}

I prototipi della sezione precedente richiedono etichette note per scrivere $u_{ik}$; senza etichette questo passo non è possibile, e «a quali cluster appartiene questo punto» va trattato come insieme da determinare nel suo complesso. L'evidential c-means (ECM) di Masson e Denœux assegna a ogni campione una massa su sottoinsiemi di cluster, nell'insieme chiamato **partizione credale** (credal partition). Il rappresentante $\bar v_A$ di ogni sottoinsieme non vuoto $A$ è la media dei centri dei cluster che lo compongono. Si usa $\alpha$ per penalizzare gli insiemi troppo grandi, $\beta>1$ per controllare la dispersione della massa e $\delta$ come distanza corrispondente al costo dell'outlier. Per un campione, il contributo nella funzione obiettivo è

$$
J_x=\sum_{A\ne\varnothing}|A|^\alpha m_x(A)^\beta\lVert x-\bar v_A\rVert^2
+\delta^2 m_x(\varnothing)^\beta.
$$

ECM aggiorna alternativamente le masse dei campioni e i centri dei cluster. Fissati i centri, per ogni campione le masse su tutti i sottoinsiemi dell'insieme delle parti (compreso l'insieme vuoto) sono non negative e sommano a 1; la massa dell'insieme vuoto indica l'entità di outlier. Se tutti i coefficienti di costo $c_A$ sono positivi, minimizzare $\sum_A c_A m_x(A)^\beta$ richiede che $c_A m_x(A)^{\beta-1}$ sia uguale per ogni $A$, quindi la massa è proporzionale a $c_A^{-1/(\beta-1)}$. Se esistono termini a costo zero, il programma divide la massa in parti uguali tra questi termini.

Si prendano i campioni 0, 1, 2 e i centri iniziali 0 e 2. I parametri predefiniti sono $\alpha=1,\beta=2,\delta=10$. Per il punto intermedio 1, nell'ordine insieme vuoto, A, B, AB, i quattro coefficienti di costo sono 100, 1, 1, 0; il centro del cluster composto è $(0+2)/2=1$ e il suo coefficiente di costo $|A|^\alpha\lVert x-\bar v_A\rVert^2=2\times0=0$: solo il suo costo è nullo.

```pycon
>>> from dstz.clustering import evidential_cmeans
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> result = evidential_cmeans([[0], [1], [2]], centers)
>>> result.converged, result.masses[1].tolist()
(True, [0.0, 0.0, 0.0, 1.0])
>>> from_mass_vector(result.masses[1], ["甲", "乙"])[both]
1.0

```

Nello stesso punto intermedio lo strato dei prototipi lascia un terzo della massa all'insieme completo, mentre ECM dà massa 1 a $\{A,B\}$; con due cluster questo insieme coincide con l'insieme completo del quadro dei cluster. Lo strato dei prototipi combina i supporti di due rappresentanti etichettati, mentre ECM confronta le distanze dei rappresentanti di ciascun sottoinsieme dal campione. L'insieme vuoto di ECM porta anche il costo dell'outlier, diversamente dalla causa per cui due sensori hanno intersezione vuota. [Lavoro originale su ECM](https://doi.org/10.1016/j.patcog.2007.08.014)

## 10.3　Variante　Aggiungere un cluster lontano {#_3}

Le due sezioni precedenti dispongono le colonne d'uscita in base al quadro di discernimento: lo strato dei prototipi elenca solo le singole classi e l'insieme completo, mentre ECM elenca l'insieme vuoto e tutti i sottoinsiemi non vuoti; confrontando gli stessi dati tra le due uscite, numero e ordine delle colonne non coincidono. Se un terzo cluster C è molto lontano dal punto intermedio, il modello può assegnare massa solo all'insieme formato da A e B?

**Risposta.** Con tre cluster, l'ECM sull'insieme completo delle parti ha 8 colonne e può comunque assegnare massa specificamente a {A, B}, escludendo C. In questo caso lo strato dei prototipi ha solo 4 colonne, l'ultima delle quali contiene A, B e C insieme. Queste 4 colonne rappresentano, nell'ordine, A, B, C e l'insieme completo. Anche il vettore dell'insieme delle parti di un quadro binario ha 4 colonne, ma la prima è l'insieme vuoto. Prima di leggere occorre verificare numero e ordine delle classi.

Dall'[uso dello strato dei prototipi](../functions/enn.md#usage-dstz.enn.prototype_masses) si entra nel codice API di [prototype_masses](../../api/enn.md#dstz.enn.prototype_masses) per vedere le due variabili interne `single` e `whole`. Poi nel codice API di [evidential_cmeans](../../api/clustering.md#dstz.clustering.evidential_cmeans) si cercano il costo dei sottoinsiemi e il ramo a distanza nulla. Se si dispone solo di distanze a coppie, si possono consultare [EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) e [NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) per un'altra costruzione.

L'addestramento può fissare parametri come supporto massimo, decadimento, posizione dei prototipi e gradi di appartenenza; l'esponenziale gaussiano e la funzione di costo di ECM sono scelte di progetto, mentre scala di distanza, numero di vicini e $\alpha$, $\beta$, $\delta$ di ECM vanno scelti di nuovo in base ai dati. Ogni parametro dello strato dei prototipi corrisponde a una grandezza identificabile; l'input del capitolo successivo proviene invece da una rete, e se i valori che essa produce possano valere come evidenza e fino a che punto richiede un altro strumento di verifica.

## 10.4　Risorse correlate {#resources}

[BFTA 2025 Lezione 11 · Apprendimento automatico evidenziale](https://www.bfasociety.org/BFTA2025/index.html#programme) offre appunti pubblici. Confrontando il metodo dei vicini e quello dei prototipi, si individui la massa che passa all'insieme completo quando la distanza aumenta.

## 10.5　Riferimenti bibliografici {#references}

1. T. Denœux (1995). [A k-nearest neighbor classification rule based on Dempster-Shafer theory](https://doi.org/10.1109/21.376493). *IEEE Transactions on Systems, Man, and Cybernetics*, 25(5), 804–813.
2. T. Denœux (2000). [A neural network classifier based on Dempster-Shafer theory](https://doi.org/10.1109/3468.833094). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 30(2), 131–150.
3. Thierry Denœux (2008). [A k-Nearest Neighbor Classification Rule Based on Dempster-Shafer Theory](https://doi.org/10.1007/978-3-540-44792-4_29). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 737–760.
4. Marie-Hélène Masson, T. Denœux (2008). [ECM: An evidential version of the fuzzy c-means algorithm](https://doi.org/10.1016/j.patcog.2007.08.014). *Pattern Recognition*, 41(4), 1384–1397.
5. T. Denœux, M.-H. Masson (2004). [EVCLUS: Evidential Clustering of Proximity Data](https://doi.org/10.1109/TSMCB.2002.806496). *IEEE Transactions on Systems, Man and Cybernetics, Part B (Cybernetics)*, 34(1), 95–109.
6. Thierry Denœux (2021). [NN-EVCLUS: Neural network-based evidential clustering](https://doi.org/10.1016/j.ins.2021.05.011). *Information Sciences*, 572, 297–330.
7. Zheng Tong, Philippe Xu, Thierry Denœux (2021). [An evidential classifier based on Dempster-Shafer theory and deep learning](https://arxiv.org/abs/2103.13549). *arXiv*, 2103.13549.

[Unità successiva　Apprendimento profondo dell'evidenza](deep.md) · [Percorso di studio](index.md)
