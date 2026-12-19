# Esperimento completo　Una previsione inoltrata

Domani c'è una consegna all'aperto. Passare a un veicolo coperto costa 7.5 unità di costo in più. Il veicolo scoperto perde 10 se piove e 0 se non piove. Il decisore usa BetP per calcolare il costo atteso. Il radar e la stazione a terra forniscono un'osservazione ciascuno, e la piattaforma inoltra anche il record grezzo del radar. Che effetto avrebbe sulla scelta del veicolo trattare i tre messaggi come osservazioni indipendenti?

[![Il rapporto del radar R7 arriva due volte, direttamente e attraverso la piattaforma. Il rapporto della stazione S3 arriva una volta.](../../assets/forwarded.png){ .lesson-figure }](../../assets/forwarded.png)

Questo esperimento verifica in tre punti l'effetto delle osservazioni ripetute sulla decisione.

1. Con due record indipendenti si calcolano conflitto, limiti inferiore e superiore della pioggia e costo atteso.
2. Se si conta l'inoltro come terza fonte indipendente, cambia la scelta del veicolo?
3. Guardando solo il vettore finale delle masse, si riesce a scoprire quale messaggio è una copia?

## Primo passo　Fissare prima fonti e quadro

Qui i processi generativi delle due osservazioni originali sono trattati come indipendenti e il quadro è pioggia e sereno. Per ogni messaggio si registrano, nell'ordine, canale, numero dell'osservazione originale e tavola delle masse. Deduplicando per numero dell'osservazione originale, si controlla prima che le tavole delle masse sotto lo stesso numero coincidano.

```pycon
>>> from functools import reduce
>>> from dstz import Element, Evidence, Graph, bel, pl, ds_rule
>>> from dstz.evpiece import conjunctive_rule, conflict_mass
>>> from dstz.evpiece import pignistic_probability_transformation as betp
>>> rain, dry, sky = Element({"雨"}), Element({"晴"}), Element({"雨", "晴"})
>>> radar = Evidence({rain: 0.6, sky: 0.4})
>>> station = Evidence({dry: 0.3, sky: 0.7})
>>> messages = [("雷达", "R7", radar), ("地面站", "S3", station), ("平台", "R7", radar)]
>>> unique = {}
>>> for channel, origin, observation in messages:
...     if origin in unique and unique[origin] != observation:
...         raise ValueError("同一观测出现两个版本")
...     unique[origin] = observation
>>> len(messages), len(unique)
(3, 2)
>>> raw = reduce(conjunctive_rule, unique.values())
>>> valid = reduce(ds_rule, unique.values())
>>> round(raw[Element(set())], 3), round(bel(rain, valid), 4), round(pl(rain, valid), 4)
(0.18, 0.5122, 0.8537)

```

## Secondo passo　Controllare il risultato con un altro percorso di calcolo

Il percorso sparso interseca gli elementi focali. Il percorso vettoriale li dispone secondo gli indici binari e realizza la congiunzione tramite la moltiplicazione delle funzioni comuni. Qui le tre funzioni di combinazione ricevono due input alla volta. `reduce` combina prima i primi due, poi inserisce via via le osservazioni rimanenti. Nel confronto voce per voce vanno confrontate tutte e quattro le componenti, compreso l'insieme vuoto.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors, mass_vector
>>> frame = ["雨", "晴"]
>>> arrays = [mass_vector(m, frame) for m in unique.values()]
>>> via_vector = reduce(combine_vectors, arrays)
>>> via_vector.round(4).tolist()
[0.18, 0.42, 0.12, 0.28]
>>> float(abs(via_vector - mass_vector(raw, frame)).max()) < 1e-12
True

```

I due vettori hanno la stessa lunghezza; occorre anche verificare quale tempo rappresenta ciascuna posizione. Mantenendo l'ordine del radar come pioggia, sereno e cambiando solo l'ordine della stazione a terra in sereno, pioggia, si ricalcola la congiunzione.

```pycon
>>> wrong_order = mass_vector(station, ["晴", "雨"])
>>> combine_vectors(arrays[0], wrong_order).round(4).tolist()
[0.0, 0.72, 0.0, 0.28]

