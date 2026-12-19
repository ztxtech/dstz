# 3 Dopo aver appreso che un evento si è verificato

!!! abstract "Punti chiave del capitolo"
    - **Problema**: dopo l'aggiunta dell'asserzione $E=\{甲,乙\}$, come si aggiorna la tabella delle masse e quali condizioni richiede ciascuna delle due letture.
    - **Guida**: dopo l'aggiunta dell'asserzione, come vanno filtrati gli insiemi candidati e i campioni? I due filtri danno la stessa risposta sul supporto di A?
    - **Metodo**: la lettura uno interseca gli insiemi candidati con $E$ e normalizza, ottenendo per A una credenza di 0.7; la lettura due filtra solo i campioni compatibili, con probabilità condizionale in $[0.4,0.7]$.
    - **Confine**: la lettura uno richiede $\operatorname{Pl}(E)>0$; la lettura due si calcola in forma chiusa dalla tabella originale quando $\operatorname{Bel}(E)>0$ (così il denominatore è positivo); il messaggio stesso può anche sbagliare.

**Struttura del capitolo**

```mermaid
mindmap
  root((Dopo aver appreso che un evento si è verificato))
    3.1 Restringere gli insiemi candidati
      Intersezione con il messaggio
      Normalizzare per Pl E
    3.2 Filtrare i campioni
      Conservare solo i campioni in E
      Probabilità condizionale come intervallo
    3.3 Prima dividere le stazioni
      Il confine dell'armadietto 1 passa da 0-0.7 a 0-1
      Aggiungendo la ripartizione equa si ottengono 0.35 e 0.5
    Confini e condizioni
      Le due letture hanno condizioni diverse
      La massa eliminata non entra nel risultato
```

### Ripasso precedente

L'unità 1 tratta l'insieme candidato indicato da ogni registrazione come oggetto che porta supporto: sommando le masse degli elementi focali interamente contenuti in un evento si ottiene il limite inferiore, sommando quelle degli elementi focali che intersecano l'evento si ottiene il limite superiore. L'unità 2 completa la direzione inversa: risalendo per dimensione crescente dell'insieme, si sottraggono dal limite inferiore $\operatorname{Bel}$ le masse dei sottoinsiemi propri per recuperare $m(A)$; la stessa pagina definisce anche la funzione di comunanza $Q(A)=\sum_{B\supseteq A}m(B)$, che somma le masse degli elementi focali contenenti $A$. Queste conversioni avvengono solo all'interno della stessa tabella di masse, e la tabella stessa non cambia con i messaggi.

Le unità 1 e 2 danno letture interne a un'evidenza data e non spiegano come ricalcolare la tabella dopo che un evento è stato osservato. Questo capitolo parte da $m(\{甲\})=0.2$, $m(\{乙\})=0.3$ e $m(\{甲,丙\})=0.5$, e quando arriva il messaggio $E=\{甲,乙\}$ deve distinguere due letture: una restringe l'insieme candidato di ogni registrazione, l'altra scarta i campioni fuori dall'evento. Le due hanno premesse diverse e danno risposte diverse per lo stesso evento.

### Limiti precedenti

- **Relazioni statiche**: massa, Bel/Pl e funzione di comunanza dell'unità 2 sono reciprocamente invertibili, e nessuna cambia con un messaggio.
- **Eliminare non basta**: per $E=\{甲,乙\}$ tutti e tre gli elementi focali intersecano il messaggio, e eliminare senza cambiare la tabella lascerebbe A con supporto 0.2; intersecando uno per uno, $\{甲,丙\}$ si restringe a $\{甲\}$ e il supporto diventa 0.7.
- **Dopo l'esclusione serve anche l'intersezione**: quando il messaggio si restringe ad A, l'elemento $\{乙\}$ di massa 0.3 viene eliminato del tutto e il restante 0.7 è normalizzato a 1; escludere senza intersecare $\{甲,丙\}$ con A darebbe ad A un supporto di soli $0.2/0.7\approx0.29$, mentre intersecando l'intero blocco $\{甲,丙\}$ passa ad A e il supporto diventa 1.
- **Letture non distinte**: quando il messaggio filtra solo i pacchi già consegnati, la parte delle registrazioni del terzo tipo consegnata a C esce dal denominatore, e la probabilità di A è $[0.4,0.7]$ invece di 0.7.

### Intuizioni di questa unità

- **Condizionamento di Dempster**: si scrive il messaggio come massa unitaria su $E$, si congiunge con l'originale e si normalizza, con denominatore $\operatorname{Pl}(E)$.
- **Riscrittura equivalente**: $B\cap E$ cade dentro $A$ se e solo se l'elemento focale originale $B$ cade dentro $A\cup E^c$; gli elementi focali interamente contenuti in $E^c$ vanno sottratti.
- **Questo esempio**: tutti e tre gli elementi focali intersecano $E$, il denominatore è 1, $\{甲,丙\}$ si restringe a $\{甲\}$, la massa resta 0.5 e la massa di A è $0.2+0.5=0.7$.
- **Solo filtro dei campioni**: sia $x\in[0,0.5]$ la quota del terzo tipo di registrazione assegnata ad A; la probabilità condizionale $(0.2+x)/(0.5+x)$ ha estremi 0.4 e 0.7.
- **Credenza condizionale**: Fagin e Halpern prendono l'infimo di questo insieme di probabilità condizionali; quando $\operatorname{Bel}(E)>0$ (denominatore positivo), il limite inferiore si calcola in forma chiusa dalla tabella originale, e qui il denominatore è $0.2+0.3$.

