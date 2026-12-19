# 2　Massa, funzione di comunanza e inversione

!!! abstract "Punti chiave del capitolo"
    - **Domanda**: dati i limiti o le somme sui sovrainsiemi accumulati dalle masse, come si recupera la massa assegnata a ogni insieme in modo indipendente e come si riduce la congiunzione di due corpi di evidenza a un'operazione termine per termine.
    - **Guida**: la somma sui sottoinsiemi non si scompone termine per termine rispetto all'intersezione: quale gruppo di quantità trasforma la congiunzione in un prodotto termine per termine? E come si converte questa nuova coordinata nelle masse originali e viceversa?
    - **Metodo**: l'inversione di Möbius torna dai limiti alle masse, la funzione di comunanza torna dalle masse alle somme sui sovrainsiemi; la congiunzione si moltiplica termine per termine su $Q$ e poi si inverte.
    - **Limiti**: lo sviluppo standard assume $m(\varnothing)=0$, e la massa sull'insieme vuoto si tratta come nella sezione 2.5; la conversione richiede comunque di percorrere $2^n$ termini.

**Struttura del capitolo**

```mermaid
mindmap
  root((Massa, funzione di comunanza e inversione))
    2.1 Da sottoinsiemi a sovrainsiemi
      La comunanza si moltiplica termine per termine
      La congiunzione diventa moltiplicazione
    2.2 Differenza tra Pl e Q
      Intersezione e inclusione
      Differenza massima 1
    2.3 Matrici di combinazione
      Confronto colonna per colonna delle due matrici
    2.4 Verifica dell'inversione
      Criterio della massa negativa
      La monotonia non basta
    2.5 Convenzioni con l'insieme vuoto
      Massa totale e massa non vuota
    Limiti e costi
      Convenzione dell'insieme vuoto
      Dimensione della scansione
```

### Ripasso dei contenuti precedenti

L'unità 1 fa puntare ogni record a un insieme di condizioni meteorologiche compatibili e somma le probabilità dei record che mappano allo stesso insieme per ottenere le masse: 0.42 a $\{雨\}$, 0.18 a $\{晴\}$ e 0.40 a $\{雨,晴\}$. Nel caso di una query su un evento, sommare le masse degli elementi focali contenuti interamente nell'evento dà la credenza, e sommare le masse degli elementi focali che intersecano l'evento dà la plausibilità; così il limite inferiore e quello superiore della pioggia si leggono come $\operatorname{Bel}(雨)=0.42$ e $\operatorname{Pl}(雨)=0.82$.

Entrambi i limiti si accumulano termine per termine dall'intera tabella di massa, quindi leggere ciascun limite richiede di scorrere gli elementi focali. Dai limiti accumulati non si vede quanto un insieme abbia ricevuto per sé; per tornare dai limiti alle masse serve un'altra inversione, e combinare due corpi di evidenza richiede ancora di intersecare a coppie, con il numero di coppie che cresce come il quadrato del numero di elementi focali. Questo capitolo si chiede se da questi limiti si possa invertire la massa assegnata indipendentemente a ciascun insieme e se, cambiando gruppo di quantità, la congiunzione di due corpi di evidenza possa diventare un'operazione termine per termine.

### Limiti dei contenuti precedenti

Prendiamo la cornice binaria $\Omega=\{a,b\}$: le masse dei quattro insiemi, i due limiti e la funzione di comunanza formano una tabella:

| Evento | Massa $m$ | Credenza Bel | Plausibilità Pl | Comunanza $Q$ |
| --- | ---: | ---: | ---: | ---: |
| Insieme vuoto | 0 | 0 | 0 | 1 |
| {a} | 0.4 | 0.4 | 0.9 | 0.9 |
| {b} | 0.1 | 0.1 | 0.6 | 0.6 |
| {a,b} | 0.5 | 1 | 1 | 0.5 |

