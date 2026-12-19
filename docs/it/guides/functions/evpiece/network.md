# Inferisci distribuzioni marginali da relazioni multivariate

[`dstz.evpiece.network` API](../../../api/evpiece/network.md)

## Inferire lo stato della strada dalla relazione tra clima e strada {#usage-dstz.evpiece.network.infer_marginal}

[`infer_marginal` · Vedi principio e parametri](../../../api/evpiece/network.md#dstz.evpiece.network.infer_marginal)

Si dispongono clima e strada in righe secondo l'ordine dei nomi di colonna e si mettono in uno stesso elemento focale le righe non distinguibili.
Nell'esempio, con pioggia o con neve la strada è bagnata, quindi interrogando solo la strada si ottiene 1.0 per bagnata.
Dopo aver aggiunto altri rapporti, per vedere le quote in contraddizione si può disattivare la normalizzazione e guardare la massa dell'insieme vuoto.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import infer_marginal
>>> source = Evidence({Element({('雨', '湿'), ('雪', '湿')}): 1.0})
>>> infer_marginal([(('天气', '路面'), source)], ('路面',))[Element({'湿'})]
1.0

```

## Implementazione interna

Queste funzioni di supporto sono fornite per leggere il codice sorgente e per il debug.

### Verificare i nomi delle colonne prima di unire le tabelle {#usage-dstz.evpiece.network._check_scope}

[`_check_scope` · Vedi principio e parametri](../../../api/evpiece/network.md#dstz.evpiece.network._check_scope)

Quando si importa una tabella di relazione, si mettono i nomi delle colonne in una tupla nel loro ordine originale e si controllano prima i duplicati e le colonne vuote.
Nell'esempio clima e stato della strada sono due nomi validi, quindi il valore restituito è None e il controllo dà True.
Poi si devono ancora controllare il numero e l'ordine delle colonne delle righe di dati reali.

```pycon
>>> from dstz.evpiece.network import _check_scope
>>> _check_scope(('天气', '路况')) is None
True

```

### Fondere più percorsi che portano alla stessa relazione {#usage-dstz.evpiece.network._accumulate}

[`_accumulate` · Vedi principio e parametri](../../../api/evpiece/network.md#dstz.evpiece.network._accumulate)

Per controllare la massa totale del risultato dell'inferenza, verificare prima se nella tabella ci sono masse ordinarie o logaritmi naturali.
Nell'esempio si scrive un percorso ordinario nella tabella vuota e poi si legge il valore 0.5. Se si usa la modalità logaritmica,
tutti i percorsi vanno prima portati al logaritmo: sommare direttamente i valori nella tabella non rappresenta più la massa totale.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _accumulate
>>> result = Evidence()
>>> _accumulate(result, Element({(1,)}), 0.5, False)
>>> sum(result.values())
0.5

```

### Allineare le colonne comuni di due rapporti di sensori {#usage-dstz.evpiece.network._join}

[`_join` · Vedi principio e parametri](../../../api/evpiece/network.md#dstz.evpiece.network._join)

La stessa grandezza fisica deve usare nelle due tabelle gli stessi nomi di colonna e le stesse unità, per potersi abbinare per valore.
Nell'esempio entrambi i lati supportano solo la temperatura 30 e dopo il join restano la stessa colonna, la stessa riga e la massa unitaria, quindi il confronto dà True.
Se i nomi delle due colonne non coincidono, il join le tratta come variabili diverse.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> factor = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _join(factor, factor) == factor
True

```

### Trovare la causa dell'assenza di righe abbinate per una colonna con lo stesso nome {#usage-dstz.evpiece.network._join.connect}

[`_join.connect` · Vedi principio e parametri](../../../api/evpiece/network.md#dstz.evpiece.network._join.connect)

Si passa tramite la funzione di join esterna due rapporti con la sola colonna temperatura, conservando la massa grezza per vedere il conflitto.
Nell'esempio un lato ha solo 30 e l'altro solo 31; nessuna riga soddisfa entrambi i record, quindi si ottiene l'insieme vuoto.
Controllare prima unità e precisione di misura, poi stabilire se le due osservazioni sono davvero mutuamente esclusive.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _join
>>> left = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> right = (('温度',), Evidence({Element({(31,)}): 1.0}))
>>> next(iter(_join(left, right)[1])).value
set()

```

### Controllare la massa di compatibilità dopo aver eliminato l'ultima colonna {#usage-dstz.evpiece.network._project}

[`_project` · Vedi principio e parametri](../../../api/evpiece/network.md#dstz.evpiece.network._project)

Quando un gruppo di variabili non interessa l'interrogazione, si può usare la tupla vuota come colonne di destinazione per controllare quanta massa di compatibilità resta.
Nell'esempio la riga che porta la temperatura 30 diventa, dopo la proiezione, la tupla vuota, e l'insieme che la contiene conserva massa 1.0.
Attenzione a distinguere la relazione a zero colonne con una riga dalla relazione vuota senza alcuna riga: la seconda indica conflitto.

```pycon
>>> from dstz.core.atom import Element
>>> from dstz.core.distribution import Evidence
>>> from dstz.evpiece.network import _project
>>> source = (('温度',), Evidence({Element({(30,)}): 1.0}))
>>> _project(source, ())[1][Element({()})]
1.0

```
