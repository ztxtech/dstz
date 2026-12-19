# Combina e ritrai evidenza con matrici

[`dstz.math.matrix.dual` API](../../../../api/math/matrix/dual.md)

## Verificare una regola di combinazione con una matrice scelta {#usage-dstz.math.matrix.dual.matrix_rule}

[`matrix_rule` · Vedi principio e parametri](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.matrix_rule)

L'ordine degli atomi della matrice va passato così com'è a `fod`. L'esempio verifica la congiunzione con `get_qfrm(2)`:
si leggono prima il conflitto `0.75` e il `0.25` lasciato ad `A`, poi si mette il risultato al primo posto e si imposta `mul=False` per ritirare la seconda evidenza.
La seconda evidenza lascia `0.25` all'insieme completo, quindi ogni somma sui sovrainsiemi è maggiore di zero e dopo il ritiro si recupera la prima evidenza.
Se essa supportasse solo `B`, dopo la congiunzione non si distinguerebbe se la prima evidenza supporti `A` o l'insieme vuoto. Con `0/0` si ottiene solo una soluzione candidata.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.const import get_qfrm
>>> from dstz.math.matrix.dual import matrix_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> matrix, frame = get_qfrm(2), ['A', 'B']
>>> result = matrix_rule(first, second, matrix, frame)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)
>>> matrix_rule(result, second, matrix, frame, mul=False) == first
True

```

## Conservare il disaccordo tra due dispositivi {#usage-dstz.math.matrix.dual.conjunctive_rule}

[`conjunctive_rule` · Vedi principio e parametri](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.conjunctive_rule)

Quando due dispositivi valutano indipendentemente lo stesso bersaglio, si può prima calcolare la congiunzione per vedere quanta evidenza si contraddice.
Nell'esempio il primo supporta solo `A`, il secondo dà `0.75` a `B` e lascia il resto a `A` o `B`.
Lo `0.75` dell'insieme vuoto nel risultato è il conflitto, mentre la massa lasciata ad `A` è `0.25`.
Se occorre normalizzare ulteriormente sulla massa non vuota, si consideri `dstz.ds_rule`.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import conjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> result = conjunctive_rule(first, second)
>>> result[Element(set())], result[Element({'A'})]
(0.75, 0.25)

```

## Ritirare un dispositivo da un risultato congiuntivo {#usage-dstz.math.matrix.dual.de_conjunctive_rule}

[`de_conjunctive_rule` · Vedi principio e parametri](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_conjunctive_rule)

Quando un dispositivo deve essere ricalibrato, si può prima rimuovere l'evidenza che aveva contribuito. Si passa come `ev1` il risultato congiuntivo che conserva il conflitto,
e come `ev2` l'evidenza del dispositivo originale. L'esempio recupera la massa `1.0` dell'altro dispositivo su `A`.
Qui `ev2` assegna `0.25` all'insieme completo, quindi ogni somma sui sovrainsiemi è non nulla. Se una somma sui sovrainsiemi è zero,
ci possono essere più evidenze che producono lo stesso risultato anche conservando il conflitto. Se si è salvato solo il risultato normalizzato, la quantità di conflitto originale
è già andata persa. In entrambi i casi conviene ricalcolare dai dati originali.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_conjunctive_rule
>>> combined = Evidence({Element(set()): 0.75, Element({'A'}): 0.25})
>>> known = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> de_conjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## Raccogliere i candidati supportati da almeno un dispositivo {#usage-dstz.math.matrix.dual.disjunctive_rule}

[`disjunctive_rule` · Vedi principio e parametri](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.disjunctive_rule)

Quando si sa solo che almeno uno dei dispositivi è affidabile e non si può stabilire quale, si conservano i candidati presenti in entrambi.
Nell'esempio il primo sceglie solo `A`, il secondo sceglie `B` oppure ammette entrambi. Dopo la combinazione la massa di `{'A', 'B'}` è `1.0`,
a indicare che i due candidati non sono ancora distinguibili: non se ne può dedurre che valgano metà ciascuno.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import disjunctive_rule
>>> first = Evidence({Element({'A'}): 1.0})
>>> second = Evidence({Element({'B'}): 0.75, Element({'A', 'B'}): 0.25})
>>> disjunctive_rule(first, second)[Element({'A', 'B'})]
1.0

