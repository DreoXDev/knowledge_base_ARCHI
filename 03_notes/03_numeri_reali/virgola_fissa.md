# Virgola fissa - esercizi

Fonte: `Esercitazione1-CodificaNumeriTesto.pdf`, esercizi 20-21. Affidabilita: esercitazione ufficiale verificata.

## Da decimale a fixed point binario

1. Convertire la parte intera in binario.
2. Convertire la parte frazionaria moltiplicando ripetutamente per 2.
3. A ogni moltiplicazione:
   - scrivere 1 se il risultato e' almeno 1;
   - scrivere 0 se il risultato e' minore di 1;
   - continuare con la sola parte frazionaria.
4. Fermarsi quando la parte frazionaria diventa 0 oppure quando finiscono i bit disponibili.

## Esempio: 23.625

```text
parte intera: 23 = 00010111
parte frazionaria:
0.625 * 2 = 1.25 -> 1
0.25  * 2 = 0.50 -> 0
0.50  * 2 = 1.00 -> 1
```

Risultato con 8 bit interi e 8 bit frazionari:

```text
00010111.10100000_2
```

> Nota di controllo
> Il PDF cita il segno, ma la soluzione finale usa 8 bit per la parte intera e 8 bit per la parte frazionaria senza campo di segno separato. Manteniamo questa convenzione per coerenza con l'esercizio.

## Errore di approssimazione

$$
errore = numero\ reale - approssimante
$$

Esempio:

```text
Intervallo [5, 17.8], 7 bit
2^7 = 128 valori
ampiezza = 17.8 - 5 = 12.8
passo = 12.8 / 128 = 0.1
14.888 viene approssimato a 14.9
errore = 14.888 - 14.9 = -0.012
```

