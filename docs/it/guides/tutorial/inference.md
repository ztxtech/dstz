# 15 Inferenza dei parametri dai campioni

!!! abstract "Punti chiave del capitolo"
    - **Problema**: Quando i parametri sono sconosciuti e si osserva un solo campione, come esprimere il supporto senza introdurre un prior separato?
    - **Guida**: Sotto quali estrazioni casuali una macchina produce l'osservazione vista? Quali macchine sono compatibili con la stessa osservazione? Senza prior, come ripartire i pesi tra queste possibilità compatibili?
    - **Metodo**: Scrivere il meccanismo come mappa da una variabile casuale latente $U$ all'osservazione, mantenere solo i valori di $U$ compatibili con l'osservazione, normalizzarli con uguale probabilità e aggregarli in insiemi di parametri.
    - **Confini**: L'equiprobabilità resta un input di modellazione; l'output è una massa su insiemi di parametri, da leggere come intervallo per un singolo parametro; tra lettura e stato resta ancora un livello intermedio.

**Struttura del capitolo**

```mermaid
mindmap
  root((Inferenza dei parametri dai campioni))
    15.1 Insiemi di parametri compatibili
      Filtrare riga per riga le righe compatibili
      Differenza tra Bel e Pl
    15.2 Cambiare il meccanismo generativo
      Estrazioni mutuamente esclusive e indipendenti
      Tre gruppi di masse diversi
    15.3 Aggiungere un prior
      Il prior determina il posterior
    Confini e costi
      L'uniformità è un'ipotesi
      Anche il meccanismo è un input
      La lettura è idealizzata
```

### Ripasso dei capitoli precedenti

L'unità 1 somma le masse degli elementi focali interamente contenuti in un evento per ottenere il limite inferiore $\operatorname{Bel}(A)$, e somma le masse degli elementi focali che intersecano l'evento per ottenere il limite superiore $\operatorname{Pl}(A)$; la registrazione delle precipitazioni si legge quindi come 0.42 e 0.82. L'unità 4 unisce due tavole di massa per intersezione, dove $K$ è la massa con intersezione vuota e i termini non vuoti vengono divisi per $1-K$; l'unità 7, quando sono note solo le probabilità condizionate di osservazione $p_x$, costruisce la tavola con il prodotto $m(B)=\prod_{x\in B}p_x\prod_{x\notin B}(1-p_x)$; gli input 1, 0.6 e 0.2 danno a $\{b,c\}$ plausibilità 0.68. L'unità 10 calcola per distanza il supporto $s_i=\alpha_i\exp(-\gamma_i\lVert x-v_i\rVert^2)$ dalle posizioni prototipo $v_i$, dal supporto massimo $\alpha_i$ e dall'intensità di decadimento $\gamma_i$, lasciando la differenza all'insieme completo; l'unità 14 risolve inversamente dalla tavola combinata il peso che ogni fattore di supporto semplice lascia all'insieme completo, ottenendo solo un valore puntuale.

Questi passaggi partono tutti da una tavola di massa già determinata: la tavola è scritta in anticipo oppure calcolata da un meccanismo, una regola o parametri dati, e il campione determina solo i numeri della tavola. Quando è disponibile solo la verosimiglianza, essa fornisce la probabilità dell'osservazione per ogni parametro candidato, ma non dice quali parametri possano essere compatibili con l'osservazione nella stessa estrazione casuale, né offre una regola per distribuire i pesi sugli insiemi di parametri dopo l'osservazione; il modello a prodotto dell'unità 7 è solo una delle convenzioni generative. Questo capitolo risponde a come, senza introdurre un prior separato, costruire dall'osservazione una massa su insiemi di parametri e leggerne i limiti inferiore e superiore.

### Limiti precedenti

- **Solo dentro la tavola**: le operazioni delle unità da 1 a 14 partono tutte da una tavola di massa già determinata; la tavola viene calcolata da rapporti, regole, campioni o parametri dati (l'unità 7 dalle verosimiglianze e dai conteggi, l'unità 10 dalle distanze), mentre l'ignoto dei parametri è il nuovo problema di questo capitolo.
- **Parametri sconosciuti**: nell'inferenza sui parametri è sconosciuto persino se oggi sia in funzione la macchina vecchia o quella nuova; la vecchia porta il pacco ad A con probabilità 0.25, la nuova con probabilità 0.75, oggi è in funzione una sola macchina e l'osservazione è che il primo pacco è andato ad A.
- **Il prior determina la risposta**: con prior 0.8 per la vecchia e 0.2 per la nuova, il posterior della nuova è $3/7$; con metà a testa, la stessa osservazione dà $3/4$; l'informazione in più non sta nell'osservazione.
- **Mappa mancante**: con la sola verosimiglianza non si può scrivere una tavola di massa unica; la sezione 15.2 fa passare la stessa verosimiglianza attraverso tre meccanismi generativi ottenendo tre gruppi di masse tra loro diversi, e la scelta del meccanismo non sta nella verosimiglianza.

