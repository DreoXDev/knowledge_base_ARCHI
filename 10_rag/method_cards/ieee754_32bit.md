# Method card - IEEE 754 singola precisione

Fonte: `Esercitazione1-CodificaNumeriTesto.pdf`, esercizi 22-23.

## Formato

| Campo | Bit |
|---|---:|
| Segno | 1 |
| Esponente | 8 |
| Mantissa/frazione | 23 |

## Formula

$$
X = (-1)^S \cdot (1 + frazione) \cdot 2^{E - 127}
$$

## Decimale -> IEEE 754

1. Determinare il segno.
2. Convertire il valore assoluto in binario.
3. Normalizzare in `1.xxxxx * 2^e`.
4. Codificare l'esponente come `e + 127`.
5. Scrivere nella mantissa solo la parte dopo `1.`.
6. Riempire a 23 bit.

## IEEE 754 -> decimale

1. Leggere segno.
2. Leggere esponente e calcolare `E - 127`.
3. Ricostruire `1 + frazione`.
4. Applicare la formula.

## Esempi

```text
13.25_10 -> 0 10000010 10101000000000000000000
1 10000000 11000000000000000000000 -> -3.5
```

