# 8　Valutazione multi-attributo e basi di regole di credenza (BRB)

!!! abstract "Punti chiave del capitolo"
    - **Domanda**: una stessa valutazione è data da più attributi, ognuno con il proprio peso di preferenza e la propria affidabilità dei dati: i due tipi di coefficienti possono entrare nella stessa tabella di risultati?
    - **Guida**: in 8.1 il residuo dopo lo sconto di affidabilità va all'insieme completo; se invece si usa la regola ER di 8.2, in quale termine compaiono rispettivamente affidabilità e peso?
    - **Metodo**: l'affidabilità sconta i sottoinsiemi propri di una singola fonte (8.1), mentre il peso entra nella regola ER solo nell'aggregazione tra attributi (8.2).
    - **Limiti**: nei casi di esempio pesi delle regole, pesi degli attributi e coefficienti di affidabilità sono dati dall'esterno; 8.3.3 aggiunge l'adattamento dei conseguenti su valutazioni di ordini (l'originale consente di regolare i parametri dai dati sotto vincoli); quando gli attributi si concatenano, le combinazioni di elementi focali da enumerare nella tabella di massa congiunta crescono esponenzialmente con il numero di variabili.

**Struttura del capitolo**

```mermaid
mindmap
  root((Valutazione multi-attributo e basi di regole di credenza))
    8.1 Sconto di affidabilità
      I sottoinsiemi propri si moltiplicano per r
      La parte ridotta va all'insieme completo
      Conflitto e massa dell'insieme completo
    8.2 Regola ER
      Supporto pesato v
      Il caso speciale completamente affidabile
    8.3 Base di regole di credenza
      Pesi di attivazione
      Conseguenti e residuo dei pesi
      Addestramento e aggiunta o rimozione di regole
    Limiti
      Parametri dati dall'esterno o appresi
      La concatenazione degli attributi resta all'unità successiva
```

I casi di esempio di questo capitolo sono nella tabella seguente:

| Fonte | Buono | Medio | Peso $w$ | Affidabilità $r$ |
| --- | ---: | ---: | ---: | ---: |
| Puntualità | 0.8 | 0.2 | 0.6 | 0.8 |
| Servizio | 0.3 | 0.7 | 0.4 | 0.5 |

### Ripasso dei contenuti precedenti

Le operazioni delle unità dalla 1 alla 7 agiscono tutte sulla tabella degli elementi focali, senza una struttura di righe tra attributi. Per una query sull'evento $A$, sommando le masse degli elementi focali contenuti interamente in $A$ si ottiene $\operatorname{Bel}(A)$, e sommando quelle degli elementi focali che intersecano $A$ si ottiene $\operatorname{Pl}(A)$ (unità 1); l'unità 4 moltiplica a coppie le due tabelle raggruppando per intersezione, indica con $K$ la parte con intersezione vuota e divide le altre voci per $1-K$; l'unità 5 applica lo sconto di affidabilità $r$ a una singola fonte, moltiplicando per $r$ la massa dei sottoinsiemi propri e spostando la parte ridotta sull'insieme completo: per esempio 0.6 e 0.4 con $r=0.8$ diventano 0.48 e 0.52 (dove 0.4 è già massa dell'insieme completo e dopo lo sconto vale $0.4\times0.8+(1-0.8)=0.52$). L'unità 7 risale invece all'origine della tabella: costruisce le masse da contorni di singoletti, verosimiglianze, descrizioni sfocate o conteggi campionari.

Queste operazioni cambiano solo i pesi o la distribuzione di massa all'interno della tabella degli elementi focali e non creano struttura tra gli attributi. La congiunzione dell'unità 4 è simmetrica rispetto ai due rapporti, e lo sconto dell'unità 5 cambia solo la massa degli elementi focali all'interno di una fonte: nessuna delle due produce pesi tra attributi né distingue l'affidabilità dei dati dall'importanza dell'attributo. Quando gli attributi danno componenti di preferenza e ciascun attributo ha la propria affidabilità, non era definito in precedenza se scontare prima l'affidabilità dentro ogni riga e poi combinare, oppure aggregare in una volta sola supporti grezzi, pesi e residui di affidabilità.

### Limiti dei contenuti precedenti

- **Solo la tabella degli elementi focali**: le operazioni delle unità dalla 1 alla 6 si svolgono sulla tabella degli elementi focali (l'unità 4 unisce due rapporti, l'unità 5 tratta le fonti), l'unità 7 la costruisce dai contorni, e questo capitolo la espande in più righe per attributo.
- **Due operazioni non producono pesi**: né la congiunzione dell'unità 4 né lo sconto dell'unità 5 generano pesi, e nessuna delle due distingue l'attendibilità dei dati dall'importanza dell'attributo.
- **Lo stesso valore**: la quota di giudizio positivo della puntualità, 0.8, ha lo stesso valore dell'affidabilità 0.8; il peso 0.6 per il supporto di grado 0.8 dà 0.48, e anche la massa 0.6 per l'affidabilità 0.8 dà 0.48. Guardando solo il prodotto non si distingue quale fattore sia stato moltiplicato, ma i due hanno significato e passi di applicazione diversi.
- **Simmetria della congiunzione**: nel caso speciale ER di questa pagina, i pesi degli attributi non si possono scrivere direttamente nella congiunzione e entrano solo nei coefficienti lineari e nei prodotti di 8.2.

### Intuizioni di questa unità

- **Due percorsi**: 8.1 è lo sconto di Shafer più la combinazione di Dempster, e usa solo l'affidabilità; la formula ER di 8.2 usa direttamente $p$ grezzi, i pesi $w$ e $(1-r)$, senza usare l'output di 8.1: peso e affidabilità occupano posizioni diverse nello stesso passo.
- **8.1 usa solo l'affidabilità**: si moltiplica per $r$ la massa di ciascun sottoinsieme proprio e la parte ridotta va all'insieme completo; poi le due tabelle scontate vengono combinate con Dempster, e conflitto e massa dell'insieme completo risultano determinati dai due passi insieme.
- **Il peso entra in 8.2**: supporto pesato $v_{ji}=w_i p_{ji}$; i primi due termini corrispondono al residuo di affidabilità di un lato moltiplicato per il supporto che l'altro dà a quel grado, il terzo al fatto che entrambi i lati puntano allo stesso grado.
- **Verifica del caso speciale ER**: quando entrambi i rapporti sono del tutto affidabili i primi due termini sono zero, e per «Buono» si ha $0.24/(0.24+0.14)\approx0.6316$, uguale alla congiunzione normalizzata delle masse originali sui singoletti.
- **I conseguenti sono memorizzati a parte**: una regola può sostenere più conclusioni insieme, e la parte indecisa non va compressa in un singolo punto.

!!! important "Formula chiave"
    $$t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2},\qquad p_j=\frac{t_j}{\sum_k t_k}$$

    Ambito di applicazione in 8.2: due evidenze indipendenti, gli elementi focali di ogni evidenza contengono un solo grado (nessun insieme composto), la stessa evidenza può sostenere più gradi insieme, le somme dei supporti di ogni riga sono 1, e $0\le w_i\le1$, $0\le r_i\le1$, $\sum_k t_k>0$.

### Limiti e costi

- **Parametri dati dall'esterno**: in questa pagina 8.3.3 adatta solo i conseguenti (l'originale consente anche di regolare sotto vincoli pesi delle regole e pesi degli attributi); quando nelle regole veloce e lenta la credenza di «Buono» vale rispettivamente 0.7 e 0.2 (vettori dei conseguenti $(0.3,0.7)$ e $(0.8,0.2)$), l'errore quadratico medio (MSE) è 0.006667 e la somma degli errori al quadrato è 0.02; pesi e coefficienti di sconto restano dati dall'esterno nel caso di esempio.
- **Numero di regole fino a centinaia o migliaia**: credenze dei conseguenti, pesi delle regole e pesi degli attributi di ogni regola sono difficili da determinare solo con giudizio soggettivo (Yang et al. 2007).
- **Ambito del caso speciale**: la formula di 8.2 richiede che gli elementi focali di ogni evidenza contengano un solo grado (nessun insieme composto) e che la somma dei supporti di ogni riga sia 1; quando un rapporto ne indica solo metà o compaiono elementi focali composti occorre tornare alla formula generale ed enumerare le intersezioni degli elementi focali.
- **Spazi di output diversi**: la combinazione scontata di 8.1 contiene una voce per l'insieme completo e ha tre colonne $(0.5931,0.2739,0.1330)$; il caso speciale ER di 8.2 dà solo $(0.6825,0.3175)$; scalando le prime due colonne di 8.1 in modo che sommino a 1 si ottiene $(0.6840,0.3160)$, diverso dal risultato ER, e la scalatura forzata a somma 1 elimina anche la voce dell'insieme completo. La differenza non è solo nello spazio di output: ER normalizza a parte pesi e affidabilità e li inserisce nello stesso passo, non è lo stesso gruppo di formule dello sconto di Shafer di 8.1, e i due percorsi non si ottengono l'uno dall'altro per scalatura.
- **Aggiunta e rimozione di regole**: dopo aver aggiunto una copia all'ordine veloce, «Buono» sale da 0.4370 a 0.5413; la difficoltà di concatenare gli attributi resta all'unità 9.

