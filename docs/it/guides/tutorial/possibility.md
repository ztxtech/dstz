# 7 Possibilità, verosimiglianza e conteggio

!!! abstract "Punti chiave del capitolo"
    - **Problema**: data una colonna di verosimiglianze dei singoli punti 1, 0.6, 0.2, è possibile recuperare la tabella delle masse che l'ha generata.
    - **Guida**: perché sommare le verosimiglianze dei singoli punti conta due volte? Per eliminare la duplicazione, quale relazione devono soddisfare gli elementi focali? Dopo l'annidamento, quale numero determina la verosimiglianza di un evento non vuoto? E quale convenzione vale per l'insieme vuoto?
    - **Metodo**: si prende il massimo sugli elementi focali annidati; per una descrizione sfocata si prende prima il massimo sotto ogni interpretazione e poi si pesa per la probabilità dell'interpretazione; vi sono anche costruzioni tramite prodotto e conteggio (7.1–7.4).
    - **Confini**: quando il supporto è distribuito su elementi focali incrociati, il contorno fornisce solo un intervallo.

**Struttura del capitolo**

```mermaid
mindmap
  root((Possibilità, verosimiglianza e conteggio))
    7.1 Elementi focali annidati
      Funzioni di credenza consonanti
      Prendere il massimo
      Recupero per differenze decrescenti
    7.2 Insiemi sfocati casuali
      Prima il massimo sotto ogni interpretazione, poi la pesatura per probabilità
      Conservare i gradi di appartenenza
    7.3 Bayes generalizzato
      Costruzione per prodotto
      Massa dell'insieme vuoto
    7.4 Conteggio dei campioni
      Forza a priori s
      Intervallo di previsione
```

### Riepilogo delle unità precedenti

Le unità dalla 1 alla 6 trattano principalmente una tabella di masse già data (e le sue varianti: mondo aperto, numeri D e masse complesse), oppure elementi focali e masse riassunti da registrazioni tramite una mappatura a più valori. Per interrogare un evento, si sommano le masse degli elementi focali interamente contenuti nell'evento e si ottiene il limite inferiore $\operatorname{Bel}(A)=\sum_{\varnothing\ne B\subseteq A}m(B)$; si sommano le masse degli elementi focali che intersecano l'evento e si ottiene il limite superiore $\operatorname{Pl}(A)=\sum_{B\cap A\ne\varnothing}m(B)$. Il record di pioggia dell'unità 1 assegna alle masse $\{雨\}$, $\{晴\}$ e $\{雨,晴\}$ i valori 0.42, 0.18 e 0.40, quindi $\operatorname{Bel}(雨)=0.42$ e $\operatorname{Pl}(雨)=0.82$. L'unità 2 usa l'inversione per recuperare l'intera tabella delle masse dai limiti, l'unità 4 combina due tabelle per intersezione, e la BetP dell'unità 6 divide la massa di ogni elemento focale non vuoto in parti uguali fra gli atomi contenuti, poi divide per la massa totale non nulla.

Le operazioni precedenti prendono tutte in input una tabella di masse completa. In pratica l'input è spesso solo la verosimiglianza di ciascun singolo punto $\pi(x)=\operatorname{Pl}(\{x\})$, che somma le masse di tutti gli elementi focali contenenti $x$ senza registrare su quale elemento focale cada ciascuna massa; la stessa colonna di valori singoli 1, 0.6, 0.2 può corrispondere a infinite tabelle di masse. Le tabelle annidata, incrociata e di prodotto presentate più avanti danno a $\{b,c\}$ verosimiglianze pari a 0.6, 0.8 e 0.68, quindi ricostruire la tabella delle masse dal contorno manca di condizioni sufficienti. Anche il modo in cui ottenere i valori singoli da verosimiglianze statistiche, descrizioni sfocate o conteggi di campioni non era stato definito prima.

### Limiti precedenti

- **Operazioni solo su tabelle**: Bel e Pl delle unità dalla 1 alla 6 sommano su una tabella; se si ha solo il contorno non c'è input, e il contorno non basta a determinare quella tabella.
- **Doppio conteggio**: il contorno non registra su quale elemento focale cade la massa; sommando 0.6 e 0.2 si ottiene 0.8, mentre la tabella annidata dà solo 0.6; l'addizione non può autocorreggersi strutturalmente.
- **Origine indeterminata**: una verosimiglianza statistica può essere moltiplicata per un qualsiasi numero positivo (7.3); il conteggio determina solo un intervallo (7.4); una descrizione sfocata fornisce una riga di gradi di appartenenza per ogni interpretazione (7.2).

