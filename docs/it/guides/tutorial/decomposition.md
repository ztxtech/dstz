# 14 Decomposizione canonica, conflitto interno e ritiro dell'evidenza

!!! abstract "Punti chiave del capitolo"
    - **Problema**: una tabella combinata si può scomporre in un unico insieme di fattori semplici, e in quale termine finisce la massa di conflitto tolta dalla normalizzazione.
    - **Guida**: dopo aver moltiplicato le funzioni di comunalità di due fattori semplici, come si ricavano dalla tabella combinata i rispettivi pesi? Sapendo solo che almeno una fonte è affidabile, come si scambia la direzione disgiuntiva tramite il complemento? Dopo che il logaritmo trasforma il prodotto in somma, come si separa termine per termine ciascun peso?
    - **Metodo**: si prende il logaritmo della funzione di comunalità e con l'inversione di Möbius sui sovrainsiemi si risolve termine per termine per i pesi $w(S)$; nella direzione disgiuntiva si sostituisce il sottoinsieme con il suo complemento.
    - **Confine**: la congiunzione richiede $m(\Omega)>0$, la disgiunzione richiede che la massa dell'insieme vuoto della tabella originale sia positiva; i pesi possono superare 1; il ritiro richiede inoltre di conservare la tabella congiuntiva non normalizzata e la funzione di comunalità.

**Struttura del capitolo**

```mermaid
mindmap
  root((Decomposizione canonica e ritiro dell'evidenza))
    14.1 Funzioni di supporto semplici
      Sottoinsiemi con pesi
      Il fattore dà w all'insieme completo
    14.2-14.3 Dualità e inversione
      Il sottoinsieme diventa complemento
      Logaritmo per separare i termini
    14.4 Tracce della normalizzazione
      Peso dell'insieme vuoto 1/0.7
    14.5-14.6 Pesi e ritiro
      Peso su sottoinsieme non vuoto 4/3
      Dividere per la funzione di comunalità e reinvertire
    Confini
      La massa di Ω deve essere maggiore di 0
      Conservare la tabella non normalizzata
```

### Ripasso precedente

L'unità 1 somma le masse degli elementi focali interamente contenuti in un evento e ottiene il limite inferiore Bel; somma le masse degli elementi focali che intersecano l'evento e ottiene il limite superiore Pl. L'unità 2 sostituisce la massa con la funzione di comunalità $Q(S)=\sum_{T\supseteq S}m(T)$, che somma le masse degli elementi focali che contengono $S$, rende la congiunzione non normalizzata termine per termine in $Q$ e fornisce i passi per invertire i limiti in masse. L'unità 4 moltiplica a coppie i due rapporti e aggrega per intersezione: il radar dà 0.6 alla pioggia e 0.4 all'insieme completo, la stazione a terra dà 0.3 al sereno e 0.7 all'insieme completo; dopo l'accoppiamento l'insieme vuoto vale 0.18, la pioggia 0.42, il sereno 0.12 e l'insieme completo 0.28; in condizioni di compatibilità i termini non vuoti si dividono per $1-K=0.82$ e la massa della pioggia diventa $0.5122$. L'unità 5 confronta dove finisce la massa dell'insieme vuoto e nella sezione 5.6 scompone le fonti ripetute in fattori di supporto semplici, prendendo il peso minore per lo stesso fattore.

Queste unità o sommano/invertono una singola evidenza o calcolano in avanti la tabella combinata. Nella tabella combinata i prodotti di coppie diverse di elementi focali sono già sommati nella stessa cella e la normalizzazione ha tolto dalla tabella la massa dell'insieme vuoto; partendo dalla tabella non si distinguono i contributi dei singoli rapporti né si capisce da quanti rapporti sia nata. Per risolvere termine per termine ciascun fattore e ritirarne uno occorre una coordinata in cui la congiunzione procede termine per termine e l'operazione inversa è definita.

### Limiti precedenti

