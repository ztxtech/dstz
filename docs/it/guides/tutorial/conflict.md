# 5　Conflitto, affidabilità e fonti ripetute

!!! abstract "Punti chiave del capitolo"
    - **Problema**: Che cosa significa una massa di 0.18 sull'insieme vuoto dopo l'accoppiamento e può essere chiamata conflitto? Come si legge la stessa tavola quando le fonti sono duplicate o il quadro è incompleto?
    - **Guida**: In quali modi può finire la massa dell'insieme vuoto e dove ciascuna destinazione porta il conflitto? Che cosa misurano rispettivamente la massa dell'insieme vuoto, la distanza tra due distribuzioni di probabilità pignistiche (vettori BetP) e la distanza di Jousselme? Basta uno solo di questi numeri per stabilire se esiste un conflitto? Perché lo stesso record inoltrato due volte non può essere contato come fonti indipendenti?
    - **Metodo**: Confrontare le quattro destinazioni della massa dell'insieme vuoto, misurare le due evidenze con $\operatorname{difBetP}$ di Liu e con la distanza di Jousselme e deduplicare le fonti ripetute con la congiunzione cauta quando $m(\Omega)>0$.
    - **Confini**: La misura del conflitto è separata dalla sua gestione; la distribuzione dipende dal raggruppamento delle fonti e i coefficienti di sconto sono forniti dall'esterno. La regola di normalizzazione di Dempster non è definita quando $K=1$, ma conservare l'insieme vuoto o usare un'altra regola di gestione permette comunque di calcolare.

**Struttura del capitolo**

```mermaid
mindmap
  root((Conflitto, affidabilità e fonti ripetute))
    5.1 Quattro destinazioni
      Lasciare l'insieme vuoto e passare all'insieme completo
      Unione e ripartizione proporzionale
    5.2 Ordine di combinazione
      La combinazione a coppie cambia l'allocazione
      Unire più fonti in una sola volta
    5.3-5.5 Coesistenza, quadro aperto e fase
      Il conflitto non è disaccordo quando le affermazioni possono coesistere
      La massa sull'insieme vuoto può indicare un quadro incompleto
      Tenere separati somma e modulo delle masse complesse
    5.6-5.7 Deduplicazione e sconto
      La congiunzione cauta prende il peso minore
      Un input ripetuto non si amplifica
      Lo sconto non sostituisce la deduplicazione
```

### Riepilogo del materiale precedente

L'unità 4 moltiplicava a coppie gli insiemi candidati di due rapporti e raggruppava i prodotti per intersezione: il radar dà pioggia 0.6 e insieme completo 0.4, la stazione a terra dà sereno 0.3 e insieme completo 0.7; dei quattro prodotti a coppie, la coppia con intersezione vuota dà $K=0.6\times0.3=0.18$, mentre le altre tre vanno per intersezione a pioggia 0.42, sereno 0.12 e insieme completo 0.28. Sotto la condizione di compatibilità si dividono i termini non vuoti per $1-K=0.82$ e la massa della pioggia diventa $0.42/0.82\approx0.5122$. L'unità 4 usava anche la regola disgiuntiva per sostituire l'intersezione con l'unione, ottenendo in questo esempio solo l'insieme completo con massa 1.

L'unità 4 ha mostrato solo due modi di trattare la massa dell'insieme vuoto: la congiunzione non normalizzata la lascia nell'insieme vuoto, mentre la regola di Dempster esclude il termine dell'insieme vuoto dal numeratore e usa come denominatore la massa totale non vuota $1-K$. Che cosa rappresenti $0.18$ in sé, se possa essere considerato conflitto e quali altre collocazioni esistano non era stato ancora chiarito; inoltre la moltiplicazione a coppie richiede estrazioni indipendenti e non lascia posto alle fonti ripetute e all'affidabilità. Questo capitolo confronta prima le quattro destinazioni della massa dell'insieme vuoto, poi affronta questi problemi legati alle fonti.

### Limiti precedenti

