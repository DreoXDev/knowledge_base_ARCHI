# Segnali di controllo single-cycle

Fonte: `Cap5_Datapath.pdf`, sezione 5.4.

## Segnali principali

| Segnale | Funzione |
|---|---|
| `RegDst` | sceglie registro destinazione `rt`/`rd` |
| `ALUSrc` | sceglie secondo input ALU |
| `MemtoReg` | sceglie dato da scrivere nel register file |
| `RegWrite` | abilita scrittura nel register file |
| `MemRead` | abilita lettura data memory |
| `MemWrite` | abilita scrittura data memory |
| `Branch` | indica istruzione branch |
| `ALUOp` | indica classe operazione ALU |
| `PCSrc` | sceglie branch target o PC+4 |

## Tabella base

| Istruzione | RegDst | ALUSrc | MemtoReg | RegWrite | MemRead | MemWrite | Branch | ALUOp |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| R-format | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 10 |
| `lw` | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 00 |
| `sw` | X | 1 | X | 0 | 0 | 1 | 0 | 00 |
| `beq` | X | 0 | X | 0 | 0 | 0 | 1 | 01 |

## Nota

`X` significa don't care: il valore non importa perche' il risultato del mux non viene usato.
