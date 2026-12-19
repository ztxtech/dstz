# 18　Calcolo approssimato e campionamento in caso di conflitto elevato

!!! abstract "Punti chiave del capitolo"
    - **Domanda**: con diecimila elementi focali per lato le coppie sono circa cento milioni; si può stimare con il campionamento il risultato della congiunzione entro una precisione data?
    - **Guida**: quando cento milioni di coppie non si possono percorrere una per una, come si stima con la frequenza delle intersezioni la massa di ogni intersezione? Se cento estrazioni non trovano mai una coppia compatibile, si può concludere che il conflitto è totale? Quando le coppie compatibili sono rare o si conosce solo la probabilità di selezione, come cambiare l'estrazione perché i campioni non cadano nell'insieme vuoto?
    - **Metodo**: si estraggono indipendentemente elementi focali dai due lati secondo la massa e si accumulano le frequenze delle intersezioni; quando il conflitto è raro si fissa prima un lato e si estrae dal lato compatibile.
    - **Limiti**: dimensione campionaria e seme vanno indicati con la conclusione; quando $K$ è vicino a 1 l'intersezione non vuota diventa un evento raro.

**Struttura del capitolo**

```mermaid
mindmap
  root((Calcolo approssimato e campionamento sotto conflitto elevato))
    18.1 Stima dalla frequenza delle intersezioni
      Estrazione indipendente dai due lati
      Variabile indicatrice dell'insieme vuoto
    18.2 Conflitto elevato e campionamento condizionato
      Cento estrazioni tutte in conflitto
      Estrazione per probabilità condizionata moltiplicata per il peso
    18.3 Probabilità di selezione
      Genera per impostazione predefinita insiemi non vuoti
    Limiti
      Dimensione campionaria e seme indicati con la conclusione
      Valido solo per elementi focali numerabili
```

### Ripasso dei contenuti precedenti

L'unità 4 combina due rapporti per intersezione: si moltiplica ogni coppia di elementi focali, si raggruppa per intersezione, si indica con $K$ la parte con intersezione vuota e si dividono le voci non vuote per $1-K$ in condizione di compatibilità. Il radar dà pioggia 0.6 e insieme completo 0.4, la stazione a terra dà sereno 0.3 e insieme completo 0.7, e i quattro prodotti danno insieme vuoto 0.18, pioggia 0.42, sereno 0.12 e insieme completo 0.28. L'unità 14 usa un rapporto con A 0.6 e insieme completo 0.4 e uno con B 0.5 e insieme completo 0.5 in una tabella a quattro caselle, ottenendo insieme vuoto 0.3, A 0.3, B 0.2 e insieme completo 0.2, e ne estrae i rispettivi fattori canonici. L'unità 17, quando la famiglia ammessa forma un albero, riduce le coppie a un accumulo nodo per nodo lungo la catena degli antenati, ma richiede che i rapporti cadano sui nodi e che la struttura sia chiusa; se la struttura non lo soddisfa o gli elementi focali sono troppi bisogna ancora campionare.

Tutti questi calcoli devono controllare a coppie gli elementi focali dei due lati: diecimila elementi focali per lato formano circa cento milioni di coppie, e nella scansione a coppie non c'è nulla da risparmiare; $m_{\cap}(S)$ somma il contributo di ogni coppia con intersezione $S$, e anche la massa di conflitto $K$ viene solo dalle coppie con intersezione vuota: saltare una coppia significa perdere un termine. Non era definito in precedenza se si possano stimare queste masse con un numero finito di estrazioni entro una precisione data, come dare un valore quando le coppie compatibili sono così rare che cento estrazioni non ne trovano nemmeno una, e come far sì che i campioni non cadano nell'insieme vuoto quando si conosce solo la probabilità di selezione.

### Limiti dei contenuti precedenti

