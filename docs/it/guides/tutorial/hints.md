# 16　Modelli di indizi, logica epistemica e audit

!!! abstract "Punti chiave del capitolo"
    - **Problema**: La corrispondenza tra una lettura e l'insieme delle risposte dipende dallo stato del dispositivo; come registrare come massa questa corrispondenza condizionata da ipotesi?
    - **Guida**: A quale insieme di risposte corrisponde una lettura sotto una data ipotesi sul dispositivo? Sapere che si è nel settore nord permette di dedurre la stazione concreta? Quando due attestazioni della stessa origine vengono trattate come due evidenze indipendenti, il rischio di audit viene sovrastimato o sottostimato?
    - **Metodo**: Registrare terne (ipotesi, probabilità, insieme di risposte compatibile) e sommare le probabilità per lo stesso insieme di risposte; scrivere la logica epistemica come $\operatorname{Bel}(E)=P(K(E))$.
    - **Confini**: Sia le probabilità degli stati sia le relazioni di compatibilità vanno registrate a parte; le fonti si deduplicano per nome, quindi una copia rinominata della stessa origine non viene individuata.

**Struttura del capitolo**

```mermaid
mindmap
  root((Modelli di indizi, logica epistemica e audit))
    16.1 Modelli di indizi
      Ipotesi con relazioni di compatibilità
      Sommare le probabilità per insieme di risposte
    16.2 Logica epistemica
      Sapere A o B
      Sapere quale dei due
    16.3 Rischio di audit
      Moltiplicare attestazioni indipendenti
      La copia conta una volta sola
    Confini e costi
      La registrazione è un'ipotesi aggiuntiva
      Deduplicare solo a parità di nome
```

### Riepilogo del materiale precedente

L'unità 1 riconduceva ogni record a un insieme candidato tramite la mappatura a più valori $\Gamma$, sommava le probabilità dei record che cadono sullo stesso insieme ottenendo la massa $m(B)=P\{s:\Gamma(s)=B\}$, sommava le masse interamente contenute in un evento per il limite inferiore e quelle che intersecano l'evento per il limite superiore; il record della pioggia si leggeva così come 0.42 e 0.82. L'unità 4 moltiplicava a coppie due rapporti e li raggruppava per intersezione, dividendo i termini non vuoti per $1-K$. L'unità 15 scriveva le osservazioni di due macchine come quattro valori equiprobabili dello stesso numero casuale latente $U\in\{1,2,3,4\}$; dopo aver osservato A tratteneva solo i valori compatibili 1, 2 e 3 e li normalizzava in modo equiprobabile, ottenendo $\operatorname{Bel}(\{nuovo\})=2/3$ e $\operatorname{Pl}(\{nuovo\})=1$.

Tutti questi calcoli trattavano la lettura direttamente come etichetta: qualunque insieme fosse letto riceveva la massa, e la corrispondenza tra letture e insiemi di risposte era data in anticipo. L'unità 15 presupponeva che la lettura identificasse direttamente la destinazione reale. Quando la lettura passa attraverso un dispositivo, la stessa lettura può corrispondere a insiemi di risposte diversi a seconda che il dispositivo funzioni o sia bloccato, e la probabilità dello stato bloccato non aveva posto nella tavola. I precedenti Bel e Pl accumulavano soltanto massa, senza chiedersi da quante attestazioni provenisse. Questo capitolo registra prima stati del dispositivo e relazioni di compatibilità in un modello di indizi, poi affronta la duplicazione delle fonti nell'audit.

### Limiti precedenti

