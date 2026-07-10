# Esempi svolti - Numeri reali e caratteri

Fonte: `4 - NumeriDecimaliECaratteri.pdf`, slide 9-30, 36, 41-43. Affidabilita: primaria.

## Binario frazionario -> decimale

$$
101.01_2 = 1\cdot2^2 + 0\cdot2^1 + 1\cdot2^0 + 0\cdot2^{-1} + 1\cdot2^{-2}
$$

$$
= 4 + 0 + 1 + 0 + 0.25 = 5.25_{10}
$$

## Decimale frazionario -> binario

Esempio: $9.6234_{10}$.

Parte intera:

```text
9 -> 1001_2
```

Parte frazionaria:

```text
0.6234 * 2 = 1.2468 -> bit 1
0.2468 * 2 = 0.4936 -> bit 0
0.4936 * 2 = 0.9872 -> bit 0
0.9872 * 2 = 1.9744 -> bit 1
```

La frazione non termina nei primi bit disponibili: compare errore di approssimazione.

## Normalizzazione di -53.5

$$
-53.5_{10} = -110101.1_2
$$

Normalizzato:

$$
-110101.1_2 = -1.101011_2 \cdot 2^5
$$

Per IEEE 754 single precision:

```text
S = 1
esponente reale = 5
E memorizzato = 5 + 127 = 132 = 10000100
mantissa memorizzata = 10101100000000000000000
```

## Decodifica IEEE 754: -5

Input:

```text
1 10000001 01000000000000000000000
```

Calcolo:

```text
S = 1 -> negativo
E = 10000001_2 = 129
e = 129 - 127 = 2
M = 1.01_2 = 1.25
X = -1.25 * 2^2 = -5
```

## Codifica IEEE 754: 8.5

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

## ASCII: parola come sequenza di caratteri

La parola `informatica` e' una sequenza di caratteri, e ogni carattere e' associato a un codice numerico. Le slide mostrano ciascuna lettera codificata come byte ASCII.

## Unicode: code point

Esempi dalle slide:

```text
fi -> 0000FB01
simbolo musicale greco antico -> 0001D235
```

