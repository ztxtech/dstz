# 20　Due spettri del vettore di massa

!!! abstract "Punti chiave del capitolo"
    - **Problema**: Esiste un insieme di coordinate in cui combinazioni come la congiunzione o la differenza simmetrica si eseguono in modo indipendente per coordinata, con una trasformazione invertibile e un risultato riconducibile a un vettore di massa?
    - **Guida**: Quali coordinate trasformano i prodotti a coppie della congiunzione non normalizzata in una moltiplicazione punto per punto? Moltiplicando punto per punto due spettri e applicando l'antitrasformata, si ottiene la differenza simmetrica o l'intersezione?
    - **Metodo**: La congiunzione moltiplica voce per voce nelle coordinate della funzione di comunalità; la differenza simmetrica usa la matrice di Walsh–Hadamard, che è anche un caso particolare della trasformata di Fourier alle frequenze standard.
    - **Confini**: Entrambe le costruzioni richiedono un ordine degli atomi concordato per disporre gli indici; il prodotto degli spettri di Walsh (e il prodotto di Fourier alle frequenze standard) corrisponde alla differenza simmetrica, non all'intersezione.

**Struttura del capitolo**

```mermaid
mindmap
  root((Due spettri del vettore di massa))
    20.1 Trasformata di Walsh–Hadamard
      Indice fisso per ogni atomo
      La matrice dei segni è invertibile
    20.2 Frequenze di Fourier
      Una frequenza dà due vincoli reali
      I punti della griglia corrispondono a quattro righe
    20.3 Prodotto degli spettri
      La congiunzione usa la funzione di comunalità
      Il prodotto degli spettri di Walsh dà la differenza simmetrica
    Confini
      Riordinare gli atomi permuta gli indici
      Gli elementi focali continui non sono trattati
```

### Riepilogo del materiale precedente

L'unità 2 trasformava la massa nella funzione di comunalità $Q(A)=\sum_{B\supseteq A}m(B)$, cioè la somma delle masse degli elementi focali che contengono $A$; su di essa la congiunzione non normalizzata diventa una moltiplicazione voce per voce $Q_{\cap}(S)=Q_1(S)Q_2(S)$. Prendendo l'esempio dell'unità 2, $Q(\varnothing)=1$, $Q(\{a\})=0.9$, $Q(\{b\})=0.6$ e $Q(\{a,b\})=0.5$; due evidenze con la stessa tavola di massa e indipendenti moltiplicano voce per voce i valori di $Q$ e poi invertono, ottenendo massa $0.9^2-0.5^2=0.56$ per $\{a\}$ e $1-0.9^2-0.6^2+0.5^2=0.08$ per l'insieme vuoto. La congiunzione dell'unità 4 accoppia per intersezione; contando su tutti i $2^n$ sottoinsiemi (compresi insieme vuoto e voci di massa nulla), per due atomi le 4 voci richiedono 16 coppie e per tre atomi le 8 voci richiedono 64 coppie; contando sugli elementi focali non vuoti, sono rispettivamente 9 e 49 coppie. L'unità 17 è passata ai nodi di un albero e l'unità 18 al campionamento, scambiando rispettivamente ipotesi strutturali ed errore casuale con la scalabilità.

Tutti questi metodi restano in coordinate organizzate per sottoinsieme. Le trasformate diretta e inversa della funzione di comunalità richiedono ciascuna $O(n2^n)$ operazioni e non erano ancora confrontate con un altro insieme di coordinate invertibili. Assegnare a ogni elemento focale un indice fisso, costruire una trasformazione con coefficienti di segno positivo e negativo e stabilire se in quelle coordinate la moltiplicazione voce per voce restituisca l'intersezione o la differenza simmetrica non era stato definito prima.

### Limiti precedenti