- **Il numero di coppie cresce al quadrato**: i 7 nodi di quattro stazioni richiedono già 49 coppie; raddoppiando il numero di elementi focali le coppie quadruplicano, e diecimila elementi focali per lato danno circa cento milioni di coppie; l'unità 17 riduce le coppie a un accumulo lungo la catena degli antenati solo quando la famiglia ammessa forma un albero, altrimenti occorre ancora procedere a coppie.
- **I gruppi per intersezione non si possono fondere**: $m_{\cap}(S)$ somma le coppie con intersezione $S$, e saltare una coppia significa perdere un termine.
- **Massa di conflitto**: $K$ viene solo dalle coppie con intersezione vuota, e per contarli tutti bisogna comunque controllare ogni coppia.
- **Cambiare coordinate ha comunque un costo esponenziale**: il numero di coppie del prodotto a coppie cresce come il quadrato del numero di elementi focali; l'unità 2 passa alle coordinate della funzione di comunanza e solo così trasforma la congiunzione non normalizzata in un prodotto termine per termine, al prezzo di percorrere $2^n$ termini.
- **Lacuna dell'approssimazione**: l'errore va indicato insieme alla dimensione campionaria; quando il conflitto è così raro da non produrre coppie compatibili bisogna comunque dare un valore.

### Intuizioni di questa unità

- **La frequenza è la stima**: ogni coppia compare con probabilità $m_1(X)m_2(Y)$; la frequenza delle intersezioni uguali a $S$ stima $m_{\cap}(S)$ in senso atteso.
- **Indicatore di conflitto**: vale 1 se l'intersezione è vuota, altrimenti 0; nella tabella a quattro caselle di 18.1, su 10000 estrazioni (`seed=42`) si hanno 2946 conflitti, $\hat K=0.2946$.
- **Deviazione standard**: la varianza di una singola variabile indicatrice è $K(1-K)$; per la tabella a quattro caselle di 18.1, con $K=0.3$ esatto la deviazione standard della media campionaria è $\sqrt{0.3\times0.7/10000}\approx0.00458$ (con $\hat K=0.2946$ si ottiene circa 0.00456); occorre quadruplicare il campione per dimezzarla.
- **Estrazione condizionata**: si estrae prima $X$ secondo $m_1$, poi il lato destro secondo $m_2(Y)/\operatorname{Pl}_2(X)$ (se $\operatorname{Pl}_2(X)=0$ si salta), e si accumula $\operatorname{Pl}_2(X)$ sull'intersezione prima di dividere per il peso totale.
- **Probabilità di selezione**: quando le due probabilità di selezione scendono a 0.01, l'estrazione indipendente dà l'insieme vuoto con probabilità $0.99^2=0.9801$, mentre l'estrazione condizionata dà ogni volta un insieme non vuoto (18.3).

!!! important "Conclusione chiave"
    Estraendo elementi focali indipendentemente secondo la massa, il valore atteso della frequenza delle intersezioni è $m_{\cap}(S)$; quando si riporta la stima $\hat K$ bisogna indicare anche la dimensione campionaria e il seme casuale, per esempio 10000 estrazioni con `seed=42` danno $\hat K=0.2946$.

### Limiti e costi

