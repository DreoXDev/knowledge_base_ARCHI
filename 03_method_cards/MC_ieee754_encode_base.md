# MC - Codifica IEEE 754 single precision

Fonte: `4 - NumeriDecimaliECaratteri.pdf`, slide 27.

## Quando usarla

Quando devi trasformare un numero decimale semplice nella sua rappresentazione IEEE 754 single precision.

## Procedura

1. Determina il segno `S`.
2. Converti il valore assoluto in binario.
3. Normalizza nella forma `1.xxx * 2^e`.
4. Calcola l'esponente memorizzato:

```text
E = e + 127
```

5. Scrivi `E` su 8 bit.
6. Scrivi i bit dopo `1.` nella mantissa, completando a 23 bit.
7. Unisci `S | E | M`.

## Esempio svolto: 8.5

```text
8.5_10 = 1000.1_2 = 1.0001_2 * 2^3
S = 0
E = 3 + 127 = 130 = 10000010
M = 00010000000000000000000
```

Risultato:

```text
0 10000010 00010000000000000000000
```

## Errori tipici

- Memorizzare anche il bit nascosto nella mantissa.
- Usare eccesso 128 invece di eccesso 127 per single precision.
- Non normalizzare il numero.

## Domande chiuse probabili

- Qual e' l'esponente memorizzato per esponente reale 3?
- Dove viene messo il bit di segno?

## Domande aperte probabili

- Spiega come codificare 8.5 in IEEE 754 single precision.

## Collegamenti

[[../02_teoria/ieee_754]]

