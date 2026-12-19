# 6　Dalla credenza all'azione

!!! abstract "Punti chiave del capitolo"
    - **Domanda**: data una tabella di massa e alcune azioni candidate, come si comprime un intervallo in una scelta e dove va la massa dell'insieme vuoto.
    - **Guida**: come si ripartisce la massa di un elemento focale tra gli atomi, e la massa dell'insieme vuoto entra o no nel denominatore? Un intervallo può solo eliminare azioni: cosa si fa quando entrambe restano? Quando la pioggia si divide in due candidati, come cambiano le quote?
    - **Metodo**: BetP ripartisce in parti uguali la massa di ogni elemento focale non vuoto tra gli atomi che contiene e poi divide per il totale non vuoto: la pioggia ottiene 0.6829, sopra la soglia 0.6; in alternativa si conserva l'intervallo per un filtro di dominanza.
    - **Limiti**: la ripartizione uguale è una convenzione e la partizione atomica va fissata prima; tenere o togliere l'insieme vuoto capovolge la conclusione, quindi il criterio va enunciato insieme alla probabilità.

**Struttura del capitolo**

```mermaid
mindmap
  root((Dalla credenza all'azione))
    6.1 Due livelli
      Il livello della credenza conserva l'insieme vuoto
      Il livello decisionale ripartisce la massa in parti uguali
    6.2 Criteri decisionali
      Perdita attesa minima sotto BetP
      Caso peggiore e filtro di dominanza
    6.3 Dividere la pioggia in due
      La ripartizione uguale agisce sugli atomi
      Prima raffinare, poi dividere
    Limiti e costi
      La partizione atomica si fissa prima
      I criteri non sono determinati dai dati
```

### Ripasso dei contenuti precedenti

L'unità 1 somma le masse degli elementi focali contenuti interamente nell'evento per ottenere il limite inferiore e le masse degli elementi focali che intersecano l'evento per ottenere il limite superiore; il record di pioggia di una singola stazione dà $\operatorname{Bel}(雨)=0.42$ e $\operatorname{Pl}(雨)=0.82$, e le probabilità compatibili di giorno piovoso coprono l'intervallo da 0.42 a 0.82. L'unità 4 moltiplica a coppie gli insiemi candidati del radar e della stazione a terra e li raggruppa per intersezione: la coppia con intersezione vuota conserva massa 0.18, mentre pioggia, sereno e insieme completo ricevono rispettivamente 0.42, 0.12 e 0.28, per un totale non vuoto di 0.82. L'unità 5 confronta quattro destinazioni per la massa dell'insieme vuoto: la congiunzione non normalizzata la lascia nell'insieme vuoto, Yager la dà all'insieme completo, Dubois–Prade all'unione, PCR5 la ridistribuisce in proporzione a entrambe le parti.

Questi risultati danno limiti e una tabella di massa completa, ma non un confronto tra azioni: con perdita $10p$ senza ombrello ($p$ è la probabilità di pioggia) e costo 6 per portare l'ombrello, la probabilità soglia è $p=0.6$ e l'intervallo $[0.42,0.82]$ attraversa 0.6, quindi i due estremi non stabiliscono se prendere l'ombrello; tenendo la massa dell'insieme vuoto nella tabella della congiunzione con denominatore il totale 1, la pioggia ottiene 0.56, mentre dividendo per il totale non vuoto 0.82 si ottiene 0.6829: i due valori cadono esattamente ai lati opposti di 0.6. Comprimere una tabella di massa in un numero confrontabile e decidere se la massa dell'insieme vuoto entra nel denominatore in fase decisionale non erano stati specificati in precedenza.

### Limiti dei contenuti precedenti

- **I limiti possono solo eliminare**: nell'unità 1 Bel e Pl valgono 0.42 e 0.82; la soglia, da $10p=6$ con perdita 0 quando non piove, è 0.6; senza ombrello, $p=0.42$ costa 4.2 e $p=0.82$ costa 8.2.
- **L'insieme vuoto cambia l'azione**: dopo la congiunzione l'insieme vuoto vale 0.18; tenendolo nella tabella con denominatore il totale 1 la quota della pioggia è 0.56, sotto la soglia, mentre dividendo per il totale non vuoto 0.82 si ottiene 0.6829, sopra la soglia.
- **La regola non è fissata**: le unità 4 e 5 confrontano destinazioni e misure per la massa dell'insieme vuoto lasciata nella tabella, ma non stabiliscono quale si debba adottare in pratica; non era specificato se la ripartizione uguale in fase decisionale debba dividere ancora per il totale non vuoto.
- **L'oggetto della ripartizione non è fissato**: dopo aver diviso la pioggia in pioggia leggera e forte, la quota di probabilità della pioggia (BetP) passa da 0.62 a 0.6867, e la giustificazione della stessa azione cambia con la partizione (6.3).