```

## Ripristinare l'altra evidenza a partire dai candidati uniti {#usage-dstz.math.matrix.dual.de_disjunctive_rule}

[`de_disjunctive_rule` · Vedi principio e parametri](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual.de_disjunctive_rule)

Note l'assegnazione originale di una fonte e il risultato disgiuntivo delle due, si passano nell'ordine «risultato, fonte nota».
Nell'esempio la fonte nota ha massa `0.25` sull'insieme vuoto, che conserva l'informazione necessaria a distinguere l'altra evidenza,
quindi si può recuperare la massa `1.0` su `A`. Se le somme sui sottoinsiemi della fonte nota contengono zero, conviene conservare anche i record originali.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import de_disjunctive_rule
>>> combined = Evidence({Element({'A'}): 0.25, Element({'A', 'B'}): 0.75})
>>> known = Evidence({Element(set()): 0.25, Element({'B'}): 0.75})
>>> de_disjunctive_rule(combined, known)[Element({'A'})]
1.0

```

## Implementazione interna

Queste funzioni di supporto sono fornite per leggere il codice sorgente e per il debug.

### Individuare le componenti nulle nella combinazione inversa {#usage-dstz.math.matrix.dual._combine}

[`_combine` · Vedi principio e parametri](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._combine)

Quando si esegue il debug di `matrix_rule`, si guardano prima i due array trasformati. Si mette il valore già combinato a sinistra,
il fattore noto a destra e si passa `False`. Nell'esempio il primo termine dà `0.5`,
il secondo ha due zeri e lo zero restituito è solo un valore candidato. Con l'evidenza originale conviene chiamare direttamente la funzione di combinazione inversa corrispondente.

```pycon
>>> from dstz.math.backend import as_array
>>> from dstz.math.matrix.dual import _combine
>>> _combine(as_array([1, 0]), as_array([2, 0]), False).tolist()
[0.5, 0.0]

```

### Stabilire se il risultato dell'inversione può essere una distribuzione di massa {#usage-dstz.math.matrix.dual._positive_masses}

[`_positive_masses` · Vedi principio e parametri](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._positive_masses)

Per controllare il risultato dell'inversione si passa l'ordine originale degli atomi. Nell'esempio le due posizioni rappresentano l'insieme vuoto e `{'A'}`,
e la distribuzione restituita conserva solo la seconda con massa `1.0`. Se il valore negativo supera la tolleranza, torna a verificare matrice e fattore noto:
prendere direttamente il valore assoluto cambierebbe la distribuzione di massa.

```pycon
>>> from dstz import Element
>>> from dstz.math.matrix.dual import _positive_masses
>>> _positive_masses([0, 1], ['A'])[Element({'A'})]
1.0

```

### Verificare la trasformazione scelta da una regola di combinazione {#usage-dstz.math.matrix.dual._standard_rule}

[`_standard_rule` · Vedi principio e parametri](../../../../api/math/matrix/dual.md#dstz.math.matrix.dual._standard_rule)

Per fare debug della regola standard, si parte da un'evidenza che supporta solo `A` per un controllo rapido. Per la congiunzione si usa `commonality`
e si passa `True`: entrambe le volte si determina `A`, quindi il risultato deve restare invariato. Su dati reali si possono usare direttamente
`conjunctive_rule` o `disjunctive_rule`, che scelgono la trasformazione.

```pycon
>>> from dstz import Element, Evidence
>>> from dstz.math.matrix.dual import _standard_rule
>>> source = Evidence({Element({'A'}): 1.0})
>>> _standard_rule(source, source, 'commonality', True) == source
True

```