- **Significato e destinazione del conflitto non stabiliti**: l'unità 4 mostrava solo la normalizzazione che elimina l'insieme vuoto e la non normalizzazione che lo lascia al suo posto; non c'era ancora un criterio per dire che cosa significhi una massa di 0.18 sull'insieme vuoto dopo l'accoppiamento, se si possa chiamare conflitto e quando trasferirla all'insieme completo, assegnarla all'unione o ripartirla in proporzione.
- **Indipendenza e fonti ripetute**: la moltiplicazione a coppie vale solo se le fonti sono indipendenti; due dispositivi che leggono lo stesso record contano due volte lo stesso supporto: con a e b a 0.5 ciascuno la distanza di Jousselme (e più avanti $\operatorname{difBetP}$) è zero, mentre il conflitto a coppie è $2\times0.5\times0.5=0.5$.
- **La normalizzazione amplifica le affermazioni**: A assegna 0.99 ad a e 0.01 a c, B assegna 0.99 a b e 0.01 a c; la massa compatibile vale $1-K=0.0001$ e dopo la normalizzazione $m(\{c\})=1$; quando $K=1$ il denominatore è zero e la regola non è definita (4.2, 4.3).

[![The two off-diagonal outcomes each contribute 0.25 to the conflict.](../../assets/pairing.png){ .lesson-figure }](../../assets/pairing.png)

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conflict_mass, jousselme_distance
>>> a, b, ab = Element({"a"}), Element({"b"}), Element({"a", "b"})
>>> same = Evidence({a: 0.5, b: 0.5})
>>> conflict_mass(same, same), jousselme_distance(same, same)
(0.5, 0.0)