- **Errore aleatorio**: cambiando il seme, 0.2946 cambia; dimensione campionaria e seme vanno indicati con la conclusione e il confronto va fatto con una tolleranza.
- **Eventi rari**: a parità di campione gli eventi rari sono pochi e l'errore relativo si amplifica; quando $K$ è vicino a 1 l'evento raro diventa l'intersezione non vuota, come mostra l'esempio di cento estrazioni in 18.2.
- **Dipendenza destra/sinistra e conflitto elevato**: nella direzione originale, con il campionamento indipendente ordinario la probabilità che cento estrazioni diano tutte l'insieme vuoto è circa 0.9048, e in quel caso la normalizzazione diretta solleva `ValueError` perché non c'è alcuna intersezione non vuota; passando al campionamento condizionato si ottiene ogni volta AB compatibile con A, con peso cumulato 0.1. Scambiando i lati e facendo poi il campionamento condizionato, la probabilità di estrarre prima B è 0.999 e a quel punto la probabilità che il lato destro sia compatibile con B è zero: la probabilità che tutte le cento estrazioni vengano saltate è ancora circa 0.9048, il peso cumulato è zero e anche qui si solleva `ValueError`; la massa compatibile non normalizzata esatta resta 0.001.
- **Costo della scansione**: il campionamento indipendente ordinario estrae solo i due lati secondo la distribuzione a ogni passo; il campionamento condizionato per importanza deve filtrare gli elementi focali di destra per ogni diverso elemento focale di sinistra, e con molti elementi focali occorre organizzare in anticipo gli insiemi compatibili o cambiare strategia.
- **Elementi focali numerabili**: diecimila elementi focali si possono numerare uno a uno; gli elementi focali a intervallo non hanno una numerazione finita (vedi la fine di 18.3 e l'unità 19).

!!! warning "Errore frequente"
    Se seme e dimensione campionaria non vengono indicati con la conclusione, letture come 0.2946 non si possono ricalcolare; quando $K$ è vicino a 1, cento estrazioni possono non trovare nemmeno un'intersezione compatibile.

## 18.1　Stimare il conflitto dalla frequenza delle intersezioni {#_1}

Cento milioni di coppie non si possono percorrere una per una: qui si sostituiscono con un numero finito di estrazioni indipendenti, assumendo che i due corpi di evidenza siano indipendenti tra loro e che ogni estrazione sia indipendente, estraendo ogni volta un elemento focale per lato secondo la massa, e si verifica il metodo con la tabella a quattro caselle dell'[unità 14](decomposition.md). Il vettore registra in ordine le masse di insieme vuoto, A, B, AB. C'è conflitto solo se a sinistra si estrae A e a destra B, con probabilità $0.6\times0.5=0.3$. Anche A intersecato con l'insieme completo dà A, con probabilità 0.3. Quando a sinistra si estrae l'insieme completo, l'intersezione è decisa dal lato destro, e B e AB ricevono $0.4\times0.5=0.2$ ciascuno.

```pycon
>>> from dstz import Element, Evidence, mass_vector
>>> from dstz.evpiece import conjunctive_rule, monte_carlo_conjunctive
>>> empty, a, b, both = [Element(set(s)) for s in ('', 'A', 'B', 'AB')]
>>> left = Evidence({a: 0.6, both: 0.4})
>>> right = Evidence({b: 0.5, both: 0.5})
>>> exact = conjunctive_rule(left, right)
>>> estimate = monte_carlo_conjunctive(left, right, 10000, seed=42)
>>> for source in (exact, estimate):
...     print(mass_vector(source, 'AB').round(4).tolist())
[0.3, 0.3, 0.2, 0.2]
[0.2946, 0.3011, 0.1995, 0.2048]

```

Ogni intersezione vuota vale 1, altrimenti 0. Su 10000 estrazioni indipendenti si hanno 2946 conflitti, con media campionaria $\hat K=0.2946$. La varianza di una singola variabile indicatrice è $K(1-K)$, quindi la deviazione standard della media campionaria è $\sqrt{K(1-K)/10000}\approx0.00458$. Questa stima è 0.0054 sotto il valore esatto, circa 1.18 deviazioni standard. Per dimezzare la deviazione standard servirebbe un campione quattro volte più grande. Il codice usa `seed=42`: fissare il seme permette di riprodurre questa stima. Per un insieme qualsiasi $S$, la stima di $m_{\cap}(S)$ è anch'essa una stima di frequenza non distorta, con varianza $m_{\cap}(S)(1-m_{\cap}(S))/N$, e con l'approssimazione normale si può riportare l'errore o risalire alla dimensione campionaria; le varianze dei due tipi di stima hanno entrambe la forma $p(1-p)/N$, con parametri di probabilità diversi.

## 18.2　Se cento estrazioni sono tutte in conflitto, si può concludere che il conflitto è totale? {#_2}

Nel campionamento indipendente ordinario la normalizzazione ha al denominatore il numero di campioni con intersezione non vuota; nel campionamento condizionato il denominatore diventa il peso cumulato, e se non se ne estrae nessuno la frequenza condizionata o la normalizzazione non si possono calcolare. Qui si calcola prima quanto è comune questo caso. Il lato sinistro sostiene solo A, il destro dà massa 0.999 a B e 0.001 all'insieme completo. L'intersezione è non vuota solo se il lato destro estrae l'insieme completo. Perciò, anche esistendo una coppia di elementi focali compatibili, la probabilità che 100 estrazioni indipendenti diano tutte intersezione vuota resta $0.999^{100}\approx0.9048$.

[![Con probabilità di conflitto 0.999 per estrazione, tutte le 100 estrazioni sono in conflitto con probabilità 0.9048.](../../assets/rare-events.png){ .lesson-figure }](../../assets/rare-events.png)

```pycon
>>> certain = Evidence({a: 1.0})
>>> rare = Evidence({b: 0.999, both: 0.001})
>>> round(0.999 ** 100, 4), conjunctive_rule(certain, rare)[a]
(0.9048, 0.001)
>>> sampled = monte_carlo_conjunctive(certain, rare, 100, seed=4)
>>> sampled[empty]
1.0

```

La normalizzazione richiede di condizionare all'intersezione non vuota. In questo campione il conteggio dei non vuoti è zero, quindi la frequenza condizionata non si può calcolare. Si può estrarre prima l'elemento focale sinistro $X$ secondo $m_1$, poi $Y$ tra gli elementi focali di destra che intersecano $X$. La massa totale dei candidati è $\operatorname{Pl}_2(X)$, quindi la probabilità di estrarre ciascun candidato diventa $m_2(Y)/\operatorname{Pl}_2(X)$.

Per ripristinare i pesi relativi originali delle coppie di elementi focali, a ogni passo si accumula $\operatorname{Pl}_2(X)$ sull'intersezione e alla fine si divide per il peso totale cumulato. Se $\operatorname{Pl}_2(X)=0$, si salta questa estrazione. In generale, dato $X$, si estrae $Y$ secondo $m_2(Y)/\operatorname{Pl}_2(X)$ e si usa $\operatorname{Pl}_2(X)\mathbf 1\{X\cap Y=C\}$ come contributo al $C$ non vuoto; prendendo l'attesa insieme su $X$ dell'estrazione e su $Y$ estratto condizionatamente si ottiene $m_\cap(C)$; l'attesa della somma dei pesi di tutti i contributi non vuoti di una singola estrazione, $\operatorname{Pl}_2(X)$, è $1-K$; l'attesa del peso cumulato su $N$ estrazioni è $N(1-K)$, e la normalizzazione usa il peso cumulato effettivo. La quantità non normalizzata $H(C)/N$ è non distorta; il rapporto normalizzato $\hat m(C)=H(C)/\sum_D H(D)$ è una stima di proporzione, distorta per campioni finiti ma convergente all'aumentare di $N$. `importance_sampling=True` richiede anche `normalize=True`, altrimenti l'interfaccia solleva `ValueError`. In questo esempio $X$ è sempre A e a destra c'è solo l'insieme completo. Le 100 estrazioni accumulano su A $100\times0.001=0.1$, cioè tutto il peso cumulato, e dopo la normalizzazione A vale 1.0.

```pycon
>>> conditional = monte_carlo_conjunctive(certain, rare, 100, seed=4,
...                                        normalize=True, importance_sampling=True)
>>> conditional[a]
1.0

```

**Perché moltiplicare per la massa compatibile?** Si supponga che il lato sinistro assegni 0.5 a ciascuno dei due singoletti A e B, e il lato destro 0.9 ad A e 0.1 a B. Dato il singoletto sinistro, a destra si può estrarre solo lo stesso singoletto. Se si contano solo le occorrenze, le frequenze di A e B tendono entrambe a 0.5. Moltiplicando per la massa compatibile, il contributo atteso di ciascuna per estrazione è $0.5\times0.9=0.45$ e $0.5\times0.1=0.05$. Dopo la normalizzazione si ottengono 0.9 e 0.1, coerenti con il calcolo esatto: la congiunzione non normalizzata esatta è A 0.45, B 0.05, $K=0.5$, e solo dopo la normalizzazione diventa 0.9 e 0.1.

**Tornando all'esempio ad alto conflitto, cosa succede scambiando i lati?** La probabilità di estrarre prima B è 0.999; a quel punto l'altro lato ha solo A e la probabilità di compatibilità è zero. La probabilità che tutte le 100 estrazioni vengano saltate resta circa 0.9048. Il peso cumulato è allora zero, la normalizzazione non è definita e la funzione solleva `ValueError`. La massa compatibile non normalizzata esatta di questo esempio resta 0.001. La congiunzione esatta è commutativa, ma l'efficienza del campionamento condizionato dipende da quale lato si estrae per primo. Nel [codice del campionamento condizionato](../../api/evpiece/sampling.md#dstz.evpiece.sampling.monte_carlo_conjunctive) si può vedere `_conditional_hits`, chiamato da `monte_carlo_conjunctive`, e individuare il punto in cui vengono saltati gli elementi focali sinistri incompatibili.

## 18.3　Quando si conosce solo la probabilità di selezione di ciascuna ipotesi {#_3}

L'insieme vuoto consuma campioni anche in un altro modo: quando le probabilità di selezione sono tutte piccole, l'estrazione indipendente dà per lo più l'insieme vuoto. Nella modalità di normalizzazione predefinita, per stimare la massa di un singoletto dalla probabilità di selezione occorre condizionare il campione all'insieme non vuoto; altrimenti l'estrazione indipendente cade per lo più nell'insieme vuoto (`normalize=False` permette comunque di conservare l'insieme vuoto e stimare la massa non normalizzata). La [costruzione bayesiana generalizzata](possibility.md) assume che A e B siano selezionati indipendentemente nello stesso insieme casuale con probabilità 0.6 e 0.3. La probabilità che almeno uno sia selezionato è $1-0.4\times0.7=0.72$. La probabilità che sia selezionato solo A è $0.6\times0.7=0.42$; condizionando all'insieme non vuoto, la massa del singoletto A è $0.42/0.72\approx0.5833$.

```pycon
>>> from dstz.evpiece import generalized_bayes, monte_carlo_bayes
>>> chances = {'A': 0.6, 'B': 0.3}
>>> truth = generalized_bayes(chances)[a]
>>> sampled_a = monte_carlo_bayes(chances, 10000, seed=42)[a]
>>> round(truth, 4), abs(sampled_a - truth) < 0.02
(0.5833, True)

```

`monte_carlo_bayes` genera direttamente insiemi non vuoti per impostazione predefinita. In questo esempio si seleziona prima A con probabilità $0.6/0.72$. Se A è selezionato, B viene selezionato ancora con probabilità 0.3. Se A non è selezionato, B deve esserlo. Questo è il caso di due ipotesi; con più ipotesi si calcola la probabilità di estrazione condizionata di ciascuna voce con la ricorrenza all'indietro $q_i=p_i+(1-p_i)q_{i+1}$, usando $p_i/q_i$ prima del primo successo. Quando entrambe le probabilità di selezione scendono a 0.01, l'estrazione indipendente dà l'insieme vuoto con probabilità $0.99^2=0.9801$, mentre l'estrazione condizionata diretta dà ancora ogni volta un insieme non vuoto. [Teorema bayesiano generalizzato di Philippe Smets](https://doi.org/10.1016/0888-613X%2893%2990005-X) · [Uso del campionamento](../functions/evpiece/sampling.md)

Il prezzo è l'errore aleatorio: occorre quadruplicare il campione per dimezzare la deviazione standard, e seme e dimensione campionaria vanno scritti nella conclusione. Resta aperto il problema del numero di elementi focali: diecimila elementi focali si possono numerare uno a uno e estrarre secondo la massa, ma gli elementi focali a intervallo non hanno una numerazione finita, e la distribuzione di campionamento stessa va definita prima. L'unità successiva tratta l'evidenza continua e la sovrapposizione di intervalli.

## 18.4　Risorse correlate {#resources}

[BFTA 2025, lezione 10 · Calcolo approssimato delle funzioni di credenza](https://www.bfasociety.org/BFTA2025/index.html#programme) offre dispense pubbliche. Fissa un budget di campionamento e registra quanti campioni validi restano quando il conflitto cresce.

## 18.5　Riferimenti bibliografici (References) {#references}

1. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
2. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.

[Unità successiva　Evidenza continua e sovrapposizione di intervalli](continuous.md) · [Percorso di apprendimento](index.md)