!!! warning "Errore frequente"
    Mescolare peso, supporto del grado e affidabilità in un unico coefficiente fa perdere l'identificabilità: il peso 0.6 per il supporto di grado 0.8 e la massa 0.6 per l'affidabilità 0.8 danno entrambi 0.48, e dal solo prodotto non si distingue se 0.8 sia supporto di grado o affidabilità.

## 8.1　Calcolare prima lo sconto di affidabilità {#_1}

Si regola prima la colonna dell'affidabilità, perché lo sconto agisce elemento focale per elemento focale e ha un oggetto diverso dai pesi degli attributi. Lo sconto di affidabilità moltiplica per $r$ la massa di ciascun sottoinsieme proprio e trasferisce all'insieme completo la massa ridotta, indicando che quella parte di supporto non distingue i gradi. Nell'ordine «Buono, Medio, insieme completo», il rapporto sulla puntualità dopo lo sconto vale $(0.64,0.16,0.20)$ e quello sul servizio $(0.15,0.35,0.50)$. Si assume che i due rapporti siano evidenze indipendenti sulla stessa valutazione e li si combina con la regola di Dempster.

[![Lo sconto di affidabilità lascia 0.20 non impegnati per la puntualità e 0.50 per il servizio.](../../assets/discount.png){ .lesson-figure }](../../assets/discount.png)