```

`conflict_mass` misura la massa con intersezione vuota nella congiunzione non normalizzata (la somma dei prodotti a coppie delle due tavole); se l'indipendenza valga va stabilito separatamente. La distanza di Jousselme confronta prima due vettori di massa e poi usa il rapporto di intersezione su unione per attribuire una somiglianza agli elementi focali sovrapposti. Weiru Liu considera insieme due grandezze: la massa dell'insieme vuoto e la distanza tra le distribuzioni di probabilità pignistiche (BetP, definita nell'unità 6) delle due evidenze

$$
\operatorname{difBetP}(m_1,m_2)=\max_{A\subseteq\Omega}\left|\operatorname{BetP}_1(A)-\operatorname{BetP}_2(A)\right|,
$$

dove $\operatorname{BetP}_i(A)=\sum_{x\in A}\operatorname{BetP}_i(\{x\})$; si dichiara conflitto solo quando entrambe superano una soglia data. In questo esempio le due distribuzioni BetP sono identiche, $\operatorname{difBetP}=0$, e anche la distanza di Jousselme calcolata a parte è zero. Per confronto, in 4.1 il radar e la stazione a terra hanno BetP pari a pioggia 0.8/sereno 0.2 e pioggia 0.35/sereno 0.65, $\operatorname{difBetP}=0.45$ mentre $K=0.18$; i due numeri guardano aspetti diversi. [Liu 2006](https://doi.org/10.1016/j.artint.2006.05.002) · [Jousselme, Grenier e Bossé 2001](https://doi.org/10.1016/S1566-2535%2801%2900026-4)

### Intuizioni di questa unità

- **La massa dell'insieme vuoto può essere collocata**: 5.1 confronta quattro destinazioni usando due evidenze che supportano singoletti reciprocamente esclusivi e hanno intersezione vuota: la congiunzione non normalizzata la lascia nell'insieme vuoto, Yager la assegna all'insieme completo, Dubois–Prade all'unione, PCR5 la ripartisce in proporzione.
- **Il Pl di c vale 1 solo con Yager**: con le altre tre regole vale 0; la misura del conflitto è separata dalla sua gestione, e la gestione da sola cambia la conclusione.
- **L'indipendenza va trattata a parte**: inoltri e copie distruggono l'indipendenza; la congiunzione cauta di Denœux scompone prima entrambe le fonti nella stessa famiglia di funzioni di supporto semplice e prende il peso minore per ciascun fattore comune, così l'input ripetuto non si amplifica (5.6).
- **Tre livelli distinti**: misura, deduplicazione e sconto hanno ciascuno il proprio compito e non possono essere affidati a un unico coefficiente.

!!! important "Conclusione chiave"
    Le tre nozioni sono definite diversamente: per la stessa coppia di rapporti $K=0.5$, mentre la distanza tra le due distribuzioni BetP e la distanza di Jousselme valgono entrambe 0.

### Confini e costi

- **Stesso quadro**: la massa dell'insieme vuoto e $\operatorname{difBetP}$ vanno calcolate sullo stesso quadro; con fonti ripetute la massa dell'insieme vuoto viene amplificata: le due distribuzioni di probabilità pignistiche sono identiche e $\operatorname{difBetP}=0$, mentre $K=0.5$ è solo l'output dell'accoppiamento e secondo Liu 2006 non costituisce conflitto.
- **Tutte le fonti fornite in una volta**: PCR6 e PCR5 applicato ripetutamente a coppie danno risultati diversi; con tre fonti il loro raggruppamento cambia a quale parte torna il conflitto (5.2).
- **Condizioni della congiunzione cauta**: la decomposizione richiede lo stesso quadro e una massa strettamente positiva sull'insieme completo; i pesi canonici possono superare 1 e l'interpretazione diretta come probabilità vale solo per funzioni di supporto semplice ordinarie (5.6).
- **Sconto e insieme vuoto**: il coefficiente di sconto non è ricavato dai dati; l'insieme vuoto può anche indicare che il quadro non elenca tutte le possibilità (sezione 5.4); quale totale dividere nella normalizzazione è indicato nella sezione 6.1, che calcola BetP con il totale non vuoto conservando la tavola originale per controllare il conflitto.
- **Confine del capitolo**: questa unità fornisce limiti, destinazioni e criteri di diagnosi; l'ordinamento delle azioni è lasciato all'unità 6.

!!! warning "Errore frequente"
    Quando lo stesso record viene inoltrato due volte, il conflitto a coppie $K=0.5$ con a e b a 0.5 ciascuno riflette soltanto la mutua esclusione di a e b e il conteggio duplicato; non va considerato conflitto tra due fonti indipendenti. In questo esempio $m(\Omega)=0$, quindi questa implementazione non può eseguire direttamente la decomposizione canonica; tale evidenza può conservare una sola copia oppure usare una regola dedicata. Se si usa lo sconto per rendere $m(\Omega)>0$, occorre dichiarare che modifica l'evidenza e riportare i parametri; non può essere chiamato confronto neutro.

## 5.1　Un conflitto, quattro destinazioni {#_1}

Per collocare la massa di conflitto su un insieme, si parta da un esempio estremo. Sia il quadro composto da tre atomi reciprocamente esclusivi a, b e c. Due evidenze affermano rispettivamente a e b. I due elementi focali hanno intersezione vuota e la massa di conflitto vale 1. Si confrontino le quattro regole seguenti per stabilire quale lasci possibile la validità di c.

```pycon
>>> from dstz.evpiece import conjunctive_rule, yager_rule, dubois_prade_rule, pcr5_rule
>>> x, y = Evidence({a: 1.0}), Evidence({b: 1.0})
>>> frame = {"a", "b", "c"}
>>> conjunctive_rule(x, y)[Element(set())]
1.0
>>> yager_rule(x, y, frame=frame)[Element(frame)]
1.0
>>> dubois_prade_rule(x, y)[ab]
1.0
>>> split = pcr5_rule(x, y)
>>> split[a], split[b]
(0.5, 0.5)