```

Dopo lo scambio, lo 0.3 che la stazione a terra assegna al sereno viene letto come supporto alla pioggia. I due termini prima mutuamente esclusi ora puntano allo stesso esito e il conflitto scende da 0.18 a 0. La massa della pioggia è ora $1-0.4\times0.7=0.72$. Ciò mostra che l'operazione vettoriale richiede che tutte le fonti usino lo stesso ordine degli atomi.

## Terzo passo　Rintracciare il messaggio che cambia la decisione

```pycon
>>> counted_twice = ds_rule(valid, radar)
>>> for fused in (valid, counted_twice):
...     probability = betp(fused)[Element("雨")]
...     cost = probability * 10
...     print(round(probability, 4), round(cost, 2), "带顶棚" if cost > 7.5 else "敞篷")
0.6829 6.83 敞篷
0.861 8.61 带顶棚
>>> duplicate_pair = ds_rule(radar, radar)
>>> round(duplicate_pair[rain], 2), round(conflict_mass(duplicate_pair, station), 3)
(0.84, 0.252)

```

Combinando lo stesso record del radar come due evidenze indipendenti, la massa della pioggia passa da 0.6 a $1-0.4^2=0.84$. Combinando poi l'osservazione della stazione a terra, il conflitto passa da 0.18 a 0.252. La massa non normalizzata della pioggia è $0.84\times0.7=0.588$, quella dell'insieme completo $0.16\times0.7=0.112$. BetP vale $(0.588+0.112/2)/0.748$. Contare una volta in più lo stesso record fa superare al costo atteso la soglia di 7.5.

## Quarto passo　Leggere insieme evidenza e registro delle fonti

```pycon
>>> provenance = Graph({"R7", "S3", "雷达", "地面站", "平台"},
...                    [(origin, channel) for channel, origin, _ in messages])
>>> sorted(target for origin, target in provenance.edges if origin == "R7")
['平台', '雷达']

```

Qui gli archi del grafo registrano «quale record originale ha prodotto quale messaggio». Due strumenti davvero indipendenti possono anche riportare per caso numeri identici, e il vettore finale non distingue le due situazioni. La deduplicazione si basa sull'identificatore dell'osservazione. Se anche le relazioni tra fonti sono incerte, si possono assegnare masse a grafi di fonti candidati come nell'[esperimento sull'insieme di grafi](graphset.md), specificando a parte come trattare le dipendenze in ciascun grafo.

## Variante　Un'altra stazione radar dà esattamente gli stessi valori

Ora dalla piattaforma arriva l'osservazione indipendente di un'altra stazione radar, R8. Essa fornisce masse esattamente uguali a quelle di R7. Mantenendo le variabili dei primi quattro passi, prevedere le quattro componenti e la scelta del veicolo.

```pycon
>>> independent = {**unique, "R8": Evidence({rain: 0.6, sky: 0.4})}
>>> raw_three = reduce(conjunctive_rule, independent.values())
>>> vectors = [mass_vector(m, frame) for m in independent.values()]
>>> vector_three = reduce(combine_vectors, vectors)
>>> len(independent), vector_three.round(4).tolist()
(3, [0.252, 0.588, 0.048, 0.112])
>>> float(abs(vector_three - mass_vector(raw_three, frame)).max()) < 1e-12
True
>>> fused_three = reduce(ds_rule, independent.values())
>>> cost_three = 10 * betp(fused_three)[Element("雨")]
>>> round(cost_three, 2), "带顶棚" if cost_three > 7.5 else "敞篷"
(8.61, '带顶棚')

```

Questa volta il costo è esattamente 8.61, lo stesso calcolato nel terzo passo contando per errore la copia. La differenza va cercata nel registro di acquisizione. R8 ha un proprio processo di misura, mentre l'inoltro di R7 da parte della piattaforma aggiunge solo un canale di trasmissione. Nella realtà, anche con numeri diversi, occorre verificare se due apparecchi condividono dati a monte.

## Approfondimento　Quando cambiare veicolo se anche il grafo delle fonti è incerto {#uncertain-source}

La piattaforma ha perso il numero dell'osservazione. Il log ammette solo due spiegazioni: l'inoltro di R7 oppure un R8 indipendente. Per decidere occorre stimare la probabilità che il messaggio della piattaforma provenga da R8 e trovare la probabilità critica che fa cambiare la scelta del veicolo.

Stimare la probabilità della fonte richiede registri di acquisizione aggiuntivi o un modello. Qui si calcola prima la probabilità critica. Si usa il `provenance` precedente per il caso dell'inoltro e si costruisce un altro grafo per R8. Si conviene che i due grafi siano i casi completi, mutuamente esclusivi ed esaustivi, e che la massa di ciascuno sia la probabilità assegnata a quel caso dopo aver letto il registro. Per ciascun grafo si riprendono i costi attesi condizionali già calcolati.

```pycon
>>> independent_graph = Graph({"R7", "S3", "R8", "雷达", "地面站", "平台"},
...                           [("R7", "雷达"), ("S3", "地面站"), ("R8", "平台")])
>>> copy_case, new_case = Element(provenance), Element(independent_graph)
>>> cost_two = 10 * betp(valid)[Element("雨")]
>>> costs = {copy_case: cost_two, new_case: cost_three}
>>> for p in (0.3, 0.4):
...     scenarios = Evidence({copy_case: 1 - p, new_case: p})
...     expected = sum(weight * costs[case] for case, weight in scenarios.items())
...     print(p, round(expected, 2), "带顶棚" if expected > 7.5 else "敞篷")
0.3 7.36 敞篷
0.4 7.54 带顶棚

