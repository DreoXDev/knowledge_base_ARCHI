# IEEE 754 singola precisione - esercizi

Fonte: `Esercitazione1-CodificaNumeriTesto.pdf`, esercizi 22-23. Affidabilita: esercitazione ufficiale verificata.

Formato a 32 bit:

| Campo | Bit |
|---|---:|
| Segno | 1 |
| Esponente | 8 |
| Mantissa/frazione | 23 |

Formula per numeri normalizzati:

$$
X = (-1)^S \cdot (1 + frazione) \cdot 2^{E - 127}
$$

## Decimale -> IEEE 754: 13.25

```text
13.25_10 = 1101.01_2
normalizzato = 1.10101 * 2^3
segno = 0
esponente = 3 + 127 = 130 = 10000010_2
mantissa = 10101000000000000000000
```

Risultato:

```text
0 10000010 10101000000000000000000
```

## IEEE 754 -> decimale

Input:

```text
1 10000000 11000000000000000000000
```

Soluzione:

```text
segno = 1 -> negativo
esponente = 128 - 127 = 1
frazione = 2^-1 + 2^-2 = 0.75
valore = -1 * (1 + 0.75) * 2^1 = -3.5
```

Nota: la mantissa memorizzata non contiene il bit nascosto `1.`.

> Nota di controllo
> Nell'esercizio 22 la normalizzazione va intesa come trasformazione nella forma `1.xxxxx * 2^e`.

