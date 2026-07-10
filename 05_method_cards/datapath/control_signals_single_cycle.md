# Method card - Segnali single-cycle

Fonte: `Cap5_Datapath.pdf`.

| Istruzione | RegDst | ALUSrc | MemtoReg | RegWrite | MemRead | MemWrite | Branch | ALUOp |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| R-format | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 10 |
| `lw` | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 00 |
| `sw` | X | 1 | X | 0 | 0 | 1 | 0 | 00 |
| `beq` | X | 0 | X | 0 | 0 | 0 | 1 | 01 |

## Memoria veloce

- R-type: `RegDst=1`, perche' scrive `rd`.
- `lw`: `MemtoReg=1`, perche' scrive nel register file il dato letto da memoria.
- `sw`: `RegWrite=0`, perche' non scrive registri.
- `beq`: `Branch=1`, ma `PCSrc` dipende anche da `Zero`.
