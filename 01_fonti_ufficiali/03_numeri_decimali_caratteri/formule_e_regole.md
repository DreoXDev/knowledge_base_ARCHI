# Formule e regole - Numeri reali e caratteri

Fonte: `4 - NumeriDecimaliECaratteri.pdf`, slide 2-45. Affidabilita: primaria.

## Virgola fissa

Unsigned fixed point:

```text
N = bit totali
I = bit parte intera
D = N - I = bit parte frazionaria
```

Signed fixed point:

```text
N = bit totali
1 bit = segno
I = bit parte intera
D = N - (I + 1) = bit parte frazionaria
```

Regola di conversione binario frazionario -> decimale:

$$
b_k\ldots b_0.b_{-1}\ldots b_{-m}
= \sum_{i=-m}^{k} b_i 2^i
$$

## Virgola mobile

Forma generale:

$$
N = \pm M \cdot B^{\pm E}
$$

Per numeri con segno:

$$
X = (-1)^S \cdot M \cdot B^E
$$

## Forma normalizzata

Base 10:

```text
3.634 * 10^36
```

Base 2:

```text
1.xxx * 2^yy
```

## IEEE 754 single precision

Campi:

| Campo | Bit |
|---|---:|
| Segno | 1 |
| Esponente | 8 |
| Mantissa | 23 |
| Totale | 32 |

Formula:

$$
X = (-1)^S \cdot (1 + 0.M) \cdot 2^{E-127}
$$

Esponente reale:

$$
e = E - 127
$$

## Errore

Dato un numero reale $n$ e il numero rappresentato $n'$:

$$
e_A = n - n'
$$

$$
e_R = \frac{e_A}{n} = \frac{n-n'}{n}
$$

## ASCII e Unicode

- ASCII standard: 7 bit, 128 simboli.
- ASCII esteso: 8 bit, fino a 256 simboli.
- Unicode: code point rappresentabili con piu bit, fino a 32 bit nel modello citato dalle slide.
- UTF-8: codifica Unicode a lunghezza variabile da 1 a 4 byte.

