# Method card - Complemento a 2

Fonte: `Esercitazione1-CodificaNumeriTesto.pdf`, esercizi 6-11.

## Intervallo rappresentabile

Con $n$ bit:

$$
[-2^{n-1}, 2^{n-1}-1]
$$

## Decimale positivo -> CA2

Scrivere il numero in binario su $n$ bit.

## Decimale negativo -> CA2

1. Scrivere il modulo su $n$ bit.
2. Invertire tutti i bit.
3. Sommare 1.

## CA2 -> decimale, metodo pesato

Se MSB = 1:

$$
valore = -2^{n-1} + \text{pesi positivi dei bit rimanenti}
$$

## CA2 -> decimale, metodo inversione

1. Invertire i bit.
2. Sommare 1.
3. Leggere il modulo.
4. Aggiungere il segno meno.

## Esempio

```text
-59 su 8 bit = 11000101_CA2
11000101_CA2 = -128 + 64 + 4 + 1 = -59
```

## Estensione del segno

Replicare il MSB a sinistra.