### Intuizione di questa unità

- **Annotare il meccanismo**: Si supponga che la variabile casuale latente $U$ assuma quattro valori equiprobabili e che il meccanismo specifichi verso quale stazione ciascuna delle due macchine spedisce per ogni $U$; dopo l'osservazione di A, per ogni $U$ si elenca l'insieme di parametri che sotto quel $U$ possono produrre A. L'insieme di ogni riga è l'insieme di compatibilità di quel $U$, e le righe non vuote vengono aggregate per peso in masse.
- **Assegnare massa per insieme di compatibilità**: Con $U=4$ entrambe le macchine spediscono a B, quindi quella riga viene esclusa; gli altri tre valori erano equiprobabili e, condizionando al fatto che l'insieme di compatibilità sia non vuoto, ogni valore riceve peso $(1/4)/(3/4)=1/3$.
- **Due input**: L'equiprobabilità propria del meccanismo e il filtro fornito dall'osservazione; il filtro elimina solo le righe incompatibili, mentre i pesi rimanenti vengono rinormalizzati dall'equiprobabilità.
- **Lettura**: 2 e 3 ammettono solo la macchina nuova, quindi $\operatorname{Bel}(\{nuovo\})=2/3$; tutti e tre i numeri ammettono la macchina nuova, quindi $\operatorname{Pl}(\{nuovo\})=1$, e la differenza è la massa di parametri ancora indeterminata, qui $m(\{vecchio, nuovo\})=1/3$.
- **Cambiare meccanismo**: Il modello con $U$ condiviso di 15.1, il modello con esiti mutuamente esclusivi di 15.2 e il modello con numeri casuali indipendenti mantengono tutti la verosimiglianza per macchina 0.25 e 0.75, ma danno tre gruppi di masse diversi; nel modello indipendente, tra le 16 coppie equiprobabili si escludono le 3 coppie in cui entrambe le macchine spediscono a B, e le masse dei tre insiemi non vuoti $\{vecchio\}$, $\{nuovo\}$, $\{vecchio, nuovo\}$ sono nell'ordine $1/13$, $9/13$, $3/13$.

!!! important "Conclusione chiave"
    Mantenere solo i numeri casuali latenti compatibili con l'osservazione, normalizzarli con uguale probabilità e aggregarli in insiemi di parametri: $\operatorname{Bel}(\{nuovo\})=2/3$, $\operatorname{Pl}(\{nuovo\})=1$; cambiando meccanismo, la stessa verosimiglianza dà tre gruppi di masse diversi.

### Confini e costi

- **L'uniformità è un'ipotesi**: che $U$ assuma quattro valori equiprobabili è, come il prior, un input esterno all'osservazione; cambiando i pesi relativi tra le righe compatibili rimanenti gli insiemi di compatibilità non cambiano, per esempio cambiano $\operatorname{Bel}(\{nuovo\})$ e $\operatorname{Pl}(\{vecchio\})$, mentre $\operatorname{Bel}(\{vecchio\})=0$ e $\operatorname{Pl}(\{nuovo\})=1$ restano invariati.
- **Anche il meccanismo è un input**: i tre meccanismi di 15.1–15.2 usano tutti atomi equiprobabili e cambiano solo la struttura congiunta, e danno anch'essi tre gruppi di masse; ciò che si omette è il passaggio del prior, non quello del meccanismo.
- **Dentro e fuori l'intervallo**: aggiungendo il prior in 15.3, il posterior $3/7$ della macchina nuova cade fuori da $[\operatorname{Bel}(\{nuovo\}),\operatorname{Pl}(\{nuovo\})]=[2/3,1]$ di 15.1, mentre $3/4$ con metà a testa cade dentro l'intervallo; il prodotto di prior e osservazione serve solo al confronto, e la costruzione di questo capitolo non contiene un prior.
- **Lettura idealizzata**: questo capitolo presuppone che ciò che si legge sia la destinazione reale; la lettura effettiva passa per uno strumento, il display può bloccarsi o ripetere solo l'ultimo valore, e questo è l'ingresso dell'unità 16.