```pycon
>>> from dstz import Element, Evidence, ds_rule
>>> from dstz.evpiece import shafer_discounting
>>> good, fair, all_grades = (Element(s) for s in ({"好"}, {"一般"}, {"好", "一般"}))
>>> speed = Evidence({good: 0.8, fair: 0.2})
>>> service = Evidence({good: 0.3, fair: 0.7})
>>> first = shafer_discounting(speed, 0.8)
>>> second = shafer_discounting(service, 0.5)
>>> [round(first[key], 2) for key in (good, fair, all_grades)]
[0.64, 0.16, 0.2]
>>> round(ds_rule(first, second)[all_grades], 4)
0.133

```

Quando i due rapporti sostengono gradi opposti nasce conflitto, con massa $K=0.64\times0.35+0.16\times0.15=0.248$. L'intersezione è l'insieme completo solo se entrambi i lati conservano l'insieme completo. Dopo la normalizzazione la massa dell'insieme completo è quindi $0.20\times0.50/(1-K)\approx0.1330$. Questo passo usa solo l'affidabilità; la sezione successiva introduce i pesi degli attributi.

## 8.2　Calcolo a mano della regola ER di Yang e Xu {#yang-xu-er}

Lo 0.133 calcolato nella sezione precedente non dipende dai due pesi: lo 0.6 e lo 0.4 della tabella entrano in gioco solo tra gli attributi. La regola ER descrive proprio questo effetto e scrive il residuo di affidabilità come coefficiente $(1-r_i)$. Si prende il caso speciale del paper del 2013 con due evidenze indipendenti, in cui gli elementi focali di ogni evidenza contengono un solo grado (nessun insieme composto) e la somma dei supporti di ogni riga è 1. ER è l'abbreviazione di evidential reasoning. Il supporto che il rapporto $i$ dà al grado $j$ si indica con $p_{ji}$, e il supporto pesato con $v_{ji}=w_i p_{ji}$. In questo caso speciale, il prodotto dei due apporti che puntano allo stesso grado e i due contributi in cui si conserva un solo lato formano il punteggio non normalizzato.

$$
t_j=(1-r_2)v_{j1}+(1-r_1)v_{j2}+v_{j1}v_{j2}.
$$

$$
p_j=\frac{t_j}{\sum_k t_k}.
$$