!!! important "Formula centrale"
    $$\operatorname{Bel}_D(A\mid E)=\frac{\operatorname{Bel}(A\cup E^c)-\operatorname{Bel}(E^c)}{\operatorname{Pl}(E)}$$

### Confini e costi

- **Condizioni separate**: la lettura uno richiede $\operatorname{Pl}(E)>0$; per la lettura due, il limite inferiore in forma chiusa dalla tabella originale vale quando $\operatorname{Bel}(E)>0$ (così il denominatore è positivo); il codice di questa pagina tratta evidenza a mondo chiuso, richiedendo $m(\varnothing)=0$ e massa totale 1.
- **Anche il messaggio può sbagliare**: entrambi i percorsi ereditano i requisiti di affidabilità della regola di fusione; l'asserzione stessa proviene da un'osservazione.
- **Dove va la massa eliminata**: la massa rimossa è $1-\operatorname{Pl}(E)$; la lettura uno ne conserva l'effetto solo tramite il denominatore, e il solo risultato non dice quanto sia stato rimosso.
- **La suddivisione aggiunge un'ipotesi**: la sezione 3.3 divide A in due armadietti; il confine del primo passa da $[0,0.7]$ a $[0,1]$, e solo aggiungendo l'ipotesi di ripartizione equa si ottengono 0.35 e 0.5.

!!! warning "Facili trabocchetti"
    La lettura uno richiede $\operatorname{Pl}(E)>0$ e dà 0.7; la lettura due filtra i campioni e dà l'intervallo di probabilità condizionale $[0.4,0.7]$, il cui infimo (credenza condizionale) è 0.4, calcolato in forma chiusa dalla tabella originale quando $\operatorname{Bel}(E)>0$ (denominatore positivo). Le condizioni sono diverse e le due non si possono scambiare.

## 3.1 Metodo uno: restringere l'insieme candidato di ogni registrazione {#_1}

La prima lettura tratta il messaggio come restrizione sugli insiemi candidati: vincola l'ampiezza che ogni registrazione può ancora impegnare. Si scrive la nuova evidenza come $m_E(E)=1$, dove $E=\{甲,乙\}$. Si interseca ogni insieme candidato originale con $E$. Le registrazioni compatibili si conservano, quelle completamente incompatibili si eliminano, e la massa rimanente si normalizza in proporzione. Questo si chiama condizionamento di Dempster. Per un evento di interrogazione $A$ si richiede $\operatorname{Pl}(E)>0$.

$$
\operatorname{Bel}_D(A\mid E)=
\frac{\operatorname{Bel}(A\cup E^c)-\operatorname{Bel}(E^c)}
{\operatorname{Pl}(E)}.
$$

Qui $E^c$ è il complemento di $E$ nella cornice. Come si ottiene il numeratore? L'intersezione $B\cap E$ cade dentro $A$ se e solo se l'elemento focale originale $B$ cade dentro $A\cup E^c$. Gli elementi focali interamente contenuti in $E^c$, dopo l'intersezione con $E$, diventano vuoti e vanno sottratti. Il denominatore invece è la massa totale di tutti gli elementi focali che intersecano $E$.

In questo esempio tutti e tre gli elementi focali originali intersecano $E$, quindi il denominatore è 1. L'insieme candidato delle registrazioni del terzo tipo si restringe da {A, C} a {A}, e la sua massa resta 0.5. La massa di A è quindi $0.2+0.5=0.7$.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> from dstz.evpiece import conditioning
>>> a, b = Element({"甲"}), Element({"乙"})
>>> prior = Evidence({a: 0.2, b: 0.3, Element({"甲", "丙"}): 0.5})
>>> posterior = conditioning(prior, {"甲", "乙"})
>>> round(bel(a, posterior), 2), round(pl(a, posterior), 2)
(0.7, 0.7)

```

## 3.2 Metodo due: filtrare i pacchi già consegnati {#_2}

La prima lettura assegna in blocco lo 0.5 ad A; secondo la lettura che filtra i campioni, la parte di quel blocco consegnata a C esce dal denominatore, e la probabilità di A non è più un valore fissato. Se i pacchi sono già stati consegnati, il sistema logistico filtra solo i campioni «effettivamente in A o in B», e la parte delle registrazioni del terzo tipo originariamente consegnata a C viene scartata. Sia $x$ la massa del terzo tipo di registrazione assegnata ad A; può assumere valori tra 0 e 0.5. La massa totale già in A o in B è $0.5+x$.

$$
P(甲\mid E)=\frac{0.2+x}{0.5+x}.
$$

```pycon
>>> [round((0.2 + x) / (0.5 + x), 3) for x in (0.0, 0.25, 0.5)]
[0.4, 0.6, 0.7]