[![Con una probabilità di pioggia di 0.6 la perdita attesa è 6 in entrambe le scelte.](../../assets/umbrella.png){ .lesson-figure }](../../assets/umbrella.png)

### Intuizioni di questa unità

- **Una trasformazione di probabilità**: BetP ripartisce in parti uguali la massa di ogni elemento focale non vuoto tra gli atomi che contiene e poi divide per il totale non vuoto, così una tabella diventa un valore scalare confrontabile (6.1).
- **Radar e stazione a terra**: insieme vuoto, pioggia, sereno e insieme completo valgono in ordine 0.18, 0.42, 0.12 e 0.28; la pioggia ottiene 0.6829, sopra la soglia (6.1).
- **Convenzione e criterio**: per il record di una singola stazione BetP dà 0.62, mentre trattare 0.42 di Bel come probabilità porta dall'altra parte della soglia; i tre criteri della tabella di 6.2 usano la stessa evidenza: perdita attesa minima e perdita minima nel caso peggiore scelgono entrambi di portare l'ombrello, mentre l'eliminazione per dominanza lascia due candidati; l'ultimo paragrafo di 6.2 confronta inoltre la trasformazione Pl normalizzata sui singoletti, che dà una conclusione diversa.

!!! important "Formula chiave"
    $$\operatorname{BetP}(x)=\frac{1}{1-m(\varnothing)}\sum_{B\ni x}\frac{m(B)}{|B|}.$$

### Limiti e costi

- **Tre premesse**: BetP richiede una cornice decisionale fissa, massa totale 1 e $0\le m(\varnothing)<1$; quando la massa non vuota è zero il denominatore è zero e la quantità non è definita (6.1).
- **Destinazione dell'insieme vuoto**: `normalize_conflict=True` indica solo che si usa il totale non vuoto; la tabella originale resta consultabile per il conflitto.
- **Atomi e criterio**: dividere in parti uguali e poi raffinare dà numeri diversi dal raffinare e poi dividere, ed è questa la differenza tra 0.62 e 0.6867 (6.3); quando il costo dell'ombrello sale a 7, la scelta di BetP si capovolge mentre il caso peggiore resta uguale, e le stime dei due criteri per l'uscita senza ombrello, 6.2 e 8.2, differiscono di 2 (6.2).
- **Rifiuto e parità**: la conclusione può non essere una sola azione: il rifiuto restituisce l'insieme vuoto, mentre la parità conserva più candidati (6.3).
- **Input a mondo chiuso**: `decide` accetta solo evidenza a mondo chiuso; quando è presente massa sull'insieme vuoto bisogna prima convertirla in una tabella a mondo chiuso secondo la convenzione scelta (per esempio eliminando la voce dell'insieme vuoto e rinormalizzando, oppure usando BetP con `normalize_conflict=True`); la tabella grezza non può essere passata direttamente.

!!! warning "Errore frequente"
    Quando il costo dell'ombrello diventa 7, la scelta di BetP passa a non portare l'ombrello, mentre il criterio del caso peggiore continua a portarlo; trattare l'intervallo o le probabilità puntuali come valori esatti porta a scegliere subito l'azione sbagliata.

## 6.1　I due livelli di Smets e Kennes {#smets-kennes}

Le due difficoltà precedenti — dagli estremi non si legge un ordinamento, e tenere o togliere l'insieme vuoto può capovolgere la conclusione — si affrontano con un apposito livello di traduzione. Il modello di credenza trasferibile (Transferable Belief Model, TBM) divide il giudizio su due livelli. Al **livello della credenza** si conservano il supporto e il suo trasferimento, così l'insieme vuoto può portare massa. Al **livello decisionale** bisogna dare un prezzo alle opzioni concrete, e solo allora la massa di ogni elemento focale non vuoto viene ripartita in parti uguali tra gli atomi che contiene. Questo dà la probabilità pignistica BetP. Si fissa la cornice decisionale, si assume massa totale 1 e massa dell'insieme vuoto minore di 1. Per un atomo $x$ si ha