- **La lettura trattata come evidenza**: nelle unità da 1 a 15 la massa si registrava sull'insieme indicato dall'etichetta (la mappatura a più valori dell'unità 1, l'intersezione a coppie dell'unità 4) e la corrispondenza tra letture e stati era considerata nota.
- **Lo 0.2 non ha posto**: quando si legge “settore nord”, le probabilità dello stato normale e di quello bloccato sono 0.8 e 0.2; registrare direttamente la lettura come massa 1 su $\{A,B\}$ fa salire $\operatorname{Bel}(\text{settore nord})$ da 0.8 a 1, senza lasciare un posto separato allo 0.2 dello stato bloccato.
- **Due tipi di sapere confusi**: registrando 0.8 su $\{A,B\}$ si ha $\operatorname{Bel}(\{A,B\})=0.8$ mentre $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$; se si suddivide 0.8 in 0.4 per A e 0.4 per B, allora $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0.4$ mentre $\operatorname{Bel}(\{A,B\})$ resta 0.8. Guardando solo $\operatorname{Bel}(\{A,B\})$ non si distinguono queste due registrazioni; serve $K(E)$ per distinguere “si può determinare che è dentro $\{A,B\}$” da “si può determinare quale dei due è”.
- **L'origine non viene chiesta**: Bel e Pl accumulano solo massa; se due attestazioni provengono dalla stessa origine, moltiplicare due volte lo stesso 0.2 abbassa il rischio da 0.2 a 0.04 senza fondamento.

### Intuizioni di questa unità

- **Registrazione**: il modello di indizi (16.1) scrive un'evidenza come un insieme di ipotesi con probabilità, ciascuna accompagnata da una relazione di compatibilità $\Gamma$ che la porta a un insieme di risposte ammesso.
- **La massa nasce da una somma**: la massa non è più la quantità registrata in origine, ma la somma delle probabilità delle ipotesi corrispondenti allo stesso insieme di risposte; lo stato normale 0.8 corrisponde a $\{A,B\}$, quello bloccato 0.2 a $\{A,B,C\}$; la lettura decide prima quali stati registrare, poi la massa si aggrega per insieme di risposte compatibile, senza prendere direttamente come elemento focale l'insieme corrispondente alla lettura.
- **Lettura**: $K(E)=\{s:\Gamma(s)\subseteq E\}$ è l'insieme delle ipotesi sotto cui si può determinare $E$, quindi $\operatorname{Bel}(E)=P(K(E))$; $\Gamma(\text{normale})=\{A,B\}$ è contenuto nel settore nord, da cui $\operatorname{Bel}(\text{settore nord})=0.8$, mentre non è contenuto né in $\{A\}$ né in $\{B\}$, da cui $\operatorname{Bel}(A)=\operatorname{Bel}(B)=0$.
- **Suddivisione nella registrazione**: 16.2 assegna tutto lo 0.8 del settore nord ad A, facendo salire `bel(a)` da 0 a 0.8; l'incremento deriva interamente dall'ipotesi aggiuntiva introdotta nella registrazione.
- **Audit**: si guarda solo l'origine della massa, senza passare da $\Gamma$; due attestazioni indipendenti lasciano ciascuna 0.2 all'insieme completo, e la parte ancora compatibile dopo l'intersezione è $0.2\times0.2=0.04$. Una copia si sovrappone nell'origine e conta una volta sola, lasciando l'indicatore a 0.2 (16.3).

!!! important "Formula chiave"
    $$\operatorname{Bel}(E)=P(K(E)),\qquad K(E)=\{s:\Gamma(s)\subseteq E\}$$

### Confini e costi

- **Onere della registrazione**: per calcolare 0.8 occorre sia la quota di ciascuno stato sia quali risposte ciascuno stato ammette; le sole probabilità degli stati non bastano (16.1).
- **Ogni registrazione è un'ipotesi**: se invece si forza lo 0.8 del settore nord a suddividersi su singole stazioni, $\operatorname{Bel}(\text{settore nord})$ resta 0.8 in entrambe le registrazioni, ma $\operatorname{Bel}(A)$ passa da 0 a 0.8 (16.2).
- **Origine**: la deduplicazione di 16.3 avviene per nome della fonte; nomi uguali valgono come una sola fonte. Attestazioni della stessa origine con nomi diversi, come una scheda di inventario copiata da una ricevuta, richiedono ancora una traccia manuale.
- **Scala**: aggiungendo dispositivi uno alla volta, stati e insiemi di risposte si combinano e gli elementi focali crescono rapidamente con il numero di variabili; il capitolo successivo comprime questa crescita con ipotesi gerarchiche.

!!! warning "Errore frequente"
    Trattare la lettura “settore nord” direttamente come evidenza sulla stazione equivale a dare per scontato prima che il dispositivo funzioni, e $\operatorname{Bel}(\text{settore nord})$ sale da 0.8 a 1; la massa 0.2 dello stato bloccato deve avere un posto nella tavola.
## 16.1　Ricavare la massa dell'insieme di stazioni dagli stati del dispositivo {#_1}

I due stati del dispositivo danno ciascuno un insieme di risposte; ora si deve decidere quanta massa occupi ogni relazione di compatibilità e su quale insieme la massa venga alla fine registrata. Il modello di indizi di Kohlas e Monney descrive l'evidenza con un insieme di ipotesi dotate di probabilità e con relazioni di compatibilità. Qui lo stato normale lascia solo A e B, quello bloccato ammette tutte e tre le stazioni. Sommando le probabilità degli stati corrispondenti allo stesso insieme di risposte si ottiene l'assegnazione di credenza di base. [Capitolo 26 dell'antologia](https://doi.org/10.1007/978-3-540-44792-4_26)

[![A working scanner permits A or B. A stuck scanner also permits C.](../../assets/scanner.png){ .lesson-figure }](../../assets/scanner.png)

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> states = [('正常', 0.8, set('AB')), ('停滞', 0.2, set('ABC'))]
>>> report = Evidence()
>>> for name, probability, answers in states:
...     key = Element(answers)
...     report[key] = report.get(key, 0.0) + probability
>>> north, a, b = (Element(set(s)) for s in ('AB', 'A', 'B'))
>>> bel(north, report), pl(north, report), bel(a, report), bel(b, report)
(0.8, 1.0, 0, 0)

```

## 16.2　Sapere A o B permette di dedurre che si sa quale dei due? {#knowledge}

La massa di 0.8 su $\{A,B\}$ non basta da sola a dire se A o B sia determinato: occorre riportare la massa agli stati. Si indichi con $\Gamma(s)$ l'insieme di risposte ammesso dallo stato $s$. In questo modello finito, $K(E)=\{s:\Gamma(s)\subseteq E\}$ è l'insieme di tutti gli stati sotto cui l'evento $E$ si può determinare come vero, quindi $\operatorname{Bel}(E)=P(K(E))$. Nello stato normale, $\{A,B\}$ sta interamente nel settore nord, ma non è contenuto né nel singoletto $\{A\}$ né in $\{B\}$. Lo stato bloccato ammette anche C, quindi nessuno dei due stati determina una stazione concreta. [Capitolo 17 dell'antologia](https://doi.org/10.1007/978-3-540-44792-4_17)

```pycon
>>> known = {s for s, p, choices in states if choices <= set('AB')}
>>> specific = {s for s, p, choices in states if choices <= {'A'} or choices <= {'B'}}
>>> sorted(known), sorted(specific)
(['正常'], [])
>>> sum(p for s, p, choices in states if s in known)
0.8

```

Dunque la probabilità degli stati che determinano “nel settore nord” è 0.8, mentre quella degli stati che determinano “ad A” o “a B” vale 0 in entrambe le registrazioni. Se in fase di registrazione si forza soltanto la suddivisione di “settore nord” su singole stazioni, per esempio assegnando tutto lo 0.8 del settore nord ad A e conservando 0.2 sull'insieme completo, il ricalcolo di `bel(a, report)` lo fa salire da 0 a 0.8; in alternativa si può spezzare 0.8 in 0.4 per A e 0.4 per B, e allora `bel(a)` e `bel(b)` salgono entrambi a 0.4, con la stessa origine nel cambiamento dovuta all'ipotesi aggiuntiva introdotta nella registrazione. Questo incremento deriva interamente dall'ipotesi aggiuntiva della registrazione. [Capitolo 6 dell'antologia](https://doi.org/10.1007/978-3-540-44792-4_6) · [Capitolo 13](https://doi.org/10.1007/978-3-540-44792-4_13)

## 16.3　Rischio di audit con due attestazioni {#audit}

$\operatorname{Bel}$ e $\operatorname{Pl}$ sommano solo massa e non chiedono da quanti documenti provenga. Se due attestazioni hanno la stessa origine, la fusione moltiplica due volte lo stesso 0.2 e il rischio viene anzi abbassato. Per verificare “la merce è effettivamente entrata in magazzino”, questo esempio usa $\operatorname{Pl}(\text{non entrata})$ come misura del rischio di audit, cioè la massa totale ancora compatibile con “non entrata”. Una ricevuta assegna 0.8 a “entrata” e lascia il resto 0.2 all'insieme completo. La seconda attestazione può essere una copia della ricevuta oppure una scheda di inventario rilevata in modo indipendente che fornisce la stessa distribuzione di massa. Il codice deduplica per nome della fonte.

```pycon
>>> from dstz import ds_rule
>>> stored, missing, either = (Element(set(s)) for s in ('有', '无', '有无'))
>>> receipt = Evidence({stored: 0.8, either: 0.2})
>>> for origins in [('签收', '签收'), ('签收', '盘点')]:
...     records = dict.fromkeys(origins, receipt)
...     result = Evidence({either: 1.0})
...     for source in records.values():
...         result = ds_rule(result, source)
...     print(len(records), round(pl(missing, result), 2), bel(missing, result))
1 0.2 0
2 0.04 0

```

Qualunque attestazione i cui elementi focali comprendano “entrata” esclude “non entrata” per intersezione. Due attestazioni indipendenti portano entrambe la massa dell'insieme completo a $0.2\times0.2=0.04$, che è l'indicatore di rischio dopo la fusione. Una copia conta una volta sola e l'indicatore di rischio resta 0.2. In nessuno dei due casi qualche elemento focale supporta da solo “non entrata”, quindi il suo Bel vale 0 in entrambi. Se l'inventariante ha copiato la ricevuta, anche con un numero di modulo diverso, occorre comunque risalire alla stessa fonte. Questo esempio esamina una singola affermazione; per procedure di controllo condivise tra più conti si vedano il [capitolo 16 sui sistemi di ragionamento](https://doi.org/10.1007/978-3-540-44792-4_16), il [capitolo 23 sul rischio di audit](https://doi.org/10.1007/978-3-540-44792-4_23) e l'[esperimento sulla consegna con fonte incerta](lab.md#uncertain-source).

Resta il problema della scala: qui due stati e tre stazioni danno solo due elementi focali. Aggiungendo dispositivi uno alla volta, stati e insiemi di risposte si combinano e gli elementi focali crescono rapidamente con il numero di variabili. Il capitolo successivo comprime questa crescita con ipotesi gerarchiche.

## 16.4　Risorse correlate {#resources}

[BFTA 2025 Lezione 1](https://www.bfasociety.org/BFTA2025/index.html#programme) introduce le funzioni di credenza. Si elenchino come insieme le risposte possibili di ciascuno stato del dispositivo e poi si calcoli il supporto con le definizioni degli appunti.

## 16.5　Riferimenti bibliografici {#references}

1. Jürg Kohlas, Paul-André Monney (2008). [Representation of Evidence by Hints](https://doi.org/10.1007/978-3-540-44792-4_26). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 665–681.
2. Enrique H. Ruspini (2008). [Epistemic Logics, Probability, and the Calculus of Evidence](https://doi.org/10.1007/978-3-540-44792-4_17). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 435–448.
3. Glenn Shafer (2008). [Non-Additive Probabilities in the Work of Bernoulli and Lambert](https://doi.org/10.1007/978-3-540-44792-4_6). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 117–182.
4. Glenn Shafer, Amos Tversky (2008). [Languages and Designs for Probability Judgment](https://doi.org/10.1007/978-3-540-44792-4_13). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 345–374.
5. John D. Lowrance, Thomas D. Garvey, Thomas M. Strat (2008). [A Framework for Evidential-Reasoning Systems](https://doi.org/10.1007/978-3-540-44792-4_16). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 419–434.
6. Rajendra P. Srivastava, Glenn R. Shafer (2008). [Belief-Function Formulas for Audit Risk](https://doi.org/10.1007/978-3-540-44792-4_23). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 577–618.

[Unità successiva　Ipotesi gerarchiche e combinazione sparsa](hierarchy.md) · [Percorso di studio](index.md)