- **Coordinate di massa**: la congiunzione procede per coppie, i contributi di fattori diversi alla stessa cella si sommano e dalla somma non si distingue il singolo termine.
- **Non si vede il numero di rapporti**: un rapporto che dà 0.6 ad A e 0.4 all'insieme completo produce la stessa tabella di due rapporti concordi che lasciano ciascuno $\sqrt{0.4}$ all'insieme completo; dalla tabella non si capisce quali rapporti siano stati combinati e quindi non si può decidere quale ritirare.
- **Il conflitto non lascia traccia**: l'unità 4 divide la parte non corrispondente per una costante di normalizzazione e registra come $K$ la massa dell'insieme vuoto; l'unità 5 confronta le quattro destinazioni possibili della massa dell'insieme vuoto; radar e stazione a terra danno insieme vuoto 0.18, pioggia 0.42, sereno 0.12 e insieme completo 0.28; diviso per 0.82, la pioggia vale 0.5122. Nella tabella normalizzata non c'è massa dell'insieme vuoto e il conflitto resta solo nel riscalamento delle altre tre celle.
- **Si è calcolato solo in avanti**: la moltiplicazione delle funzioni di comunalità dell'unità 2 e l'aggregazione per intersezione dell'unità 4 calcolano entrambe in avanti la tabella combinata a partire da rapporti noti; risalire dalla tabella combinata ai fattori di ciascun rapporto non era ancora definito. Ritirare un rapporto scaduto richiede prima di dividere via il suo fattore e poi invertire (14.6); prima questo passo non c'era.

### Intuizioni di questa unità

- **Funzione di comunalità**: $Q(S)=\sum_{T\supseteq S}m(T)$ è la probabilità che l'elemento focale casuale contenga $S$; un'intersezione contiene $S$ se e solo se entrambi gli elementi focali contengono $S$, quindi la congiunzione indipendente moltiplica termine per termine le funzioni di comunalità.
- **Perché il logaritmo**: un fattore semplice che supporta $T$ contribuisce a $Q(S)$ con 1 se $S\subseteq T$, altrimenti con $w(T)$; il logaritmo trasforma il prodotto in somma e l'inversione di Möbius sui sovrainsiemi separa i termini, ciascuno corrispondente a un solo sottoinsieme (14.3).
- **Disgiunzione**: il passaggio al complemento scambia congiunzione e disgiunzione e richiede che la massa dell'insieme vuoto della tabella disgiuntiva originale sia positiva; dopo il complemento essa diventa la massa dell'insieme completo della tabella congiuntiva (14.2).
- **Tracce della normalizzazione**: dividere per 0.7 gli $S$ non vuoti amplia $Q(S)$ dello stesso fattore e lascia invariato $Q(\Omega)/Q(S)$; solo $Q(\varnothing)$, che vale sempre 1, non cambia. La scomposizione acquisisce così un peso generalizzato in più, che la sezione 14.4 verifica con $K=0.3$.

!!! important "Formula chiave"
    $$\log w(S)=-\sum_{T\supseteq S}(-1)^{|T|-|S|}\log Q(T),\qquad S\subsetneq\Omega$$

### Confini e costi

- **Il logaritmo deve essere definito**: la congiunzione richiede $m(\Omega)>0$, la disgiunzione richiede che la massa dell'insieme vuoto della tabella originale sia positiva; assegnando massa solo ai due punti singoli A e B si ha $Q(\Omega)=0$ e l'algoritmo a pesi finiti di 14.3 si ferma qui.
- **Pesi maggiori di 1**: la quota $1-w$ di quel sottoinsieme diventa negativa e il fattore non corrisponde più a un rapporto; il peso dell'insieme vuoto in 14.4 è $w(\varnothing)=1/0.7\approx1.4286$, e in 14.5 dopo l'aggiunta della stazione C si ha $w(A)=4/3$; un fattore generalizzato si occupa solo del riscalamento.
- **Il ritiro va archiviato**: occorre conservare la tabella congiuntiva non normalizzata e la funzione di comunalità del rapporto ritirato; ogni $Q_2(S)$ del rapporto ritirato deve essere positivo, altrimenti la divisione termine per termine dà $0/0$ (14.6). In 14.6 due rapporti concordi che lasciano ciascuno $\sqrt{0.4}$ danno la stessa tabella di un solo rapporto; per individuare il record scaduto bisogna comunque risalire al codice della fonte.
- **Valori puntuali**: l'intero insieme di pesi è un valore puntuale calcolato da una tabella e non dice quanto sia accurato se i rapporti vengono da campioni; come dare limiti quando i parametri si determinano da campioni è compito dell'unità 15.

