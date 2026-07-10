# Esercizio - Flusso `beq`

Fonte: `Cap5_Datapath.pdf`, sezioni 5.3-5.4.

## Traccia tipo

```mips
beq rs, rt, offset
```

## Soluzione

1. Fetch istruzione.
2. Legge `rs` e `rt`.
3. ALU sottrae:

```text
Register[rs] - Register[rt]
```

4. Se il risultato e' zero, `Zero=1`.
5. Calcola branch target:

```text
PC + 4 + (sign_extend(offset) << 2)
```

6. Il mux del PC sceglie branch target se:

```text
Branch AND Zero = 1
```

altrimenti sceglie `PC+4`.

## Segnali

```text
RegDst = X
ALUSrc = 0
MemtoReg = X
RegWrite = 0
MemRead = 0
MemWrite = 0
Branch = 1
ALUOp = 01
```

## Execute beq - Lezione 4

Componenti:

- register file;
- ALU;
- sign extend;
- shift left 2;
- addizionatore;
- branch control logic.

Formula:

```text
branch target = PC + 4 + (sign_extend(offset) << 2)
```

Condizione:

```text
Zero = 1 -> registri uguali
```