Per «Buono», i supporti pesati dati da puntualità e servizio sono rispettivamente 0.48 e 0.12. Sostituendo si ottiene $0.5\times0.48+0.2\times0.12+0.48\times0.12=0.3216$. Per «Medio» i supporti pesati sono 0.12 e 0.28, con punteggio $0.5\times0.12+0.2\times0.28+0.12\times0.28=0.1496$. Dopo aver ottenuto questi due punteggi con l'equazione (40) del corollario 3 dell'originale, si divide per il punteggio totale 0.4712 come nell'equazione (29). Il fattore di proporzionalità comune ai gradi si cancella nella divisione. [Yang e Xu 2013, regola ER a due fonti](https://doi.org/10.1016/j.artint.2013.09.003)

```pycon
>>> left = [0.6 * p for p in (0.8, 0.2)]
>>> right = [0.4 * p for p in (0.3, 0.7)]
>>> scores = [(1 - 0.5) * x + (1 - 0.8) * y + x * y for x, y in zip(left, right)]
>>> [round(score, 4) for score in scores]
[0.3216, 0.1496]
>>> [round(score / sum(scores), 4) for score in scores]
[0.6825, 0.3175]

```

Questo caso speciale ER assegna il supporto finale solo ai gradi di valutazione. La combinazione scontata del passo precedente restituiva anche l'insieme completo, quindi i due spazi di output differiscono. Se il rapporto contiene di per sé la voce «Buono o Medio», occorre enumerare le intersezioni degli elementi focali nella formula generale e distinguere la parte senza valutazione dal residuo di affidabilità. Forzare le prime due colonne a sommare a 1 cancella questa informazione.

**Variante.** Si rendano entrambi i rapporti completamente affidabili, mantenendo positivi i pesi. I primi due termini della formula si annullano e il prodotto di pesi comune a numeratore e denominatore si semplifica. Per «Buono» il risultato è $0.24/(0.24+0.14)\approx0.6316$. In questo caso coincide con la congiunzione normalizzata delle due masse originali sui singoletti. Se la somma dei punteggi dei due lati per un grado è zero (per esempio con affidabilità completa e due supporti su gradi disgiunti), anche il denominatore è zero.

```pycon
>>> round(ds_rule(speed, service)[good], 4)
0.6316

```

## 8.3　Come una base di regole di credenza fornisce una valutazione {#brb}

La formula di 8.2 richiede che gli elementi focali di ogni evidenza contengano un solo grado e che la somma dei supporti di ogni riga sia 1 (nessun insieme composto); quando un rapporto ne indica solo metà o compaiono elementi focali composti, bisogna tornare alla formula generale per enumerare le intersezioni degli elementi focali. La base di regole di credenza (Belief Rule Base, BRB) scrive questo tipo di aggregazione come tabella di regole, memorizza i conseguenti a parte e permette che una regola sostenga più conclusioni insieme. Per esempio, quando l'esperto ritiene che la consegna sia veloce, la credenza che la valutazione sia «Buono» è 0.8 e quella che sia «Medio» è 0.2. Mettendo insieme queste regole e inserendo un record concreto di puntualità, si può inferire la valutazione finale con RIMER. Guardiamo prima queste due regole.

| Antecedente della regola | Peso della regola | Conseguente Buono | Conseguente Medio |
| --- | ---: | ---: | ---: |
| Veloce | 1 | 0.8 | 0.2 |
| Lento | 0.5 | 0.1 | 0.9 |

Si converte la puntualità in un punteggio da 0 a 100, dove più alto significa più veloce. Si prendono 0 e 100 come valori di riferimento per lento e veloce. Il punteggio 60 cade tra i due: con l'interpolazione lineare si ottiene lento 0.4, veloce 0.6. Si noti che i valori di riferimento sono forniti in ordine crescente, mentre la tabella delle regole mette veloce nella prima riga.

```pycon
>>> from dstz.evpiece import reference_matching, rule_activation, brb_inference
>>> slow, fast = reference_matching(60, [0, 100]).tolist()
>>> matches = [[fast], [slow]]
>>> matches
[[0.6], [0.4]]

```

### 8.3.1　Come due regole si dividono i pesi di attivazione {#activation}

Con un solo antecedente, «puntualità», le due regole corrispondono a veloce e lento. I gradi di corrispondenza dell'input sono 0.6 e 0.4, i pesi delle regole 1 e 0.5. Con un solo attributo e peso relativo dell'attributo pari a 1, si dividono i rispettivi prodotti per la somma dei prodotti e si ottengono i pesi di attivazione.

```pycon
>>> matching, weights = [0.6, 0.4], [1.0, 0.5]
>>> products = [degree * weight for degree, weight in zip(matching, weights)]
>>> activation = [value / sum(products) for value in products]
>>> [round(value, 3) for value in activation]
[0.75, 0.25]

```