$$
\operatorname{BetP}(x)=\frac{1}{1-m(\varnothing)}
\sum_{B\ni x}\frac{m(B)}{|B|}.
$$

Riprendiamo i dati di radar e stazione a terra dell'unità 4. Dopo la congiunzione, insieme vuoto, pioggia, sereno e insieme completo hanno masse 0.18, 0.42, 0.12 e 0.28 in quest'ordine. La pioggia riceve $0.42+0.28/2=0.56$. La parte non vuota vale 0.82, quindi la probabilità decisionale è circa 0.6829.

```pycon
>>> from dstz import Element, Evidence, bel, pl
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> raw = Evidence({Element(set()): 0.18, rain: 0.42, dry: 0.12, sky: 0.28})
>>> round(bel(rain, raw) + pl(dry, raw), 2)
0.82
>>> p = betp(raw, normalize_conflict=True)[Element("雨")]
>>> round(p, 4), round(10 * p, 2), 6 < 10 * p
(0.6829, 6.83, True)

```

Si noti che `betp` restituisce come chiavi atomi scalari, quindi nella query si usa `Element("雨")`, mentre le chiavi della tabella di evidenza sono insiemi `Element({"雨"})`; per impostazione predefinita incontrare massa sull'insieme vuoto dà errore, perciò qui si passa esplicitamente `normalize_conflict=True`. Per una funzione di massa con massa totale 1, gli eventi complementari soddisfano $\operatorname{Bel}(A)+\operatorname{Pl}(A^c)=1-m(\varnothing)$; la tabella originale resta consultabile per il conflitto. Se la massa non vuota è zero, BetP non è definita. [Smets e Kennes 1994](https://doi.org/10.1016/0004-3702%2894%2990026-4)

## 6.2　Come criteri decisionali diversi usano la stessa evidenza {#_1}

Il 0.6829 della sezione precedente non è solo un numero: contiene già una convenzione di trasformazione, e trattarlo direttamente come probabilità di pioggia equivale a nasconderla. Torniamo al record della singola stazione dell'unità 1. Ora la probabilità di pioggia può assumere valori tra 0.42 e 0.82, e la perdita attesa senza ombrello sta tra 4.2 e 8.2. Il decisore può scegliere criteri diversi.

| Criterio | Calcolo | Azione |
| --- | --- | --- |
| Perdita attesa minima sotto BetP | $10\times0.62=6.2$ confrontato con 6 | Portare l'ombrello |
| Perdita attesa minima nel caso peggiore | 8.2 confrontato con 6 | Portare l'ombrello |
| Elimina solo le azioni peggiori per ogni probabilità compatibile | L'intervallo attraversa 6 | Conservare entrambe le azioni |