- **La massa dei non singoletti va invertita**: nella tabella la colonna Bel ha solo 0, 0.4, 0.1 e 1; in questo esempio le masse dei singoletti si leggono direttamente da Bel, ma quanto riceve $\{a,b\}$ per sé richiede di sottrarre i due singoletti da $\operatorname{Bel}(\{a,b\})=1$, ottenendo 0.5.
- **Dimensione dell'accumulo termine per termine**: con tre atomi e 7 sottoinsiemi non vuoti servono $3^3-2^3=19$ gruppi di addizioni e sottrazioni.
- **Crescita con il numero di atomi**: quattro atomi 65 gruppi, otto atomi 6305 gruppi, venti atomi circa $3.5\times10^{9}$ gruppi.
- **La monotonia non garantisce masse non negative**: nella sezione 2.4, con limiti inferiori dei tre singoletti pari a 0, dei binari pari a 0.6 e dell'insieme completo pari a 1, la massa dell'insieme completo invertita è $1-3\times0.6=-0.8$.
- **L'accoppiamento rimane**: combinare due corpi di evidenza richiede ancora intersezioni a coppie; con $p$ e $q$ elementi focali il numero di coppie è $pq$, che a parità di dimensione è quadratico (unità 4).

### Intuizioni di questa unità

- **Inversione di Möbius**: da $\operatorname{Bel}(A)$ si sottraggono le masse di tutti i sottoinsiemi propri non vuoti; il resto è $m(A)$, calcolato in ordine crescente di dimensione dell'insieme.
- **La ricorrenza si chiude**: ogni sottoinsieme proprio di $A$ è più piccolo di $A$, ogni passo usa solo termini già calcolati e il risultato dell'inversione è unico.
- **Funzione di comunanza**: $Q(A)=\sum_{B\supseteq A}m(B)$ sostituisce la somma con quella sui sovrainsiemi, così la congiunzione diventa un prodotto termine per termine seguito da un'inversione.
- **Perché i sovrainsiemi**: l'intersezione contiene $A$ se e solo se entrambi i lati contengono $A$; la somma sui sottoinsiemi non porta alla stessa conclusione.

!!! important "Formula chiave"
    $$m(A)=\sum_{B\subseteq A}(-1)^{|A|-|B|}\operatorname{Bel}(B).$$

### Limiti e costi

- **Premesse dell'inversione**: lo sviluppo standard assume zero la voce dell'insieme vuoto; per recuperare $m(\varnothing)$ si fornisce la massa totale come nella sezione 2.5, e quando la massa di conflitto resta nell'insieme vuoto si tratta $Q(\varnothing)$ secondo due convenzioni distinte.
- **Costo della scansione dei sottoinsiemi**: la conversione tra le tre rappresentazioni percorre comunque $2^n$ termini e con $n$ atomi richiede $O(n2^n)$ operazioni; nella sezione 2.5 la trasformata veloce non riduce il numero di termini.
- **L'input è dato**: l'inversione assume che la tabella di massa non cambi con messaggi successivi; su una cornice finita limiti e masse si convertono a vicenda mediante inversione, ma per ottenere una funzione di massa legittima servono anche estremi corretti e coefficienti di Möbius non negativi (sezione 2.4).
- **Il criterio va applicato prima**: l'esempio con valore negativo della sezione 2.4 mostra che la monotonia non basta; occorre prima verificare che i coefficienti di Möbius siano non negativi.

!!! warning "Errore frequente"
    Nella sezione 2.4 i limiti inferiori sono monotoni ma l'inversione dà $-0.8$; sostituire $m(\varnothing)=0$ in una tabella di massa con conflitto calcola male $Q(\varnothing)$.

## 2.1　Sostituire i sottoinsiemi con i sovrainsiemi {#_1}

L'inversione dà le masse, ma la combinazione richiede ancora intersezioni a coppie, e la somma sui sottoinsiemi non si scompone termine per termine rispetto all'intersezione: l'intersezione cade dentro $A$ senza che nessuno dei due lati debba cadere da solo dentro $A$. La funzione di comunanza (commonality) chiede «quanta massa è stata data a insiemi candidati che contengono interamente $A$». Con $B$ si indica l'elemento focale che partecipa alla somma.

$$
Q(A)=\sum_{B\supseteq A}m(B).
$$

Su un singoletto «interseca» e «contiene» coincidono. Su due atomi, Pl richiede che ne compaia almeno uno, mentre $Q$ richiede che compaiano tutti. Per la congiunzione non normalizzata di fonti indipendenti, l'intersezione di due insiemi candidati contiene $A$ esattamente quando entrambi i lati contengono $A$. Le due funzioni di comunanza si possono quindi moltiplicare termine per termine e poi invertire una volta.

