# Esercizio - Passi multicycle

Fonte: `Cap5_Datapath.pdf`, sezione 5.5.

## Passi comuni

### 1. Instruction fetch

- `MemRead`;
- `IorD = 0`;
- `IRWrite`;
- ALU calcola `PC + 4`;
- `PCWrite`.

### 2. Instruction decode / register fetch

- legge registri;
- puo' calcolare branch target in anticipo.

## Percorsi per istruzione

### R-type

1. fetch;
2. decode/register fetch;
3. ALU execution;
4. R-type completion: write-back da `ALUOut`.

### `lw`

1. fetch;
2. decode/register fetch;
3. memory address computation;
4. memory access;
5. memory read completion / write-back.

### `sw`

1. fetch;
2. decode/register fetch;
3. memory address computation;
4. memory access write.

### `beq`

1. fetch;
2. decode/register fetch;
3. branch completion con `PCWriteCond`.

### `j`

1. fetch;
2. decode;
3. jump completion con `PCWrite`.

## Tabella passi multi-ciclo

| Step | R-Type | Memory-reference | Branch | Jump |
|---|---|---|---|---|
| Instruction fetch | `IR <- Memory[PC]`, `PC <- PC+4` | stesso | stesso | stesso |
| Instruction decode/register fetch | `A <- Reg[IR[25:21]]`, `B <- Reg[IR[20:16]]`, `ALUOut <- PC + (sign-extend(IR[15:0]) << 2)` | stesso | stesso | stesso |
| Execution / address computation / branch/jump completion | `ALUOut <- A op B` | `ALUOut <- A + sign-extend(IR[15:0])` | `if A == B PC <- ALUOut` | `PC <- {PC[31:28], IR[25:0] << 2}` |
| Memory access or R-type completion | `Reg[IR[15:11]] <- ALUOut` | Load: `MDR <- Memory[ALUOut]` oppure Store: `Memory[ALUOut] <- B` | - | - |
| Memory read completion | - | Load: `Reg[IR[20:16]] <- MDR` | - | - |