### Intuizioni di questa unità

- **L'annidamento elimina la duplicazione**: quando ogni elemento focale contiene il precedente, $\operatorname{Pl}(A)$ è uguale al valore singolo più grande in $A$ (sezione 7.1).
- **Algoritmo di recupero**: si ordinano i valori singoli in ordine decrescente e si sottraggono uno alla volta; la differenza è la massa dell'insieme formato dai primi $i$ atomi, con uno zero aggiunto dopo l'ultimo termine.
- **Perché prendere il massimo**: con l'annidamento, si prende un atomo $x$ dal più piccolo elemento focale che interseca $A$; da quel momento ogni elemento focale che interseca $A$ contiene $x$, quindi $\operatorname{Pl}(A)=\pi(x)=\max_{y\in A}\pi(y)$.
- **Descrizione sfocata**: si prende prima il grado di appartenenza massimo all'interno di ogni interpretazione, poi si somma pesando per la probabilità dell'interpretazione; si sommano i massimi di ciascuna interpretazione (sezione 7.2).
- **Misura di necessità**: $N(A)=1-\Pi(A^c)$, calcolata dal complemento.

!!! important "Formula centrale"
    $$\Pi(A)=\max_{x\in A}\pi(x)$$

    Vale per le funzioni di credenza annidate (consonanti) (7.1); la Pl di un insieme sfocato casuale pesa il grado di appartenenza massimo sotto ogni interpretazione con la probabilità dell'interpretazione (7.2).

### Confini e costi

- **La consonanza è un prerequisito**: la stessa colonna 1, 0.6, 0.2 può corrispondere a infinite tabelle; per esempio, le tre tabelle annidata, incrociata e di prodotto presentate più avanti danno a $\{b,c\}$ verosimiglianze pari a 0.6, 0.8 e 0.68, quindi comprese tra 0.6 e 0.8: il limite inferiore è dato da $\max(0.6,0.2)=0.6$, il limite superiore dalla subadditività $\operatorname{Pl}(\{b,c\})\le\operatorname{Pl}(\{b\})+\operatorname{Pl}(\{c\})=0.8$ (7.1, 7.3).
- **Elementi focali sfocati**: sotto ogni interpretazione si prende prima il grado di appartenenza massimo, poi si pesa per la probabilità dell'interpretazione; nell'intersezione prodotto bisogna conservare i gradi di appartenenza originali (sezione 7.2).
- **Bayes generalizzato**: l'ammissione di ciascuna ipotesi è indipendente dalle altre, e l'input deve essere una probabilità; una densità continua può superare 1, quindi si fissano prima l'evento osservato e le probabilità condizionate (7.3).
- **Costruzione per conteggio**: occorre dare una forza a priori $s$; l'intervallo varia con $s$ (7.4).
- **Seguito**: questo capitolo tratta solo l'evidenza su una singola variabile (cornice di discernimento); come organizzare le tabelle di masse quando più attributi hanno ciascuno pesi e affidabilità delle fonti è lasciato all'unità 8.

!!! warning "Errore frequente"
    Sommando i valori singoli 0.6 e 0.2 di b e c si ottiene 0.8, mentre la tabella annidata dà solo 0.6: lo 0.2 mancante è l'insieme completo contato due volte.

## 7.1 Elementi focali annidati e possibilità {#_1}

Sommare i valori singoli conta due volte gli elementi focali che contengono più atomi; per eliminare questa duplicazione occorre prima limitare le relazioni di inclusione fra elementi focali. Siano tre elementi focali non vuoti {a}, {a,b} e {a,b,c} in quest'ordine. Ogni insieme contiene il precedente; una funzione di credenza siffatta si chiama funzione di credenza consonante. Si scrive $\pi(x)=\operatorname{Pl}(\{x\})$. In questa cornice finita e normalizzata, la verosimiglianza di un qualsiasi evento non vuoto $A$ è uguale al valore singolo più grande in esso contenuto, e la credenza si ricava dal complemento. Si fissa per convenzione $\Pi(\varnothing)=0$, quindi $N(\Omega)=1$.