```

Scrivendo la frazione come $1-0.3/(0.5+x)$ si vede che cresce al crescere di $x$. Se tutti i pacchi del terzo tipo sono stati consegnati a C, dopo il filtro restano solo i primi due tipi, e A vale $0.2/0.5=0.4$. Se sono stati tutti consegnati ad A, restano tutti e tre i tipi e A vale 0.7. Si ottiene così l'intervallo $[0.4,0.7]$. La credenza condizionale studiata da Fagin e Halpern prende l'infimo di questo insieme di probabilità condizionali. Se $\operatorname{Bel}(E)>0$, il denominatore è garantito positivo e il limite inferiore si calcola direttamente dalla tabella originale.

[![Il condizionamento di ciascuna probabilità dà una curva crescente da 0.4 a 0.7. L'intersezione di ogni registrazione dà 0.7.](../../assets/conditioning.png){ .lesson-figure }](../../assets/conditioning.png)

$$
\operatorname{Bel}_{FH}(A\mid E)=
\frac{\operatorname{Bel}(A\cap E)}
{\operatorname{Bel}(A\cap E)+\operatorname{Pl}(A^c\cap E)}.
$$

In questo esempio il denominatore è $0.2+0.3$. Il metodo precedente fa agire il nuovo vincolo sugli insiemi candidati e conserva i pesi relativi tra registrazioni compatibili. Il metodo successivo condiziona con $E$ ogni distribuzione compatibile, e la quota di A nei campioni rimanenti varia con $x$. Come vengono prodotte le registrazioni determina quale interpretazione usare. [Fagin e Halpern, teorema 2.2](https://arxiv.org/abs/1304.1119) · [Jaffray, capitolo 22 dell'antologia](https://doi.org/10.1007/978-3-540-44792-4_22)

## 3.3 Variante: prima dividere le stazioni {#_3}

Il metodo uno dà un numero per l'intera stazione A; come il confine segua scendendo al livello degli armadietti va precisato a parte. Si divide A in due armadietti, mentre B ha un solo armadietto. Riprendendo il risultato del metodo uno, all'inizio si sa solo che il pacco è arrivato ad A o a B. Si può ora assegnare 0.35 a ciascun armadietto di A? E se arriva un messaggio che conferma che il pacco è alla stazione A, come cambia la risposta?

```pycon
>>> from dstz.evpiece import refinement, coarsening
>>> shelves = {"甲": {"甲1", "甲2"}, "乙": {"乙1"}}
>>> detailed = refinement(posterior, shelves)
>>> drawer = Element({"甲1"})
>>> float(bel(drawer, detailed)), round(pl(drawer, detailed), 2)
(0.0, 0.7)
>>> coarsening(detailed, shelves) == posterior
True
>>> at_a = conditioning(detailed, {"甲1", "甲2"})
>>> float(bel(drawer, at_a)), float(pl(drawer, at_a))
(0.0, 1.0)

```

**Soluzione.** Prima del messaggio, lo 0.7 di A va all'unione dei due armadietti, e il confine del primo armadietto è $[0,0.7]$. Dopo il messaggio, B viene escluso, l'unione dei due armadietti riceve 1 e il confine del primo armadietto diventa $[0,1]$. Aggiungendo in più l'ipotesi di ripartizione equa, i valori assegnati al primo armadietto nelle due fasi sono rispettivamente 0.35 e 0.5. Il messaggio che fissa la stazione ammette ancora uno qualsiasi dei due armadietti.

Si vede prima la [chiamata di aggiornamento per evento](../functions/evpiece/fusion.md#usage-dstz.evpiece.fusion.conditioning), poi come [conditioning](../../api/evpiece/fusion.md#dstz.evpiece.fusion.conditioning) costruisce la massa unitaria e chiama `ds_rule`. Il secondo metodo in questa pagina enumera direttamente gli estremi. Le trasformazioni della cornice sono in [refinement](../../api/evpiece/frame.md#dstz.evpiece.frame.refinement).

Il problema lasciato è proprio questo messaggio: qui lo si tratta come un'evidenza assolutamente vera, mentre in pratica proviene anch'esso da osservazioni e può sbagliare. Il capitolo successivo deve unire proprio due fonti che possono sbagliare entrambe.

## 3.4 Risorse correlate {#resources}

La [lezione 6 di BFTA 2025 · probabilità imprecise](https://www.bfasociety.org/BFTA2025/index.html#programme) offre appunti pubblici. Prima si condiziona ogni probabilità compatibile, poi si trovano il minimo e il massimo della probabilità condizionale.

## 3.5 Riferimenti bibliografici (References) {#references}

1. Ronald Fagin, Joseph Y. Halpern (1990). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1119, 2013.
2. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.

[Unità successiva: come si fondono due messaggi](combination.md) · [Percorso di studio](index.md)
