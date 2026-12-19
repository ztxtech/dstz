# Calcola masse dalle distanze dai prototipi

[`dstz.enn` API](../../api/enn.md)

## Esaminare la massa dell'insieme completo con prototipi di opinione opposta {#usage-dstz.enn.prototype_masses}

[`prototype_masses` · Vedi principio e parametri](../../api/enn.md#dstz.enn.prototype_masses)

Allinea prima le scale delle caratteristiche di campione e prototipi, poi compila appartenenza, affidabilità e precisione nell'ordine delle righe dei prototipi.
Nell'esempio il campione coincide con il primo prototipo ma l'affidabilità è solo 0.5, quindi metà della massa resta all'insieme completo.
Aggiungendo un prototipo altrettanto affidabile ma a favore dell'altra classe, le due classi e l'insieme completo occupano ciascuno circa un terzo; l'ultimo termine rappresenta la massa che non distingue ancora le due classi.

```pycon
>>> from dstz.enn import prototype_masses
>>> prototype_masses([0], [[0]], [[1, 0]], [0.5], [1]).tolist()
[0.5, 0.0, 0.5]
>>> masses = prototype_masses([0], [[0], [0]], [[1, 0], [0, 1]], [0.5, 0.5], [1, 1])
>>> [round(float(value), 4) for value in masses]
[0.3333, 0.3333, 0.3333]

```