```

Si indichi con $p$ la probabilità del caso R8. Il costo atteso del veicolo scoperto è $(1-p)C_2+pC_3$, dove $C_2$ e $C_3$ derivano rispettivamente da due e tre osservazioni indipendenti. Uguagliandolo a 7.5 e usando i costi non arrotondati si trova il punto critico.

[![I costi attesi si incrociano alla probabilità 0.3767 che la piattaforma abbia un'osservazione indipendente.](../../assets/vehicle-cost.png){ .lesson-figure }](../../assets/vehicle-cost.png)

```pycon
>>> threshold = (7.5 - cost_two) / (cost_three - cost_two)
>>> round(threshold, 4)
0.3767

```

Quando $p$ coincide esattamente con il valore critico non arrotondato, i costi attesi dei due veicoli sono uguali. Il codice sopra, a parità, preferisce il veicolo scoperto.

**Decisione intervallare.** Se il log riesce solo a limitare $p$ a $[0.3,0.4]$, questo intervallo attraversa il punto critico. Ciascun veicolo è più conveniente per una parte delle probabilità compatibili. Adottando il criterio della [minimizzazione della perdita attesa peggiore](decisions.md), il costo peggiore del veicolo scoperto è circa 7.54 mentre il veicolo coperto resta sempre a 7.5, quindi si sceglie il veicolo coperto. Se in seguito si conferma che $p$ è al massimo 0.3, in tutto l'intervallo il veicolo scoperto è più conveniente.

Qui si fa una media ponderata dei costi sotto i due grafi. Se si calcolasse direttamente l'[intersezione dei due grafi](graphset.md#partial-graphs), entrambi gli archi verso la piattaforma sparirebbero e resterebbero solo i record comuni, dai quali non si può leggere quale costo usare.

**Tre cose da verificare leggendo il codice.** [Come si somma la congiunzione](../../api/evpiece/dual.md#dstz.evpiece.dual.combine_focals), [come si moltiplicano e si invertono i vettori](../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors), [come BetP tratta l'insieme vuoto](../../api/evpiece/single.md#dstz.evpiece.single.pignistic_probability_transformation). Per riesaminare l'implementazione di altre ricerche si può proseguire da [lavori originali ed esperimenti di riproduzione](../../development/validation.md).

## Risorse correlate {#resources}

[BFTA 2025 Lezione 2 · Misurare l'incoerenza](https://www.bfasociety.org/BFTA2025/index.html#programme) offre appunti pubblici. Si calcoli una volta il rapporto inoltrato dalla piattaforma e poi due volte, confrontando il cambiamento della massa dell'insieme vuoto e dell'azione finale.

## Riferimenti bibliografici {#references}

1. Philippe Smets, Robert Kennes (1994). [The transferable belief model](https://doi.org/10.1016/0004-3702%2894%2990026-4). *Artificial Intelligence*, 66(2), 191–234.
2. Philippe Smets (2002). [The application of the matrix calculus to belief functions](https://doi.org/10.1016/S0888-613X%2802%2900066-X). *International Journal of Approximate Reasoning*, 31(1-2), 1–30.
3. Thierry Denœux (2008). [Conjunctive and disjunctive combination of belief functions induced by nondistinct bodies of evidence](https://doi.org/10.1016/j.artint.2007.05.008). *Artificial Intelligence*, 172(2-3), 234–264.

[Leggere i filoni di ricerca per dibattito](traditions.md) · [Guida capitolo per capitolo alla raccolta classica](classics.md) · [Percorso di studio](index.md)