```

| Regola | Interpretazione del conflitto di questa coppia | Con conflitto parziale |
| --- | --- | --- |
| Congiunzione non normalizzata | Registra esplicitamente che le due affermazioni non possono valere insieme | L'insieme vuoto accumula tutti i prodotti di masse in conflitto |
| Yager | Ritira il giudizio, lasciando tutto l'insieme completo indeciso | Assegna il conflitto complessivo all'insieme completo esplicito |
| Regola mista di Dubois–Prade | Conserva almeno i candidati citati dalle parti in conflitto | Ogni coppia in conflitto va alla propria unione, mentre le coppie compatibili continuano a intersecarsi |
| PCR5 | Restituisce alle due parti la massa contesa | Se le due masse sono $x,y>0$, del prodotto $xy$ torna $x^2y/(x+y)$ al primo termine |

Tra questi quattro risultati, solo la regola di Yager assegna il conflitto all'insieme completo che contiene c, quindi il Pl di c vale 1. La regola di Dubois–Prade assegna questa coppia di conflitto a {a,b}, quindi il Pl di c vale 0.

La disgiunzione prende l'unione di **tutte** le coppie. Sostituendo una parte con {a,b} e lasciando l'altra a {a}, si vede la differenza tra disgiunzione e regola mista di Dubois–Prade. PCR6 con più fonti richiede di fornire tutte le fonti in una volta; distribuire il conflitto una volta a metà strada può cambiare il risultato. [Yager 1987](https://doi.org/10.1016/0020-0255%2887%2990007-7) · [Dubois e Prade 1988](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) · [PCR5](https://arxiv.org/abs/cs/0408064) · [PCR6](https://arxiv.org/abs/0806.1797)

## 5.2　Perché la combinazione unica e quella a coppie danno risultati diversi {#redistribution}

Quando il conflitto torna a entrambe le parti, quanto riceve ciascuna dipende da quante fonti partecipano al conflitto, e l'ordine di combinazione cambia questo numero. Tre fonti indipendenti assegnano rispettivamente tutta la massa ad a, a e b. PCR6 ripartisce i prodotti di conflitto in proporzione alla massa con cui ciascuna fonte partecipa al conflitto. Le tre masse valgono 1, quindi ogni fonte riceve $1/3$; due di esse corrispondono ad a, per un totale di $2/3$. Se prima si combinano i due rapporti che supportano a, il risultato intermedio conserva solo la massa 1 su a e non può più riflettere il numero originale di fonti. Combinandolo poi con b, ciascuna parte riceve $1/2$. Con due fonti PCR6 equivale a PCR5, quindi qui di seguito due applicazioni di PCR5 mostrano la combinazione a coppie.

```pycon
>>> from dstz.evpiece import pcr6_rule, mean_rule, disjunctive_rule, florea_rule
>>> round(pcr6_rule(x, x, y)[a], 4), pcr5_rule(pcr5_rule(x, x), y)[a]
(0.6667, 0.5)
>>> uncertain = Evidence({ab: 1.0})
>>> for rule in (conjunctive_rule, disjunctive_rule, mean_rule, florea_rule):
...     result = rule(x, uncertain)
...     print([result.get(k, 0.0) for k in (a, ab)])
[1.0, 0.0]
[0.0, 1.0]
[0.5, 0.5]
[1.0, 0.0]

```

Le ultime quattro righe usano invece a e ab compatibili. L'intersezione lascia a, l'unione conserva ab, la media equivale a scegliere un rapporto con uguale probabilità. La ponderazione simmetrica di Florea con conflitto nullo dà l'intersezione; al crescere del conflitto aumenta il peso dell'unione. La regola pesa intersezione e unione come $m(C)=[(1-K)m_\cap(C)+K m_\vee(C)]/(1-K+K^2)$. Cambiando il secondo rapporto in modo che metà supporti b e metà vada ad ab, il conflitto diventa 0.5 e la massa di a diventa $(1-0.5)\times0.5/(1-0.5+0.5^2)=1/3$. [Florea e altri](https://doi.org/10.1016/j.inffus.2008.08.007) · [convenzioni sui pesi](../coverage.md)

```pycon
>>> partial = Evidence({b: 0.5, ab: 0.5})
>>> round(florea_rule(x, partial)[a], 4)
0.3333
>>> round(jousselme_distance(x, uncertain), 4), jousselme_distance(x, y)
(0.7071, 1.0)