[![Bel somma sui sottoinsiemi di {a}. Q somma sui sovrainsiemi di {a}. Le due somme valgono 0.4 e 0.9.](../../assets/subset-sums.png){ .lesson-figure }](../../assets/subset-sums.png)

```pycon
>>> from dstz.math.matrix.transforms import belief_transform, powerset_transform
>>> mass = [0.0, 0.4, 0.1, 0.5]
>>> belief = belief_transform(mass)
>>> belief.tolist()
[0.0, 0.4, 0.1, 1.0]
>>> belief_transform(belief, inverse=True).round(4).tolist()
[0.0, 0.4, 0.1, 0.5]
>>> common = powerset_transform(mass)
>>> common.round(4).tolist()
[1.0, 0.9, 0.6, 0.5]
>>> powerset_transform(common * common, inverse=True).round(4).tolist()
[0.08, 0.56, 0.11, 0.25]

```

Gli indici del vettore seguono l'ordine binario. Il bit meno significativo rappresenta a, il secondo rappresenta b, quindi l'indice 3 indica l'insieme completo. L'ultima riga calcola esattamente la congiunzione non normalizzata di due corpi di evidenza identici e indipendenti. Per il singoletto a, la massa la cui intersezione contiene a vale $0.9^2=0.81$; sottraendo $0.5^2=0.25$ dell'intersezione uguale all'insieme completo si ottiene $0.56$. I due accoppiamenti di singoletti mutuamente esclusivi contribuiscono ciascuno $0.4\times0.1$, quindi la massa dell'insieme vuoto è 0.08. Se i due messaggi hanno la stessa fonte, vedi [evidenza ripetuta](conflict.md).

## 2.2　Riscaldamento　Quanto possono differire Pl e funzione di comunanza di un evento {#pl}

Bel, Pl e $Q$ si accumulano tutti dalle masse, con condizioni di somma che differiscono di poco: Bel richiede che l'elemento focale cada interamente dentro $A$, Pl richiede che intersechi $A$, e la differenza tra questi due limiti viene dagli elementi focali che contengono atomi fuori da $A$; $Q$ richiede che l'elemento focale contenga $A$, e la sua differenza da Pl viene dagli elementi focali che coprono solo una parte di $A$. Per un evento non vuoto $A$, quanto può valere al massimo la differenza tra Pl e $Q$? Si dispongano tre atomi come a, b, c e due elementi focali {a,b} e {a,c} con masse 0.3 e 0.7. Sia $A=\{b,c\}$. Per ogni elemento focale $B$, controlla in ordine $B\subseteq A$, $B\cap A\ne\varnothing$ e $B\supseteq A$, e calcola su questa base Bel, Pl e $Q$.

```pycon
>>> table = [0.0, 0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0]
>>> bc = 2 + 4
>>> lower_bc = belief_transform(table)[bc]
>>> upper_bc = belief_transform(table, domain="plausibility")[bc]
>>> common_bc = powerset_transform(table)[bc]
>>> [float(value) for value in (lower_bc, upper_bc, common_bc)]
[0.0, 1.0, 0.0]
>>> powerset_transform(table).round(3).tolist()
[1.0, 1.0, 0.3, 0.3, 0.7, 0.7, 0.0, 0.0]

```

**Soluzione.** Entrambi gli elementi focali contengono a, che è fuori dall'evento $A$, quindi $\operatorname{Bel}(A)=0$. Intersecano $A$ rispettivamente attraverso b e c, quindi $\operatorname{Pl}(A)=0.3+0.7=1$. A entrambi gli elementi focali manca un membro di $A$, quindi $Q(A)=0$. In questo esempio $A=\{b,c\}$ è non vuoto e la differenza tra Pl e $Q$ raggiunge il valore massimo 1; per $A=\varnothing$ si calcola a parte secondo la convenzione della sezione 2.5.

Aggiungiamo un altro messaggio che assegna tutta la massa a {b,c}. Proviamo separatamente la congiunzione e la disgiunzione. La prima conserva l'intersezione, la seconda l'unione. Che l'unione di due insiemi cada dentro un dato insieme richiede esattamente che vi cadano entrambi i lati, quindi nella disgiunzione ciò che si moltiplica è la somma sui sottoinsiemi (`implicability`), cioè $I(A)=\sum_{B\subseteq A}m(B)$. Questa include anche la voce dell'insieme vuoto e coincide con Bel solo quando $m(\varnothing)=0$.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> extra = [0.0] * 8
>>> extra[bc] = 1.0
>>> combine_vectors(table, extra).round(3).tolist()
[0.0, 0.0, 0.3, 0.0, 0.7, 0.0, 0.0, 0.0]
>>> combine_vectors(table, extra, rule="disjunctive").round(3).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0]