Le intensità delle due regole sono $1\times0.6=0.6$ e $0.5\times0.4=0.2$. Il peso di attivazione della prima è $0.6/0.8=0.75$, quindi la massa che assegna a «Buono» è $0.75\times0.8=0.6$. Se i gradi di corrispondenza delle due regole sono entrambi zero, occorre aggiungere regole che coprano questo input: la divisione diretta incontra un denominatore nullo.

Se ogni regola richiede che più condizioni valgano contemporaneamente, si eleva a potenza il grado di corrispondenza $\alpha_{ki}$ di ogni antecedente della regola $k$ con l'esponente normalizzato $\delta_i/\max_j\delta_j$, poi si moltiplica per il peso della regola $\theta_k$. Si calcola prima l'intensità relativa $s_k$ e poi si normalizza per la somma delle intensità di tutte le regole. [Yang et al. 2006, RIMER](https://doi.org/10.1109/TSMCA.2005.851270) · [Yang et al. 2007, equazione (5)](https://doi.org/10.1109/TSMCA.2007.897606)

$$
s_k=\theta_k\prod_{i:\,\delta_i>0} \alpha_{ki}^{\delta_i/\max_j \delta_j},\qquad
w_k=\frac{s_k}{\sum_l s_l}.
$$

Qui il denominatore $\max_j\delta_j$ si calcola sugli attributi antecedenti usati da quella regola; DSTZ adotta pesi degli attributi condivisi, quindi tutte le regole usano lo stesso insieme di $\delta_i$.

I pesi degli attributi devono essere non negativi e almeno uno positivo. Gli attributi con peso zero non partecipano al prodotto, quindi anche se il grado di corrispondenza di quell'attributo è zero la regola può ancora attivarsi. Basta che un attributo con peso positivo abbia grado di corrispondenza zero perché l'intensità dell'intera regola sia zero. La normalizzazione richiede inoltre che almeno una regola abbia intensità positiva.

```pycon
>>> rule_activation(matches, rule_weights=weights).round(4).tolist()
[0.75, 0.25]
>>> beliefs = [[0.8, 0.2], [0.1, 0.9]]
>>> result = brb_inference(matches, beliefs, rule_weights=weights)
>>> result.round(4).tolist()
[0.6994, 0.3006, 0.0]

```

Perché «Buono» ha ottenuto 0.6994? Le masse che le due regole assegnano rispettivamente a «Buono», «Medio» e al residuo di peso sono $(0.6,0.15,0.25)$ e $(0.025,0.225,0.75)$. Quando entrambe le regole sostengono «Buono», oppure una sostiene «Buono» e l'altra conserva solo il residuo di peso, l'intersezione è «Buono». Sommando questi tre termini si ottiene 0.47125. Allo stesso modo «Medio» ottiene 0.2025. I conseguenti di entrambe le regole sono completi e la parte indecisa è zero. Nella normalizzazione si escludono il conflitto e la parte che entrambi i lati conservano per il peso: il denominatore è $0.47125+0.2025=0.67375$.

```pycon
>>> good_mass = 0.6 * 0.025 + 0.6 * 0.75 + 0.25 * 0.025
>>> fair_mass = 0.15 * 0.225 + 0.15 * 0.75 + 0.25 * 0.225
>>> round(good_mass / (good_mass + fair_mass), 4)
0.6994

```

### 8.3.2　Il conseguente è scritto solo a metà: dove è finito il resto del supporto {#incomplete}

Si porta la puntualità a 50 punti e si rendono le due regole di uguale peso. La prima assegna solo 0.5 a «Buono» e lascia indecisa l'altra metà. La seconda sostiene completamente «Medio». A questo punto occorre distinguere due quantità che restano sull'insieme completo.

| Regola | Buono | Medio | Conseguente indeciso | Conservato per il peso |
| --- | ---: | ---: | ---: | ---: |
| Veloce | 0.25 | 0 | 0.25 | 0.5 |
| Lento | 0 | 0.5 | 0 | 0.5 |

La massa con intersezione vuota è $0.25\times0.5=0.125$, mentre la massa che entrambe le regole conservano per il peso è $0.5^2=0.25$. Togliendo questi due termini, il denominatore è 0.625. La massa indecisa della prima regola moltiplicata per il residuo di peso della seconda lascia ancora $0.25\times0.5=0.125$ senza grado determinato. L'ultima voce del vettore restituito è quindi $0.125/0.625=0.2$.

```pycon
>>> uncertain = brb_inference([[0.5], [0.5]], [[0.5, 0], [0, 1]])
>>> uncertain.round(4).tolist()
[0.2, 0.6, 0.2]

```

**Esercizio.** Si aggiunga un altro antecedente, «servizio tempestivo», che entrambe le regole richiedono. Si supponga che il suo grado di corrispondenza sia 1 e che il suo peso d'attributo sia il doppio di quello della puntualità. I gradi di corrispondenza di veloce e lento per la puntualità diventano 0.2 e 0.8, con le due regole di uguale peso. Poiché il grado di corrispondenza del servizio è 1, il suo contributo all'intensità delle due regole è lo stesso. L'esponente della puntualità è 0.5: senza pesi degli attributi il rapporto tra veloce e lento è 1 a 4, mentre dopo la ponderazione diventa 1 a 2 (rapporto $\sqrt{0.2}/\sqrt{0.8}=1/2$). Per calcolare la valutazione finale si torna a usare il conseguente completo `beliefs` di 8.3.1.

```pycon
>>> two_inputs = [[0.2, 1.0], [0.8, 1.0]]
>>> rule_activation(two_inputs, attribute_weights=[1, 2]).round(4).tolist()
[0.3333, 0.6667]
>>> brb_inference(two_inputs, beliefs, attribute_weights=[1, 2]).round(4).tolist()
[0.2464, 0.7536, 0.0]

```

### 8.3.3　Risalire ai conseguenti dalle valutazioni degli ordini {#training}

Si hanno tre ordini con valutazioni reali: due ordini veloci hanno ricevuto 0.6 e 0.8, un ordine lento 0.2. Prendendo le utilità di «Medio» e «Buono» rispettivamente 0 e 1, il conseguente si scrive $[1-p,p]$ e la valutazione prevista è $p$. Quando ogni ordine attiva una sola regola, le due regole si possono adattare separatamente.

La somma degli errori al quadrato per gli ordini veloci è $(p-0.6)^2+(p-0.8)^2=2(p-0.7)^2+0.02$, minima per $p=0.7$. L'ordine lento ha una sola osservazione e il valore ottimo è 0.2. Si verificano questi due conseguenti con l'inferenza in avanti, notando che qui l'ordine dei gradi è «Medio, Buono».

```pycon
>>> from statistics import mean
>>> scores = [0.6, 0.8, 0.2]
>>> fitted = [[1-p, p] for p in (mean(scores[:2]), scores[2])]
>>> inputs = [[[1], [0]], [[1], [0]], [[0], [1]]]
>>> predictions = brb_inference(inputs, fitted)[:, 1].tolist()
>>> predictions
[0.7, 0.7, 0.2]
>>> round(mean((y - p)**2 for y, p in zip(scores, predictions)), 6)
0.006667

```

Questo è un caso speciale del modello di addestramento numerico di [Yang et al. 2007, §III-B](https://doi.org/10.1109/TSMCA.2007.897606). Quando due regole si attivano insieme, l'errore del medesimo ordine risente di entrambi i conseguenti. L'originale consente anche di regolare sotto vincoli pesi delle regole e pesi degli attributi.

### 8.3.4　A parità di punteggio, gli errori per grado sono uguali? {#distribution-training}

Si passano i gradi a scarso, medio, buono, con utilità rispettivamente 0, 0.5 e 1. Il primo cliente dà solo una valutazione media, mentre un altro gruppo di clienti dà metà valutazioni scarse e metà buone. Se la regola prevede una valutazione media per entrambi, che feedback danno il punteggio medio e l'errore per grado?

```pycon
>>> utility = [0, 0.5, 1]
>>> predicted = [0, 1, 0]
>>> for observed in ([0, 1, 0], [0.5, 0, 0.5]):
...     score = sum(u*b for u, b in zip(utility, observed))
...     print(score, [(p-b)**2 for p, b in zip(predicted, observed)])
0.5 [0, 0, 0]
0.5 [0.25, 1, 0.25]

```

Registrando solo il punteggio, l'errore delle due previsioni è zero. Registrando la distribuzione dei gradi, l'errore al quadrato della voce «medio» passa da 0 a 1. [Yang et al. 2007, §III-C, D](https://doi.org/10.1109/TSMCA.2007.897606) discutono rispettivamente l'addestramento con output distributivo e con output misto. Se il primo ordine ha solo il punteggio e il secondo la distribuzione, si possono calcolare separatamente l'errore di punteggio del primo e i tre errori per grado del secondo. Questo esercizio calcola le componenti dell'obiettivo di ottimizzazione; per il modo di bilanciare obiettivi diversi si vedano le equazioni (13)–(22) dell'originale.

### 8.3.5　Come due livelli di regole trasmettono il giudizio {#hierarchical}

Il primo livello fornisce la distribuzione «Medio, Buono» in base alla puntualità, e il secondo prevede su questa base se il cliente effettuerà un nuovo ordine. Le due regole del secondo livello corrispondono a «Medio» e «Buono» e danno credenze di riacquisto rispettivamente 0.1 e 0.9. Si confrontano due modi di input: prima si conserva il giudizio completo del primo livello, poi si conserva solo il grado con punteggio più alto.

```pycon
>>> repeat = [[0.9, 0.1], [0.1, 0.9]]
>>> lower = brb_inference([[1], [0]], fitted)
>>> for degrees in (lower[:2], [0, 1]):
...     upper = brb_inference([[d] for d in degrees], repeat)
...     print(round(float(upper[1]), 4))
0.759
0.9

```

Il primo livello dà $(0.3,0.7)$, e le due regole superiori di uguale peso lo usano come pesi di attivazione; le due colonne di ogni riga di `repeat` sono, in ordine, «non riacquisto, riacquisto». La massa non normalizzata del riacquisto si combina termine per termine con il metodo di 8.3.2: $0.03\times0.63+0.03\times0.3+0.7\times0.63=0.4689$, quella del non riacquisto è 0.1489, e dopo la normalizzazione la credenza del riacquisto è circa 0.759. Il secondo calcolo conserva solo «Buono», quindi la regola corrispondente a «Medio» perde il peso di attivazione 0.3 che aveva. Se i dati di addestramento contengono solo l'esito di riacquisto, si possono regolare insieme i parametri dei due livelli in base all'errore di previsione del livello superiore. [Yang et al. 2007, §IV equazioni (30)–(34)](https://doi.org/10.1109/TSMCA.2007.897606) discutono questo addestramento congiunto. L'esempio precedente fissa i parametri e mostra il passaggio tra i livelli.

### 8.3.6　All'arrivo di un nuovo ordine, serve aggiungere una regola? {#online}

Cosa succede se si aggiunge una regola duplicata quando un nuovo record ha un antecedente identico a uno esistente? Riprendendo i conseguenti appresi sopra, si aggiunge una copia all'ordine veloce e si confronta un ordine che sta a metà tra veloce e lento.

```pycon
>>> middle = [[0.5], [0.5]]
>>> rule_activation(middle).tolist()
[0.5, 0.5]
>>> copied = middle + [middle[0]]
>>> round(float(sum(rule_activation(copied)[::2])), 4)
0.6667
>>> round(float(brb_inference(middle, fitted)[1]), 4)
0.437
>>> round(float(brb_inference(copied, fitted + [fitted[0]])[1]), 4)
0.5413

```

Dopo la duplicazione le tre regole valgono un terzo ciascuna e il peso di attivazione totale dell'ordine veloce passa da metà a due terzi. La credenza di «Buono» sale di conseguenza da 0.4370 a 0.5413, anche se la copia non porta nuova informazione di valutazione. [Zhou et al. 2010](https://doi.org/10.1016/j.eswa.2009.07.067) usano nel §4 l'utilità statistica per decidere aggiunta e rimozione di regole e aggiornano i parametri ordine per ordine. Prendendo l'equazione (9), si supponga che le somme delle intensità di corrispondenza non normalizzate delle due regole sugli ordini storici siano 8 e 2, con valutazioni medie dei conseguenti 0.7 e 0.2. Moltiplicando la valutazione di ogni regola per la quota della sua intensità cumulata si ottiene il contributo di ciascuna.

```pycon
>>> strengths = [8, 2]
>>> [round(row[1]*s/sum(strengths), 2) for row, s in zip(fitted, strengths)]
[0.56, 0.04]

```

Se in futuro aumenta la quota di ordini lenti, crescerà anche il contributo della seconda regola. Prova a cambiare le intensità in `[2, 8]` e osserva l'ordine dei contributi delle due regole. Un aggiornamento online completo deve anche controllare le condizioni per aggiungere regole e la soglia di potatura.

### 8.3.7　Quando occorre estendere la base di regole di credenza {#extended}

La BRB tradizionale precedente assegna un solo grado di riferimento a ogni antecedente. Se il record di un ordine storico è «veloce 0.7, lento 0.3», conservare solo il «veloce» con corrispondenza massima perde lo 0.3 del «lento». La base di regole di credenza estesa (EBRB) permette di memorizzare una distribuzione nell'antecedente della regola. Le due registrazioni storiche sotto scelgono la stessa voce massima: solo conservando l'intera riga si vede la loro differenza. [Liu et al. 2013, rappresentazione e generazione di regole estese](https://doi.org/10.1016/j.knosys.2013.08.019)

```pycon
>>> history = [[0.7, 0.3], [1.0, 0.0]]
>>> [row.index(max(row)) for row in history]
[0, 0]
>>> [row[1] for row in history]
[0.3, 0.0]

```

Questo passo confronta solo la rappresentazione dell'antecedente. L'attuale [interfaccia BRB](../functions/evpiece/brb.md) gestisce input completi, regole congiuntive con pesi degli attributi condivisi e corrispondenza dell'antecedente a un solo grado di riferimento (una regola dà un grado di corrispondenza per un attributo), con conseguenti che possono essere distribuzioni su più gradi e possono conservare una parte indecisa. Segui il [codice di brb_inference](../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference) per vedere come si ricorrono rispettivamente `unknown` e `unused`. Per apprendere i pesi dai campioni o generare regole con distribuzioni, continua con i [paper sull'addestramento dei parametri e sulle regole estese](papers.md#rule-papers).

I casi di esempio del capitolo e l'adattamento di 8.3.3 trattano pesi delle regole, pesi degli attributi e coefficienti di affidabilità (sconto) solo come dati dall'esterno; l'originale e i lavori successivi consentono di regolare o stimare questi parametri dai dati sotto vincoli, come mostrano i paper sull'addestramento dei parametri e sulle regole estese. Resta anche un punto non trattato: qui gli attributi sono paralleli, mentre in una valutazione reale l'output di un attributo è spesso l'input del successivo, e con molte variabili le combinazioni di elementi focali da enumerare nella tabella di massa congiunta crescono in modo esponenziale nel numero di variabili. L'unità 9 affronta questa concatenazione.

## 8.4　Risorse correlate {#resources}

I casi di esempio di questo capitolo hanno solo due o tre attributi e poche regole; quando la scala cresce servono un'altra implementazione e una verifica con un confronto esterno. La [BFTA 2025, lezione 3](https://www.bfasociety.org/BFTA2025/index.html#programme) presenta la combinazione delle funzioni di credenza. Usa come confronto le due valutazioni complete di questo capitolo: porta prima pesi e affidabilità a 1, poi abbassa un solo peso.

## 8.5　Riferimenti bibliografici (References) {#references}

1. Jian-Bo Yang, Dong-Ling Xu (2013). [Evidential reasoning rule for evidence combination](https://doi.org/10.1016/j.artint.2013.09.003). *Artificial Intelligence*, 205, 1–29.
2. Jian-Bo Yang et al. (2006). [Belief rule-base inference methodology using the evidential reasoning approach—RIMER](https://doi.org/10.1109/TSMCA.2005.851270). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 36(2), 266–285.
3. Jian-Bo Yang et al. (2007). [Optimization Models for Training Belief-Rule-Based Systems](https://doi.org/10.1109/TSMCA.2007.897606). *IEEE Transactions on Systems, Man, and Cybernetics - Part A: Systems and Humans*, 37(4), 569–585.
4. Zhi-Jie Zhou et al. (2010). [A sequential learning algorithm for online constructing belief-rule-based systems](https://doi.org/10.1016/j.eswa.2009.07.067). *Expert Systems with Applications*, 37(2), 1790–1799.
5. Jun Liu et al. (2013). [A novel belief rule base representation, generation and its inference methodology](https://doi.org/10.1016/j.knosys.2013.08.019). *Knowledge-Based Systems*, 53, 129–141.
6. Glenn Shafer (1976). [A Mathematical Theory of Evidence](https://doi.org/10.1515/9780691214696). *Princeton University Press*.
7. Leilei Chang et al. (2013). [Structure learning for belief rule base expert system: A comparative study](https://doi.org/10.1016/j.knosys.2012.10.016). *Knowledge-Based Systems*, 39, 159–172.

[Unità successiva　Propagazione multivariata e previsione degli stati](networks.md) · [Percorso di apprendimento](index.md)