```

L'ultima riga confronta due rapporti con un solo elemento focale ciascuno. Qui il quadrato della distanza è 1 meno il rapporto di intersezione su unione: quello di a e ab vale metà, quello di a e b vale zero. Due insiemi diversi con un membro comune riescono a manifestare tale sovrapposizione nella distanza.

## 5.3　Quando due descrizioni possono valere insieme {#overlap}

Le quattro destinazioni precedenti danno per scontato che a e b siano reciprocamente esclusivi. Se le due descrizioni possono coesistere, la premessa di intersezione vuota non vale più e la massa di conflitto non indica un vero disaccordo. Si sostituiscano a e b con “fragile” e “da conservare in frigo”. Due sensori ne confermano ciascuno uno. In questo caso il giudizio di intersezione vuota vale ancora?

La DSmT di Dezert e Smarandache parte dalle proposizioni e ammette espressioni costruite con intersezione e unione. Il modello libero conserva l'intersezione dei due termini, mentre il modello ibrido può escludere alcuni casi secondo vincoli di dominio. Leggendo il testo originale, si individuino prima quali intersezioni il modello dichiara vuote e poi si esamini la regola di combinazione. [Introduzione alla DSmT](https://arxiv.org/abs/0903.0279) L'esempio seguente raffina prima le proposizioni in stati di imballaggio reciprocamente esclusivi, poi calcola sul quadro raffinato con l'intersezione ordinaria di insiemi e la regola di Dempster; le formule di combinazione dei modelli libero e ibrido della DSmT non vengono sviluppate in questa pagina.

In questo piccolo esempio si può ragionare con quattro stati di imballaggio reciprocamente esclusivi: tre hanno supporto, il quarto “nessuno dei due” è escluso da entrambi i sensori e ha massa zero. Ogni atomo è una descrizione completa e i due sensori ne lasciano due ciascuno. Così si può fare un confronto con le operazioni ordinarie sugli insiemi.

```pycon
>>> fragile = Element({"只易碎", "两者兼有"})
>>> chilled = Element({"只需冷藏", "两者兼有"})
>>> sensor_one = Evidence({fragile: 1.0})
>>> sensor_two = Evidence({chilled: 1.0})
>>> conflict_mass(sensor_one, sensor_two)
0.0
>>> ds_rule(sensor_one, sensor_two)[Element({"两者兼有"})]
1.0

```

Il quarto stato “nessuno dei due” non compare nel quadro del codice, il che equivale a massa zero. Se una regola di dominio vieta davvero “entrambi”, togliendolo il conflitto torna a 1. In questo esempio a cambiare il risultato sono gli stati ammessi. PCR5 invece distribuisce, nel quadro dato, un conflitto già insorto.

## 5.4　Quando i candidati possono mancare dall'elenco, che cosa significa l'insieme vuoto {#open-world}

La massa nell'insieme vuoto ha un'altra origine possibile: non indica impossibilità, ma che il quadro non ha elencato tutto. Due addetti allo smistamento scelgono una stazione tra a e b, ma esiste in realtà un'altra stazione non ancora registrata. Si considerino due tavole di massa totale 1. La prima proviene da una sola fonte e lascia 0.2 a una possibilità fuori dal quadro. La seconda proviene da due fonti a mondo chiuso: una supporta solo a e l'altra assegna 0.2 a b e conserva il resto. Dopo la congiunzione si riescono a distinguere queste due origini?

```pycon
>>> empty = Element(set())
>>> outside = Evidence({empty: 0.2, a: 0.8})
>>> disagreement = conjunctive_rule(x, Evidence({b: 0.2, ab: 0.8}))
>>> outside == disagreement
True

```

Nell'interpretazione a mondo aperto della [teoria dell'evidenza generalizzata](https://doi.org/10.1007/s10489-015-0661-2), la voce sull'insieme vuoto della prima tavola esprime un quadro incompleto. Lo 0.2 della seconda tavola è riconducibile a rapporti reciprocamente esclusivi. Le due tavole hanno le stesse voci di massa positiva, ma il trattamento dipende dal processo di raccolta. Se si è confermata una stazione aggiuntiva c, si può estendere esplicitamente il quadro, assegnarle questa voce e poi interrogare il limite superiore di “in a o b”. Questo esempio confronta solo rappresentazione e semantica. `conflict_mass` e la distanza di Jousselme richiedono input a mondo chiuso; per calcolare queste due grandezze su una tavola a mondo aperto occorre prima estendere il quadro o trattare a parte la voce dell'insieme vuoto. L'[unità 6](decisions.md) calcola BetP su una tavola che conserva la voce dell'insieme vuoto normalizzando sul totale non vuoto, e riporta a parte 0.56 con denominatore 1 come confronto.

```pycon
>>> from dstz import pl
>>> expanded = Evidence({Element({'c'}): 0.2, a: 0.8})
>>> pl(ab, expanded), pl(Element({'c'}), expanded)
(0.8, 0.2)

