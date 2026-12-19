# 9 Propagazione multivariata e previsione di stato

!!! abstract "Punti chiave del capitolo"
    - **Problema**: ogni relazione dichiara solo quali variabili coinvolge, e la cornice non è fissata in anticipo; quando tempo meteorologico, fondo stradale e velocità assumono tre valori ciascuno, ci sono 27 atomi e $2^{27}$, circa $1.34\times10^{8}$, posizioni.
    - **Guida**: una tabella congiunta di 27 atomi si può elencare direttamente? Ogni relazione coinvolge solo due o tre di esse; basta conservare le righe che ammette? Nel collegare le relazioni, quale variabile va eliminata per prima per non perdere informazione?
    - **Metodo**: non si costruisce la tabella congiunta; si scrive ogni relazione come righe ammesse e si usano solo le due operazioni di connessione ed eliminazione per propagare le letture lungo la variabile obiettivo (9.1).
    - **Confine**: il costo sta nelle premesse sull'ordine di eliminazione, nella dimensione delle tabelle intermedie e nella convenzione sulla forza di supporto tra righe.

**Struttura del capitolo**

```mermaid
mindmap
  root((Propagazione multivariata e previsione di stato))
    9.1 Connessione ed eliminazione
      Righe ammesse
      Variabili condivise con valori uguali
      Sommare le masse dopo la proiezione
    9.2 Ricerca a ritroso dal risultato
      Il conflitto va all'insieme vuoto
      Normalizzare il risultato condizionale
    9.3 L'istante successivo
      La regola disgiuntiva prende l'unione
      Le masse di transizione si moltiplicano
    Confine
      L'ordine di eliminazione ha premesse
      Cambiare ordine cambia la tabella intermedia
```

### Ripasso precedente

I calcoli delle prime otto unità si svolgono su una tabella di masse con cornice fissata, con massa assegnata a diversi insiemi candidati (elementi focali). L'unità 4 interseca a coppie due tabelle, registra come $K$ la massa con intersezione vuota e divide ogni termine non nullo per $1-K$; la regola disgiuntiva sostituisce l'intersezione con l'unione. L'unità 8 aggiunge a ogni attributo un peso $w_i$ e un'affidabilità $r_i$: lo sconto per affidabilità moltiplica per $r_i$ la massa dei sottoinsiemi propri e trasferisce la parte ridotta all'insieme completo; la regola ER (ragionamento evidenziale) calcola prima il supporto pesato di ciascun grado $v_{ji}=w_i p_{ji}$ ($p_{ji}$ è il supporto dato al grado $j$ dal rapporto $i$), poi aggrega con $t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2}$. Prendendo come esempio la puntualità (buono 0.8, discreto 0.2, $w=0.6$, $r=0.8$) e il servizio (buono 0.3, discreto 0.7, $w=0.4$, $r=0.5$) dell'unità 8, «buono» ottiene 0.3216; sommandolo a 0.1496 di «discreto» e normalizzando si ottiene 0.6825.

Queste formule presuppongono tutte che le variabili siano già elencate come elementi focali nella stessa cornice. Con attributi affiancati si può ancora enumerare voce per voce; quando invece l'output di un attributo diventa l'input del successivo, le variabili coinvolte negli attributi non sono le stesse: se tempo meteorologico, fondo stradale e velocità assumono tre valori ciascuno, ci sono 27 esiti mutuamente esclusivi (atomi) e $2^{27}$, circa $1.34\times10^{8}$, posizioni possibili di elementi focali; accoppiando due tabelle di questo tipo su tutte le posizioni si arriva nel caso peggiore al quadrato di $2^{27}$. La fine dell'unità 8 si ferma qui; il testo precedente non registrava quali variabili fossero condivise e non definiva connessione ed eliminazione.

### Limiti precedenti

- **Cornice fissata in anticipo**: le prime otto unità prendono come input una cornice fissata e elencano la massa come elementi focali su quella cornice; la scala è determinata dal numero di variabili.
- **L'accoppiamento è quadratico**: fondere due tabelle di questo tipo accoppia su tutte le posizioni possibili di elementi focali ($2^{27}$), arrivando nel caso peggiore all'ordine di $1.8\times10^{16}$.
- **Le fonti coprono solo relazioni locali**: la stazione meteorologica dà solo pioggia 0.8 e indeciso 0.2; la relazione tra fondo stradale e velocità elenca solo bagnato–lento, asciutto–lento, asciutto–veloce. Sono relazioni locali e non c'è una tabella congiunta delle tre variabili.
- **Estendere significa costruire la tabella congiunta**: estendere una per una le restrizioni locali a tutte le variabili e poi intersecare richiede di calcolare voce per voce su una tabella congiunta che elenca tutti gli atomi.
- **Manca la notazione per concatenare**: la fine dell'unità 8 vuole collegare l'output di un attributo come input del successivo, ma non c'è notazione per le variabili condivise; 9.1 le scrive nei nomi delle variabili.

