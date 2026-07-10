# Multi-ciclo - Fetch e Decode

Fonte: `Lezione5-Datapath-2025.pdf`, slide 10-11.

## Passo 1: Fetch

Operazioni:

```text
IR <- M[PC]
PC <- PC + 4
```

### Segnali coinvolti

Per leggere dalla memoria:

```text
MemRead
```

Per scrivere nell'Instruction Register:

```text
IRWrite
```

Per indicare che l'indirizzo della memoria viene dal PC:

```text
IorD = 0
```

Per incrementare il PC:

```text
ALUSrcA = 0
ALUSrcB = 01
ALUOp = 00
```

Per salvare il nuovo valore nel PC:

```text
PCSource = 00
PCWrite = 1
```

## Passo 2: Decode / Register Fetch

Operazioni:

```text
A <- Reg[IR[25:21]]
B <- Reg[IR[20:16]]
ALUOut <- PC + (sign-extend(IR[15:0]) << 2)
```

### Segnali coinvolti

Per calcolare un eventuale indirizzo di branch:

```text
ALUSrcA = 0
ALUSrcB = 11
ALUOp = 00
```

## Nota

Il passo 2 prepara il branch target anche se poi l'istruzione non sara' necessariamente un branch.

Questo e' possibile perche' la ALU e' libera in quel ciclo.
