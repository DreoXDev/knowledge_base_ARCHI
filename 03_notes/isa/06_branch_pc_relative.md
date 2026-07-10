# Branch e PC-relative addressing

Fonte: `Lezione3-ISA3-2025.pdf`, slide 6, 13. Affidabilita: alta.

## Istruzioni branch

Le istruzioni di branch sono usate per salti condizionati.

Esempio ufficiale:

```mips
bne $s0, $s1, Exit
```

Significato:

```text
se $s0 != $s1, salta all'etichetta Exit
```

## Formato I-type per branch

| Campo | Bit | Significato |
|---|---:|---|
| opcode | 6 | codice operativo |
| rs | 5 | primo registro |
| rt | 5 | secondo registro |
| immediate / BA | 16 | branch address / offset |

Per `bne`:

```text
opcode = 000101 = 0x05 = 5
```

## Etichette

In assembly si scrive una label:

```mips
bne $s0, $s1, Exit
```

L'assembler traduce `Exit` in uno spiazzamento.

## Formula dell'indirizzo di destinazione

Se `CA` e' l'indirizzo dell'istruzione corrente:

```text
target = CA + 4 + BranchAddr * 4
```

Perche:

- ogni istruzione occupa 4 byte;
- il PC e' gia stato incrementato;
- durante il calcolo del branch il PC contiene gia `CA + 4`;
- `BranchAddr` rappresenta il numero di word da saltare rispetto al PC gia incrementato.

## Range del branch

Il campo immediato e' su 16 bit in complemento a 2:

```text
-2^15 <= BranchAddr < 2^15
```

Questo permette salti relativi al PC, adatti per loop e if.

## Trappola classica

Il branch offset non e' un offset in byte diretto. E' un offset in word rispetto a `PC + 4`.

```text
BranchAddr = (target - (CA + 4)) / 4
```

