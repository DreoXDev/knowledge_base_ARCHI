# Esercizio - FSM di controllo multi-ciclo

Fonte: `Lezione5-Datapath-2025.pdf`, slide 22-23.

## Obiettivo

Saper spiegare la FSM che controlla il datapath multi-ciclo.

## Stati principali

| Stato | Nome | Segnali/azione principali |
|---:|---|---|
| 0 | Instruction fetch | `MemRead`, `IRWrite`, `ALUSrcB=01`, `ALUOp=00`, `PCWrite`, `PCSource=00` |
| 1 | Decode/register fetch | `ALUSrcA=0`, `ALUSrcB=11`, `ALUOp=00` |
| 2 | Memory address computation | `ALUSrcA=1`, `ALUSrcB=10`, `ALUOp=00` |
| 3 | Memory access load | `MemRead`, `IorD=1` |
| 4 | Memory read completion | `RegDst=0`, `RegWrite`, `MemtoReg=1` |
| 5 | Memory access store | `MemWrite`, `IorD=1` |
| 6 | R-Type execution | `ALUSrcA=1`, `ALUSrcB=00`, `ALUOp=10` |
| 7 | R-Type completion | `RegDst=1`, `RegWrite`, `MemtoReg=0` |
| 8 | Branch completion | `ALUSrcA=1`, `ALUSrcB=00`, `ALUOp=01`, `PCWriteCond`, `PCSource=01` |
| 9 | Jump completion | `PCWrite`, `PCSource=10` |

## Transizioni principali

```text
0 -> 1
1 -> 2 per lw/sw
1 -> 6 per R-Type
1 -> 8 per beq
1 -> 9 per j
2 -> 3 per lw
2 -> 5 per sw
3 -> 4
4 -> 0
5 -> 0
6 -> 7
7 -> 0
8 -> 0
9 -> 0
```
