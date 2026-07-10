# MC - Decodifica IEEE 754 single precision

Fonte: `4 - NumeriDecimaliECaratteri.pdf`, slide 24-26.

## Input

32 bit divisi come:

```text
S | EEEEEEEE | MMMMMMMMMMMMMMMMMMMMMMM
```

## Passi

1. Leggi il bit di segno `S`.
   - `S = 0` -> numero positivo.
   - `S = 1` -> numero negativo.
2. Converti l'esponente `E` da binario a decimale.
3. Calcola l'esponente reale:

```text
e = E - 127
```

4. Ricostruisci la mantissa normalizzata:

```text
1.M
```

5. Calcola:

$$
X = (-1)^S \cdot (1.M) \cdot 2^e
$$

## Esempio svolto

Input:

```text
1 10000001 01000000000000000000000
```

Calcolo:

```text
S = 1 -> negativo
E = 10000001_2 = 129
e = 129 - 127 = 2
1.M = 1.01_2 = 1.25
X = -1.25 * 2^2 = -5
```

## Errori tipici

- Dimenticare il bit nascosto `1`.
- Interpretare l'esponente come CA2 invece che come eccesso 127.
- Dimenticare il segno.

## Domande chiuse probabili

- Quanti bit ha l'esponente in single precision?
- Come si calcola l'esponente reale?

## Domande aperte probabili

- Decodifica un numero IEEE 754 dato come sequenza di 32 bit.

## Collegamenti

[[../02_teoria/ieee_754]]