### Intuizioni di questa unità

- **Due operazioni bastano**: la connessione conserva solo le righe con valori uguali nelle variabili condivise; eliminare una variabile cancella la sua colonna e fonde le righe duplicate nello stesso elemento focale.
- **La proiezione somma**: quando elementi focali diversi si proiettano sullo stesso insieme, le masse si sommano; la connessione ha la stessa origine della congiunzione dell'unità 4, e l'eliminazione corrisponde alla marginalizzazione.
- **La tabella congiunta non si costruisce**: in 9.1 la previsione ha 2 elementi focali, la tabella del fondo stradale ha 1 elemento focale con 2 righe, quella della velocità ha 1 elemento focale con 3 righe; la lettura resta comunque $m(\{慢\})=0.8$, $m(\{快,慢\})=0.2$.
- **La tabella di relazione ha massa 1**: dare massa 1 all'intera tabella significa che il vincolo vale; assegnare massa separatamente a ogni riga specificherebbe il supporto relativo tra righe, caso che la fine di 9.3 elenca come non trattato.
- **Condizioni di compatibilità**: Shenoy e Shafer riducono il calcolo locale a combinazione, marginalizzazione e relative condizioni di compatibilità, garantendo che l'ordine di eliminazione non cambi la lettura finale.

!!! important "Conclusione chiave"
    Scrivendo ogni relazione come righe ammesse e usando solo connessione ed eliminazione, si ottengono le letture senza costruire la tabella congiunta.

### Confini e costi

- **Premesse dell'eliminazione**: prima di eliminare una variabile occorre collegare tutti i fattori che la citano; se le relazioni successive non la citano, si può proiettare in anticipo senza cambiare il risultato. In 9.1 il tempo meteorologico si elimina presto solo perché la relazione sulla velocità ha bisogno del solo fondo stradale; con un altro vincolo che citasse insieme tempo e velocità occorrerebbe attendere tutti.
- **Cambiare ordine cambia la tabella intermedia**: l'ordine di eliminazione non cambia la lettura finale ma cambia la dimensione delle tabelle intermedie; quanto cambia si può calcolare nell'esercizio di 9.4, e nel caso peggiore può restare una tabella congiunta molto grande.
- **Vincoli rigidi**: in 9.2, osservando velocità alta, lo 0.8 che prima sosteneva la pioggia passa tutto all'insieme vuoto; dello 0.2 prima indeciso resta solo la parte compatibile con il sole, e normalizzando $0.2/(1-0.8)=1$; la conclusione dipende dalla riga secondo cui il fondo bagnato consente solo andatura lenta.
- **Dipendenza dalle fonti non trattata**: se due relazioni provengono dallo stesso lotto di registrazioni, fonderle come fonti indipendenti porterebbe a contare due volte.
- **Masse di transizione**: il passaggio all'istante successivo va specificato a parte; in 9.3 le tre masse di domani 0.4, 0.5, 0.1 derivano da lì, e da dove vengano le masse resta all'unità 10.

!!! warning "Facili trabocchetti"
    Se esiste un altro vincolo che cita insieme tempo e velocità, collegare solo localmente tempo e fondo stradale e poi proiettare lo perderebbe; occorre prima collegare tutti i fattori che coinvolgono il tempo, poi eliminarlo.

## 9.1 Connettere le tabelle di relazione per variabili condivise {#_1}

Per evitare di costruire la tabella congiunta delle tre variabili, occorre prima cambiare rappresentazione: si scrive ogni relazione come un insieme di righe ammesse, dichiarando solo quali variabili coinvolge. La prima ammette (pioggia, bagnato), (sole, asciutto); la seconda ammette (bagnato, lento), (asciutto, lento), (asciutto, veloce). Un'intera tabella di relazione riceve massa 1, intendendo che il vincolo vale. Se si assegnasse massa separatamente a ogni riga, si specificherebbe in più il supporto relativo tra righe.

[![Un fondo stradale bagnato consente solo andatura lenta. Un fondo asciutto consente sia andatura lenta sia veloce.](../../assets/traffic.png){ .lesson-figure }](../../assets/traffic.png)

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.evpiece import infer_marginal
>>> forecast = Evidence({Element({"雨"}): 0.8, Element({"雨", "晴"}): 0.2})
>>> surface = Evidence({Element({("雨", "湿"), ("晴", "干")}): 1.0})
>>> traffic = Evidence({Element({("湿", "慢"), ("干", "慢"), ("干", "快")}): 1.0})
>>> factors = [(("天气",), forecast), (("天气", "路面"), surface), (("路面", "速度"), traffic)]
>>> speed = infer_marginal(factors, ("速度",))
>>> speed[Element({"慢"})], speed[Element({"快", "慢"})]
(0.8, 0.2)

