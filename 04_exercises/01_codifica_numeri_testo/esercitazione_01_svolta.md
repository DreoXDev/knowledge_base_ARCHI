# Esercitazione 1 - Codifica numeri e testo

Fonte: `Esercitazione1-CodificaNumeriTesto.pdf`. Tipo fonte: esercitazione ufficiale verificata.

## Indice esercizi

| Esercizio | Tema | Stato |
|---:|---|---|
| 1 | Hex -> binario | verificato |
| 2 | Decimale -> hex | verificato |
| 3 | Posizioni bit | verificato |
| 4 | Conversioni bin/ott/hex | verificato |
| 5 | Modulo e segno | verificato |
| 6 | Complemento a 2 | verificato |
| 7 | CA2 -> decimale | verificato |
| 8 | CA2 lungo -> decimale | parziale: input grafico non leggibile, risultato verificato se valore = -500 |
| 9 | Confronto MS/CA2 | verificato |
| 10 | Sottrazione CA2 | risultato verificato, dettagli grafici non leggibili |
| 11 | Sottrazione CA2 | verificato |
| 12 | Somma hex | verificato |
| 13 | Somma bin/hex | verificato |
| 14 | Basi generiche | verificato con typo |
| 15 | Eccesso 128 -> decimale | verificato |
| 16 | Decimale -> eccesso 128 | verificato |
| 17 | Capacita memoria | verificato |
| 18 | Overflow | verificato |
| 19 | ASCII | verificato |
| 20 | Virgola fissa | verificato con nota |
| 21 | Errore approssimazione | verificato |
| 22 | Decimale -> IEEE 754 | verificato |
| 23 | IEEE 754 -> decimale | verificato |

## Esercizio 1 - Hex -> binario

### Testo

Convertire `0x52`, `0x1010101`, `0xF3B4C` in binario.

### Metodo

Ogni cifra hex diventa 4 bit.

### Soluzione pulita

```text
0x52 = 0101 0010_2
0x1010101 = 0001 0000 0001 0000 0001 0000 0001_2
0xF3B4C = 1111 0011 1011 0100 1100_2
```

### Collegamenti

- [[../../10_rag/method_cards/conversioni_basi]]

## Esercizio 2 - Decimale -> esadecimale

### Testo

Convertire $98_{10}$ in esadecimale.

### Metodo

Divisioni successive per 16 oppure passaggio da binario raggruppato in nibble.

### Soluzione pulita

```text
98 : 16 = 6 resto 2
6  : 16 = 0 resto 6
98_10 = 62_16 = 0x62
```

Verifica binaria:

```text
98_10 = 1100010_2 = 0110 0010_2 = 0x62
```

## Esercizio 3 - Posizioni bit

### Testo

Se $100_{10}$ fosse rappresentato in binario, quale sarebbe il valore dei bit in posizione 3 e 5?

### Soluzione pulita

```text
100_10 = 64 + 32 + 4 = 1100100_2
```

Contando la posizione 1 come coefficiente di $2^0$:

```text
posizione 3 -> coefficiente di 2^2 -> 1
posizione 5 -> coefficiente di 2^4 -> 0
```

## Esercizio 4 - Conversioni bin/ott/hex

### Soluzione pulita

```text
110011101111011_2 = 110 011 101 111 011_2 = 63573_8
110011101111011_2 = 0110 0111 0111 1011_2 = 677B_16

0x71A9 = 0111 0001 1010 1001_2 = 111 000 110 101 001_2 = 70651_8

736_8 = 111 011 110_2 = 0001 1101 1110_2 = 1DE_16
```

## Esercizio 5 - Modulo e segno

### Soluzione pulita

```text
+33  = 00100001_MS
+10  = 00001010_MS
+59  = 00111011_MS
-59  = 10111011_MS
-20  = 10010100_MS
-114 = 11110010_MS
```

## Esercizio 6 - Complemento a 2

### Soluzione pulita

```text
+33  = 00100001_CA2
+10  = 00001010_CA2
+59  = 00111011_CA2
-59  = 11000101_CA2
-20  = 11101100_CA2
-114 = 10001110_CA2
```

## Esercizio 7 - CA2 -> decimale

### Soluzione pulita

```text
11000101_CA2 = -128 + 64 + 4 + 1 = -59
1101_CA2 = -(0010 + 1) = -3
101_CA2 = -(010 + 1) = -3
111101_CA2 = -32 + 16 + 8 + 4 + 1 = -3
```

## Esercizio 8 - CA2 lungo -> decimale

