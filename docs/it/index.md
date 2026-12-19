---
title: Documentazione e tutorial della libreria Python
image: assets/weather.png
---

# ![ZTX Tech](assets/dstz.png) DSTZ Teoria dell'evidenza {#dstz .dstz-title}

[![Python 3.9+](assets/python.png)](guides/index.md)
[![Package on PyPI](assets/package.png)](https://pypi.org/project/dstz/)
[![MIT License](assets/license.png)](https://github.com/ztxtech/dstz/blob/main/LICENSE)
[![Source on GitHub](assets/source.png)](https://github.com/ztxtech/dstz)
{: .dstz-badges }

Una stazione meteorologica ha evidenza 0.42 a favore della pioggia e 0.18 a favore della non pioggia, mentre il restante 0.40 non distingue ancora tra i due esiti. Come conservare questa informazione? Quando un altro dispositivo dà il giudizio opposto, come calcolare il conflitto?

[![Stazione meteorologica con 0.42 per la pioggia, 0.40 per entrambi gli esiti e 0.18 per la non pioggia](assets/weather.png){ .lesson-figure }](assets/weather.png)

Si parte da [una previsione del tempo](guides/evidence.md), si usa DSTZ in Python per calcolare l'intervallo di credenza, si confronta la [regola di combinazione delle evidenze di Dempster–Shafer](guides/tutorial/combination.md) e poi si traccia il risultato. Si possono anche usare [insiemi di permutazioni casuali e insiemi di grafi casuali](guides/tutorial/graphset.md) per conservare ordine e connessioni, oppure l'[apprendimento profondo dell'evidenza](guides/tutorial/deep.md) per stimare l'incertezza della previsione.

Per uno studio sistematico si può partire da [Imparare la teoria dell'evidenza](guides/tutorial/index.md). Prima si spiega che differenza c'è tra due record che riportano entrambi una probabilità di pioggia del 50%, poi si segue l'esempio fino all'implementazione delle funzioni. Infine nell'[esperimento di consegna](guides/tutorial/lab.md) si trova un messaggio ripetuto che cambia la decisione.

Nella [biblioteca dei metodi della teoria dell'evidenza](https://ztxtech.github.io/dstz/it/) si cercano gli algoritmi per paper o per nome di funzione, si consultano figure e tabelle originali, derivazioni matematiche e implementazioni delle funzioni, e si copiano esempi Python e test. Si può provare a partire dalla [classificazione con apprendimento profondo dell'evidenza](https://ztxtech.github.io/dstz/it/#method/edl), selezionare predecessori, successori e tag simili nel [grafico dei legami tra paper](https://ztxtech.github.io/dstz/it/#map/edl) e confrontare paper classici e recenti nelle diverse direzioni. Si può anche sfogliare la [cronologia per tag](https://ztxtech.github.io/dstz/it/#map/all) o cercare nella [biblioteca di paper aggiornata ogni giorno](https://ztxtech.github.io/dstz/it/#papers).

| Ingresso | Cosa si trova qui |
| --- | --- |
| [Tutorial](guides/tutorial/index.md) | Seguire gli esercizi di *Imparare la teoria dell'evidenza*, ricostruire i [filoni di ricerca](guides/tutorial/traditions.md), consultare i [30 capitoli della raccolta classica](guides/tutorial/classics.md) e i [paper tematici](guides/tutorial/papers.md) |
| [Documentazione d'uso](guides/index.md) | Installazione e avvio rapido, oppure [cercare le funzioni per attività](guides/functions/index.md) per vedere come preparare gli input, scegliere le opzioni e leggere gli output |
| [API](api/index.md) | Consultare per modulo firme delle funzioni, parametri, valori restituiti, eccezioni ed esempi di chiamata |
| [Documentazione per sviluppatori](development/index.md) | Stratificazione del codice, estensione dei backend, provenienza degli algoritmi, esperimenti di riproduzione, test e manutenzione della documentazione |
