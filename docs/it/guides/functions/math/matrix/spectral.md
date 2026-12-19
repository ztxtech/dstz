# Calcola e inverti spettri di Fourier e Walsh–Hadamard

[`dstz.math.matrix.spectral` API](../../../../api/math/matrix/spectral.md)

## Osserva la risposta di un'assegnazione in più punti di frequenza {#usage-dstz.math.matrix.spectral.fourier_transform}

[`fourier_transform` · Vedi principio e parametri](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.fourier_transform)

Assegna a ogni atomo una frequenza angolare nell'ordine del quadro. L'esempio legge prima la massa totale all'origine, poi porta la prima frequenza a π: a quel punto tutte le masse che contengono il primo atomo cambiano segno. Per esaminare un lotto di masse sulla stessa serie di frequenze, aggiungi all'array di masse un asse di frequenza di lunghezza uno.

```pycon
>>> from math import pi
>>> from dstz.math.matrix.spectral import fourier_transform
>>> spectrum = fourier_transform([0, .4, .3, .3], [[0, 0], [pi, 0]])
>>> spectrum.real.round(6).tolist()
[1.0, -0.4]

```

## Recupera la massa di ciascun elemento focale da campioni complessi {#usage-dstz.math.matrix.spectral.inverse_fourier_transform}

[`inverse_fourier_transform` · Vedi principio e parametri](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.inverse_fourier_transform)

Disponi gli assi di frequenza nell'ordine del quadro, facendo partire ogni asse da zero e omettendo alla fine il campione 2π ripetuto. I quattro punti di frequenza dell'esempio distano π/2. Se ogni asse usa solo zero e π ed è già appiattito nell'ordine degli indici dei sottoinsiemi, chiama `walsh_hadamard_transform` sullo spettro reale con `inverse=True`.

```pycon
>>> from dstz.math.matrix.spectral import inverse_fourier_transform
>>> inverse_fourier_transform([1, .25-.75j, -.5, .25+.75j], 1).tolist()
[0.25, 0.75]

```

## Calcola in una volta tutti i punti di frequenza fatti di zero e π {#usage-dstz.math.matrix.spectral.walsh_hadamard_transform}

[`walsh_hadamard_transform` · Vedi principio e parametri](../../../../api/math/matrix/spectral.md#dstz.math.matrix.spectral.walsh_hadamard_transform)

Disponi le masse nell'ordine degli indici dei sottoinsiemi; lo stesso indice nel valore restituito indica quali atomi hanno frequenza π. Nell'esempio il valore spettrale del primo atomo è negativo perché la massa che lo contiene è 0.8. In fase di inversione conserva i valori negativi e la voce di indice zero.

```pycon
>>> from dstz.math.matrix.spectral import walsh_hadamard_transform
>>> spectrum = walsh_hadamard_transform([0, .3, .2, .5])
>>> spectrum.round(6).tolist()
[1.0, -0.6, -0.4, 0.0]
>>> walsh_hadamard_transform(spectrum, inverse=True).round(6).tolist()
[0.0, 0.3, 0.2, 0.5]

```