```

Nel connettere due tabelle si fondono solo le righe con valori uguali nelle variabili condivise. Nell'eliminare una variabile si cancella la colonna corrispondente e si fondono le righe duplicate nello stesso elemento focale. Se elementi focali diversi si proiettano nello stesso insieme, le masse si sommano.

Si connette prima la previsione con la prima tabella di relazione sulla variabile tempo, poi si elimina il tempo. La massa 0.8 corrisponde a fondo bagnato, la massa 0.2 a fondo asciutto e bagnato. Poi si connette alla seconda tabella sul fondo stradale e si elimina il fondo. Il fondo bagnato ammette solo andatura lenta, quindi $m(\{慢\})=0.8$. I due fondi asciutto e bagnato insieme ammettono veloce e lento, quindi $m(\{快,慢\})=0.2$. Eliminare il tempo in anticipo è lecito perché tutti i fattori che lo citano sono già collegati insieme, e la successiva relazione sulla velocità ha bisogno di conoscere solo il fondo; se ci fosse un altro vincolo che cita insieme tempo e velocità, occorrerebbe trattare insieme tutti i fattori che coinvolgono il tempo.

Shenoy e Shafer riducono questo calcolo locale a combinazione, marginalizzazione e relative condizioni di compatibilità. L'ordine di eliminazione cambia la dimensione delle tabelle intermedie. Nel caso peggiore può ancora comparire una tabella congiunta molto grande. [Assiomi di propagazione, capitolo 20 dell'antologia](https://doi.org/10.1007/978-3-540-44792-4_20)

## 9.2 Ricavare l'evidenza dal risultato {#_2}

9.1 ha propagato la tabella di relazione solo verso la velocità. La domanda inversa è se dall'osservazione si possa risalire al tempo. Osservando nello stesso istante anche velocità alta, nella tabella di relazione solo il fondo asciutto ammette andatura veloce, quindi può essere solo sole. Questo messaggio elimina insieme lo 0.8 che prima sosteneva la pioggia. Si guarda prima il conflitto, poi il risultato condizionato.

```pycon
>>> fast = (("速度",), Evidence({Element({"快"}): 1.0}))
>>> raw = infer_marginal(factors + [fast], ("天气",), normalize=False)
>>> raw[Element(set())], raw[Element({"晴"})]
(0.8, 0.2)
>>> infer_marginal(factors + [fast], ("天气",))[Element({"晴"})]
1.0

```

L'elemento focale che prima sosteneva la pioggia non ha righe compatibili, e la massa 0.8 passa tutta all'insieme vuoto. Lo 0.2 rimasto è compatibile solo con il sole, e normalizzando la massa del sole diventa $0.2/(1-0.8)=1$. Questa conclusione dipende dal vincolo rigido «il fondo bagnato consente solo andatura lenta». Se un veicolo reale potesse andare veloce anche su fondo bagnato, si dovrebbe ammettere quella riga. Se le due relazioni provengono dallo stesso lotto di registrazioni di addestramento, occorre considerare a parte anche la dipendenza delle fonti.

## 9.3 L'insieme candidato all'istante successivo {#_3}

Le due direzioni di 9.1 e 9.2 si fermano allo stesso istante. Passando all'istante successivo, la domanda passa da «quali righe sono compatibili» a «quali stati candidati di oggi ammettono ciascuno domani», e l'insieme candidato può contenere più di uno stato. Supponiamo che oggi piova e che domani possano esserci pioggia o sole, ciascuno per metà. Se oggi c'è sole, domani c'è sicuramente sole. Se l'insieme candidato di oggi è $\{雨,晴\}$, entrambi gli stati iniziali possono valere, e nella previsione si devono conservare i successori ammessi da ciascuno stato. `markov_predict` prende l'unione degli insiemi di successori di ciascuno stato con la regola disgiuntiva, pesando con il prodotto delle masse di transizione. In questo esempio l'elemento focale $\{雨,晴\}$ ha lo stato sole che porta sicuramente al sole; lo stato pioggia che passa a pioggia con probabilità 0.5 dà, unito al successore dello stato sole, $\{雨,晴\}$; quando passa al sole con 0.5, l'unione è $\{晴\}$.

```pycon
>>> from dstz.evpiece import markov_predict
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> transition = {"雨": Evidence({rain: 0.5, dry: 0.5}), "晴": Evidence({dry: 1.0})}
>>> tomorrow = markov_predict(forecast, transition)
>>> [round(tomorrow[key], 2) for key in (rain, dry, sky)]
[0.4, 0.5, 0.1]

