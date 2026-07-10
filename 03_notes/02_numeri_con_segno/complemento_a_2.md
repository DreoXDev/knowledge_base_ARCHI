# Complemento a 2 - pratica

Fonte: `Esercitazione1-CodificaNumeriTesto.pdf`, esercizi 6-11. Affidabilita: esercitazione ufficiale verificata.

## Intervallo rappresentabile

Con $n$ bit:

$$
[-2^{n-1}, 2^{n-1}-1]
$$

## Da decimale positivo a CA2

Scrivere il numero in binario su $n$ bit.

## Da decimale negativo a CA2

1. Scrivere il modulo su $n$ bit.
2. Invertire tutti i bit.
3. Sommare 1.

Esempio:

```text
-59 su 8 bit:
59 = 00111011
inverti = 11000100
+1 = 11000101_CA2
```

## Da CA2 a decimale - metodo pesato

Se il MSB vale 1:

$$
valore = -2^{n-1} + \text{somma dei pesi positivi dei bit rimanenti}
$$

Esempio:

```text
11000101_CA2 = -128 + 64 + 4 + 1 = -59
```

## Da CA2 a decimale - metodo inversione

Se MSB = 1:

1. invertire i bit;
2. sommare 1;
3. leggere il modulo;
4. aggiungere il segno meno.

## Estensione del segno

In CA2 l'estensione del segno si fa replicando il bit piu significativo a sinistra.

```text
101_CA2 = -3
1101_CA2 = -3
111101_CA2 = -3
```

Sono lo stesso valore se interpretati con lunghezze coerenti.

## Sottrazioni verificate

```text
53 - 35 = 18
15 - 38 = -23 = 11101001_CA2 su 8 bit
```

Per l'esercizio 10 il dettaglio grafico della somma e dei riporti non e' leggibile nell'estrazione testuale, ma il risultato aritmetico e' verificato.