!!! warning "Errore frequente"
    La stessa verosimiglianza nei tre meccanismi di 15.1–15.2 dà tre gruppi di masse; se il meccanismo non è scrivibile, non c'è risposta univoca. Anche atomi equiprobabili sono un input che non è stato omesso.
## 15.1 Estrapolare dall'osservazione le macchine compatibili {#_1}

Per rispondere a questa domanda, bisogna sostituire «quanto supporto» con una forma verificabile riga per riga: quali valori dei parametri possono produrre, con la stessa estrazione casuale, l'osservazione già vista. Si usa un unico numero casuale uniforme $U\in\{1,2,3,4\}$ per descrivere le possibili uscite delle due macchine. La macchina vecchia spedisce ad A solo con $U=1$, mentre la nuova spedisce ad A con $U=1,2,3$. Dopo aver osservato A, si elencano per ogni $U$ le macchine che possono produrre questa osservazione.

| Estrazione | Macchina vecchia | Macchina nuova | Parametri compatibili con l'osservazione |
| --- | --- | --- | --- |
| 1 | A | A | vecchio, nuovo |
| 2, 3 | B | A | nuovo |
| 4 | B | B | insieme vuoto |

[![L'estrazione 1 ammette entrambe le macchine, le estrazioni 2 e 3 ammettono solo la macchina nuova e l'estrazione 4 è incompatibile con A.](../../assets/machines.png){ .lesson-figure }](../../assets/machines.png)

Con $U=4$ entrambe le macchine spediscono a B, quindi questa riga viene esclusa. Gli altri tre numeri erano originariamente equiprobabili; condizionando al fatto che l'insieme di compatibilità sia non vuoto, ogni numero ha peso $(1/4)/(3/4)=1/3$. Tra questi, 2 e 3 ammettono solo la macchina nuova, quindi $\operatorname{Bel}(\{nuovo\})=2/3$. Tutti e tre i numeri ammettono la macchina nuova, quindi $\operatorname{Pl}(\{nuovo\})=1$. Il [capitolo 2](https://doi.org/10.1007/978-3-540-44792-4_2), il [capitolo 10](https://doi.org/10.1007/978-3-540-44792-4_10) e il [capitolo 30](https://doi.org/10.1007/978-3-540-44792-4_30) dell'antologia discussa trattano l'inferenza dei parametri dai campioni.

```pycon
>>> from collections import Counter
>>> from dstz import Element, Evidence, bel, pl, ds_rule
>>> hits = {'旧': {1}, '新': {1, 2, 3}}
>>> worlds = [Element({k for k in hits if u in hits[k]}) for u in range(1, 5)]
>>> counts = Counter(w for w in worlds if w.value)
>>> model = Evidence({w: n / sum(counts.values()) for w, n in counts.items()})
>>> new = Element({'新'})
>>> round(bel(new, model), 4), pl(new, model)
(0.6667, 1.0)

```

## 15.2 La stessa verosimiglianza, un altro meccanismo generativo {#coupling}

I valori di Bel e Pl sopra derivano entrambi dalla convenzione che «un solo numero casuale governa entrambe le macchine»; condividere $U$ è solo un modo di accoppiare le due verosimiglianze per macchina sotto la stessa campionatura, poiché oggi funziona una sola macchina, questa struttura congiunta non ha di per sé significato osservativo e cambiarla cambia le masse. Se la macchina vecchia spedisse ad A solo quando si estrae 4, dopo aver osservato A ogni numero corrisponderebbe a una sola macchina. Si consideri ora un modello in cui le due macchine usino numeri casuali indipendenti. Tra le 16 coppie equiprobabili, quelle in cui solo la vecchia spedisce ad A sono $1\times1=1$ (l'unico valore in cui la vecchia spedisce ad A × l'unico valore in cui la nuova non spedisce ad A), quelle in cui solo la nuova spedisce ad A sono $3\times3=9$ (i 3 valori in cui la vecchia non spedisce ad A × i 3 valori in cui la nuova spedisce ad A), e quelle in cui entrambe spediscono ad A sono $1\times3=3$. Dopo aver escluso le 3 coppie in cui entrambe spediscono a B, le masse dei tre insiemi non vuoti sono nell'ordine $1/13$, $9/13$ e $3/13$. `generalized_bayes` usa questo modello di selezione indipendente.

```pycon
>>> from dstz.evpiece import generalized_bayes
>>> old, both = Element({'旧'}), Element({'旧', '新'})
>>> exclusive = Evidence({old: 0.25, new: 0.75})
>>> independent = generalized_bayes({'旧': 0.25, '新': 0.75})
>>> for source in (model, exclusive, independent):
...     print([round(source.get(k, 0.0), 4) for k in (old, new, both)])
[0.0, 0.6667, 0.3333]
[0.25, 0.75, 0.0]
[0.0769, 0.6923, 0.2308]

```

