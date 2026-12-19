# Scegliere gli articoli in base alla domanda

Prima si sceglie una domanda di ricerca, poi si confrontano input, ipotesi e output di due riferimenti. La seconda colonna elenca le domande a cui rispondere durante la lettura approfondita, la terza offre l'esercizio corrispondente o il rimando al testo originale. I titoli dei libri e degli articoli sono abbreviati; i titoli completi e i dati di pubblicazione sono nei [riferimenti](#references) alla fine della pagina. Per i numeri di capitolo e di pagina dell'antologia si consulti la [guida capitolo per capitolo](classics.md). Per cercare dispense, atti di convegno o altre implementazioni si vada a [Corsi e software](#resources).

## Prima tappa: Probabilità inferiori e inferenza statistica

| Riferimento | Domanda di lettura approfondita | Confronto pratico |
| --- | --- | --- |
| [Dempster 1967 · Upper and Lower Probabilities](https://doi.org/10.1214/aoms/1177698950) | Come le due immagini inverse, interna ed esterna, di una mappatura multivalore forniscono limiti di probabilità? | [Costruire masse da quattro registrazioni](bounds.md) |
| [Dempster 1968 · A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x) | Nell'inferenza statistica, quali parti dell'informazione campionaria si possono combinare? | [Confrontare due condizionamenti](conditioning.md) |
| [Shafer 1976 · A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696) | Quali dipendenze legano supporto semplice, pesi, somma ortogonale e raffinamento della cornice? | [Congiunzione](combination.md) e [decomposizione canonica](decomposition.md) |
| [Fagin e Halpern · A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119) | Perché aggiornare una alla volta le probabilità compatibili conserva un intervallo più ampio? | [Calcolare 0,4 e 0,7](conditioning.md) |
| [Walley 1996 · Inferences from Multinomial Data](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x) | Come influiscono la dimensione del campione e la forza della prior sull'intervallo di previsione? | [Lasciare spazio ai candidati con conteggio nullo](possibility.md) |
| [Martin e Liu · Inferential Models](https://arxiv.org/abs/1206.4091) | Come la validità dell'insieme casuale di previsione vincola il supporto di affermazioni errate? | [Derivare una copertura del 90% da un Pl puntuale](bounds.md#calibration) |
| [Martin 2025 · Decision-Theoretic Properties of Possibilistic Inferential Models](https://proceedings.mlr.press/v290/martin25a.html) | Come portare nella valutazione delle azioni i requisiti di affidabilità dell'inferenza? | Calcolare prima la [perdita attesa nel caso peggiore con l'ombrello](decisions.md), poi verificare nel testo originale rispetto a quale riferimento l'integrale di Choquet valuta le azioni |
| [Cuzzolin 2021 · The Geometry of Belief Functions](https://doi.org/10.1007/978-3-030-63153-6_7) | Qual è la differenza tra la posizione di una funzione di credenza nello spazio delle credenze e l'insieme delle distribuzioni che essa ammette nello spazio delle probabilità? | [Elencare i quattro vertici dell'insieme credale](bounds.md#credal-set) |
| [Smets 2005 · Belief Functions on Real Numbers](https://doi.org/10.1016/j.ijar.2005.04.001) | Quali regioni nel piano degli estremi corrispondono a inclusione, intersezione e copertura? | [Integrazione su intervalli](continuous.md) |

**Esempio.** Si supponga che gli estremi di un intervallo casuale soddisfino $0\le l\le r\le1$, con densità congiunta pari a 2. Perché l'intervallo cada interamente nella metà sinistra occorre $0\le l\le r\le1/2$; il dominio di integrazione è un triangolo di area $1/8$, con probabilità $2\times1/8=1/4$. Perché l'intervallo copra il punto medio occorre $0\le l\le1/2\le r\le1$; il dominio di integrazione è un rettangolo di area $1/4$, con probabilità $2\times1/4=1/2$.

## Seconda tappa: Credenza, possibilità e azione

| Riferimento | Domanda di lettura approfondita | Confronto pratico |
| --- | --- | --- |
| [Zadeh 1978 · Fuzzy Sets as a Basis for a Theory of Possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5) | Perché una distribuzione di possibilità valuta le unioni con il massimo? | [Insiemi annidati](possibility.md) |
| [Smets 1993 · Disjunctive Rule and Generalized Bayesian Theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X) | Come il supporto condizionale di un'osservazione sotto ciascuna ipotesi si traduce in elementi focali? | [Costruzione del prodotto delle verosimiglianze](possibility.md) |
| [Smets e Kennes 1994 · The Transferable Belief Model](https://doi.org/10.1016/0004-3702%2894%2990026-4) | Quando conservare la massa dell'insieme vuoto e quando distribuirla agli atomi decisionali? | [Due livelli di giudizio](decisions.md) |
| [Cobb e Shenoy 2006 · Plausibility Transformation](https://doi.org/10.1016/j.ijar.2005.06.008) | Come la normalizzazione degli Pl puntuali modifica i rapporti relativi? | [Confrontare due trasformazioni](decisions.md) |
| [Dubois, Prade e Smets 2008 · A Definition of Subjective Possibility](https://doi.org/10.1016/j.ijar.2007.01.005) | Quando una probabilità puntuale corrisponde a più masse, come scegliere una rappresentazione annidata? | [BetP inversa](../../api/evpiece/decision.md#dstz.evpiece.decision.inverse_pignistic) |
| [Jøsang 2016 · Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1) | Come credenza, massa non assegnata e tasso base determinano insieme la probabilità attesa? | [Modificare il tasso base](deep.md#opinion); per gli operatori di opinione generali leggere il testo originale |
| [Denœux · Decision-Making with Belief Functions](https://arxiv.org/abs/1808.05322) | Quali criteri danno un'azione unica e quali eliminano solo azioni dominate? | [Modificare il costo dell'ombrello](decisions.md) |
| [Denœux · Belief Functions Induced by Random Fuzzy Sets](https://arxiv.org/abs/2004.11638v2) | Come distinguere nello stesso modello aleatorietà e confini concettuali? | [Massimizzare prima o mediare prima](possibility.md#random-fuzzy) |
| [Denœux, BELIEF 2026 · Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3) | Come l'altezza dell'intersezione prodotto modifica la probabilità che una coppia di elementi focali venga estratta? | [Calcolare l'altezza dell'intersezione](possibility.md#random-fuzzy); per i tre schemi di campionamento leggere il testo originale |

## Terza tappa: Conflitto, dipendenza e calcolo

| Riferimento | Domanda di lettura approfondita | Confronto pratico |
| --- | --- | --- |
| [Zadeh · A Simple View of the Dempster-Shafer Theory, ristampa](https://doi.org/10.1142/9789814261302_0033) | Perché un candidato supportato pochissimo da entrambe le parti può ricevere tutta la massa condizionale? | [Un termine compatibile su diecimila](combination.md) |
| [Yager 1987 · New Combination Rules](https://doi.org/10.1016/0020-0255%2887%2990007-7) | Quando il conflitto va all'insieme completo, come la dimensione della cornice influenza la risposta? | [Introdurre un terzo candidato](conflict.md) |
| [Dubois e Prade 1988 · Representation and Combination of Uncertainty](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x) | Come far intersecare le coppie compatibili e conservare un'unione locale per le coppie in conflitto? | [Confrontare dove va il conflitto](conflict.md) |
| [Kennes e Smets · Computational Aspects of the Möbius Transform](https://arxiv.org/abs/1304.1122) | Come l'accumulo lungo un bit binario evita una matrice di trasformazione esplicita? | [Moltiplicazione e inversione](transforms.md) |
| [Smets 2002 · The Application of the Matrix Calculus to Belief Functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X) | Perché la congiunzione moltiplica le somme sui sovrainsiemi e la disgiunzione quelle sui sottoinsiemi? | [Ricalcolare la settima colonna delle due matrici della tabella 10 del manoscritto degli autori](transforms.md#smets-table), poi vedere la [diagonalizzazione matriciale](../matrix.md) |
| [Jousselme, Grenier e Bossé 2001 · A New Distance](https://doi.org/10.1016/S1566-2535%2801%2900026-4) | Come rendere elementi focali distinti ma intersecantesi più vicini di elementi del tutto disgiunti? | [Confrontare rapporto intersezione-unione e distanza](conflict.md#redistribution) |
| [Smarandache e Dezert · Proportional Conflict Redistribution](https://arxiv.org/abs/cs/0408064) | Per restituire un conflitto di una singola coppia a entrambe le parti, quali prodotti vanno conservati nel calcolo? | [PCR5](../../api/evpiece/fusion.md#dstz.evpiece.fusion.pcr5_rule) |
| [Martin e Osswald · Generalization of the PCR Rule](https://arxiv.org/abs/0806.1797) | In un conflitto multi-sorgente, quanto spetta a ciascuna sorgente? | [PCR6 con più sorgenti passate in una volta](conflict.md#redistribution) |
| [Liu 2006 · Analyzing the Degree of Conflict](https://doi.org/10.1016/j.artint.2006.05.002) | Guardando solo la massa dell'insieme vuoto, quali situazioni si confondono? | [Due rapporti identici](conflict.md) |
| [Smets 2007 · Analyzing the Combination of Conflicting Belief Functions](https://doi.org/10.1016/j.inffus.2006.04.003) | Dopo aver osservato un conflitto, quali ipotesi di modellazione meritano di essere riesaminate? | [Riesaminare le sorgenti](lab.md) |
| [Denœux 2008 · Non-distinct Bodies of Evidence](https://doi.org/10.1016/j.artint.2007.05.008) | Quale decomposizione permette a informazioni sovrapposte di contare una sola volta? | [Decomposizione multifattoriale e congiunzione prudente](decomposition.md) |
| [Cheng e Deng · Fourier Transform of Basic Probability Assignment](https://doi.org/10.1016/j.ins.2025.122818) | Quanti contributi di fase di atomi contiene un punto di frequenza? | [Punti di frequenza complessi e inversione](spectral.md#fourier) |
| [Cheng e Deng · Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30) | Perché valori spettrali negativi possono derivare da masse non negative? | [Compilare a mano una tavola dei segni di quattro righe](spectral.md) |
| [Landes e Destercke 2025 · On the Value of Varied Evidence for Imprecise Probabilities](https://proceedings.mlr.press/v290/landes25a.html) | Quando alzare il supporto di un'ipotesi e restringere l'intervallo di probabilità danno valutazioni diverse? | [Confrontare un radar indipendente e un rapporto inoltrato](lab.md); per i controesempi alle due proposizioni leggere il testo originale |
| [Pichon, Landes e Destercke, BELIEF 2026 · The Variety of Evidence Thesis Holds in Evidence Theory](https://doi.org/10.1007/978-3-032-41960-6_33) | Passando al modello evidenziale, come si rappresenta una sorgente parzialmente affidabile? Quale ipotesi cambia la conclusione? | Leggere in coppia con la voce precedente, calcolare prima lo [sconto di affidabilità](conflict.md) |
| [Dezert e Smarandache · An Introduction to DSmT](https://arxiv.org/abs/0903.0279) | Se le proposizioni originali ammettono sovrapposizione, quali intersezioni possono restare non vuote? Quali sono escluse dai vincoli? | [Enumerare gli stati di confezionamento per confrontare](conflict.md#overlap); per la costruzione dell'iper-powerset leggere il testo originale |
| [Shenoy e Shafer · Axioms for Probability and Belief-Function Propagation, edizione dell'antologia](https://doi.org/10.1007/978-3-540-44792-4_20) | Quali proprietà di distributività devono soddisfare i calcoli locali? | [Eliminazione di variabili](networks.md) |
| [Sangalli, Krak e de Campos 2025 · Conservative Inference in Credal Chains](https://proceedings.mlr.press/v290/sangalli25a.html) | Quanto è più ampio l'intervallo conservativo propagando Bel e Pl rispetto alle probabilità compatibili dell'enumerazione diretta della rete? | [Catena a tre variabili](networks.md); per gli algoritmi di approssimazione delle reti credali leggere il testo originale |

## Quarta tappa: Giudizi multi-attributo e rappresentazioni estese {#rule-papers}

| Riferimento | Domanda di lettura approfondita | Confronto pratico |
| --- | --- | --- |
| [Yang et al. 2006 · RIMER](https://doi.org/10.1109/TSMCA.2005.851270) | Cosa determina il grado di attivazione di una regola e cosa determina il suo conseguente? | [Corrispondenza, attivazione e sintesi della base di regole di credenza](reasoning.md#brb) |
| [Yang et al. 2007 · Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606) | Come stimare dai campioni di addestramento i pesi delle regole, i pesi degli attributi e le credenze dei conseguenti? | [Inferire il conseguente dal punteggio degli ordini](reasoning.md#training) |
| [Zhou et al. 2010 · A Sequential Learning Algorithm for Online Constructing Belief-Rule-Based Systems](https://doi.org/10.1016/j.eswa.2009.07.067) | Quando arriva un nuovo campione, conviene aggiungere una regola o modificare una regola esistente? | [Effetto dell'aggiunta ripetuta di una regola](reasoning.md#online) |
| [Chang et al. 2013 · Structure Learning for Belief Rule Base Expert System](https://doi.org/10.1016/j.knosys.2012.10.016) | Quali antecedenti e quali regole vanno conservati? | [Portare a zero il peso di un attributo](reasoning.md#activation); per la ricerca della struttura leggere il testo originale |
| [Liu et al. 2013 · A Novel Belief Rule Base Representation](https://doi.org/10.1016/j.knosys.2013.08.019) | Come far conservare a una singola regola l'incertezza dell'input stesso? | [Antecedenti di BRB classico ed EBRB](reasoning.md#extended) |
| [Yang e Xu 2013 · Evidential Reasoning Rule for Evidence Combination](https://doi.org/10.1016/j.artint.2013.09.003) | Dove entrano rispettivamente importanza e affidabilità? | [Calcolare a mano il caso speciale a due sorgenti](reasoning.md) |
| [Deng · Generalized Evidence Theory](https://doi.org/10.1007/s10489-015-0661-2) | Come esprimere che una risposta esterna alla cornice resta ancora possibile? | [Due origini della stessa tavola](conflict.md#open-world); per la combinazione generalizzata leggere il testo originale |
| [Xiao · Generalization of Dempster–Shafer Theory](https://doi.org/10.1007/s10489-019-01617-y) | Con masse complesse, come si definiscono modulo, fase e conflitto? | [Confrontare l'ordine di somma e modulo](conflict.md#complex); per la combinazione complessa leggere il testo originale |
| [Deng · D Numbers Theory](https://arxiv.org/abs/1405.3175v1) | Quando il supporto è assegnato solo per l'ottanta percento, cosa cancella la normalizzazione? | [Ricalcolare la rappresentazione integrale dell'eq. (17)](conflict.md#d-numbers) |
| [Deng 2022 · Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542) | Quale dei due lati determina l'ordine conservato dall'intersezione? | [Scambiare input sinistro e destro](graphset.md) |
| [Wang, Li e Deng 2024 · A New Orthogonal Sum](https://doi.org/10.1016/j.fss.2024.109034) | Come un conflitto d'ordine produce più risultati candidati? | [Due classifiche invertite](ranking.md) |
| [Cheng et al. 2026 · Rappresentazione tramite matrice di adiacenza delle permutazioni](https://doi.org/10.1016/j.cja.2026.104569) | Come ottenere una classifica da punteggi ripetuti e poi assegnare masse ai candidati? | [Codifica di adiacenza e classifica](ranking.md) |
| [Zhan, Li e Deng 2024 · Random Graph Set, preprint v2](https://arxiv.org/abs/2402.13058v2) | Quali proprietà appartengono a operazioni generiche sui pattern e quali dipendono dall'operatore di grafo scelto? | [Archi diretti e proiezione](graphset.md) e [archi non osservati](graphset.md#partial-graphs) |

## Quinta tappa: Contenuto informativo e conteggio strutturale

| Riferimento | Domanda di lettura approfondita | Confronto pratico |
| --- | --- | --- |
| [Shannon 1948 · A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) | I valori di una variabile casuale sono atomi, elementi focali o stati interni? | [Confrontare i due problemi di campionamento](information.md) |
| [Dubois e Prade 1987 · Measures of Information](https://doi.org/10.1016/0165-0114%2887%2990088-1) | Perché la cardinalità logaritmica media quantifica la non specificità? | [Misura di Hartley ponderata](../../api/math/stat/moment.md#dstz.math.stat.moment.nonspecificity) |
| [Deng 2016 · Deng Entropy](https://doi.org/10.1016/j.chaos.2016.07.014) | Perché un elemento focale di dimensione due corrisponde a tre stati interni non vuoti? | [Calcolare il massimo di due atomi](information.md) |
| [Chen e Deng · Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975) | Contando gli eventi ordinati, come cresce il numero di stati interni? | [Entropia delle permutazioni](../../api/math/stat/moment.md#dstz.math.stat.moment.rps_entropy) |
| [Deng e Deng · Maximum Entropy of Random Permutation Set](https://doi.org/10.1007/s00500-022-07351-x) | Perché eventi di lunghezza diversa ricevono masse diverse nella distribuzione ottimale? | Confrontare l'[eq. (19) del preprint](https://arxiv.org/abs/2203.11941v1) e la [distribuzione a entropia massima](../../api/math/stat/distribution.md#dstz.math.stat.distribution.max_rps_entropy_distribution), provando a [togliere l'ordine](information.md#forget-order) |
| [Zhan et al. 2024 · Generalized Information Entropy and Generalized Information Dimension](https://doi.org/10.1016/j.chaos.2024.114976) | Cambiando la regola di generazione degli eventi interni, quale grandezza del conteggio cambia? | [Derivare il numero di stati e il limite superiore dell'entropia](information.md#maximum); per la dimensione informativa leggere il testo originale |
| [Zhan, He e Deng 2026 · Ternary Coding of Maximum Deng Entropy](https://doi.org/10.1016/j.fss.2026.109913) | Come due livelli di scelta dei sottoinsiemi corrispondono a tre stati di codifica? | [Due tavole di verità](patterns.md#truth) |

## Sesta tappa: Dai vicini più prossimi alle reti neurali

| Riferimento | Domanda di lettura approfondita | Confronto pratico |
| --- | --- | --- |
| [Denœux 1995 · A k-Nearest Neighbor Classification Rule](https://doi.org/10.1109/21.376493) | Quando un vicino di etichetta nota si allontana, quale parte della massa aumenta? | [Spostare il punto di interrogazione](learning.md#knn) |
| [Denœux 2000 · A Neural Network Classifier](https://doi.org/10.1109/3468.833094) | Cosa controllano rispettivamente posizione del prototipo, affidabilità e grado di appartenenza? | [Strato delle masse dei prototipi](../../api/enn.md#dstz.enn.prototype_masses) |
| [Denœux e Masson 2004 · EVCLUS](https://doi.org/10.1109/TSMCB.2002.806496) | Con sole distanze tra oggetti, come si apprende una partizione in insiemi? | Leggere il testo originale e confrontare con i requisiti di input di ECM |
| [Masson e Denœux 2008 · ECM](https://doi.org/10.1016/j.patcog.2007.08.014) | Come competono i costi dei cluster compositi e degli outlier? | [Campione mediano](learning.md) |
| [Sensoy et al. 2018 · Evidential Deep Learning](https://arxiv.org/abs/1806.01768v3) | Una stessa media predetta può provenire da concentrazioni totali diverse? | [Perdita di classificazione](deep.md) |
| [Amini et al. 2020 · Deep Evidential Regression](https://arxiv.org/abs/1910.02600) | La densità predetta determina univocamente le due varianze? | [Fissare la distribuzione di Student t](deep.md) |
| [Tong, Xu e Denœux 2021 · An Evidential Classifier](https://arxiv.org/abs/2103.13549) | Come le caratteristiche neurali passano allo strato dei prototipi e cosa riceve lo strato decisionale? | [Dimensioni dell'output dei prototipi](learning.md) |
| [Han et al. 2021 · Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051) | Come il rapporto tra massa di una singola classe e massa dell'insieme completo semplifica la combinazione? | [Addestramento a sei viste](../learning.md) e [partizione dei dati](../../development/validation.md) |
| [Denœux 2021 · NN-EVCLUS](https://doi.org/10.1016/j.ins.2021.05.011) | Come apprendere dalle relazioni a coppie degli oggetti di addestramento la mappatura verso nuovi oggetti? | Leggere il testo originale e confrontare con il [clustering](learning.md) |
| [Denœux 2022 · Regression Based on Random Fuzzy Numbers](https://doi.org/10.1007/978-3-031-17801-6_6) | Come un numero fuzzy aleatorio descrive insieme posizione centrale e sfumatura? | Leggere il testo originale e confrontare con il [modello normale-inversa-gamma](deep.md) |
| [Shen et al. 2024 · Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160) | Con più dati, la grandezza usata come incertezza del secondo ordine cambia come previsto? | [Stessa media, concentrazioni diverse](deep.md) |
| [Juergens et al. 2024 · Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html) | Le soluzioni di diverse perdite del secondo ordine sono determinate univocamente? | Leggere il testo originale e confrontare con la [decomposizione della varianza predetta](deep.md) |
| [Zhou et al., BELIEF 2026 · Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9) | Se i canali di classificazione sono mutuamente esclusivi, come produce la rete elementi focali sovrapponibili? | [Elementi focali compositi in una classificazione a tre classi](deep.md#power-set); per l'addestramento del Power-Set Network leggere il testo originale |

## Corsi, atti e software {#resources}

La Belief Functions and Applications Society (BFAS) ha reso pubbliche le dispense di tutte le 11 lezioni della scuola BFTA 2025 tenuta a Granada. Scegli la lezione qui sotto nel [programma](https://www.bfasociety.org/BFTA2025/index.html#programme) e scarica il PDF. Gli esercizi della tabella usano DSTZ: si possono fare una volta e poi confrontare con le definizioni delle dispense.

| Cosa si vuole approfondire | Lezione corrispondente | Esercizio da riportare |
| --- | --- | --- |
| Da un'evidenza a più evidenze | Lezione 1 fondamenti, lezione 2 incoerenza, lezione 3 combinazione | Perché la distanza tra [rapporti identici](conflict.md) è zero, mentre il conflitto congiuntivo è 0.5? |
| Come evitare l'enumerazione esaustiva | Lezione 4 modelli grafici, lezione 10 approssimazione | Nella [catena a tre variabili](networks.md), quale passo si può eliminare in modo esatto? Perché il [campionamento ad alto conflitto](sampling.md) può mancare tutte le coppie compatibili? |
| Il significato statistico dei limiti inferiore e superiore | Lezione 5 inferenza statistica, lezione 6 probabilità imprecise | Con i [due condizionamenti](conditioning.md) indica come un nuovo messaggio cambia la proporzione del campione |
| Quando anche la descrizione è sfumata | Lezione 7 insiemi casuali e insiemi fuzzy casuali, lezione 9 teoria dell'evidenza generalizzata | [Scambiare massimo e media](possibility.md#random-fuzzy) e scrivere l'informazione congiunta perduta |
| Addestramento e scelta dell'azione | Lezione 8 decisione, lezione 11 apprendimento automatico evidenziale | [Fissare le probabilità di classificazione](deep.md#view-conflict), cambiando la regola di fusione e la soglia di revisione manuale |

**Seguire i nuovi articoli.** Dagli [incontri passati della BFAS](https://www.bfasociety.org/#conferences) si accede agli atti. Gli [atti di BELIEF 2026](https://doi.org/10.1007/978-3-032-41960-6) di Nanchino raccolgono 39 articoli. Tre voci della tabella qui sopra sono marcate per edizione del convegno; i capitoli sono usciti nell'ottobre 2026 e l'anno di copyright del volume è il 2027. Nel confronto con la [conferenza sulle probabilità imprecise ISIPTA 2025](https://proceedings.mlr.press/v290/), verificare prima come ciascuna parte definisce «indipendenza delle sorgenti» e «affidabilità».

**Calcolare due volte lo stesso numero.** Il [catalogo software della società](https://www.bfasociety.org/#software) raccoglie strumenti come TBM, iBelief, pyds ed evclust. Prendi i due messaggi grezzi dell'[esperimento completo](lab.md): ottieni prima in DSTZ la massa dell'insieme vuoto $K=0.18$, poi cerca `conflict` nel [codice sorgente di pyds](https://github.com/reineking/pyds/blob/30d669c5826366031ae820623e18f0546a3fa3d6/pyds.py). Questa funzione restituisce il peso di conflitto $w=-\ln(1-K)$, qui circa 0.19845. Si può recuperare la massa dell'insieme vuoto con $1-\exp(-w)$. Per condurre propri esperimenti si può scegliere un problema dai [dataset della società](https://www.bfasociety.org/#datasets) o riprendere la partizione dei dati dell'[esperimento a sei viste](../learning.md).

## Estendere il tutorial con un articolo {#extend}

Leggendo un nuovo articolo, confronta prima la sua domanda di ricerca con gli [esperimenti per ramo](index.md#branches) esistenti. Per esempio, scrivendo sia AB sia BA come insiemi, le due registrazioni diventano identiche. Per studiare come l'ordine modifica il supporto, si può partire da questa coppia di registrazioni e calcolare separatamente il [supporto con membri uguali e con ordine compatibile](ranking.md). Se la differenza tra i due supporti nasce dall'ordine, nell'esperimento vanno conservate le permutazioni originali.

Parti da un input calcolabile a mano. Indica chiaramente la cornice, gli indicatori, la posizione delle formule, la versione e l'output da verificare secondo il testo originale. Con lo stesso input fornisci un metodo di confronto, poi cambia una condizione perché i due metodi diano risposte diverse. Per esempio, con solo due atomi mutuamente esclusivi l'unione locale può coincidere proprio con l'insieme completo. Aggiungendo un terzo atomo è facile verificare la differenza tra Yager e Dubois–Prade.

Per le implementazioni esistenti si può seguire l'[uso delle funzioni](../functions/index.md) fino all'[API e al codice sorgente](../../api/index.md). Prima di una verifica tra librerie controlla le [differenze di input e normalizzazione](../coverage.md). Per i metodi ancora da implementare, la [voce di riproduzione degli articoli](../paper.md) permette di indicare l'opera originale e i risultati attesi; le patch candidate devono comunque passare la [revisione sul testo originale e la verifica numerica](../../development/paper.md).

## Riferimenti {#references}

1. A. P. Dempster (1967). [Upper and Lower Probabilities Induced by a Multivalued Mapping](https://doi.org/10.1214/aoms/1177698950). *The Annals of Mathematical Statistics*, 38(2), 325–339.
2. A. P. Dempster (1968). [A Generalization of Bayesian Inference](https://doi.org/10.1111/j.2517-6161.1968.tb00722.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 30(2), 205–232.
3. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
4. Ronald Fagin, Joseph Y. Halpern (1990). [A New Approach to Updating Beliefs](https://arxiv.org/abs/1304.1119). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1119, 2013.
5. Peter Walley (1996). [Inferences from Multinomial Data: Learning About a Bag of Marbles](https://doi.org/10.1111/j.2517-6161.1996.tb02065.x). *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 58(1), 3–34.
6. Ryan Martin, Chuanhai Liu (2012). [Inferential models: A framework for prior-free posterior probabilistic inference](https://arxiv.org/abs/1206.4091). *arXiv*, 1206.4091.
7. Ryan Martin (2025). [Decision-theoretic properties of possibilistic inferential models](https://proceedings.mlr.press/v290/martin25a.html). *Proceedings of Machine Learning Research*, 290, 183–195.
8. Fabio Cuzzolin (2021). [The geometry of belief functions](https://doi.org/10.1007/978-3-030-63153-6_7). *The Geometry of Uncertainty*, 323–349.
9. Philippe Smets (2005). [Belief functions on real numbers](https://doi.org/10.1016/j.ijar.2005.04.001). *International Journal of Approximate Reasoning*, 40(3), 181–223.
10. L. A. Zadeh (1978). [Fuzzy sets as a basis for a theory of possibility](https://doi.org/10.1016/0165-0114%2878%2990029-5). *Fuzzy Sets and Systems*, 1(1), 3–28.
11. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.
12. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
13. Barry R. Cobb, Prakash P. Shenoy (2006). [On the plausibility transformation method for translating belief function models to probability models](https://doi.org/10.1016/j.ijar.2005.06.008). *International Journal of Approximate Reasoning*, 41(3), 314–330.
14. Didier Dubois, Henri Prade, Philippe Smets (2008). [A definition of subjective possibility](https://doi.org/10.1016/j.ijar.2007.01.005). *International Journal of Approximate Reasoning*, 48(2), 352–364.
15. Audun Jøsang (2016). [Subjective Logic](https://doi.org/10.1007/978-3-319-42337-1). *Springer*.
16. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
17. Thierry Denœux (2020). [Belief functions induced by random fuzzy sets: A general framework for representing uncertain and fuzzy evidence](https://arxiv.org/abs/2004.11638v2). *arXiv*, 2004.11638v2.
18. Thierry Denœux (2026). [Monte Carlo Combination of Random Fuzzy Sets](https://doi.org/10.1007/978-3-032-41960-6_3). *BELIEF 2026*, 21–28.
19. Lotfi A. Zadeh (1996). [A Simple View of the Dempster-Shafer Theory of Evidence and its Implication for the Rule of Combination](https://doi.org/10.1142/9789814261302_0033). *Fuzzy Sets, Fuzzy Logic, and Fuzzy Systems*, 674–679.
20. Ronald R. Yager (1987). [On the Dempster-Shafer framework and new combination rules](https://doi.org/10.1016/0020-0255%2887%2990007-7). *Information Sciences*, 41(2), 93–137.
21. Didier Dubois, Henri Prade (1988). [Representation and combination of uncertainty with belief functions and possibility measures](https://doi.org/10.1111/j.1467-8640.1988.tb00279.x). *Computational Intelligence*, 4(3), 244–264.
22. Robert Kennes, Philippe Smets (1990). [Computational Aspects of the Mobius Transform](https://arxiv.org/abs/1304.1122). *Proceedings of the Sixth Conference on Uncertainty in Artificial Intelligence (UAI 1990)*; arXiv:1304.1122, 2013.
23. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
24. Anne-Laure Jousselme, Dominic Grenier, Éloi Bossé (2001). [A new distance between two bodies of evidence](https://doi.org/10.1016/S1566-2535%2801%2900026-4). *Information Fusion*, 2(2), 91–101.
25. Florentin Smarandache, Jean Dezert (2004). [Proportional Conflict Redistribution Rules for Information Fusion](https://arxiv.org/abs/cs/0408064). *arXiv*, cs/0408064.
26. Arnaud Martin, Christophe Osswald (2008). [A new generalization of the proportional conflict redistribution rule stable in terms of decision](https://arxiv.org/abs/0806.1797). *arXiv*, 0806.1797.
27. Weiru Liu (2006). [Analyzing the degree of conflict among belief functions](https://doi.org/10.1016/j.artint.2006.05.002). *Artificial Intelligence*, 170(11), 909–924.
28. Philippe Smets (2007). [Analyzing the combination of conflicting belief functions](https://doi.org/10.1016/j.inffus.2006.04.003). *Information Fusion*, 8(4), 387–412.
29. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.
30. Ruolan Cheng, Yong Deng (2026). [Fourier transform of basic probability assignment](https://doi.org/10.1016/j.ins.2025.122818). *Information Sciences*, 728, 122818.
31. Ruolan Cheng, Yong Deng (2026). [Walsh-Hadamard Transform of Basic Probability Assignment](https://doi.org/10.1007/978-3-032-41960-6_30). *BELIEF 2026*, 291–299.
32. Jürgen Landes, Sébastien Destercke (2025). [On the value of varied evidence for imprecise probabilities](https://proceedings.mlr.press/v290/landes25a.html). *Proceedings of Machine Learning Research*, 290, 169–182.
33. Frédéric Pichon, Jürgen Landes, Sébastien Destercke (2026). [The Variety of Evidence Thesis Holds in Evidence Theory](https://doi.org/10.1007/978-3-032-41960-6_33). *BELIEF 2026*, 319–327.
34. Jean Dezert, Florentin Smarandache (2009). [An introduction to DSmT](https://arxiv.org/abs/0903.0279). *arXiv*, 0903.0279.
35. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
36. Marco Sangalli, Thomas Krak, Cassio de Campos (2025). [Towards conservative inference in credal networks using belief functions: the case of credal chains](https://proceedings.mlr.press/v290/sangalli25a.html). *Proceedings of Machine Learning Research*, 290, 231–241.
37. Jian-Bo Yang et al. (2006). [Belief rule-base inference methodology using the evidential reasoning approach—RIMER](https://doi.org/10.1109/TSMCA.2005.851270). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 36(2), 266–285.
38. Jian-Bo Yang et al. (2007). [Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 37(4), 569–585.
39. Zhi-Jie Zhou et al. (2010). [A sequential learning algorithm for online constructing belief-rule-based systems](https://doi.org/10.1016/j.eswa.2009.07.067). *Expert Systems with Applications*, 37(2), 1790–1799.
40. Leilei Chang et al. (2013). [Structure learning for belief rule base expert system: A comparative study](https://doi.org/10.1016/j.knosys.2012.10.016). *Knowledge-Based Systems*, 39, 159–172.
41. Jun Liu et al. (2013). [A novel belief rule base representation, generation and its inference methodology](https://doi.org/10.1016/j.knosys.2013.08.019). *Knowledge-Based Systems*, 53, 129–141.
42. Jian-Bo Yang, Dong-Ling Xu (2013). [Evidential reasoning rule for evidence combination](https://doi.org/10.1016/j.artint.2013.09.003). *Artificial Intelligence*, 205, 1–29.
43. Yong Deng (2015). [Generalized evidence theory](https://doi.org/10.1007/s10489-015-0661-2). *Applied Intelligence*, 43(3), 530–543.
44. Fuyuan Xiao (2020). [Generalization of Dempster–Shafer theory: A complex mass function](https://doi.org/10.1007/s10489-019-01617-y). *Applied Intelligence*, 50(10), 3266–3275.
45. Yong Deng (2022). [Random Permutation Set](https://doi.org/10.15837/ijccc.2022.1.4542). *International Journal of Computers Communications & Control*, 17(1).
46. Yidan Wang, Zhen Li, Yong Deng (2024). [A new orthogonal sum in Random Permutation Set](https://doi.org/10.1016/j.fss.2024.109034). *Fuzzy Sets and Systems*, 490, 109034.
47. Ruolan Cheng et al. (2026). [Adjacency matrix encoding for random permutation set](https://doi.org/10.1016/j.cja.2026.104569). *Chinese Journal of Aeronautics*, 104569.
48. Tianxiang Zhan, Zhen Li, Yong Deng (2024). [Random Graph Set and Evidence Pattern Reasoning Model](https://arxiv.org/abs/2402.13058v2). *arXiv*, 2402.13058v2.
49. C. E. Shannon (1948). [A Mathematical Theory of Communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal*, 27(3), 379–423.
50. Didier Dubois, Henri Prade (1987). [Properties of measures of information in evidence and possibility theories](https://doi.org/10.1016/0165-0114%2887%2990088-1). *Fuzzy Sets and Systems*, 24(2), 161–182.
51. Yong Deng (2016). [Deng entropy](https://doi.org/10.1016/j.chaos.2016.07.014). *Chaos, Solitons & Fractals*, 91, 549–553.
52. Luyuan Chen, Yong Deng (2024). [Entropy of Random Permutation Set](https://doi.org/10.1080/03610926.2023.2173975). *Communications in Statistics - Theory and Methods*, 53(11), 4127–4146.
53. Jixiang Deng, Yong Deng (2022). [Maximum entropy of random permutation set](https://doi.org/10.1007/s00500-022-07351-x). *Soft Computing*, 26(21), 11265–11275. [arXiv:2203.11941v1](https://arxiv.org/abs/2203.11941v1).
54. Tianxiang Zhan et al. (2024). [Generalized information entropy and generalized information dimension](https://doi.org/10.1016/j.chaos.2024.114976). *Chaos, Solitons & Fractals*, 184, 114976.
55. Tianxiang Zhan, Yuanpeng He, Yong Deng (2026). [Ternary coding of maximum Deng entropy](https://doi.org/10.1016/j.fss.2026.109913). *Fuzzy Sets and Systems*, 539, 109913.
56. T. Denœux (1995). [A k-nearest neighbor classification rule based on Dempster-Shafer theory](https://doi.org/10.1109/21.376493). *IEEE Transactions on Systems, Man, and Cybernetics*, 25(5), 804–813.
57. T. Denœux (2000). [A neural network classifier based on Dempster-Shafer theory](https://doi.org/10.1109/3468.833094). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 30(2), 131–150.
58. T. Denœux, M.-H. Masson (2004). [EVCLUS: Evidential Clustering of Proximity Data](https://doi.org/10.1109/TSMCB.2002.806496). *IEEE Transactions on Systems, Man and Cybernetics, Part B (Cybernetics)*, 34(1), 95–109.
59. Marie-Hélène Masson, T. Denœux (2008). [ECM: An evidential version of the fuzzy c-means algorithm](https://doi.org/10.1016/j.patcog.2007.08.014). *Pattern Recognition*, 41(4), 1384–1397.
60. Murat Sensoy, Lance Kaplan, Melih Kandemir (2018). [Evidential Deep Learning to Quantify Classification Uncertainty](https://arxiv.org/abs/1806.01768v3). *arXiv*, 1806.01768v3.
61. Alexander Amini et al. (2020). [Deep Evidential Regression](https://arxiv.org/abs/1910.02600v2). *arXiv*, 1910.02600v2.
62. Zheng Tong, Philippe Xu, Thierry Denœux (2021). [An evidential classifier based on Dempster-Shafer theory and deep learning](https://arxiv.org/abs/2103.13549). *arXiv*, 2103.13549.
63. Zongbo Han et al. (2021). [Trusted Multi-View Classification](https://arxiv.org/abs/2102.02051v1). *arXiv*, 2102.02051v1.
64. Thierry Denœux (2021). [NN-EVCLUS: Neural network-based evidential clustering](https://doi.org/10.1016/j.ins.2021.05.011). *Information Sciences*, 572, 297–330.
65. Thierry Denœux (2022). [An Evidential Neural Network Model for Regression Based on Random Fuzzy Numbers](https://doi.org/10.1007/978-3-031-17801-6_6). *BELIEF 2022*, 57–66.
66. Maohao Shen et al. (2024). [Are Uncertainty Quantification Capabilities of Evidential Deep Learning a Mirage?](https://arxiv.org/abs/2402.06160). *arXiv*, 2402.06160.
67. Mira Juergens et al. (2024). [Is Epistemic Uncertainty Faithfully Represented by Evidential Deep Learning Methods?](https://proceedings.mlr.press/v235/juergens24a.html). *Proceedings of Machine Learning Research*, 235, 22624–22642.
68. Qianli Zhou et al. (2026). [Deep Learning Uncertainty Quantification with Belief Structure](https://doi.org/10.1007/978-3-032-41960-6_9). *BELIEF 2026*, 82–92.
69. Thierry Denœux, Anne-Laure Jousselme, Zhi-Gang Su (eds.) (2027). [Belief Functions: Theory and Applications](https://doi.org/10.1007/978-3-032-41960-6). *BELIEF 2026*, Springer.
70. ISIPTA (2025). [Proceedings of the Fourteenth International Symposium on Imprecise Probabilities: Theories and Applications](https://proceedings.mlr.press/v290/). *Proceedings of Machine Learning Research*, 290.
71. Deng, Y. (2014). [D numbers theory: a generalization of Dempster-Shafer evidence theory](https://arxiv.org/abs/1405.3175v1). *arXiv*, 1405.3175v1.

[Percorso di apprendimento](index.md) · [Linee di ricerca](traditions.md) · [Guida capitolo per capitolo dell'antologia](classics.md)
