# Multi-ciclo - Passi per classe di istruzione

Fonte: `Lezione5-Datapath-2025.pdf`, slide 12-19.

## `lw` e `sw`

### Passo 3: calcolo indirizzo

```text
ALUOut <- A + sign-extend(IR[15:0])
```

Segnali:

```text
ALUSrcA = 1
ALUSrcB = 10
ALUOp = 00
```

### Passo 4 per `lw`: accesso memoria in lettura

```text
MDR <- M[ALUOut]
```

Segnali:

```text
IorD = 1
MemRead = 1
```

### Passo 4 per `sw`: accesso memoria in scrittura

```text
M[ALUOut] <- B
```

Segnali:

```text
IorD = 1
MemWrite = 1
```

### Passo 5 per `lw`: write-back

```text
Reg[IR[20:16]] <- MDR
```

Segnali:

```text
RegDst = 0
RegWrite = 1
MemtoReg = 1
```

## R-Type

### Passo 3: esecuzione ALU

```text
ALUOut <- A op B
```

Segnali:

```text
ALUSrcA = 1
ALUSrcB = 00
ALUOp = 10
```

### Passo 4: write-back

```text
Reg[IR[15:11]] <- ALUOut
```

Segnali:

```text
RegDst = 1
RegWrite = 1
MemtoReg = 0
```

## `beq`

### Passo 3: completamento branch

```text
if A == B then PC <- ALUOut
```

Segnali:

```text
ALUSrcA = 1
ALUSrcB = 00
ALUOp = 01
PCWriteCond = 1
PCSource = 01
```

La ALU sottrae `A - B`; se `Zero = 1`, il PC viene scritto con `ALUOut`.

## `j`

### Passo 3: completamento jump

```text
PC <- {PC[31:28], IR[25:0] << 2}
```

Segnali:

```text
PCWrite = 1
PCSource = 10
```