```

Lo 0.8 che oggi sostiene solo la pioggia contribuisce per 0.4 a pioggia e per 0.4 a sole di domani. Lo 0.2 indeciso di oggi contribuisce per 0.1 a sole e per 0.1 all'insieme completo di domani. Le tre masse sono quindi 0.4, 0.5 e 0.1.

**Perché le masse di transizione si possono moltiplicare?** `markov_predict` presuppone che, dato l'elemento focale corrente, si estragga in modo indipendente un insieme successore per ciascuno stato possibile in esso. Supponiamo che l'elemento focale corrente contenga due stati, ciascuno dei quali passa a x o a y con la stessa probabilità. Con estrazioni indipendenti, delle quattro combinazioni equiprobabili due producono successori diversi, e la probabilità che l'unione sia {x, y} è $2/4=0.5$. Se i due stati condividono un'unica estrazione, quando esce x vanno entrambi a x e quando esce y vanno entrambi a y, e quella probabilità diventa 0. I due modelli hanno la stessa probabilità di transizione di una riga, ma meccanismi di transizione congiunti diversi.

**Variante.** Se prima si applica BetP alla previsione di oggi e poi si usa una transizione probabilistica ordinaria, cosa si ottiene? Oggi la probabilità di pioggia è 0.9, domani quella di pioggia è 0.45. In questo esempio, prevedere prima e poi applicare BetP dà anche 0.45. Con tre possibili stati correnti, tutti nello stesso elemento focale, di cui due vanno sicuramente a x e uno sicuramente a y, la ripartizione anticipata dà a x due terzi, mentre prendere prima l'unione dei successori e poi ripartire dà a x solo metà. Nell'unione, il successore x prodotto da due stati si conserva una sola volta.

```pycon
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> prior = Evidence({Element(set("abc")): 1.0})
>>> model = {key: Evidence({Element({target}): 1.0}) for key, target in zip("abc", "xxy")}
>>> round(betp(prior)[Element("a")] + betp(prior)[Element("b")], 4)
0.6667
>>> betp(markov_predict(prior, model))[Element("x")]
0.5

```

Dall'[esempio multivariato](../network.md) si entra in [infer_marginal](../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal) per vedere quali righe conserva `_join` e come `_project` fonde lo stesso risultato. Poi si legge la chiamata a `disjunctive_rule` in [markov_predict](../../api/evpiece/markov.md#dstz.evpiece.markov.markov_predict). Qui il grafo rappresenta come le variabili si connettono. [L'unità sugli insiemi di grafi](graphset.md) metterà l'intero grafo in un elemento focale: quali oggetti trattano i due casi?

Restano tre cose: l'ordine di eliminazione ha solo spiegato le premesse, quanto cambia la dimensione della tabella intermedia cambiando ordine va calcolato nell'esercizio di 9.4; la tabella di relazione tratta ogni vincolo come rigido, mentre confidenza tra righe e origine comune di due relazioni dallo stesso lotto non sono trattate qui; da dove vengano le masse viene sempre dato per noto. Quest'ultimo è il problema che prende in carico l'unità 10: ci sono solo campioni, non un esperto che fornisca la tabella.

## 9.4 Risorse correlate {#resources}

La [lezione 4 di BFTA 2025 · modelli grafici e calcolo locale](https://www.bfasociety.org/BFTA2025/index.html#programme) offre appunti pubblici. Cambiando l'ordine di eliminazione per una catena di tre variabili, si registri la tabella intermedia più grande nei due calcoli (in numero totale di voci, cioè righe per colonne): eliminando prima il tempo si ha un massimo di 8 voci, eliminando prima il fondo stradale un massimo di 9; contando solo le righe o gli elementi focali, il picco di entrambi gli ordini è 4 righe e 2 elementi focali. La tabella intermedia si può calcolare a mano a ogni passo di connessione e proiezione, oppure guardare chiamando `_join` e `_project` nel codice sorgente; basta cambiare l'ordine in `factors` per cambiare l'ordine di eliminazione.

## 9.5 Riferimenti bibliografici (References) {#references}

1. Prakash P. Shenoy, Glenn Shafer (2008). [Axioms for Probability and Belief-Function Propagation](https://doi.org/10.1007/978-3-540-44792-4_20). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 499–528.
2. Philippe Smets (1993). [Belief functions: The disjunctive rule of combination and the generalized Bayesian theorem](https://doi.org/10.1016/0888-613X%2893%2990005-X). *International Journal of Approximate Reasoning*, 9(1), 1–35.

[Unità successiva: vicini più prossimi, prototipi e clustering](learning.md) · [Percorso di studio](index.md)