```

### 5.4.1　Come i numeri D conservano la quota non assegnata {#d-numbers}

Due giurie votano sulla stessa scala da 100 punti e danno 60 e 90. Il gruppo A assegna ai due livelli rispettivamente 0.4 e 0.4 di supporto, lasciando 0.2 non assegnato. Il gruppo B assegna 0.5 a ciascuno. Facendo la media ponderata solo sul supporto già espresso, entrambi i gruppi danno 75. Si può capire da questa media quale gruppo ha conservato un'opinione?

La definizione 9 dell'[articolo originale sui numeri D](https://arxiv.org/abs/1405.3175v1) ammette totali inferiori a 1 e descrizioni candidate sovrapposte. Qui si considera il caso scalare a punto singolo dell'equazione (16), ponendo a zero la voce dell'insieme vuoto. La rappresentazione integrale dell'equazione (17) è $I(D)=\sum_i b_i v_i$, dove $b_i$ è il punteggio e $v_i$ è il supporto assegnato a quel punteggio.

```pycon
>>> for votes in ([(60, 0.4), (90, 0.4)], [(60, 0.5), (90, 0.5)]):
...     total = sum(weight for score, weight in votes)
...     value = sum(score * weight for score, weight in votes)
...     print(round(1 - total, 1), value, value / total)
0.2 60.0 75.0
0.0 75.0 75.0

```

Le tre colonne sono nell'ordine la quota non assegnata, il valore integrale e la media calcolata sulle quote assegnate. Il valore integrale del gruppo A è inferiore di 15 punti ai 75 del gruppo B: è solo una relazione aritmetica con il gruppo B e coincide per caso con $0.2\times75$; la quota non assegnata in sé non assegna alcun punteggio. Conservare le prime due colonne è necessario per distinguere “tutti danno 60” da “è stato assegnato solo l'ottanta per cento del supporto, con media 75 sulla parte assegnata”.

## 5.5　Quando la massa stessa ha una fase {#complex}

Le sezioni precedenti danno per scontato che la massa sia reale e si possa sommare voce per voce. Nell'[assegnazione di credenza complessa](https://doi.org/10.1007/s10489-019-01617-y) la massa è un numero complesso con modulo e fase. Si costruisca un esempio a due elementi con i numeri complessi di Python, con massa dell'insieme vuoto nulla e parti immaginarie dei due singoletti che si annullano. Si confrontino “prima somma, poi modulo” e “prima modulo, poi somma”.

```pycon
>>> masses = [0.5 + 0.5j, 0.5 - 0.5j]
>>> sum(masses), abs(sum(masses)), round(sum(map(abs, masses)), 4)
((1+0j), 1.0, 1.4142)

```

Entrambe le masse complesse hanno modulo minore di 1, ma la somma dei moduli è $1.4142>1$: i moduli non si possono sommare direttamente come probabilità. Sostituendole con due masse reali 0.5 la differenza di fase scompare e i due ordini coincidono. Qui Python serve a lavorare sui vincoli delle masse complesse. In DSTZ `Evidence` memorizza masse reali. I numeri complessi che compaiono nella [trasformata di Fourier](spectral.md#fourier) derivano dal moltiplicare masse reali per fattori di frequenza.

## 5.6　Quanto aumenta la fiducia con un inoltro {#_2}

È qui che le fonti ripetute manifestano le loro conseguenze: la congiunzione richiede che i due rapporti siano indipendenti, e inoltri e copie rompono esattamente questa condizione. Un nuovo rapporto assegna 0.6 ad a e lascia il resto all'insieme completo. Se due fonti indipendenti riportano entrambe questo, a resta non confermato solo quando entrambe lasciano il giudizio all'insieme completo, quindi la massa che supporta esplicitamente a vale $1-0.4^2=0.84$. Se invece è semplicemente lo stesso messaggio inoltrato due volte, la registrazione della fonte basta già a deduplicarlo.

Quando le fonti possono sovrapporsi in parte, la congiunzione cauta di Denœux scompone prima entrambe le parti nella stessa famiglia di funzioni di supporto semplice. Per questo esempio serve un solo fattore. Tale fattore assegna all'insieme completo massa $w=0.4$ e a $\{a\}$ massa $1-w=0.6$. La congiunzione indipendente moltiplica i due pesi, mentre la congiunzione cauta prende il peso minore per lo stesso fattore. Se lo stesso peso viene fornito ripetutamente, il minimo è ancora il peso stesso.

```pycon
>>> from dstz.evpiece import cautious_rule, canonical_weights, shafer_discounting
>>> report = Evidence({a: 0.6, ab: 0.4})
>>> round(canonical_weights(report)[a], 2)
0.4
>>> [round(m[a], 2) for m in (ds_rule(report, report), cautious_rule(report, report))]
[0.84, 0.6]
>>> discounted = shafer_discounting(report, 0.8)
>>> round(discounted[a], 2), round(discounted[ab], 2)
(0.48, 0.52)

