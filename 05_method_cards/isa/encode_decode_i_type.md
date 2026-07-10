# Method card - Codifica e decodifica istruzioni I-type

Fonte: `Lezione2-ISA2-2025.pdf`, slide 4, 7, 9, 23. Affidabilita: alta.

## Quando usarla

Usala per istruzioni come:

- `addi`
- `lw`
- `sw`
- altre istruzioni I-type viste successivamente

## Formato

```text
op rs rt immediate
6  5  5  16 bit
```

## Codifica da assembly a macchina

### Caso `addi`

Assembly:

```mips
addi rt, rs, imm
```

Campi:

```text
op = opcode addi
rs = registro sorgente
rt = registro destinazione
imm = costante su 16 bit in CA2
```

### Caso `lw`

Assembly:

```mips
lw rt, offset(rs)
```

Campi:

```text
op = opcode lw
rs = registro base
rt = registro destinazione
imm = offset
```

### Caso `sw`

Assembly:

```mips
sw rt, offset(rs)
```

Campi:

```text
op = opcode sw
rs = registro base
rt = registro sorgente
imm = offset
```

## Decodifica da esadecimale

1. Trasforma ogni cifra hex in 4 bit.
2. Dividi i 32 bit in:

```text
6 | 5 | 5 | 16
```

3. Interpreta `op`.
4. Interpreta `rs`, `rt`.
5. Interpreta l'immediato:
   - se e' signed, leggerlo in CA2;
   - per `addi`, e' signed;
   - per offset load/store, va trattato come spiazzamento signed su 16 bit.
6. Scrivi l'assembly.

## Esempi verificati

```text
lw $9, 8($10)
= 100011 01010 01001 0000000000001000
= 0x8D490008

0x2149FFFF
= 001000 01010 01001 1111111111111111
= addi $9, $10, -1
```

## Esempio - addi

```text
00100010111010110000000001100000
```

diventa:

```mips
addi $11, $23, 96
```

## Esempio - lw

```text
0x8fa40000
```

diventa:

```mips
lw $4, 0($29)
```

## Esempio - andi

Campi:

```text
opcode=0xC, rs=0x10, rt=0xF, imm=0x1
```

diventano:

```mips
andi $15, $16, 1
```

con esadecimale:

```text
0x320F0001
```

## Trappole comuni

- In assembly `lw rt, offset(rs)`, ma nei bit l'ordine e' `op rs rt imm`.
- In `sw`, `rt` e' il registro sorgente, non destinazione.
- Gli offset sono in byte, non in word.
- Se devi andare avanti di 3 word, devi aggiungere `3*4 = 12` byte.
- Non sovrascrivere il registro base se ti serve ancora.
