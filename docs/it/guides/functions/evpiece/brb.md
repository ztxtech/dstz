# Inferisci distribuzioni di gradi con una base di regole di credenza

[`dstz.evpiece.brb` API](../../../api/evpiece/brb.md)

## Convertire un valore misurato in gradi di corrispondenza per ciascun livello {#usage-dstz.evpiece.brb.reference_matching}

[`reference_matching` · Vedi principio e parametri](../../../api/evpiece/brb.md#dstz.evpiece.brb.reference_matching)

Ogni attributo usa i propri valori di riferimento crescenti. Nell'esempio 70 si trova fra 60 e 100, con gradi di corrispondenza 0.75 e 0.25 rispettivamente per il livello medio e quello alto. Si sceglie la colonna corrispondente in base all'antecedente della regola.

```pycon
>>> from dstz.evpiece import reference_matching
>>> reference_matching([60, 70], [0, 60, 100]).tolist()
[[0.0, 1.0, 0.0], [0.0, 0.75, 0.25]]

```

## Controllare quali regole sono attivate dall'input corrente {#usage-dstz.evpiece.brb.rule_activation}

[`rule_activation` · Vedi principio e parametri](../../../api/evpiece/brb.md#dstz.evpiece.brb.rule_activation)

Ogni riga è una regola, ogni colonna è il grado di corrispondenza di un input a un antecedente di quella regola. Nell'esempio il peso della seconda regola è dimezzato e il rapporto di attivazione passa da 3 a 2 a 3 a 1.

```pycon
>>> from dstz.evpiece import rule_activation
>>> rule_activation([[0.6], [0.4]], rule_weights=[1, 0.5]).round(4).tolist()
[0.75, 0.25]

```

## Inferire una distribuzione di gradi da più regole di credenza {#usage-dstz.evpiece.brb.brb_inference}

[`brb_inference` · Vedi principio e parametri](../../../api/evpiece/brb.md#dstz.evpiece.brb.brb_inference)

Le regole si allineano per riga e le colonne dei conseguenti si compilano nello stesso ordine dei gradi. Nell'esempio le due regole hanno la stessa attivazione, e metà credenza della prima regola non è assegnata. L'ultima voce dell'output è la quota che dopo la fusione resta non assegnata a nessun grado.

```pycon
>>> from dstz.evpiece import brb_inference
>>> result = brb_inference([[1], [1]], [[0.5, 0], [0, 1]])
>>> result.round(4).tolist()
[0.2, 0.6, 0.2]

```