```

L'ultima riga mostra lo sconto di affidabilità. Si supponga che la probabilità che la fonte sia affidabile sia 0.8; quando la fonte non è affidabile, supporta solo l'insieme completo. Dopo lo sconto la massa di a vale $0.8\times0.6=0.48$ e quella dell'insieme completo $0.8\times0.4+0.2=0.52$. Lo sconto descrive l'affidabilità di una singola fonte. La congiunzione cauta tratta la sovrapposizione informativa tra più fonti. I pesi canonici generali possono superare 1 e l'interpretazione diretta come probabilità vale solo per funzioni di supporto semplice ordinarie. La decomposizione attuale di DSTZ richiede lo stesso quadro e una massa strettamente positiva sull'insieme completo. [La combinazione di fonti non distinte di Denœux](https://doi.org/10.1016/j.artint.2007.05.008)

Per risalire da un risultato di congiunzione a più supporti semplici, si prosegua con [decomposizione canonica, conflitto interno e ritiro dell'evidenza](decomposition.md).

## 5.7　Variante: lo sconto di affidabilità su una copia può sostituire la deduplicazione {#_3}

Combinare l'originale con una copia di affidabilità 0.8 come fonti indipendenti può sostituire la deduplicazione?

**Risposta.** Lo sconto tratta l'affidabilità, la deduplicazione tratta la duplicazione: le due cose non sono intercambiabili. Se si combinano l'originale e una copia di affidabilità 0.8 come fonti indipendenti, la massa di a vale $1-0.4\times0.52=0.792$, ancora superiore a 0.6 dell'originale. Si cerchino nel [come scontare](../functions/evpiece/single.md#usage-dstz.evpiece.single.shafer_discounting) e nel [codice della congiunzione cauta](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.cautious_rule) rispettivamente il punto in cui si moltiplica per l'affidabilità e quello in cui si prende il peso minore. Tornando al radar 0.6 e alla stazione a terra 0.3 di 4.1, il conflitto 0.18 viene ripartito in proporzione alle masse delle due parti: la pioggia riceve $0.18\times0.6/0.9=0.12$ e il sereno 0.06; sommando i termini compatibili si ottengono 0.54 e 0.18, mentre l'insieme completo resta 0.28. [Codice di PCR5](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule)

Nessuno di questi risultati può ancora ordinare le azioni: con la regola di Yager il Pl di c vale 1, PCR5 restituisce massa e non una scelta, e il coefficiente di sconto va ancora fornito dall'esterno. Partendo da questi limiti, l'unità 6 li converte in numeri confrontabili.

## 5.8　Risorse correlate {#resources}

[BFTA 2025 Lezione 2 · Misurare l'incoerenza](https://www.bfasociety.org/BFTA2025/index.html#programme) offre appunti pubblici. Usando i due rapporti identici di questo capitolo, si verifichi voce per voce quali indicatori sono nulli e quali no, e se ne spieghi la differenza.

## 5.9　Riferimenti bibliografici {#references}

1. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
2. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
3. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
4. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
5. Florentin Smarandache, Jean Dezert (2004). [Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064). *arXiv*, cs/0408064.
6. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
7. Mihai Cristian Florea et al. (2009). [Robust combination rules for evidence theory](https://doi.org/10.1016/j.inffus.2008.08.007). *Information Fusion*, 10(2), 183–197.
8. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
9. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
10. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
11. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
12. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
13. Deng, Y. (2014). [D numbers theory: a generalization of Dempster-Shafer evidence theory](https://arxiv.org/abs/1405.3175v1). *arXiv*, 1405.3175v1.

[Unità successiva　Dalla credenza all'azione](decisions.md) · [Percorso di studio](index.md)
