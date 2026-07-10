# Esercizio - Flusso R-type nel datapath

Fonte: `Cap5_Datapath.pdf`, sezioni 5.3-5.4.

## Traccia tipo

Descrivere il datapath per:

```mips
add rd, rs, rt
```

## Soluzione

1. Fetch istruzione da instruction memory.
2. Calcolo `PC + 4`.
3. Register file legge `rs` e `rt`.
4. ALU riceve `Read data 1` e `Read data 2`.
5. ALU esegue operazione determinata da `ALUOp=10` e `funct`.
6. Il risultato ALU viene scritto in `rd`.

## Segnali

```text
RegDst = 1
ALUSrc = 0
MemtoReg = 0
RegWrite = 1
MemRead = 0
MemWrite = 0
Branch = 0
ALUOp = 10
```

## Execute R-Type - Lezione 4

Per R-Type si usano:

- register file;
- ALU;
- `RegWrite`;
- `ALU operation`.

Percorso:

```text
Read data 1, Read data 2 -> ALU -> ALU result -> Write data
```