- **Costo dell'accoppiamento**: su tutti i sottoinsiemi (compresi insieme vuoto e voci di massa nulla), due atomi hanno 4 voci e 16 accoppiamenti, tre atomi hanno 8 voci e 64 accoppiamenti; a ogni atomo aggiunto il numero di accoppiamenti si moltiplica per quattro. Sugli elementi focali non vuoti sono 9 e 49 coppie.
- **Somme sui sottoinsiemi**: per leggere $\operatorname{Bel}(A)$ occorre ancora sommare sui sottoinsiemi di $A$.
- **La congiunzione non si fattorizza**: $m_{\cap}(S)$ è determinato da entrambe le tavole intere; non esiste una formula che dipenda solo da $m_1(S)$ e $m_2(S)$.
- **Scorciatoie già viste**: l'unità 17 è passata ai nodi di un albero e l'unità 18 al campionamento, al prezzo di ipotesi strutturali o errore casuale.
- **Coordinate di comunalità non confrontate con gli spettri**: l'unità 2 aveva già trasformato la congiunzione in una moltiplicazione voce per voce con la funzione di comunalità, con trasformate diretta e inversa da $O(n2^n)$ ciascuna, ma non l'aveva affiancata alla trasformata spettrale.

### Intuizioni di questa unità

- **La congiunzione moltiplica per coordinata**: nella congiunzione non normalizzata entrambe le fonti contengono $S$ se e solo se ciascuna contiene $S$, quindi $Q_{\cap}(S)=Q_1(S)Q_2(S)$.
- **Costo della congiunzione**: $Q$ e $m$ sono legati dalla trasformata zeta/Möbius e servono due trasformate dirette, una inversione (ciascuna $O(n2^n)$) e $2^n$ moltiplicazioni.
- **La differenza simmetrica passa da un'operazione di gruppo**: i caratteri su $(\mathbb{Z}_2)^n$ sono $(-1)^{|S\cap X|}$; ordinati per $(S,X)$ formano la matrice di Walsh–Hadamard, invertibile per ortogonalità, e la convoluzione per differenza simmetrica diventa una moltiplicazione punto per punto nello spettro.
- **I due operandi sono diversi**: il prodotto degli spettri restituisce $X\triangle Y$ e non $X\cap Y$; quando entrambe le parti supportano solo $A$, il prodotto degli spettri dà l'insieme vuoto e la congiunzione dà $A$ (20.3).

!!! important "Formula chiave"
    $$W(S)=\sum_X(-1)^{|S\cap X|}m(X),\qquad F(\omega)=\sum_X m(X)e^{-i\sum_{j\in X}\omega_j}$$

    $$Q_{\cap}(S)=Q_1(S)Q_2(S)\qquad(\text{congiunzione non normalizzata})$$

### Confini e costi

- **Ordine degli atomi**: entrambe le trasformazioni richiedono di concordare l'ordine degli atomi per disporre gli indici; cambiare ordine permuta solo indici e assi di frequenza, e il risultato calcolato subisce la permutazione corrispondente.
- **Crescita della scala**: aggiungendo un atomo il numero di punti di frequenza passa da $2^n$ a $2^{n+1}$, la stessa origine del problema di scala delle unità 17 e 18.
- **Numero di punti di frequenza**: una frequenza generale fornisce due vincoli, su parte reale e parte immaginaria; contando frequenze indipendenti, per invertire $2^n$ componenti servono almeno $2^{n-1}$ frequenze (con masse reali le frequenze negative e positive sono coniugate e non vanno contate due volte). È solo un limite inferiore di conteggio: l'interfaccia di antitrasformata di questa pagina richiede almeno due punti equidistanti per asse, quindi la griglia standard $\{0,\pi\}^n$ usa tutti i $2^n$ punti.
- **Fuori dal capitolo**: la discretizzazione degli elementi focali continui non viene trattata qui; l'ordine e la struttura non stanno nelle coordinate per insieme e sono lasciati alle unità 21 e 22.