```

I due termini della prima riga vanno rispettivamente a b e c. Nella seconda riga, qualunque elemento focale si prenda, l'unione dà l'insieme completo. Se la massa di `extra` viene spostata sul singoletto b, quanta massa cade nell'insieme vuoto dopo la congiunzione? Solo {a,c} è disgiunto da b, quindi il conflitto è 0.7.

## 2.3　Ricalcolare le due matrici di combinazione di Smets {#smets-table}

Scrivere la congiunzione come moltiplicazione termine per termine su $Q$ richiede una verifica esterna: qui si ricalcolano colonna per colonna le due matrici di combinazione; la diagonale della matrice di congiunzione deve uguagliare $Q$ termine per termine, quella della matrice di disgiunzione la somma sui sottoinsiemi. I dati originali vengono dal [paper di Smets sulle matrici](https://doi.org/10.1016/S0888-613X%2802%2900066-X), confrontato con le due matrici della [sezione 10, tabella 10, del manoscritto dell'autore](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18). L'ultima colonna della matrice di congiunzione $S$ è uguale alla prima colonna della matrice di disgiunzione $G$. In ordine crescente di indice di riga, si memorizza questa colonna in `published`, come vettore di massa del primo corpo di evidenza. Le otto posizioni sono, in ordine, insieme vuoto, a, b, ab, c, ac, bc, abc, dove bc abbrevia l'insieme {b,c}.

Perché leggere queste due colonne? La colonna $j$ della matrice dà il risultato della combinazione quando il secondo corpo di evidenza mette tutta la massa sul $j$-esimo insieme. Qualsiasi insieme intersecato con l'insieme completo o unito con l'insieme vuoto dà sé stesso. Usando in successione le otto righe della matrice identità come secondo corpo di evidenza si calcolano in una volta otto gruppi di risultati. L'interfaccia ad array restituisce un gruppo per riga: trasponendo si può confrontare colonna per colonna con l'originale.

```pycon
>>> import numpy as np
>>> published = [0.10, 0.05, 0.20, 0.15, 0.27, 0.08, 0.13, 0.02]
>>> basis = np.eye(8)
>>> S = combine_vectors([published] * 8, basis).T
>>> G = combine_vectors([published] * 8, basis, rule="disjunctive").T
>>> np.testing.assert_allclose(S[:, -1], published)
>>> np.testing.assert_allclose(G[:, 0], published)
>>> S[:, bc].round(2).tolist()
[0.15, 0.0, 0.35, 0.0, 0.35, 0.0, 0.15, 0.0]
>>> G[:, bc].round(2).tolist()
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.7, 0.3]

```

**Calcolo a mano della settima colonna.** L'indice 6 corrisponde a bc. La massa che resta su bc dopo la congiunzione viene da bc e abc, in totale $0.13+0.02=0.15$, uguale a $Q(bc)$. La massa che resta su bc dopo la disgiunzione viene da insieme vuoto, b, c, bc, in totale $0.10+0.20+0.27+0.13=0.70$. Togliendo lo 0.10 dell'insieme vuoto si ottiene $\operatorname{Bel}(bc)=0.60$. La massa che interseca bc deve includere anche ab, ac e abc, quindi $\operatorname{Pl}(bc)=0.85$.

```pycon
>>> round(float(belief_transform(published)[bc]), 2)
0.6
>>> round(float(belief_transform(published, domain="plausibility")[bc]), 2)
0.85
>>> np.testing.assert_allclose(np.diag(S), powerset_transform(published))
>>> np.testing.assert_allclose(np.diag(G), powerset_transform(published, domain="implicability"))

