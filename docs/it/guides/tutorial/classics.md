# Guida capitolo per capitolo alla raccolta classica

*Classic Works of the Dempster-Shafer Theory of Belief Functions*, pubblicato da Springer nel 2008, raccoglie un'introduzione e 29 contributi selezionati. Il catalogo dell'editore indica Roland R. Yager e Liping Liu come curatori, mentre le intestazioni d'autore dei capitoli 1, 11 e 24 usano Ronald R. Yager. Per cercare i lavori di una persona si può usare la firma riportata nei capitoli. [Catalogo dell'editore](https://link.springer.com/book/10.1007/978-3-540-44792-4) · [Firma dell'introduzione](https://doi.org/10.1007/978-3-540-44792-4_1)

Per una prima lettura si possono seguire i capitoli 3, 5, 14, 25, 28 e 29 in quest'ordine. Prendendo come esempio le [registrazioni della stazione meteorologica](bounds.md), per ogni capitolo annotare gli oggetti trattati, le ipotesi introdotte e i risultati calcolati. Per esempio, nel record il 40% non distingue pioggia e sereno. Quando si studia la rappresentazione, occorre dire a quale insieme appartiene quella massa. Quando si studiano le decisioni, occorre dire come essa entra nella perdita attesa di un'azione. Alla fine si legge il capitolo 1 per ricostruire i legami storici tra queste questioni.

La tabella seguente segue i numeri dei capitoli della raccolta e le pagine nel volume. I link portano a ciascun capitolo e i titoli brevi suggeriscono un angolo di lettura. Per cercare le pubblicazioni originali e le ricerche successive si veda la [bibliografia tematica](papers.md). Gli esempi negli esercizi sono stati progettati appositamente per questo tutorial. Quando si studia la decomposizione delle funzioni di credenza, si può prima usare l'[esercizio sul conflitto interno](decomposition.md#internal) del capitolo 15 per distinguere massa del conflitto e peso del conflitto, poi tornare alla [decomposizione canonica](decomposition.md) per controllare i fattori prima e dopo la normalizzazione.

## Probabilità, insiemi casuali e funzioni di credenza

| Capitolo e pagine | Autori e titolo breve | Cosa chiedersi durante la lettura | Esercizio di confronto |
| --- | --- | --- | --- |
| [1 · 1–34](https://doi.org/10.1007/978-3-540-44792-4_1) | Liu, Yager　Introduzione | Perché i curatori collocano nella stessa opera l'inferenza statistica, l'intelligenza artificiale e la decisione? | [Due probabilità puntuali identiche](index.md) |
| [2 · 35–56](https://doi.org/10.1007/978-3-540-44792-4_2) | Dempster　Inferenza a posteriori dai campioni | Quali vincoli forniscono i campioni e quali scelte restano a chi inferisce? | [Dalle osservazioni ai parametri](inference.md) |
| [3 · 57–72](https://doi.org/10.1007/978-3-540-44792-4_3) | Dempster　Applicazioni plurivalori | Quali due eventi dello spazio di probabilità originario inducono rispettivamente il limite inferiore e quello superiore? | [Tre tipi di record](bounds.md) |
| [4 · 73–104](https://doi.org/10.1007/978-3-540-44792-4_4) | Dempster　Generalizzazione dell'inferenza bayesiana | Quando tutta la massa cade su singoletti, perché si recupera una probabilità additiva? | [Prior e due osservazioni](inference.md) |
| [5 · 105–116](https://doi.org/10.1007/978-3-540-44792-4_5) | Nguyen　Insiemi casuali | La casualità sta nell'insieme o in un punto dell'insieme? | [Probabilità compatibili](bounds.md) |
| [6 · 117–182](https://doi.org/10.1007/978-3-540-44792-4_6) | Shafer　Bernoulli e Lambert | Perché le prime questioni di supporto toccarono l'additività? | [Sapere una disgiunzione e sapere separatamente](hints.md#knowledge) |
| [7 · 183–196](https://doi.org/10.1007/978-3-540-44792-4_7) | Shafer　Assegnazione di probabilità | Come si risale dal supporto di un evento alla sua evidenza? | [Massa e fiducia](transforms.md) |
| [8 · 197–216](https://doi.org/10.1007/978-3-540-44792-4_8) | Barnett　Metodi di calcolo | Quale struttura dell'evidenza permette di enumerare meno insiemi? | [Accumulo lungo le catene degli antenati](hierarchy.md) |
| [9 · 217–264](https://doi.org/10.1007/978-3-540-44792-4_9) | Shafer　Costruire probabilità | Per la stessa informazione, quali giudizi richiede ciascuna costruzione di un modello di probabilità diverso? | [Tre costruzioni con la stessa verosimiglianza](inference.md#coupling) |
| [10 · 265–290](https://doi.org/10.1007/978-3-540-44792-4_10) | Shafer　Modelli parametrici | Dato il modello di osservazione, come si rappresenta il supporto per i parametri? | [Il modello parametrico di una macchina](inference.md) |

**Discussione di gruppo.** Riunire le registrazioni di osservazione munite di numero di strumento in una tavola delle masse. Calcolare Bel e Pl separatamente dai record grezzi e dalla tavola delle masse, e confrontare i due gruppi di risultati. Se due osservazioni provengono dallo stesso strumento, quali campi permettono ancora di riconoscere la loro origine dopo l'aggregazione? Spiegare quali informazioni vanno conservate prima della fusione.

## Calcolo, conflitto e rappresentazione della conoscenza

| Capitolo e pagine | Autori e titolo breve | Cosa chiedersi durante la lettura | Esercizio di confronto |
| --- | --- | --- | --- |
| [11 · 291–310](https://doi.org/10.1007/978-3-540-44792-4_11) | Yager　Entropia e specificità | Quando il supporto si concentra su un insieme grande, quale tipo di incertezza rimane? | [Due ordinamenti di entropia](information.md) |
| [12 · 311–344](https://doi.org/10.1007/978-3-540-44792-4_12) | Gordon, Shortliffe　Spazi di ipotesi gerarchici | Se si ammettono solo i nodi dell'albero, l'intersezione cade ancora nell'albero? | [Albero di ipotesi chiuso rispetto all'intersezione](hierarchy.md) |
| [13 · 345–374](https://doi.org/10.1007/978-3-540-44792-4_13) | Shafer, Tversky　Linguaggi e disegni per il giudizio | Cambiando il modo di interrogare l'esperto, si ottengono risposte della stessa granularità? | [Un questionario che ammette una sola stazione](hints.md#knowledge) |
| [14 · 375–410](https://doi.org/10.1007/978-3-540-44792-4_14) | Dubois, Prade　Una lettura insiemistica | Quali relazioni tra insiemi rendono sufficiente un contorno di soli singoletti per descrivere un evento congiunto? | [Tre contorni identici](possibility.md) |
| [15 · 411–418](https://doi.org/10.1007/978-3-540-44792-4_15) | N. L. Zhang　Pesi dell'evidenza e conflitto interno | Come si distinguono il conflitto all'interno di una funzione di supporto e il disaccordo tra due fonti? | [Peso del conflitto interno da due supporti semplici](decomposition.md#internal) |
| [16 · 419–434](https://doi.org/10.1007/978-3-540-44792-4_16) | Lowrance, Garvey, Strat　Sistemi di ragionamento evidenziale | Dopo aver registrato separatamente fonti, ipotesi e relazioni, quali errori diventano più facili da localizzare? | [Rintracciare una ricevuta di consegna](hints.md#audit) |
| [17 · 435–448](https://doi.org/10.1007/978-3-540-44792-4_17) | Ruspini　Logica epistemica | Che differenza c'è tra «sapere A o B» e «sapere A, oppure sapere B»? | [Ambito di un operatore di conoscenza](hints.md#knowledge) |
| [18 · 449–476](https://doi.org/10.1007/978-3-540-44792-4_18) | Shafer, Logan　Combinazione di evidenza gerarchica | Come riducono i vincoli ad albero i risultati intermedi da conservare? | [Congiunzione esatta sull'albero e controesempio tra regioni](hierarchy.md) |
| [19 · 477–498](https://doi.org/10.1007/978-3-540-44792-4_19) | Chateauneuf, Jaffray　Inversione di Möbius | A quali condizioni una tavola monotona dei limiti inferiori si inverte in masse non negative? | [Controesempio con massa negativa](transforms.md) |
| [20 · 499–528](https://doi.org/10.1007/978-3-540-44792-4_20) | Shenoy, Shafer　Assiomi di propagazione | Quali condizioni algebriche rendono equivalente eliminare prima localmente e proiettare alla fine? | [Inferenza a tre variabili](networks.md) |

**Discussione di gruppo.** Disegnare un piccolo esempio per le «ipotesi gerarchiche» dei capitoli 12 e 18 e per i «fattori locali che condividono variabili» del capitolo 20. Poi confrontare con l'[insieme di grafi casuali](graphset.md). I nodi del grafo rappresentano ipotesi, variabili o entità osservate?

## Estensioni, decisioni e apprendimento dai dati

| Capitolo e pagine | Autori e titolo breve | Cosa chiedersi durante la lettura | Esercizio di confronto |
| --- | --- | --- | --- |
| [21 · 529–554](https://doi.org/10.1007/978-3-540-44792-4_21) | Yen　Elementi focali sfocati | Cosa descrivono rispettivamente il grado di appartenenza di «temperatura alta» e la massa proveniente dalla fonte di osservazione? | [Sfocato e casuale](possibility.md#random-fuzzy) |
| [22 · 555–576](https://doi.org/10.1007/978-3-540-44792-4_22) | Jaffray　Aggiornamento bayesiano | Quale intervallo si ottiene aggiornando una per una le probabilità compatibili? | [Filtrare i campioni consegnati](conditioning.md) |
| [23 · 577–618](https://doi.org/10.1007/978-3-540-44792-4_23) | Srivastava, Shafer　Rischio di revisione | Se due rapporti condividono un record a monte, dove va segnalato? | [Calcolo del rischio per due giustificativi](hints.md#audit) |
| [24 · 619–632](https://doi.org/10.1007/978-3-540-44792-4_24) | Yager　Decisione in condizioni di incertezza | Come cambia la scelta l'atteggiamento del decisore verso il caso peggiore? | [Costo dell'ombrello](decisions.md) |
| [25 · 633–664](https://doi.org/10.1007/978-3-540-44792-4_25) | Smets　Disgiunzione e bayesiano generalizzato | Date le probabilità di osservazione sotto ciascuna ipotesi, da quale tipo di evento proviene il termine dell'insieme vuoto? | [Disgiunzione e congiunzione](combination.md#_1) · [Selezionati ed esclusi](possibility.md#_2) |
| [26 · 665–681](https://doi.org/10.1007/978-3-540-44792-4_26) | Kohlas, Monney　Modelli di indizi | Come limita le risposte possibili un mondo ipotetico dotato di probabilità? | [Stato dell'apparecchio e risposte compatibili](hints.md) |
| [27 · 683–692](https://doi.org/10.1007/978-3-540-44792-4_27) | Rogova　Più classificatori a rete | Quale passo interpreta l'uscita della rete come evidenza combinabile? | [Combinazione di riconoscitori di caratteri e confronto con le viste multiple moderne](deep.md#classifiers) |
| [28 · 693–736](https://doi.org/10.1007/978-3-540-44792-4_28) | Smets, Kennes　Modello di credenza trasferibile | A quale livello si conserva l'insieme vuoto e a quale si inizia a tariffare l'azione? | [BetP](decisions.md) |
| [29 · 737–760](https://doi.org/10.1007/978-3-540-44792-4_29) | Denœux　Classificazione dei vicini | La distanza tra i vicini e il campione da classificare cambia quale parte della massa? | [Scegliere i vicini per punto di query](learning.md#knn) |
| [30 · 761–786](https://doi.org/10.1007/978-3-540-44792-4_30) | Dempster　Inferenza statistica logicista | Tornando al capitolo 2, che ruolo svolgono campioni, incognite e vincoli logici? | [Campioni, numeri casuali ausiliari e vincoli logici](inference.md) |

**Confronto tra epoche.** Dopo aver letto i capitoli 27 e 29, confrontare la [rete di prototipi](learning.md) e la [classificazione Dirichlet](deep.md) per segnale di addestramento, forma dell'uscita, oggetto dell'assegnazione di massa e ipotesi di fusione. Per confrontare le prestazioni di classificazione si usino la stessa partizione dei dati, la stessa definizione delle classi e la stessa metrica di valutazione. Si conservi la rappresentazione d'uscita propria di ciascun metodo e si spieghi come ricavarne la previsione di classe.

## Risorse correlate {#resources}

Le [lezioni pubbliche della società](papers.md#resources) riportano i temi di ogni lezione e gli esercizi abbinati. Quando si arriva agli assiomi di propagazione del capitolo 20, si può prima disegnare la catena a tre variabili con il modello grafico della lezione 4, poi tornare al libro per trovare le condizioni da cui dipende l'eliminazione.

## Riferimenti bibliografici {#references}

1. Roland R. Yager, Liping Liu (eds.) (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4). *Springer*.
2. Liping Liu, Ronald R. Yager (2008). [Classic Works of the Dempster-Shafer Theory of Belief Functions: An Introduction](https://doi.org/10.1007/978-3-540-44792-4_1). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 1–34.
3. Arthur P. Dempster (2008). [New Methods for Reasoning Towards Posterior Distributions Based on Sample Data](https://doi.org/10.1007/978-3-540-44792-4_2). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 35–56.
4. Arthur P. Dempster (2008). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1007/978-3-540-44792-4_3). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 57–72.
5. Arthur P. Dempster (2008). [A Generalization of Bayesian Inference](https://doi.org/10.1007/978-3-540-44792-4_4). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 73–104.
6. Hung T. Nguyen (2008). [On Random Sets and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_5). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 105–116.
7. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
8. Glenn Shafer (2008). [Allocations of Probability](https://doi.org/10.1007/978-3-540-44792-4_7). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 183–196.
9. Jeffrey A. Barnett (2008). [Computational Methods for A Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_8). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 197–216.
10. Glenn Shafer (2008). [Constructive Probability](https://doi.org/10.1007/978-3-540-44792-4_9). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 217–264.
11. Glenn Shafer (2008). [Belief Functions and Parametric Models](https://doi.org/10.1007/978-3-540-44792-4_10). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 265–290.
12. Ronald R. Yager (2008). [Entropy and Specificity in a Mathematical Theory of Evidence](https://doi.org/10.1007/978-3-540-44792-4_11). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 291–310.
13. Jean Gordon, Edward H. Shortliffe (2008). [A Method for Managing Evidential Reasoning in a Hierarchical Hypothesis Space](https://doi.org/10.1007/978-3-540-44792-4_12). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 311–344.
14. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
15. Didier Dubois, Henri Prade (2008). [A Set-Theoretic View of Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_14). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 375–410.
16. Nevin L. Zhang (2008). [Weights of Evidence and Internal Conflict for Support Functions](https://doi.org/10.1007/978-3-540-44792-4_15). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 411–418.
17. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
18. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
19. Glenn Shafer, Roger Logan (2008). [Implementing Dempster’s Rule for Hierarchical Evidence](https://doi.org/10.1007/978-3-540-44792-4_18). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 449–476.
20. Alain Chateauneuf, Jean-Yves Jaffray (2008). [Some Characterizations of Lower Probabilities and Other Monotone Capacities through the use of Möbius Inversion](https://doi.org/10.1007/978-3-540-44792-4_19). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 477–498.
21. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
22. John Yen (2008). [Generalizing the Dempster–Shafer Theory to Fuzzy Sets](https://doi.org/10.1007/978-3-540-44792-4_21). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 529–554.
23. Jean-Yves Jaffray (2008). [Bayesian Updating and Belief Functions](https://doi.org/10.1007/978-3-540-44792-4_22). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 555–576.
24. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.
25. Ronald R. Yager (2008). [Decision Making Under Dempster–Shafer Uncertainties](https://doi.org/10.1007/978-3-540-44792-4_24). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 619–632.
26. Philippe Smets (2008). [Belief Functions: The Disjunctive Rule of Combination and the Generalized Bayesian Theorem](https://doi.org/10.1007/978-3-540-44792-4_25). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 633–664.
27. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
28. Galina Rogova (2008). [Combining the Results of Several Neural Network Classifiers](https://doi.org/10.1007/978-3-540-44792-4_27). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 683–692.
29. Philippe Smets, Robert Kennes (2008). [The Transferable Belief Model](https://doi.org/10.1007/978-3-540-44792-4_28). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 693–736.
30. Thierry Denœux (2008). [A k-Nearest Neighbor Classification Rule Based on Dempster-Shafer Theory](https://doi.org/10.1007/978-3-540-44792-4_29). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 737–760.
31. Arthur P. Dempster (2008). [Logicist Statistics II: Inference](https://doi.org/10.1007/978-3-540-44792-4_30). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 761–786.

[Bibliografia tematica](papers.md) · [Filoni di ricerca](traditions.md) · [Percorso di studio](index.md)
