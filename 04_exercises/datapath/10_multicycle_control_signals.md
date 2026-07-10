# Esercizio - Segnali di controllo multi-ciclo

Fonte: `Lezione5-Datapath-2025.pdf`, slide 20-21.

## Segnali a 1 bit

| Segnale | 0 | 1 |
|---|---|---|
| `RegDst` | `rt` | `rd` |
| `RegWrite` | non scrive register file | scrive register file |
| `ALUSrcA` | PC | A |
| `MemRead` | no read | legge memoria |
| `MemWrite` | no write | scrive memoria |
| `MemtoReg` | ALUOut | MDR |
| `IorD` | PC | ALUOut |
| `IRWrite` | no write IR | scrive IR |
| `PCWrite` | no write PC | scrive PC |
| `PCWriteCond` | no branch write | scrive PC se Zero=1 |

## Segnali a 2 bit

### `ALUOp`

```text
00 -> add
01 -> subtract
10 -> funct
```

### `ALUSrcB`

```text
00 -> B
01 -> 4
10 -> sign-extend(IR[15:0])
11 -> sign-extend(IR[15:0]) << 2
```

### `PCSource`

```text
00 -> ALU output
01 -> ALUOut
10 -> jump target
```
