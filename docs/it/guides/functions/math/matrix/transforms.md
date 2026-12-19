# Elabora vettori di massa in batch

[`dstz.math.matrix.transforms` API](../../../../api/math/matrix/transforms.md)

## Convertire un dizionario di elementi focali in un vettore calcolabile in lotti {#usage-dstz.math.matrix.transforms.mass_vector}

[`mass_vector` · Vedi principio e parametri](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.mass_vector)

Prima di unire più record, fissa per tutti la stessa lista di atomi. Nell'esempio il blu
precede il rosso, quindi la massa che sostiene solo il rosso compare all'indice `2`. Il record
successivo, anche se contiene solo il blu, deve usare la stessa lista.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.transforms import mass_vector
>>> mass_vector(Evidence({Element('red'): 1.0}), ['blue', 'red']).tolist()
[0.0, 0.0, 1.0, 0.0]

```

## Leggere gli elementi focali di un campione in un'operazione in lotti {#usage-dstz.math.matrix.transforms.from_mass_vector}

[`from_mass_vector` · Vedi principio e parametri](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.from_mass_vector)

Scegli una riga del lotto e ricostruiscila con l'ordine degli atomi usato in codifica. Nell'esempio la prima voce `0.25` resta come massa dell'insieme vuoto.
Se è confermato che `1e-14` è un errore di arrotondamento, si può impostare `atol=1e-12` per filtrarlo. In addestramento si dovrebbe decodificare solo dopo aver completato la differenziazione.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.transforms import from_mass_vector
>>> from_mass_vector([0.25, 0.75], ['red'])[Element(set())]
0.25
>>> len(from_mass_vector([1e-14, 1.0], ['red'], atol=1e-12))
1

```

## Calcolare i limiti inferiore e superiore del supporto di un candidato {#usage-dstz.math.matrix.transforms.belief_transform}

[`belief_transform` · Vedi principio e parametri](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.belief_transform)

Con lo stesso vettore calcola prima il `belief` predefinito, poi scegli `plausibility`. Nell'esempio l'indice `1` corrisponde
al primo atomo: il supporto certo che riceve è `0.5`, mentre includendo anche la massa che potrebbe ancora sostenerlo si ottiene `0.75`.
Per recuperare le masse imposta `inverse=True` e, quando la massa totale non è 1, passa `total_mass`.

```pycon
>>> from dstz.math.matrix.transforms import belief_transform
>>> belief_transform([0.25, 0.5, 0, 0.25]).tolist()
[0.0, 0.5, 0.0, 0.75]
>>> belief_transform([0.25, 0.5, 0, 0.25], domain="plausibility").tolist()
[0.0, 0.75, 0.25, 0.75]
>>> belief_transform([0, 0.75], inverse=True).tolist()
[0.25, 0.75]

```

## Sommare in lotti senza costruire matrici grandi {#usage-dstz.math.matrix.transforms.powerset_transform}

[`powerset_transform` · Vedi principio e parametri](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.powerset_transform)

Metti la massa di ogni campione nell'ultima dimensione. Scegli `commonality` se vuoi sapere quali elementi focali contengono un insieme dato,
`implicability` se vuoi contare solo gli elementi focali contenuti in quell'insieme. Il secondo esempio, dopo la trasformata e l'inversa, recupera
`[0.25, 0.75]`; nell'inversione va mantenuto il `domain` usato in avanti.

```pycon
>>> from dstz.math.matrix.transforms import powerset_transform
>>> powerset_transform([0, 0.25, 0, 0.75]).tolist()
[1.0, 1.0, 0.75, 0.75]
>>> values = powerset_transform([0.25, 0.75], domain="implicability")
>>> powerset_transform(values, domain="implicability", inverse=True).tolist()
[0.25, 0.75]

```

## Unire in una volta vettori di massa prodotti da due lotti di modelli {#usage-dstz.math.matrix.transforms.combine_vectors}

[`combine_vectors` · Vedi principio e parametri](../../../../api/math/matrix/transforms.md#dstz.math.matrix.transforms.combine_vectors)

L'ultima dimensione dei due lati deve usare lo stesso ordine dei sottoinsiemi. Nell'esempio i due modelli scelgono rispettivamente solo il primo e il secondo atomo.
Per impostazione predefinita la congiunzione mette la massa all'indice `0`, indicando conflitto totale. Con `disjunctive` la massa passa all'ultima voce,
indicando che entrambi gli atomi restano candidati. Con input in lotti si può leggere il risultato riga per riga con lo stesso metodo.

```pycon
>>> from dstz.math.matrix.transforms import combine_vectors
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0]).tolist()
[1.0, 0.0, 0.0, 0.0]
>>> combine_vectors([0, 1, 0, 0], [0, 0, 1, 0], rule="disjunctive").tolist()
[0.0, 0.0, 0.0, 1.0]
>>> combine_vectors([0, 1, 0, 0], [0, 1, 0, 0], rule="xor").tolist()
[1.0, 0.0, 0.0, 0.0]

```
