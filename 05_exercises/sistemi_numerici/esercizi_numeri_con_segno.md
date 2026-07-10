# Esercizi - Numeri con segno

Fonte: `3 - NumeriConSegno.pdf`, slide 2-52. Affidabilita: alta.

## Esercizi risolti

### 1. Rappresentare -7 in CA2 su 4 bit

```text
+7 = 0111
CA1 = 1000
CA1 + 1 = 1001
```

Risultato: $-7 = 1001_{CA2}$ su 4 bit.

### 2. Interpretare 1001 in CA2 su 4 bit

MSB = 1, quindi e' negativo.

```text
CA2(1001) = 0111 = 7
```

Risultato: `1001` = -7.

### 3. Rappresentare -18 in CA2 su 8 bit ed estendere a 16 bit

```text
+18 = 00010010
CA1 = 11101101
CA1 + 1 = 11101110
```

Estensione del segno:

```text
11101110 -> 11111111 11101110
```

### 4. Somma CA2 con segno concorde e overflow

Su 4 bit:

```text
0111 (+7) + 0001 (+1) = 1000
```

Gli operandi sono positivi, il risultato ha MSB=1. Overflow.

### 5. Somma CA2 con segno discorde e assenza di overflow

Su 4 bit:

```text
0111 (+7) + 1111 (-1) = 0110 (+6)
```

Segni discordi in input: nessun overflow.

### 6. Convertire +5 e -3 in Eccesso 128

```text
+5 + 128 = 133 = 1000 0101
-3 + 128 = 125 = 0111 1101
```

### 7. Zero unico o doppio

| Codifica | Zero |
|---|---|
| MS | doppio |
| CA1 | doppio |
| CA2 | unico |
| Eccesso 128 | unico |

### 8. Intervalli con 4, 8, 16 bit

| bit | MS/CA1 | CA2 |
|---:|---|---|
| 4 | $[-7,+7]$ | $[-8,+7]$ |
| 8 | $[-127,+127]$ | $[-128,+127]$ |
| 16 | $[-32767,+32767]$ | $[-32768,+32767]$ |

## Esercizi non risolti

1. Sommare `010011` e `010001` in binario puro.
2. Sottrarre `01110` da `11101` in binario puro.
3. Stabilire se `010101 + 110100` e' rappresentabile con 6 bit unsigned.
4. Rappresentare -12 in MS su 8 bit.
5. Rappresentare -12 in CA1 su 8 bit.
6. Rappresentare -12 in CA2 su 8 bit.
7. Interpretare `1110` in CA2 su 4 bit.
8. Eseguire `0101 + 1101` in CA2 su 4 bit e verificare overflow.
9. Estendere `1011` da 4 a 8 bit in CA2.
10. Convertire -42 in Eccesso 128.