Nei tre modelli, le probabilità che la macchina vecchia e quella nuova spediscano ad A restano 0.25 e 0.75. La probabilità che entrambe le macchine soddisfino l'osservazione cambia invece con la distribuzione congiunta delle uscite latenti: con $U$ condiviso (eventi annidati) è $1/4$, con esiti mutuamente esclusivi è 0, con indipendenza è $3/16$. Il terzo numero di ogni riga sopra è la probabilità che entrambe le macchine soddisfino l'osservazione divisa per la probabilità che almeno una la soddisfi. [Teorema bayesiano generalizzato](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 15.3 Aggiungere un prior e osservare un secondo pacco {#_2}

Sopra non si è usato deliberatamente alcun prior, quindi si può leggere solo l'intervallo consentito dall'osservazione stessa; per confrontarlo con un posterior occorre prima aggiungere il prior. Il registro di avvio fornisce probabilità a priori 0.8 per la macchina vecchia e 0.2 per la nuova. Gli elementi focali del prior sono tutti puntuali; intersecando il singoletto con un elemento focale dell'osservazione, il singoletto sopravvive solo se l'elemento focale dell'osservazione contiene quella macchina, quindi prima della normalizzazione la massa di ogni singoletto è uguale alla probabilità a priori moltiplicata per il suo Pl. Nel modello con $U$ condiviso di 15.1, i Pl della macchina vecchia e della nuova sono $1/3$ e 1, esattamente le rispettive verosimiglianze divise per la probabilità di compatibilità comune $3/4$. In normalizzazione questo fattore comune si cancella, e la probabilità a posteriori della macchina nuova è

$$
\frac{0.2\times0.75}{0.8\times0.25+0.2\times0.75}=\frac{3}{7}.
$$

Se il prior dà metà a ciascuna macchina, sostituendo nella formula le verosimiglianze con i Pl (il fattore comune si cancella), la stessa espressione dà $0.5\times1/(0.5\times1+0.5\times1/3)=3/4$.

Se i due pacchi vengono gestiti dalla stessa macchina e, data la macchina, le due estrazioni sono indipendenti, il secondo pacco che va ancora ad A porta le probabilità relative a posteriori tra macchina nuova e vecchia da $3:4$ a $9:4$. La probabilità a posteriori della macchina nuova sale a $9/13$.

```pycon
>>> prior = Evidence({old: 0.8, new: 0.2})
>>> once = ds_rule(prior, model)
>>> twice = ds_rule(once, model)
>>> round(once[new], 4), round(twice[new], 4)
(0.4286, 0.6923)

```

**Esercizio.** Se il secondo pacco fosse andato a B, quali numeri della prima tabella sarebbero compatibili con l'osservazione? 2 e 3 ammettono solo la macchina vecchia, 4 ammette entrambe, quindi la seconda evidenza assegna $2/3$ alla macchina vecchia e $1/3$ all'insieme completo. Entrambe le macchine hanno probabilità $3/16$ di produrre prima A e poi B, quindi il posterior dovrebbe tornare al prior.

```pycon
>>> observed_b = Evidence({old: 2 / 3, both: 1 / 3})
>>> round(ds_rule(once, observed_b)[new], 4)
0.2

```

Se la domanda diventa «dove andrà il prossimo pacco?», le risposte candidate diventano le stazioni. Confrontare la [previsione a conteggio](possibility.md) con [l'implementazione da campioni a masse](../../api/evpiece/sampling.md#dstz.evpiece.sampling.generalized_bayes) e controllare a quale tipo di oggetto appartengano le chiavi dell'output.

Resta senza risposta il lato dell'osservazione: qui per impostazione predefinita la lettura è la destinazione reale, ma la lettura effettiva passa per uno strumento, il display può bloccarsi o ripetere solo l'ultimo valore, e tra lettura e stato serve ancora un livello, che apre il capitolo successivo.

## 15.4 Risorse correlate {#resources}

[BFTA 2025 Lezione 5 · Inferenza statistica e funzioni di credenza](https://www.bfasociety.org/BFTA2025/index.html#programme) offre dispense pubbliche. Con l'esempio delle due macchine di questo capitolo, scrivere l'insieme di parametri che possono ancora comparire dopo aver condizionato all'osservazione.

## 15.5 Riferimenti (References) {#references}

1. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
2. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
3. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.
4. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.

[Unità successiva: modelli di suggerimento, logica epistemica e audit](hints.md) · [Percorso di studio](index.md)