### Soluzione pulita

L'input grafico non e' leggibile nell'estrazione testuale. La slide mostra il calcolo:

```text
-2^9 + 2^3 + 2^2 = -512 + 8 + 4 = -500
```

Quindi il valore finale verificabile e':

```text
-500
```

## Esercizio 9 - Confronto MS e CA2

### Soluzione pulita

In MS:

```text
a) 01001 > 10001
b) 10110 > 11010
c) 101 > 11101
d) 11111 < 10001
```

In CA2:

```text
a) 01001 > 10001
b) 10110 < 11010
c) 101 = 11101
d) 11111 > 10001
```

## Esercizio 10 - 53 - 35 in CA2 su 8 bit

### Soluzione pulita

```text
53 = 00110101
35 = 00100011
-35 = 11011101
53 + (-35) = 00110101 + 11011101 = 1 00010010
```

Scarto il carry finale:

```text
00010010 = 18
```

## Esercizio 11 - 15 - 38 in CA2 su 8 bit

### Soluzione pulita

```text
15 = 00001111
38 = 00100110
-38 = 11011010
15 + (-38) = 11101001
```

Verifica:

```text
11101001_CA2 = -(00010110 + 1) = -00010111 = -23
```

## Esercizio 12 - Somma hex

### Soluzione pulita

```text
0xA789 + 0x987 = 0xB110
```

## Esercizio 13 - Somma bin/hex

### Soluzione pulita

```text
101111101101_2 = BED_16
BED_16 + 3C9_16 = FB6_16
```

In binario:

```text
3C9_16 = 001111001001_2
001111001001 + 101111101101 = 111110110110_2
```

Verifica:

```text
1111 1011 0110_2 = FB6_16
```

## Esercizio 14 - Basi generiche

### Soluzione pulita

```text
432_10 = 3212_5
12_5 = 7_10
122_8 = 82_10 = 312_5
```

> Nota di controllo
> Nella soluzione del PDF compare probabilmente `123_8`, ma il testo e il calcolo coerente sono `122_8 = 312_5`.

## Esercizio 15 - Eccesso 128 -> decimale

### Soluzione pulita

```text
00000000_ecc128 = 0 - 128 = -128
00011100_ecc128 = 28 - 128 = -100
```

## Esercizio 16 - Decimale -> eccesso 128

### Soluzione pulita

```text
-20 + 128 = 108 = 01101100_ecc128
20 + 128 = 148 = 10010100_ecc128
```

## Esercizio 17 - Capacita memoria

### Soluzione pulita

```text
20 GB = 20 * 1024 MB
4 MB = 2^2 MB
numero immagini = (20 * 1024) / 4 = 5120
```

## Esercizio 18 - Overflow

### Soluzione pulita

```text
somma con segno concorde -> puo dare overflow
somma con segno discorde -> no overflow
sottrazione con segno concorde -> no overflow
sottrazione con segno discorde -> puo dare overflow
```

## Esercizio 19 - ASCII

### Soluzione pulita

```text
Bit
Hex: 42 69 74
Dec: 66 105 116

2012
Hex: 32 30 31 32
Dec: 50 48 49 50

x=7*(y)
Hex: 78 3D 37 2A 28 79 29
Dec: 120 61 55 42 40 121 41
```

## Esercizio 20 - Virgola fissa

### Soluzione pulita

```text
23 = 00010111
0.625 -> 101
23.625 = 00010111.10100000_2
```

> Nota di controllo
> La soluzione usa 8 bit per parte intera e 8 per parte frazionaria, senza bit di segno separato.

## Esercizio 21 - Errore di approssimazione

### Soluzione pulita

```text
2^7 = 128 valori
ampiezza = 17.8 - 5 = 12.8
passo = 12.8 / 128 = 0.1
14.888 -> approssimante 14.9
errore = 14.888 - 14.9 = -0.012
```

## Esercizio 22 - 13.25 in IEEE 754

### Soluzione pulita

```text
13.25_10 = 1101.01_2
normalizzato = 1.10101 * 2^3
S = 0
E = 3 + 127 = 130 = 10000010
M = 10101000000000000000000
```

Risultato:

```text
0 10000010 10101000000000000000000
```

## Esercizio 23 - IEEE 754 -> decimale

### Soluzione pulita

```text
1 10000000 11000000000000000000000
S = 1 -> negativo
E = 128 -> e = 1
M = 1.11_2 = 1.75
X = -1.75 * 2^1 = -3.5
```