Se il costo dell'ombrello passa a 7, la prima riga sceglie di non portarlo e la seconda continua a portarlo. La prima ripartisce in parti uguali lo 0.40 dell'insieme completo e calcola la perdita con $p=0.62$. La seconda considera il caso più sfavorevole senza ombrello e calcola la perdita con $p=0.82$. I due criteri stimano la stessa azione con una differenza di 2 unità di perdita. [Rassegna di Denœux sulle decisioni](https://arxiv.org/abs/1808.05322) · [Yager, capitolo 24 dell'antologia](https://doi.org/10.1007/978-3-540-44792-4_24)

```pycon
>>> from dstz.evpiece import decide, plausibility_transformation
>>> station = Evidence({rain: 0.42, dry: 0.18, sky: 0.40})
>>> round(betp(station)[Element("雨")], 3)
0.62
>>> round(plausibility_transformation(station)[Element("雨")], 3)
0.586
>>> decide(station) == {rain}
True
>>> uniform = Evidence({sky: 1.0})
>>> decide(uniform) == {rain, dry}
True

```

La Pl normalizzata sui singoletti somma prima, per ogni atomo, le masse di tutti gli elementi focali che lo contengono (Pl dei singoletti), poi divide per la somma dei Pl dei singoletti. Per la pioggia si ottiene $0.82/(0.82+0.58)\approx0.586$. Con costo dell'ombrello 6, la perdita attesa senza ombrello calcolata con questa probabilità è circa 5.86, quindi si dovrebbe non portare l'ombrello. Il 6.2 dato da BetP rende invece più conveniente portarlo. `decide` sceglie per impostazione predefinita, con `criterion='betp'`, la classe candidata con BetP massimo e, in caso di parità, ne conserva più di una; il costo di portare l'ombrello va calcolato a parte da chi chiama, e il filtro di dominanza della tabella è un confronto concettuale, non il comportamento predefinito della funzione. `decide` restituisce un `set` di candidati rappresentati come insiemi; una `raw` con massa sull'insieme vuoto va prima trasformata in tabella a mondo chiuso e poi passata. [Cobb e Shenoy 2006](https://doi.org/10.1016/j.ijar.2005.06.008)

## 6.3　Variante　Dividere la pioggia in due {#_2}

La ripartizione uguale avviene tra gli atomi: le quote seguono la partizione atomica, e così compare una scelta non specificata prima. Si raffina la pioggia in pioggia leggera e pioggia forte, con perdita 10 per non portare l'ombrello in entrambi i casi. Dividere prima in parti uguali sulla cornice binaria e poi guardare la probabilità totale della pioggia dà lo stesso risultato che raffinare prima e dividere dopo?

```pycon
>>> from dstz.evpiece import refinement
>>> fine = refinement(station, {"雨": {"小雨", "大雨"}, "晴": {"晴"}})
>>> probabilities = betp(fine)
>>> round(sum(probabilities[Element(x)] for x in ("小雨", "大雨")), 4)
0.6867

```

**Soluzione.** Prima metà della massa dell'insieme completo andava alla pioggia, ora due terzi vanno alle due piogge, per un totale di $0.42+0.40\times2/3=0.6867$; se invece si divide in parti uguali sulla cornice binaria prima di raffinare, la probabilità della pioggia è $0.42+0.40/2=0.62$, diversa dalla precedente. Calcolare BetP e poi raffinare conserva 0.62, mentre raffinare prima e poi calcolare BetP dà 0.6867; occorre quindi fissare gli atomi decisionali prima di parlare di ripartizione uguale.

Confronta l'[uso di BetP](../functions/evpiece/single.md#usage-dstz.evpiece.single.pignistic_probability_transformation), il [codice della ripartizione](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation) e il [codice della decisione tra candidati](../../api/evpiece/decision.md#dstz.evpiece.decision.decide). Si noti che `decide(ev, criterion='bel_reject')` restituisce l'insieme vuoto per indicare rifiuto, mentre in caso di parità conserva più candidati.

La conclusione va data insieme al criterio e alla convenzione adottata, altrimenti dalla stessa evidenza si può leggere l'azione opposta. L'unità successiva riprende un passo ancora precedente: se non c'è una tabella di massa completa ma solo il contorno di verosimiglianza dei singoletti, il giudizio si può ancora ricostruire?

## 6.4　Risorse correlate {#resources}

[BFTA 2025 Lezione 8 · Decisioni in condizioni di incertezza](https://www.bfasociety.org/BFTA2025/index.html#programme) offre dispense pubbliche. Applica i criteri decisionali della lezione al problema dell'ombrello, aumenta passo dopo passo il costo dell'ombrello e osserva quando cambia l'azione.

## 6.5　Riferimenti bibliografici (References) {#references}

1. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
2. Thierry Denœux (2018). [Decision-Making with Belief Functions: a Review](https://arxiv.org/abs/1808.05322). *arXiv*, 1808.05322.
3. Ronald R. Yager (2008). [Decision Making Under Dempster–Shafer Uncertainties](https://doi.org/10.1007/978-3-540-44792-4_24). *Classic Works of the Dempster-Shafer Theory of Belief Functions*, 619–632.
4. Barry R. Cobb, Prakash P. Shenoy (2006). [On the plausibility transformation method for translating belief function models to probability models](https://doi.org/10.1016/j.ijar.2005.06.008). *International Journal of Approximate Reasoning*, 41(3), 314–330.

[Unità successiva　Possibilità, verosimiglianza e conteggio](possibility.md) · [Percorso di apprendimento](index.md)
