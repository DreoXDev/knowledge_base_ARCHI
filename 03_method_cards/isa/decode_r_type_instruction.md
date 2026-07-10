# Decodificare una istruzione MIPS R-type

Fonte: `Lezione1-ISA1-2025.pdf`, slide 21-22. Affidabilita: alta.

## Procedura

1. Se il codice e' esadecimale, convertirlo in binario usando 4 bit per ogni cifra hex.
2. Dividere i 32 bit secondo il formato R-type:

```text
6 bit | 5 bit | 5 bit | 5 bit | 5 bit | 6 bit
op    | rs    | rt    | rd    | shamt | funct
```

3. Se `op = 000000`, l'istruzione e' R-type.
4. Convertire `rs`, `rt`, `rd` in decimale.
5. Usare `funct` per capire l'operazione.
6. Scrivere l'assembly ricordando l'ordine:

```text
istruzione rd, rs, rt
```

## Esempio

```text
0x0232502A
= 0000 0010 0011 0010 0101 0000 0010 1010
= 000000 10001 10010 01010 00000 101010
= slt $10, $17, $18
```

