# Esercizio - Tabella segnali di controllo single-cycle

Fonte: `Cap5_Datapath.pdf`, sezione 5.4.

## Obiettivo

Dato il tipo di istruzione, completare la tabella dei segnali.

## Tabella

| Istruzione | RegDst | ALUSrc | MemtoReg | RegWrite | MemRead | MemWrite | Branch | ALUOp |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| R-format | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 10 |
| `lw` | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 00 |
| `sw` | X | 1 | X | 0 | 0 | 1 | 0 | 00 |
| `beq` | X | 0 | X | 0 | 0 | 0 | 1 | 01 |

## Regole rapide

- R-format: scrive `rd`, usa ALU, non usa data memory.
- `lw`: scrive `rt` con dato letto da memoria.
- `sw`: scrive memoria, non register file.
- `beq`: confronta con ALU e usa `Branch`.

## Nota su `X`

`X` = don't care, non "sconosciuto".