```

Gli ultimi due controlli estendono a tutti gli insiemi il ragionamento fatto poco fa su bc. Continua con le tabelle 11 e 12 dell'originale, oppure confronta [Il metodo delle matrici e la combinazione veloce](../matrix.md) e il [codice di combine_vectors](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors) per trovare la riga in cui congiunzione e disgiunzione scelgono direzioni di trasformazione diverse.

## 2.4　Verificare una tabella al contrario {#_2}

L'inversione ha un altro uso: dati un gruppo di limiti inferiori, se la massa ottenuta dall'inversione è negativa, quei numeri non possono provenire da alcuna assegnazione non negativa. Si diano tre singoletti, A, B e C, con limiti inferiori tutti zero, ogni coppia con limite inferiore 0.6 e l'insieme completo con limite inferiore 1. Questi limiti inferiori crescono monotonicamente con l'insieme: possono essere generati da masse non negative?

```pycon
>>> lower = [0.0, 0.0, 0.0, 0.6, 0.0, 0.6, 0.6, 1.0]
>>> recovered = belief_transform(lower, inverse=True)
>>> round(float(recovered[-1]), 2)
-0.8

```

**Soluzione.** I tre insiemi binari richiedono 0.6 ciascuno, e all'insieme completo resta $1-3\times0.6=-0.8$. La monotonia non basta a garantire che la tabella sia rappresentabile da una funzione di massa. Su una cornice finita, solo con estremi corretti e coefficienti di Möbius tutti non negativi si ottiene una funzione di credenza normalizzata. Si possono inoltre portare i limiti inferiori dei singoletti a 0.2: allora ogni insieme binario richiede altri 0.2 per sé e all'insieme completo mancano ancora 0.2.

## 2.5　Due convenzioni con l'insieme vuoto {#_3}

Lo sviluppo dell'inversione assume per impostazione predefinita $m(\varnothing)=0$, ma nei dati reali l'insieme vuoto porta spesso massa di conflitto: va chiarito prima secondo quale convenzione si calcola questa voce. La `powerset_transform` dell'interfaccia vettoriale conserva tutte le voci, quindi $Q(\varnothing)$ è uguale alla massa totale. La [q](../../api/math/func.md#dstz.math.func.q) sparsa di DSTZ somma solo gli elementi focali non vuoti. Nell'esempio sotto, la differenza tra i due è proprio il conflitto. `belief_transform` usa la massa totale fornita per recuperare la voce dell'insieme vuoto, con massa totale predefinita 1; quando la massa totale non è 1 va passata con `total_mass=`.

```pycon
>>> from dstz import Element, q
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> raw = [0.25, 0.5, 0.0, 0.25]
>>> q(Element(set()), from_mass_vector(raw, ["a", "b"])), float(powerset_transform(raw)[0])
(0.75, 1.0)
>>> belief_transform(belief_transform(raw), inverse=True).tolist()
[0.25, 0.5, 0.0, 0.25]

```

Da [belief_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform) si risale a [powerset_transform](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform). Ogni passaggio elabora un solo bit, sommando in avanti e sottraendo all'indietro. Con $n$ atomi servono $O(n2^n)$ operazioni e si devono comunque memorizzare $2^n$ numeri. Quando gli elementi focali sono pochi si può scorrere direttamente la tabella sparsa. [Chateauneuf e Jaffray, capitolo 19 dell'antologia](https://doi.org/10.1007/978-3-540-44792-4_19) · [Testo originale della trasformata veloce](https://arxiv.org/abs/1304.1122)

Restano irrisolti dimensione e premesse: la conversione tra le tre rappresentazioni va ancora fatta termine per termine su $2^n$ voci, e la voce dell'insieme vuoto va trattata a parte secondo la convenzione in uso. Queste conclusioni assumono che l'evidenza sia già data; come aggiornare le masse all'arrivo di un nuovo messaggio è il problema che affronta il capitolo successivo.

## 2.6　Risorse correlate {#resources}

Il [catalogo software BFAS](https://www.bfasociety.org/#software) elenca diverse implementazioni di funzioni di credenza. Prima di ricalcolare la tabella 10 con il toolbox TBM che vi compare, allinea la posizione dell'insieme vuoto, l'ordine dei sottoinsiemi e la direzione di righe e colonne.

## 2.7　Riferimenti bibliografici (References) {#references}

1. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
2. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
3. Robert Kennes, Philippe Smets (1990). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1122, 2013.

[Unità successiva　Dopo aver appreso un evento](conditioning.md) · [Percorso di apprendimento](index.md)