!!! warning "Errore frequente"
    È la moltiplicazione voce per voce della funzione di comunalità a dare la congiunzione; il prodotto degli spettri di Walsh (e quello degli spettri di Fourier sull'insieme standard di frequenze $\{0,\pi\}^n$) dà la convoluzione per differenza simmetrica (XOR), mentre il prodotto di Fourier a frequenze generali non è una convoluzione XOR. Quando entrambe le parti supportano solo $A$, il prodotto degli spettri di Walsh mette la massa $1$ nell'insieme vuoto e la congiunzione la mette in $A$.

## 20.1　Che cosa misura la trasformata di Walsh–Hadamard {#walshhadamard}

Per far cadere ogni insieme su un indice, si fissa prima l'ordine degli atomi A, B. A occupa il bit meno significativo e B il successivo. Agli indici interi 0, 1, 2, 3 si mettono nell'ordine insieme vuoto, A, B, AB. Per ogni insieme di interrogazione $S$, gli elementi focali che condividono con $S$ un numero dispari di atomi prendono segno negativo, quelli con numero pari prendono segno positivo.

$$
W(S)=\sum_X(-1)^{|S\cap X|}m(X).
$$

| Interrogazione | Insieme vuoto | A | B | AB | Somma pesata |
| --- | ---: | ---: | ---: | ---: | ---: |
| Insieme vuoto | +1 | +1 | +1 | +1 | 1 |
| A | +1 | −1 | +1 | −1 | −0.6 |
| B | +1 | +1 | −1 | −1 | −0.4 |
| AB | +1 | −1 | −1 | +1 | 0 |

```pycon
>>> import numpy as np
>>> import dstz
>>> m = [0.0, 0.3, 0.2, 0.5]
>>> spectrum = dstz.walsh_hadamard_transform(m)
>>> np.round(spectrum.tolist(), 4).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> recovered = dstz.walsh_hadamard_transform(spectrum, inverse=True)
>>> np.testing.assert_allclose(recovered.tolist(), m, rtol=0, atol=1e-12)
>>> np.round(recovered.tolist(), 4).tolist()
[0.0, 0.3, 0.2, 0.5]

```

Interrogando A, gli elementi focali che contengono A prendono segno negativo e gli altri positivo, quindi $W(A)=0.2-(0.3+0.5)=-0.6$. Interrogando AB, la massa totale dei due singoletti è uguale alla massa di AB, quindi $W(AB)=0$. Qui i coefficienti rappresentano la differenza tra la massa del gruppo con sovrapposizione pari e quella del gruppo con sovrapposizione dispari.

La matrice dei segni $H$ è simmetrica: il prodotto scalare di ogni riga con sé stessa vale 4 e con ogni altra riga vale 0, quindi $H^2=4I$. L'antitrasformata ripete le stesse addizioni e sottrazioni e divide per 4; per $n$ generale $H^2=2^n I$ e l'antitrasformata divide per $2^n$. Anche l'inversione di Fourier si basa sull'ortogonalità discreta di punti equidistanti che coprono un periodo intero su ciascun asse. Cancellazioni in virgola mobile possono lasciare residui dell'ordine di $10^{-17}$; il codice verifica le masse recuperate con una tolleranza assoluta prima di arrotondare. [Cheng e Deng, trasformata di Walsh–Hadamard](https://doi.org/10.1007/978-3-032-41960-6_30)

[![Even overlap contributes 0.2 and odd overlap contributes −0.8, giving a Walsh coefficient of −0.6.](../../assets/parity.png){ .lesson-figure }](../../assets/parity.png)

## 20.2　Che cosa può recuperare una frequenza di Fourier {#fourier}

La tavola dei segni della sezione precedente era calcolata a mano interrogazione per interrogazione; qui la domanda è quante incognite riesce a fissare una frequenza. Si indicano con $u,v$ le frequenze angolari di A e B, misurate in radianti. Ogni atomo contenuto in un elemento focale aggiunge all'esponente il corrispondente angolo di fase; AB contiene entrambi gli atomi, quindi il suo angolo di fase è $u+v$. Sostituendo le masse di questo esempio si ottiene

$$
F(u,v)=0.3e^{-iu}+0.2e^{-iv}+0.5e^{-i(u+v)}.
$$

```pycon
>>> value = dstz.fourier_transform(m, [0.5, 1.0])
>>> print(f'{complex(value.item()):.4f}')
0.4067-0.8109j
>>> expected = 0.3*np.exp(-0.5j) + 0.2*np.exp(-1j) + 0.5*np.exp(-1.5j)
>>> np.testing.assert_allclose(value.item(), expected, atol=1e-12)

```

Un numero complesso fornisce solo due vincoli reali, da parte reale e parte immaginaria. Se tutte e quattro le celle di massa sono incognite, anche conoscendo la massa totale pari a 1 di solito non si riesce a recuperarle in modo unico da una sola frequenza. Facendo assumere a $u$ e $v$ i valori 0 o $\pi$ si ottengono quattro punti di frequenza. Poiché $e^{-i\pi}=-1$, ogni atomo a cui si assegna $\pi$ contribuisce con un segno negativo se compare nell'elemento focale, quindi questi quattro punti di frequenza corrispondono esattamente alle quattro righe della tavola precedente.

Il primo asse della griglia è A, il secondo è B. Appiattendo per righe, dopo la frequenza nulla si legge prima $(0,\pi)$, cioè il coefficiente di B, e poi il coefficiente di A. Solo dopo la trasposizione l'ordine appiattito diventa insieme vuoto, A, B, AB. `inverse_fourier_transform` accetta direttamente la griglia originale.

```pycon
>>> grid = [[[0, 0], [0, np.pi]], [[np.pi, 0], [np.pi, np.pi]]]
>>> samples = dstz.fourier_transform(m, grid)
>>> samples.real.round(4).tolist()
[[1.0, -0.4], [-0.6, 0.0]]
>>> np.testing.assert_allclose(samples.T.reshape(-1), spectrum, atol=1e-12)
>>> back = dstz.inverse_fourier_transform(samples, 2)
>>> np.testing.assert_allclose(back, m, rtol=0, atol=1e-12)

```

## 20.3　Moltiplicando gli spettri, quale combinazione si ottiene {#_1}

Il prodotto punto per punto degli spettri non coincide necessariamente con la congiunzione: occorre prima verificare a quale combinazione corrisponde dopo l'antitrasformata. Per elementi focali $X,Y$ estratti in modo indipendente, perché la loro intersezione contenga un insieme non vuoto $S$ entrambi devono contenere $S$. Perciò la funzione di comunalità della congiunzione non normalizzata soddisfa $Q_{\cap}(S)=Q_1(S)Q_2(S)$. Moltiplicando gli spettri di Walsh, il prodotto dei due segni è

$$
(-1)^{|S\cap X|+|S\cap Y|}=(-1)^{|S\cap(X\triangle Y)|}.
$$

Gli atomi che appartengono sia a $X$ sia a $Y$ contribuiscono all'esponente 0 o 2 e non cambiano la parità. Quindi l'antitrasformata del prodotto degli spettri di Walsh dà la distribuzione di massa della differenza simmetrica $X\triangle Y$. Se due evidenze supportano entrambe solo A, l'intersezione è A e la differenza simmetrica è l'insieme vuoto.

```pycon
>>> certain = [0.0, 1.0, 0.0, 0.0]
>>> w = dstz.walsh_hadamard_transform(certain)
>>> dstz.walsh_hadamard_transform(w*w, inverse=True).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> dstz.combine_vectors(certain, certain).tolist()
[0.0, 1.0, 0.0, 0.0]

```

Il primo risultato ha massa 1 sull'insieme vuoto, perché la differenza simmetrica di due insiemi uguali è vuota. `combine_vectors` calcola per impostazione predefinita la congiunzione non normalizzata, quindi il secondo risultato mette tutta la massa su A. Se si modifica la seconda evidenza perché supporti solo B, quale insieme riceve la massa 1 nella differenza simmetrica e quale nell'intersezione? Si prosegua con l'[articolo originale sulla trasformata di Fourier](https://doi.org/10.1016/j.ins.2025.122818), il [codice degli spettri](../../api/math/matrix/spectral.md) e l'[esempio con una griglia più fitta](../matrix.md).

Il costo è che gli spettri riconoscono solo gli insiemi, non ciò che sta dentro un insieme. Le permutazioni $(A,B)$ e $(B,A)$ proiettate sull'insieme di supporto cadono entrambe sulla stessa voce di massa $\{A,B\}$; i percorsi “prima B poi A” e “prima A poi B” danno la stessa voce, quindi conflitto e combinazione non leggono l'ordine. L'unità 21 scrive l'ordine nella codifica e l'unità 22 fa portare giudizi diversi alla stessa struttura di grafo: riprendono esattamente le componenti che qui si perdono.

## 20.4　Risorse correlate {#resources}

Si usi [`hadamard` di SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.hadamard.html) per generare la matrice dei segni di ordine quattro `H = hadamard(4)`. Si dispongano le masse di questo capitolo nel vettore `m` nell'ordine insieme vuoto, A, B, AB, si confronti `H @ m` con il calcolo a mano e si recuperi il vettore originale con `H @ (H @ m) / 4`.

## 20.5　Riferimenti bibliografici {#references}

1. Ruolan Cheng, Yong Deng (2026). [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30). *BELIEF 2026*, 291–299.
2. Ruolan Cheng, Yong Deng (2026). [Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818). *Information Sciences*, 728, 122818.

[Unità successiva　Codifica per permutazioni e decisione di ordinamento](ranking.md) · [Percorso di studio](index.md)
