# Il metodo matriciale di Smets e la combinazione rapida

Il radar dice pioggia, la stazione a terra dice sereno. Nella [tavola delle intersezioni dei due bollettini](evidence.md#forecast-conflict) abbiamo calcolato un conflitto di 0.18. Con sole quattro celle, compilare la tavola cella per cella è comodo. Se i due rapporti avessero 1.024 elementi focali ciascuno, bisognerebbe riempire più di un milione di celle. Si può calcolare direttamente ogni voce del risultato?

Il metodo di Smets cambia domanda. Per ogni insieme $A$, si chiede prima se l'intersezione **contiene** $A$, poi si ricava la massa delle intersezioni **esattamente uguali** ad $A$. La prima domanda può essere calcolata separatamente dalle due fonti e alla fine si moltiplicano i numeri nella stessa posizione.

## Prima un risultato da verificare

Si supponga che le due fonti siano indipendenti e parlino del tempo nello stesso momento e luogo. Il radar assegna 0.6 alla pioggia, la stazione a terra assegna 0.3 al sereno e ciascuna lascia il resto all'insieme completo. Con $R$ si indica la pioggia, con $D$ il sereno e $\Omega=\{R,D\}$. Si eseguano in ordine i blocchi di codice con il backend NumPy predefinito.

```pycon
>>> import numpy as np
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import conjunctive_rule, disjunctive_rule
>>> from dstz.math.matrix.transforms import mass_vector, powerset_transform, combine_vectors
>>> frame = ["雨", "晴"]
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element(set(frame))
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> left, right = mass_vector(radar, frame), mass_vector(station, frame)
>>> left.tolist(), right.tolist()
([0.0, 0.6, 0.0, 0.4], [0.0, 0.0, 0.3, 0.7])
>>> reference = mass_vector(conjunctive_rule(radar, station), frame)
>>> reference.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

Le quattro posizioni sono nell'ordine insieme vuoto, pioggia, sereno, insieme completo. `conjunctive_rule` interseca a coppie e somma i prodotti con la stessa intersezione. Solo la coppia “pioggia incontra sereno” ha intersezione vuota, quindi la prima voce è $0.6\times0.3=0.18$. I due vettori di massa devono usare lo stesso `frame`, altrimenti le posizioni di pioggia e sereno si disallineano.

## Perché con una funzione comune basta moltiplicare

[![Multiplying the commonalities row by row and inverting yields masses 0.18, 0.42, 0.12 and 0.28.](../assets/vectors.png){ .lesson-figure }](../assets/vectors.png)

Indichiamo con $B,C$ gli insiemi candidati forniti dai due rapporti. Perché la loro intersezione contenga un insieme fissato $A$, entrambe le parti devono contenere $A$.

$$
B\cap C\supseteq A
\quad\Longleftrightarrow\quad
(B\supseteq A)\land(C\supseteq A).
$$

Sommando le masse di tutti gli elementi focali di un rapporto che contengono $A$ si ottiene la funzione di comunalità $q(A)$. L'indipendenza fa sì che la massa congiunta di ogni coppia di elementi focali sia uguale al prodotto delle due masse. Si può quindi separare la somma su tutte le coppie.

$$
\begin{aligned}
q_{\cap}(A)&=\sum_{B\cap C\supseteq A}m_1(B)m_2(C)\\
&=\left(\sum_{B\supseteq A}m_1(B)\right)
  \left(\sum_{C\supseteq A}m_2(C)\right)\\
&=q_1(A)q_2(A).
\end{aligned}
$$

Per esempio, entrambi gli elementi focali del radar ammettono la pioggia, mentre della stazione a terra solo l'insieme completo la ammette. Dopo la congiunzione la massa che ammette la pioggia è $1\times0.7=0.7$, che comprende anche lo 0.28 che ammette entrambi i tipi di tempo.

| Insieme da contenere | Radar $q_1$ | Stazione a terra $q_2$ | Entrambi contengono $q_{\cap}$ |
| --- | ---: | ---: | ---: |
| Insieme vuoto | 1 | 1 | 1 |
| Pioggia | 1 | 0.7 | 0.7 |
| Sereno | 0.4 | 1 | 0.4 |
| Insieme completo | 0.4 | 0.7 | 0.28 |

## Scrivere questa tavola come matrice

Si consideri la massa $m$ come vettore colonna. Le righe della matrice $M_q$ rappresentano gli insiemi da interrogare e le colonne gli elementi focali che forniscono massa. Si scrive 1 quando l'insieme della colonna contiene quello della riga, 0 negli altri casi. La seconda riga seleziona pioggia e insieme completo, calcolando esattamente il precedente “ammette la pioggia”.

$$
q=M_qm,\qquad
M_q=
\begin{pmatrix}
1&1&1&1\\
0&1&0&1\\
0&0&1&1\\
0&0&0&1
\end{pmatrix}.
$$

```pycon
>>> from dstz.math.matrix.const import get_qfrm, get_bfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> Mq = get_qfrm(len(frame))
>>> q1, q2 = Mq @ left, Mq @ right
>>> q1.tolist(), q2.tolist()
([1.0, 1.0, 0.4, 0.4], [1.0, 0.7, 1.0, 0.7])
>>> product = q1 * q2
>>> product.round(4).tolist()
[1.0, 0.7, 0.4, 0.28]
>>> round(float(q1 @ q2), 4)
2.38

```

`Mq @ left` calcola il prodotto scalare di ogni riga della matrice con il vettore di massa. Per la combinazione si usa `q1 * q2`, cioè la **moltiplicazione elemento per elemento** (prodotto di Hadamard, indicato con $\odot$), che conserva una risposta per insieme. Il prodotto scalare `q1 @ q2` di due vettori unidimensionali somma le quattro voci e il risultato 2.38 non distingue più pioggia e sereno.

### Ricavare le masse dalla funzione di comunalità

Si calcola dal fondo della tavola verso l'alto. L'insieme completo non ha soprainsiemi più grandi, quindi la sua massa è 0.28. La massa che supporta solo la pioggia è $0.7-0.28=0.42$, quella che supporta solo il sereno è $0.4-0.28=0.12$. Sottraendo queste tre voci dal totale 1, all'insieme vuoto restano 0.18. Questo passo è l'inversione di Möbius.

$$
m_{\cap}=M_q^{-1}\big((M_qm_1)\odot(M_qm_2)\big).
$$

Nel codice si risolve direttamente l'equazione $M_qm_{\cap}=q_{\cap}$. `matrix_rule` riunisce trasformazione, moltiplicazione e soluzione in una sola chiamata.

```pycon
>>> raw = np.linalg.solve(Mq, product)
>>> raw.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> via_matrix = matrix_rule(radar, station, Mq, frame)
>>> np.testing.assert_allclose(raw, reference, atol=1e-12)
>>> np.testing.assert_allclose(mass_vector(via_matrix, frame), reference, atol=1e-12)
>>> normalized = raw[1:] / raw[1:].sum()
>>> normalized.round(4).tolist()
[0.5122, 0.1463, 0.3415]
>>> np.testing.assert_allclose(normalized, mass_vector(ds_rule(radar, station), frame)[1:])

```

La congiunzione conserva prima il conflitto. Per normalizzare secondo la regola di Dempster si dividono le masse non vuote per il totale non vuoto 0.82 e si pone a zero la massa dell'insieme vuoto. Con conflitto totale il totale non vuoto è zero e `ds_rule` solleva `ValueError`.

Si noti la prima riga della tavola. Ogni insieme contiene l'insieme vuoto, quindi $q(\varnothing)$ della trasformazione vettoriale è la **massa totale**, che rimane 1 anche dopo la congiunzione. Il conflitto si legge in `raw[0]`. La query scalare [`q`](../api/math/func.md#dstz.math.func.q) di DSTZ accumula solo gli elementi focali non vuoti, quindi in questo esempio interrogando l'insieme vuoto si ottiene 0.82.

### Come la matrice di combinazione di Smets diventa diagonale

Si fissi il rapporto del radar e si indichi con la matrice $S_1$ l'operazione “congiungi con il radar”. Smets la chiama matrice di specializzazione di Dempster (specialization matrix). Se la stazione a terra assegna tutta la massa al $j$-esimo insieme, dopo la congiunzione dove finisce quella massa? La colonna $j$-esima dà la risposta. Nella formula $\operatorname{diag}(q_1)$ mette le voci di $q_1$ sulla diagonale e riempie di zeri il resto.

$$
S_1=M_q^{-1}\operatorname{diag}(q_1)M_q.
$$

```pycon
>>> S1 = np.linalg.solve(Mq, np.diag(q1) @ Mq)
>>> S1[:, 2].round(4).tolist()
[0.6, 0.0, 0.4, 0.0]
>>> np.testing.assert_allclose(S1 @ right, reference, atol=1e-12)
>>> np.testing.assert_allclose(Mq @ S1, np.diag(q1) @ Mq, atol=1e-12)

```

L'indice 2 corrisponde al sereno. Lo 0.6 del radar che supporta solo la pioggia, intersecato con il sereno, finisce nell'insieme vuoto, mentre l'altro 0.4 resta sul sereno. La stazione a terra assegna in realtà 0.3 al sereno, quindi questa colonna contribuisce $0.3\times0.6=0.18$ di conflitto.

Nelle coordinate di massa una colonna può distribuire massa su più posizioni. Nelle coordinate di comunalità $M_q S_1 M_q^{-1}$ ha valori solo sulla diagonale. La $j$-esima componente si moltiplica solo per il proprio coefficiente $q_1[j]$. È questa l'interpretazione matriciale della moltiplicazione voce per voce.

## Quale matrice cambiare quando si prende l'unione

La regola disgiuntiva assegna la massa di ogni coppia di elementi focali alla loro unione. Perché l'unione cada dentro $A$, entrambe le parti devono cadere dentro $A$. Si passa allora alla somma dei sottoinsiemi $b$ (implicabilità), includendo anche la massa dell'insieme vuoto. Con lo stesso ordine dei sottoinsiemi, la matrice della somma dei sottoinsiemi $M_b$ è esattamente la trasposta di $M_q$.

$$
b(A)=\sum_{B\subseteq A}m(B),\qquad b_{\cup}=b_1\odot b_2.
$$

```pycon
>>> Mb = get_bfrm(len(frame))
>>> np.testing.assert_array_equal(Mb, Mq.T)
>>> b1, b2 = Mb @ left, Mb @ right
>>> b1.tolist(), b2.tolist()
([0.0, 0.6, 0.0, 1.0], [0.0, 0.0, 0.3, 1.0])
>>> union = np.linalg.solve(Mb, b1 * b2)
>>> union.round(4).tolist()
[0.0, 0.0, 0.0, 1.0]
>>> np.testing.assert_allclose(union, mass_vector(disjunctive_rule(radar, station), frame))
>>> np.testing.assert_allclose(union, combine_vectors(left, right, rule="disjunctive"))

```

Stavolta l'unione di tutte e quattro le coppie è l'insieme completo. Passando a un input con conflitto, si distinguano $b(A)$ e il grado di credenza $\operatorname{Bel}(A)$: differiscono di $m(\varnothing)$. Con `powerset_transform(..., domain="implicability")` si conserva questa voce.

## Dove si risparmia tempo

La matrice esplicita permette di verificare ogni coefficiente. Nel calcolo in blocco vero e proprio, `powerset_transform` sfrutta la struttura ripetuta nella matrice ed esegue somme e sottrazioni per bit binari. Prendendo il vettore del radar come esempio, si tratta prima il bit della pioggia e poi quello del sereno. In ogni passaggio si accoppiano solo le posizioni che differiscono in quel bit.

| Passo | Insieme vuoto | Pioggia | Sereno | Insieme completo |
| --- | ---: | ---: | ---: | ---: |
| Massa iniziale | 0 | 0.6 | 0 | 0.4 |
| Si somma la componente con pioggia alla corrispondente senza pioggia | 0.6 | 0.6 | 0.4 | 0.4 |
| Si somma la componente con sereno alla corrispondente senza sereno | 1 | 1 | 0.4 | 0.4 |

Alla fine del secondo giro le quattro posizioni sono esattamente il risultato di `Mq @ left`. L'inversione sostituisce l'addizione di ogni coppia con una sottrazione. Per trattare insieme più rapporti si mettono i sottoinsiemi nell'ultima dimensione. Qui ogni rapporto occupa una riga, quindi per verificare la moltiplicazione di matrici si moltiplica a destra per la trasposta `Mq.T`.

```pycon
>>> reports = np.stack([left, right])
>>> common = powerset_transform(reports, domain="commonality")
>>> np.testing.assert_allclose(common, reports @ Mq.T)
>>> fast = powerset_transform(common[0] * common[1], inverse=True)
>>> np.testing.assert_allclose(fast, reference, atol=1e-12)
>>> combine_vectors(left, right).round(4).tolist()
[0.18, 0.42, 0.12, 0.28]

```

Con $n$ atomi una trasformazione rapida esegue $n$ passaggi e aggiorna $2^{n-1}$ posizioni per passaggio. Due trasformazioni dirette, una inversa e in mezzo $2^n$ moltiplicazioni richiedono in totale un tempo $O(n2^n)$ e ogni vettore occupa $O(2^n)$ spazio.

Con 10 atomi, per enumerare a coppie due tavole complete di massa occorre controllare $4^{10}=1\,048\,576$ coppie. Contando i passi matematici, le tre trasformazioni eseguono 15.360 addizioni e sottrazioni e tra le due funzioni di comunalità servono solo 1.024 moltiplicazioni di componenti corrispondenti. Il tempo effettivo dipende anche dal backend, dalle letture e scritture degli array e dalla dimensione del blocco. Per esempio, nell'implementazione NumPy ogni passaggio moltiplica anche per un fattore di segno. All'inizio i due bollettini hanno due elementi focali ciascuno, quindi calcolare direttamente quattro intersezioni è molto comodo.

### Esercizio　All'arrivo di un terzo rapporto indipendente

Una terza fonte assegna 0.5 alla pioggia e 0.5 all'insieme completo. Si preveda prima il conflitto. Lo 0.18 di partenza resta nell'insieme vuoto, e metà dell'originario 0.12 che supportava solo il sereno incontra la pioggia: il conflitto dovrebbe salire a 0.24. Se interessa solo il risultato finale, si può moltiplicare sempre nello spazio delle funzioni di comunalità e invertire una sola volta alla fine.

```pycon
>>> third = np.array([0.0, 0.5, 0.0, 0.5])
>>> all_reports = np.stack([left, right, third])
>>> joint = powerset_transform(all_reports).prod(axis=0)
>>> final = powerset_transform(joint, inverse=True)
>>> final.round(4).tolist()
[0.24, 0.56, 0.06, 0.14]
>>> np.testing.assert_allclose(final, combine_vectors(reference, third), atol=1e-12)

```

Qui `axis=0` moltiplica lungo le fonti e conserva tutti i sottoinsiemi. Inoltrare lo stesso bollettino ricalcola il supporto della stessa fonte, quindi prima di usare questo metodo occorre verificare l'origine del messaggio.

## Che cosa si legge quando la frequenza vale zero e π

Si mantiene l'ordine dei sottoinsiemi `∅, A, B, AB`. All'origine tutte le masse hanno lo stesso segno, quindi il valore spettrale è 1.
Portando la frequenza di A a π, i due termini che contengono A cambiano segno. Nell'esempio seguente la massa che contiene A è
`0.3 + 0.5 = 0.8`, quindi il valore a quella frequenza è `0.2 - 0.8 = -0.6`.

```pycon
>>> import numpy as np
>>> from dstz import fourier_transform, inverse_fourier_transform, walsh_hadamard_transform
>>> m = [0, .3, .2, .5]
>>> corners = np.pi * np.array([[0, 0], [1, 0], [0, 1], [1, 1]])
>>> spectrum = walsh_hadamard_transform(m)
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> np.testing.assert_allclose(fourier_transform(m, corners), spectrum, atol=1e-12)
>>> np.testing.assert_allclose(walsh_hadamard_transform(spectrum, inverse=True), m, atol=1e-12)

```

Questi soli vertici bastano a recuperare tutte le masse. Se si vogliono vedere anche le fasi alle frequenze intermedie, si dispiega una griglia nell'ordine degli atomi, facendo partire ogni asse da 0 e campionando un periodo intero a intervalli uguali, senza ripetere 2π. `indexing="ij"` assicura che il primo asse corrisponda ad A e il secondo a B.

```pycon
>>> axis = np.arange(4) * np.pi / 2
>>> grid = np.stack(np.meshgrid(axis, axis, indexing="ij"), axis=-1)
>>> sampled = fourier_transform(m, grid)
>>> np.testing.assert_allclose(inverse_fourier_transform(sampled, 2), m, atol=1e-12)

```

La derivata parziale mista della trasformata di Fourier all'origine, moltiplicata per $i^{|S|}$, dà esattamente la somma delle masse degli elementi focali che contengono $S$, cioè $q(S)$.
Perciò `powerset_transform(m)` calcola in una volta tutti i momenti misti all'origine. Moltiplicando e invertendo gli spettri di Walsh–Hadamard di due evidenze si ottiene la differenza simmetrica. Se entrambe le parti supportano solo A, lo XOR mette la massa nell'insieme vuoto e lo XNOR nell'insieme completo.

```pycon
>>> from dstz import combine_vectors
>>> certain_a = [0, 1, 0, 0]
>>> combine_vectors(certain_a, certain_a, rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors(certain_a, certain_a, rule="xnor").tolist()
[0.0, 0.0, 0.0, 1.0]

```

Si vedano [Fourier transform of basic probability assignment, equazioni (22)–(24), (28)–(37)](https://doi.org/10.1016/j.ins.2025.122818) e [Walsh-Hadamard Transform of Basic Probability Assignment, Esempio 2 e Proposizione 8](https://doi.org/10.1007/978-3-032-41960-6_30).

## Scegliere l'interfaccia e leggere il testo originale

| Dati a disposizione | Da dove partire |
| --- | --- |
| Un dizionario con pochi elementi focali | Usare l'[intersezione a coppie](functions/evpiece/dual.md#usage-dstz.evpiece.dual.conjunctive_rule) per conservare il conflitto |
| Voler verificare la matrice riga per riga | Usare la [costruzione delle matrici di trasformazione](functions/math/matrix/const.md) e [`matrix_rule`](functions/math/matrix/dual.md#usage-dstz.math.matrix.dual.matrix_rule) |
| Due lotti di vettori già codificati | Usare [`combine_vectors`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.combine_vectors) per congiunzione o disgiunzione |
| Più rapporti indipendenti, serve solo la massa finale | Usare [`powerset_transform`](functions/math/matrix/transforms.md#usage-dstz.math.matrix.transforms.powerset_transform), moltiplicare lungo le fonti e invertire una volta |

- P. Smets (2002), [The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). La sezione 3 del [manoscritto pubblico dell'autore](https://iridia.ulb.ac.be/~psmets/MatrixRepresentation.pdf#page=18) tratta le trasformate rapide; le tabelle 11 e 12 della sezione 10.1 danno rispettivamente la diagonalizzazione delle matrici congiuntiva e disgiuntiva. `QfrM` e `BfrM` nell'articolo corrispondono qui a $M_q$ e $M_b$.
- R. Kennes e P. Smets (UAI 1990), [Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122). Si confrontino la trasformazione rapida e l'[implementazione di `powerset_transform`](../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform) per osservare come ogni passaggio accoppia i sottoinsiemi.
