# Segnali di controllo a 2 bit nel datapath multi-ciclo

Fonte: `Lezione5-Datapath-2025.pdf`, slide 21.

## `ALUOp`

| Valore | Effetto |
|---|---|
| `00` | ALU esegue add |
| `01` | ALU esegue subtract |
| `10` | il campo `funct` determina l'operazione ALU |

## `ALUSrcB`

| Valore | Secondo input ALU |
|---|---|
| `00` | registro `B` |
| `01` | costante `4` |
| `10` | `sign-extend(IR[15:0])` |
| `11` | `sign-extend(IR[15:0]) << 2` |

## `PCSource`

| Valore | Nuovo valore candidato per PC |
|---|---|
| `00` | output ALU, usato per `PC + 4` |
| `01` | contenuto di `ALUOut`, cioe' branch target |
| `10` | jump target `{PC[31:28], IR[25:0] << 2}` |

## Trappole

- `ALUSrcB=01` non significa registro: significa costante `4`.
- `ALUSrcB=11` e' immediato esteso e shiftato a sinistra di 2.
- `PCSource=01` usa `ALUOut`, tipicamente branch target.
- `PCSource=10` e' per jump.