!!! warning "Facili trabocchetti"
    Troncare $w(\varnothing)=1.4286$ o scriverlo a parte come rapporto ordinario porta a errori: all'insieme vuoto toccherebbe una massa negativa; questo peso serve al riscalamento in fase di ricostruzione e troncarlo riporta indietro il conflitto originale (14.4).
## 14.1　Due supporti semplici combinati {#_1}

Ciò che il ritiro deve togliere è il singolo rapporto, quindi vediamo prima che tabella si ottiene combinando due rapporti di questo tipo. Il pacco si trova in una delle due stazioni A e B e l'insieme completo è $\Omega$. Il primo smistatore dà supporto 0.6 ad A e lascia il resto all'insieme completo. Il secondo dà supporto 0.5 a B e lascia anche lui il resto all'insieme completo. Un rapporto che assegna massa solo a un sottoinsieme proprio non vuoto e all'insieme completo si chiama **funzione di supporto semplice**. Indicando con $w$ la massa lasciata all'insieme completo, i due fattori hanno $w$ pari a 0.4 e 0.5.

[![I due supporti assegnano 0.30 al conflitto, 0.30 ad A, 0.20 a B e 0.20 all'insieme completo.](../../assets/factors.png){ .lesson-figure }](../../assets/factors.png)

```pycon
>>> import numpy as np
>>> from dstz import Element, Evidence, ds_rule, mass_vector
>>> from dstz.evpiece import conjunctive_rule, canonical_weights, from_canonical_weights
>>> empty, a, b, whole = [Element(set(s)) for s in ('', 'A', 'B', 'AB')]
>>> first = Evidence({a: 0.6, whole: 0.4})
>>> second = Evidence({b: 0.5, whole: 0.5})
>>> raw = conjunctive_rule(first, second)
>>> m = mass_vector(raw, 'AB')
>>> m.round(4).tolist()
[0.3, 0.3, 0.2, 0.2]

```

Le quattro celle sono nell'ordine insieme vuoto, A, B e insieme completo. Supponendo che i due rapporti siano indipendenti, si prendono le intersezioni a coppie e si moltiplicano le masse corrispondenti. A nasce dal primo rapporto che supporta A mentre il secondo conserva l'insieme completo, con massa $0.6\times0.5=0.3$. Quando i due rapporti supportano rispettivamente A e B, l'intersezione è vuota e anche la massa di conflitto è $0.6\times0.5=0.3$.

## 14.2　Direzioni di scomposizione per congiunzione e disgiunzione {#dual}

La scomposizione congiuntiva presuppone che valgano entrambi i rapporti; sapendo solo che almeno uno di essi è affidabile, la combinazione passa alla regola disgiuntiva e i fattori vanno ricalcolati nella direzione disgiuntiva. La regola disgiuntiva prende l'unione di ogni coppia di elementi focali e le due direzioni si scambiano tramite il complemento. Per verificare la dualità tra disgiunzione e congiunzione, si prendono prima i complementi degli elementi focali dei due supporti semplici dell'esempio precedente e l'insieme completo diventa l'insieme vuoto. I nuovi fattori danno massa solo a un sottoinsieme proprio e all'insieme vuoto. Per le leggi di De Morgan, fare prima la congiunzione e poi il complemento equivale a prendere i complementi e poi fare la disgiunzione. Conservare il termine dell'insieme vuoto è ciò che rende verificabile questa uguaglianza.

```pycon
>>> from dstz.evpiece import disjunctive_rule
>>> dual_first = Evidence({b: 0.6, empty: 0.4})
>>> dual_second = Evidence({a: 0.5, empty: 0.5})
>>> union = disjunctive_rule(dual_first, dual_second)
>>> mass_vector(union, 'AB').round(4).tolist()
[0.2, 0.2, 0.3, 0.3]
>>> np.testing.assert_allclose(mass_vector(union, 'AB'), m[::-1], atol=1e-12)

```

Nella cornice binaria il complemento scambia gli indici 0 e 3, 1 e 2. Per trovare i fattori di questa tabella disgiuntiva si possono sostituire termine per termine gli elementi focali con i loro complementi, eseguire la scomposizione congiuntiva della sezione successiva e poi prendere i complementi degli insiemi dei fattori. Qui si richiede che la massa dell'insieme vuoto della tabella disgiuntiva originale sia positiva; essa diventa esattamente la massa dell'insieme completo della tabella congiuntiva. [La regola disgiuntiva di Smets](https://doi.org/10.1016/0888-613X%2893%2990005-X)

## 14.3　Ricavare i fattori canonici dal risultato congiuntivo {#_2}

La sezione precedente ha solo mostrato che le due direzioni si possono scambiare, ma non ha ancora dato un algoritmo per ricavare i pesi da una tabella. Passiamo alle coordinate della [funzione di comunalità](transforms.md). L'insieme completo è $\Omega$. Qui si usa la somma sui sovrainsiemi che include la massa dell'insieme vuoto, con $Q(\varnothing)=1$. La funzione di comunalità $Q(S)=\sum_{T\supseteq S}m(T)$ è la probabilità che l'elemento focale casuale contenga $S$. Un'intersezione contiene $S$ se e solo se entrambi gli elementi focali contengono $S$, quindi la congiunzione indipendente moltiplica termine per termine le funzioni di comunalità. Nell'esempio $Q(A)=m(A)+m(AB)=0.5$, e analogamente $Q(B)=0.4$.

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform(m).round(4).tolist()
[1.0, 0.5, 0.4, 0.2]
>>> weights = canonical_weights(raw, 'AB')
>>> [round(weights.get(key, 1.0), 4) for key in (empty, a, b)]
[1.0, 0.4, 0.5]
>>> restored = from_canonical_weights(weights, 'AB')
>>> np.testing.assert_allclose(mass_vector(restored, 'AB'), m, atol=1e-12)

```

Perché il fattore di A usa $Q(A)$ come denominatore? Sulle due coordinate insieme completo e A, il fattore che supporta B contribuisce 0.5 in entrambe, quindi dividendo lo si elimina. Il fattore che supporta A contribuisce rispettivamente 0.4 e 1 nei due punti, quindi $w(A)=Q(\Omega)/Q(A)=0.2/0.5$. Analogamente $w(B)=0.2/0.4$. Un fattore di peso 1 lascia tutta la massa all'insieme completo, quindi la tabella restituita può ometterlo.

In generale, un fattore semplice che supporta $T$ contribuisce a $Q(S)$ con 1 quando $S\subseteq T$, altrimenti con $w(T)$. Quindi $Q(S)$ è il prodotto dei pesi di tutti i fattori il cui insieme di supporto $T$ non contiene $S$ (cioè $S\not\subseteq T$). Prendendo il logaritmo il prodotto diventa somma e l'inversione di Möbius sui sovrainsiemi separa i termini. Per ogni sottoinsieme proprio $S$ (compreso l'insieme vuoto; ponendo $S=\varnothing$ si ottiene $w(\varnothing)$) si ha

$$
\log w(S)=-\sum_{T\supseteq S}(-1)^{|T|-|S|}\log Q(T).
$$

Fissata la cornice, $m(\Omega)>0$ garantisce che ogni logaritmo sia definito. La base del logaritmo è arbitraria: cambiarla cambia solo le quantità intermedie, non $w$; il codice e il testo seguente usano il logaritmo naturale $\ln$. I pesi sono determinati univocamente da $Q(S)$ (trascurando i fattori neutri di peso 1); i fattori canonici sono unici, ma il numero dei rapporti originali non si può ancora determinare dalla tabella (14.6). Se si assegna massa solo ai due punti singoli A e B, $Q(\Omega)=0$ e questo algoritmo a pesi finiti raggiunge il suo limite. Confronta `log` e `inverse=True` nel [codice di `canonical_weights`](../../api/evpiece/decomposition.md#dstz.evpiece.decomposition.canonical_weights). [Denœux, combinazione di evidenze non indipendenti](https://doi.org/10.1016/j.artint.2007.05.008)

## 14.4　Dopo la normalizzazione, dove va il conflitto interno {#internal}

L'inversione di 14.3 usa la tabella congiuntiva di 14.1, che porta ancora l'insieme vuoto a 0.3, mentre il sistema salva la versione normalizzata: la voce dell'insieme vuoto viene tolta e le altre tre celle si dividono per 0.7. Dopo questa divisione, i pesi ricavati cambiano?

```pycon
>>> import math
>>> normalized = ds_rule(first, second)
>>> mass_vector(normalized, 'AB').round(4).tolist()
[0.0, 0.4286, 0.2857, 0.2857]
>>> factors = canonical_weights(normalized, 'AB')
>>> [round(factors[key], 4) for key in (empty, a, b)]
[1.4286, 0.4, 0.5]
>>> round(math.log(factors[empty]), 6), round(-math.log1p(-raw[empty]), 6)
(0.356675, 0.356675)

```

Per $S$ non vuoto, $Q(S)$ si amplia uniformemente di un fattore $1/0.7$, quindi $Q(\Omega)/Q(A)$ e $Q(\Omega)/Q(B)$ restano invariati. $Q(\varnothing)$ resta 1, così la scomposizione acquisisce un fattore generalizzato in più $w(\varnothing)=1/0.7$. Scriverlo a parte come rapporto ordinario darebbe all'insieme vuoto una massa negativa. Questo peso maggiore di 1 porta il riscalamento durante la ricostruzione e troncarlo riporta indietro il conflitto originale.

Per la funzione di supporto separabile costruita qui combinando (con normalizzazione della regola di Dempster) due supporti semplici ordinari, cioè una funzione di supporto sintetizzata da più fattori di supporto semplici, il peso logaritmico del fattore dell'insieme vuoto è $\ln w(\varnothing)=-\ln(1-K)$ (spesso chiamato peso di conflitto in letteratura), dove $K=0.3$ deriva dai due fattori che l'hanno costruito. Se si trattano due copie del risultato normalizzato come rapporti indipendenti, solo i due accoppiamenti incrociati di A con B producono conflitto, e la massa dell'insieme vuoto è $2\times(3/7)\times(2/7)=12/49\approx0.244898$. Leggendo [il capitolo 15 di Zhang nell'antologia](https://doi.org/10.1007/978-3-540-44792-4_15), osserva quali condizioni servono per estendere questa definizione alle funzioni di supporto generali.

```pycon
>>> from dstz.evpiece import conflict_mass
>>> round(conflict_mass(normalized, normalized), 6)
0.244898
>>> rebuilt = from_canonical_weights(factors, 'AB')
>>> np.testing.assert_allclose(mass_vector(rebuilt, 'AB'), mass_vector(normalized, 'AB'), atol=1e-12)

```

## 14.5　Senza massa dell'insieme vuoto, i pesi possono superare 1? {#1}

Il peso maggiore di 1 della sezione precedente cade sull'insieme vuoto, quindi si può ancora leggere come destinazione del conflitto. Quando la tabella non ha massa dell'insieme vuoto, i pesi possono ancora superare 1? Si aggiunge la stazione C e si divide la massa in tre parti uguali tra AB, AC e ABC. Tutti gli elementi focali contengono A e si intersecano tra loro. Prova a spiegarlo usando solo fattori ordinari che supportano AB e AC. Appena i due fattori supportano rispettivamente AB e AC, una parte della massa finisce sul punto singolo A, ma nella tabella originale l'elemento focale singolo $\{A\}$ ha massa $m(\{A\})=0$ (anche se tutti e tre gli elementi focali contengono A, $\operatorname{Pl}(\{A\})=1$, mentre $\operatorname{Bel}(\{A\})=0$).

```pycon
>>> crossing = Evidence({Element(set(s)): 1 / 3 for s in ('AB', 'AC', 'ABC')})
>>> parts = canonical_weights(crossing, 'ABC')
>>> [round(parts[Element(set(s))], 4) for s in ('AB', 'AC', 'A')]
[0.5, 0.5, 1.3333]
>>> original = from_canonical_weights(parts, 'ABC')
>>> np.testing.assert_allclose(mass_vector(original, 'ABC'), mass_vector(crossing, 'ABC'), atol=1e-12)

```

Sostituendo nella formula di inversione si ottiene $w(A)=Q(AB)Q(AC)/(Q(A)Q(ABC))=4/3$. Prendendo i due fattori ordinari di 14.5, di peso $1/2$ ciascuno, che supportano rispettivamente AB e AC, la loro congiunzione lascia $1/4$ su A; se si moltiplica nella funzione di comunalità il fattore generalizzato che supporta A con peso $w(A)=4/3$, tutti i $Q(S)$ con $S\not\subseteq A$ vengono moltiplicati per $4/3$ (compresi $Q(B)$, $Q(C)$, $Q(BC)$ e anche $Q(AB)$, $Q(AC)$, $Q(ABC)$ usati effettivamente nell'inversione). Dopo l'inversione, le masse di $AB$, $AC$ e $ABC$ passano ciascuna da $1/4$ a $1/3$, $A$ scende da $1/4$ a 0, mentre $B$, $C$, $BC$ e l'insieme vuoto restano a 0. In questo esempio il peso maggiore di 1 compare direttamente su un sottoinsieme non vuoto.

## 14.6　Ritirare un rapporto noto e poi provare una copia {#_3}

Ritirare un rapporto scaduto equivale a dividere via il suo fattore dal risultato combinato, il che richiede di avere ancora a disposizione la tabella congiuntiva non normalizzata. Conservando la congiunzione originale, si può dividere termine per termine per la funzione di comunalità del rapporto noto e poi invertire. La massa dell'insieme completo del secondo smistatore è 0.5, quindi tutti i divisori sono positivi. Per esempio, dopo aver ritirato il secondo rapporto, $Q_1(A)=0.5/0.5=1$ e $Q_1(AB)=0.2/0.5=0.4$, dunque $m_1(A)=1-0.4=0.6$. Se si modifica il secondo rapporto assegnando tutta la massa a B, allora $Q_2(A)=Q_2(AB)=0$: l'A del primo rapporto e il B del secondo hanno intersezione vuota, mentre l'AB del primo e il B del secondo hanno intersezione B; se il primo rapporto contenesse anche massa a supporto di B, quella massa finirebbe anch'essa nella cella B, quindi dalla sola tabella congiuntiva non si distinguono le quote originali di B e AB. In questo esempio estremo $0/0$ compare in entrambi i punti e il risultato restituito dopo che il codice pone quei termini a 0 non è il primo rapporto. Il codice qui sotto usa ancora la tabella originale `raw` di 14.1 e il secondo rapporto `second` (massa dell'insieme completo 0.5), quindi si può ritirare normalmente il secondo rapporto e recuperare il primo.

```pycon
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> from dstz.evpiece import cautious_rule
>>> remaining = de_conjunctive_rule(raw, second)
>>> mass_vector(remaining, 'AB').round(4).tolist()
[0.0, 0.6, 0.0, 0.4]
>>> repeated = cautious_rule(raw, first)
>>> np.testing.assert_allclose(mass_vector(repeated, 'AB'), m, atol=1e-12)
>>> round(conjunctive_rule(raw, first)[empty], 4)
0.42

```

La congiunzione cauta prende il peso minore per lo stesso fattore, quindi uno 0.4 già presente che ne incontra un altro 0.4 resta 0.4. Se si conta di nuovo il primo rapporto con la congiunzione indipendente, $0.2\times0.6=0.12$ della massa che supportava B passa all'insieme vuoto e la massa di conflitto cresce a $0.3+0.12=0.42$. **La scomposizione può dire quale record è il duplicato?** Due rapporti concordi che lasciano ciascuno $\sqrt{0.4}$ all'insieme completo lasciano 0.4 anche dopo la congiunzione. Per individuare quale record sia scaduto bisogna comunque risalire al codice della fonte.

Restano due lacune: non si riconosce quali rapporti siano stati combinati e si deve risalire al codice della fonte; i pesi sono valori puntuali calcolati da una tabella e non dicono quanto siano accurati se i rapporti vengono da campioni. Come dare limiti quando i parametri si determinano da campioni è compito del capitolo successivo.

## 14.7　Risorse correlate {#resources}

[BFTA 2025 Lezione 3 · Combinare funzioni di credenza](https://www.bfasociety.org/BFTA2025/index.html#programme) offre appunti pubblici. Confronta congiunzione cauta e congiunzione indipendente usando due copie dello stesso rapporto.

## 14.8　Riferimenti bibliografici (References) {#references}

1. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
2. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
3. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
4. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.

[Implementazione matriciale del ritiro](../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule) · [Unità successiva: inferire i parametri dai campioni](inference.md) · [Percorso di studio](index.md)
