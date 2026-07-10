# Method card - Caricare una costante a 32 bit

Fonte: `Lezione4-ASM-2025.pdf`, slide 19-20.

## Problema

Un immediato MIPS e' lungo 16 bit.

Per caricare una costante a 32 bit bisogna dividerla in:

```text
parte alta 16 bit
parte bassa 16 bit
```

## Procedura

1. Converti la costante in esadecimale a 8 cifre.
2. Prendi le prime 4 cifre hex: parte alta.
3. Prendi le ultime 4 cifre hex: parte bassa.
4. Usa `lui` per la parte alta.
5. Usa `ori` per la parte bassa.

## Esempio

```text
4000000 = 0x003D0900
```

Parte alta:

```text
0x003D
```

Parte bassa:

```text
0x0900
```

Codice:

```mips
lui $s0, 0x003d
ori $s0, $s0, 0x0900
```

## Pseudoistruzione equivalente

```mips
li $s0, 4000000
```

ma `li` non e' una istruzione macchina nativa.