$$
\Pi(A)=\max_{x\in A}\pi(x).
$$

$$
N(A)=1-\Pi(A^c).
$$

Qui $\Pi$ si chiama misura di possibilità e $N$ misura di necessità. Se $A\ne\varnothing$ ma tutti i valori singoli in $A$ sono nulli, allora $\Pi(A)=0$; per $A=\varnothing$ vale per convenzione $\Pi(\varnothing)=0$. Perché si può prendere il massimo? Si ordinano gli elementi focali annidati in ordine crescente di inclusione, si trova il primo elemento focale che interseca $A$ e si sceglie un atomo qualsiasi $x$ nell'intersezione. Da quell'elemento focale in poi (compreso esso stesso) ogni elemento focale contiene $x$, quindi gli elementi focali che intersecano $A$ sono esattamente quelli che contengono $x$; da un lato la somma delle loro masse è $\operatorname{Pl}(A)$, dall'altro la somma delle masse degli elementi focali che contengono $x$ è $\pi(x)$, quindi $\Pi(A)=\pi(x)$. Inoltre $x\in A$ e per ogni $y\in A$ si ha $\pi(y)\le\operatorname{Pl}(A)=\pi(x)$, quindi $\pi(x)=\max_{y\in A}\pi(y)$.

Questo esempio usa la colonna di valori singoli dell'inizio del capitolo: $\pi(a)=1$, $\pi(b)=0.6$, $\pi(c)=0.2$. Solo l'insieme completo contiene c, quindi l'insieme completo ha massa 0.2. Gli elementi focali che contengono b comprendono anche $\{a,b\}$, la cui massa è $0.6-0.2=0.4$. Gli elementi focali che contengono a comprendono anche $\{a,b\}$ e l'insieme completo, quindi la massa di $\{a\}$ è $1-0.6=0.4$. In generale, si ordinano i valori singoli in ordine decrescente e si sottrae il valore successivo dal valore $i$-esimo; la differenza è la massa dell'insieme formato dai primi $i$ atomi. Dopo l'ultimo termine si aggiunge zero; quando valori adiacenti sono uguali, la differenza è zero. [Zadeh 1978](https://doi.org/10.1016/0165-0114%2878%2990029-5) · [Dubois e Prade, capitolo 14 della raccolta](https://doi.org/10.1007/978-3-540-44792-4_14)

[![Le altezze delle colonne danno le plausibilità 1, 0.6 e 0.2. I tre strati hanno masse 0.4, 0.4 e 0.2.](../../assets/nested.png){ .lesson-figure }](../../assets/nested.png)

Letti in orizzontale, i colori rappresentano ciascuno un elemento focale e lo spessore della fascia rappresenta la massa. Letti in verticale, sommando gli spessori delle fasce che passano per la stessa colonna si ottiene la Pl di quell'atomo.

```pycon
>>> from dstz import Element, Evidence, pl
>>> from dstz.evpiece import contour_transformation
>>> a, ab, ac, abc = Element({"a"}), Element({"a", "b"}), Element({"a", "c"}), Element({"a", "b", "c"})
>>> nested = Evidence({a: 0.4, ab: 0.4, abc: 0.2})
>>> crossed = Evidence({a: 0.2, ab: 0.6, ac: 0.2})
>>> for source in (nested, crossed):
...     contour = contour_transformation(source)
...     print([round(contour[Element({x})], 2) for x in "abc"], round(pl(Element({"b", "c"}), source), 2))
[1.0, 0.6, 0.2] 0.6
[1.0, 0.6, 0.2] 0.8

```

Sommando le verosimiglianze singole di b e c si contano due volte gli elementi focali che contengono entrambi. Nella prima evidenza l'insieme completo viene contato due volte, quindi la verosimiglianza dell'unione è $0.6+0.2-0.2=0.6$. Nella seconda evidenza nessun elemento focale contiene sia b sia c, quindi la verosimiglianza dell'unione è $0.6+0.2=0.8$. Il contorno singoletto non può dire quanta massa sia stata contata due volte.

## 7.2 Una descrizione sfocata ha due letture {#random-fuzzy}

La regola del massimo richiede che gli elementi focali siano annidati, mentre una descrizione sfocata fornisce una riga intera di gradi di appartenenza sotto ogni interpretazione, senza elementi focali già pronti. Di un vecchio record restano solo le parole «vicino al punto di partenza». Il percorso può partire da a o da c, e le due interpretazioni pesano ciascuna metà. Nell'ordine a, b, c, i gradi di «vicino» sotto le due interpretazioni sono $(1,0.6,0.2)$ e $(0.2,0.6,1)$. Qui 0.5 descrive quale interpretazione viene scelta a caso, e 0.6 descrive il grado di appartenenza di b a «vicino».

Il modello di insieme sfocato casuale di Denœux assegna a ogni elemento focale sfocato $F_i$ una massa $m_i$. Per un evento ordinario non vuoto $A$, si prende prima il grado di appartenenza massimo sotto ogni interpretazione, poi si pesa per la probabilità dell'interpretazione. [Testo originale v2, eq. (40)](https://arxiv.org/abs/2004.11638v2)

$$
\operatorname{Pl}(A)=\sum_i m_i\max_{x\in A} F_i(x).
$$

Si prenda $A=\{a,c\}$. Sotto entrambe le interpretazioni c'è sempre un estremo che corrisponde pienamente alla descrizione. Se si mediassero prima i gradi di appartenenza dei singoli punti e poi si prendesse il massimo sugli estremi, di quanto differirebbe il risultato?

```pycon
>>> readings = [(1.0, 0.6, 0.2), (0.2, 0.6, 1.0)]
>>> sum(0.5 * max(row[0], row[2]) for row in readings)
1.0
>>> mean_profile = [sum(column) / 2 for column in zip(*readings)]
>>> max(mean_profile[0], mean_profile[2])
0.6
>>> from dstz import bel
>>> c, bc = Element({"c"}), Element({"b", "c"})
>>> mixture = Evidence({a: 0.2, ab: 0.2, c: 0.2, bc: 0.2, abc: 0.2})
>>> round(bel(ac, mixture), 2), round(pl(ac, mixture), 2)
(0.4, 1.0)

```

Le due interpretazioni raggiungono rispettivamente il massimo 1 in a e in c. Mediare prima punto per punto abbassa entrambi gli estremi a 0.6, con una differenza di 0.4 rispetto all'1.0 ottenuto prendendo direttamente il massimo. Si ordinano separatamente le due righe in ordine decrescente di grado di appartenenza (la seconda riga è c:1.0, b:0.6, a:0.2), poi si costruiscono masse annidate dalle differenze di altezza adiacenti, si moltiplica ciascuna per 0.5 e si uniscono gli insiemi identici, ottenendo `mixture`. Fra questi, solo i due singoli $\{a\}$ e $\{c\}$ sono contenuti nell'evento $A$, quindi $\operatorname{Bel}(A)=0.2+0.2=0.4$. Tutti e cinque gli elementi focali intersecano $A$, quindi $\operatorname{Pl}(A)=1$. Questa trasformazione conserva Bel e Pl per gli eventi ordinari: in generale $\operatorname{Bel}(A)=\sum_i m_i\bigl(1-\max_{x\notin A}F_i(x)\bigr)$; in questo esempio $1-\max_{x\notin A}F_i(x)$ vale $0.4$ sotto entrambe le interpretazioni, e moltiplicando ciascuno per 0.5 e sommando si ottiene $0.4$. Se in seguito si volessero combinare i due elementi focali sfocati per intersezione prodotto, occorrerebbe conservare i gradi di appartenenza originali. Si provi a moltiplicare punto per punto le due righe: si ottiene $(0.2,0.36,0.2)$. L'eq. (48) del testo originale usa il massimo 0.36 per regolare il peso di questa coppia di elementi focali. Confrontando con la [combinazione Monte Carlo](https://doi.org/10.1007/978-3-032-41960-6_3), si rifletta sul perché controllare solo che l'intersezione sia non vuota faccia perdere informazione.

## 7.3 Come generare insiemi dalla verosimiglianza {#_2}

Le differenze possono recuperare le masse da un contorno annidato, ma il contorno stesso può essere solo il supporto relativo di ciascuna ipotesi, e in tal caso non esistono nemmeno gli insiemi. La verosimiglianza statistica $L(x)$ esprime il supporto relativo all'osservazione di questi dati sotto ciascuna ipotesi, ed è di solito definita a meno di moltiplicazione per un numero positivo comune. Quando la verosimiglianza massima è positiva, dividendola per il massimo si possono costruire elementi focali annidati con le differenze di altezza di cui sopra. Un altro modello parte dalla probabilità condizionata di osservazione $p_x$ per ciascuna ipotesi e usa la costruzione di Bayes generalizzata di Smets. In questo modello l'ingresso di ciascuna ipotesi nell'insieme casuale è indipendente dalle altre. Perché il risultato sia esattamente $B$, ogni ipotesi in $B$ deve essere selezionata e ogni ipotesi fuori da $B$ deve essere esclusa.

$$
m(B)=\prod_{x\in B}p_x\prod_{x\notin B}(1-p_x).
$$

```pycon
>>> from dstz.evpiece import generalized_bayes
>>> values = {"a": 1.0, "b": 0.6, "c": 0.2}
>>> product = generalized_bayes(values, normalize=False)
>>> [round(product[key], 3) for key in (a, ab, ac, abc)]
[0.32, 0.48, 0.08, 0.12]
>>> round(pl(Element({"b", "c"}), product), 2)
0.68
>>> half = generalized_bayes({"a": 0.5, "b": 0.3, "c": 0.1}, normalize=False)
>>> round(half[Element(set())], 3)
0.315

```

Per esempio, la massa di selezionare esattamente a e b è $1\times0.6\times(1-0.2)=0.48$. La probabilità che almeno uno fra b e c venga selezionato è $1-(1-0.6)(1-0.2)=0.68$. Le tre costruzioni annidata, incrociata e di prodotto hanno un contorno singoletto del tutto identico e danno a {b,c} Pl pari a 0.6, 0.8 e 0.68. Nell'interpretazione come verosimiglianza, dimezzando tutti e tre gli input e normalizzando poi per il massimo il contorno resta $(1,0.6,0.2)$; per il modello di prodotto, invece, $p_x$ è esso stesso la probabilità di selezione. Con $(0.5,0.3,0.1)$, la probabilità che tutte e tre le ipotesi siano escluse è $0.5\times0.7\times0.9=0.315$, che è la massa dell'insieme vuoto conservata. Se si passasse $(1,0.6,0.2)$ direttamente al modello di prodotto, la massa dell'insieme vuoto sarebbe 0. L'input deve avere una scala numerica ben definita: occorre prima integrare una densità continua sull'evento osservato scelto per ottenere probabilità condizionate, e non trattare direttamente i valori di densità come $p_x$. [Smets 1993](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [Insiemi sfocati casuali e inferenza statistica di Denœux](https://arxiv.org/abs/2004.11638)

## 7.4 Quando si hanno conteggi di campioni {#_3}

Le costruzioni precedenti richiedono che i valori singoli siano già dati; con i soli conteggi di campioni questi valori possono essere determinati solo entro un intervallo. Da un sacchetto si estrae due volte con reimmissione, e in entrambi i casi esce una pallina rossa. Si sa che il sacchetto può contenere palline rosse e blu. Il modello Dirichlet impreciso di Walley fa variare le proporzioni a priori delle classi nel simplesso con una forza a priori fissa $s$. Sia $n$ il numero di osservazioni, di cui $n_r$ rosse; si assegna la forza $s$ come $st$ alle rosse e $s(1-t)$ alle blu, dove $t\in[0,1]$ è la proporzione a priori di rosse; allora la media predittiva a posteriori è $(n_r+st)/(n+s)$. Facendo variare $t$ da 0 a 1, la probabilità prevista di estrarre una pallina rossa la volta successiva cade nell'intervallo

$$
\left[\frac{n_r}{n+s},\frac{n_r+s}{n+s}\right].
$$

```pycon
>>> from dstz.evpiece import from_histogram, inverse_pignistic
>>> records = from_histogram({"红": 2, "蓝": 0}, strength=2)
>>> red = Element({"红"})
>>> bel(red, records), pl(red, records)
(0.5, 1.0)
>>> inverse_pignistic({"红": 0.75, "蓝": 0.25}) == records
True

```

Qui la forza $s$ si scinde nelle forze a priori delle due classi rossa e blu (rosso $st$, blu $s(1-t)$), quindi la media predittiva a posteriori è $(n_r+st)/(n+s)$; facendo variare $t$ da 0 a 1 si ottengono i limiti superiore e inferiore di cui sopra. In questo esempio $2/(2+2)=0.5$ è assegnato al singolo rosso, e il restante 0.5 resta all'insieme completo. Nel calcolo della BetP il rosso riceve poi metà della massa dell'insieme completo, con risultato 0.75.

**Variante.** Cosa succede se si elimina la pallina blu con conteggio zero? Eliminare il blu equivale a cambiare cornice: resta un solo atomo, la proporzione a priori può essere solo 1, e l'intervallo si restringe a $[1,1]$; conservare la categoria con conteggio zero è ciò che mantiene l'incertezza $[0.5,1]$. La BetP inversa di `inverse_pignistic` ordina prima le probabilità in ordine decrescente, poi moltiplica per $k$ la differenza fra strati adiacenti nello strato $k$ per ottenere la massa $m(A_k)=k(p_k-p_{k+1})$ dell'insieme di quello strato, dove $A_k$ è l'insieme dei $k$ atomi con probabilità più alta e $p_{n+1}=0$; in questo esempio $m(\{红\})=1\times(0.75-0.25)=0.5$ e $m(\{红,蓝\})=2\times(0.25-0)=0.5$. Si potrebbero anche assegnare direttamente 0.75 e 0.25 ai due singoli per ottenere la stessa BetP, ma Bel/Pl cambierebbero e l'intervallo IDM non sarebbe più conservato. In questo esempio si sa che il sacchetto può contenere palline blu: anche se né la prima né la seconda estrazione ha visto blu, quel candidato va comunque conservato. [Walley 1996](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) · [Dubois, Prade e Smets 2008](https://doi.org/10.1016/j.ijar.2007.01.005)

Confrontando l'[esempio di input di verosimiglianza condizionata](../functions/evpiece/sampling.md#usage-dstz.evpiece.sampling.generalized_bayes) con il [codice sorgente di generalized_bayes](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes), si individua come ogni ipotesi divide in due rami la tabella dei candidati. Poi si confronta come [from_histogram](../../api/evpiece/sampling.md#dstz.evpiece.sampling.from_histogram) e [inverse_pignistic](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) determinano la massa dell'insieme completo.

Senza imporre il vincolo di annidamento (consonanza), la stessa colonna 1, 0.6, 0.2 può corrispondere a infinite tabelle di masse; per esempio, le tre tabelle annidata, incrociata e di prodotto rendono la verosimiglianza di $\{b,c\}$ rispettivamente 0.6, 0.8 e 0.68; il contorno conserva solo il tratto tra 0.6 e 0.8 e non determina univocamente quella tabella.

## 7.5 Risorse correlate {#resources}

[BFTA 2025, lezione 7 · Insiemi casuali e insiemi sfocati casuali](https://www.bfasociety.org/BFTA2025/index.html#programme) fornisce dispense pubbliche. Confrontando le due righe di gradi di appartenenza di questo capitolo, si calcolano separatamente i risultati del prendere prima il massimo e del mediare prima.

## 7.6 Riferimenti bibliografici (References) {#references}

1. L. A. Zadeh (1978). [Fuzzy sets as a basis for a theory of possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5). *Fuzzy Sets and Systems*, 1(1), 3–28.
2. Didier Dubois, Henri Prade (2008). [A Set-Theoretic View of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_14). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 375–410.
3. Thierry Denœux (2020). [Belief functions induced by random fuzzy sets: A general framework for representing uncertain and fuzzy evidence](https://arxiv.org/abs/2004.11638v2). *arXiv*, 2004.11638v2.
4. Thierry Denœux (2026). [Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3). *BELIEF 2026*, 21–28.
5. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
6. Peter Walley (1996). [Inferences from Multinomial Data: Learning About a Bag of Marbles](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 58(1), 3–34.
7. Didier Dubois, Henri Prade, Philippe Smets (2008). [A definition of subjective possibility](https://doi.org/10.1016/j.ijar.2007.01.005). *International Journal of Approximate Reasoning*, 48(2), 352–364.

[Unità successiva　Valutazione multi-attributo e basi di regole](reasoning.md) · [Percorso di studio](index.md)
