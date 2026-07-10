# Esercitazione 2 ISA - Codifica e decodifica istruzioni

Fonte: `Esercitazione2-ISA.pdf`, esercizi 1-8. Affidabilita: alta, calcoli verificati.

## Esercizio 1 - ASCII vs istruzione macchina

### Traccia

Data l'istruzione `j xx`, occupa piu spazio in memoria la sua rappresentazione ASCII o l'istruzione macchina corrispondente dopo l'assemblaggio?

### Soluzione

`j xx` contiene 4 caratteri. Se ogni carattere ASCII occupa 1 byte:

```text
4 byte = 32 bit
```

Un'istruzione macchina MIPS occupa sempre 32 bit.

In questo caso particolare, occupano lo stesso spazio.

### Nota didattica

Non confondere codice assembly testuale e istruzione macchina. L'assembly e' testo; il processore esegue istruzioni macchina a 32 bit.

## Esercizio 2 - Decodifica binaria I-type

### Traccia

```text
00100010111010110000000001100000
```

### Soluzione

```text
001000 10111 01011 0000000001100000
```

Campi:

```text
op = 001000 = 0x08 = 8 = addi
rs = 10111 = 23
rt = 01011 = 11
imm = 0000000001100000 = 96
```

Assembly:

```mips
addi $11, $23, 96
```

Nota: la sintassi e' `addi rt, rs, imm`, ma nei bit l'ordine dei campi e' `op rs rt imm`.

## Esercizio 3 - Decodifica `0x8fa40000`

```text
0x8fa40000 =
1000 1111 1010 0100 0000 0000 0000 0000
```

Campi:

```text
op = 100011 = 35 = 0x23 = lw
rs = 11101 = 29
rt = 00100 = 4
offset = 0000000000000000 = 0
```

Assembly:

```mips
lw $4, 0($29)
```

Nota: `lw rt, offset(rs)`: `rt` e' destinazione, `rs` e' registro base.

## Esercizio 4 - Decodifica `0x0232502A`

```text
0x0232502A =
0000 0010 0011 0010 0101 0000 0010 1010
```

Campi R-type:

```text
op = 000000
rs = 10001 = 17
rt = 10010 = 18
rd = 01010 = 10
shamt = 00000
funct = 101010 = 42 = slt
```

Assembly:

```mips
slt $10, $17, $18
```

## Esercizio 5 - Codifica `sub $2, $3, $4`

Assembly:

```mips
sub $2, $3, $4
```

Campi:

```text
op = 000000
rs = $3 = 00011
rt = $4 = 00100
rd = $2 = 00010
shamt = 00000
funct = 100010 = 34 = 0x22
```

Binario:

```text
000000 00011 00100 00010 00000 100010
```

Esadecimale:

```text
0x00641022
```

## Esercizio 6 - Codifica `addi $5, $6, 100`

Campi:

```text
op = 001000 = 0x08
rs = $6 = 00110
rt = $5 = 00101
imm = 100 = 0000000001100100
```

Binario:

```text
001000 00110 00101 0000000001100100
```

Esadecimale:

```text
0x20C50064
```

## Esercizio 7 - Campi R-type: `and`

Traccia:

```text
opcode = 0x0
rs = 0x18
rt = 0x19
rd = 0x1B
shamt = 0x0
funct = 0x24
```

Soluzione:

```mips
and $27, $24, $25
```

Campi:

```text
op = 000000
rs = 11000
rt = 11001
rd = 11011
shamt = 00000
funct = 100100
```

Binario:

```text
000000 11000 11001 11011 00000 100100
```

Esadecimale:

```text
0x0319D824
```

## Esercizio 8 - Campi I-type: `andi`

Traccia:

```text
opcode = 0xC
rs = 0x10
rt = 0xF
imm = 0x1
```

Soluzione:

```mips
andi $15, $16, 1
```

Campi:

```text
op = 001100
rs = 10000
rt = 01111
imm = 0000000000000001
```

Binario:

```text
001100 10000 01111 0000000000000001
```

Esadecimale:

```text
0x320F0001
```

