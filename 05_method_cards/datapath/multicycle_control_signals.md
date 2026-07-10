# Method card - Segnali controllo multi-ciclo

Fonte: `Lezione5-Datapath-2025.pdf`.

## 1 bit

```text
RegDst: 0 rt, 1 rd
RegWrite: scrive register file
ALUSrcA: 0 PC, 1 A
MemRead: legge memoria
MemWrite: scrive memoria
MemtoReg: 0 ALUOut, 1 MDR
IorD: 0 PC, 1 ALUOut
IRWrite: scrive IR
PCWrite: scrive PC
PCWriteCond: scrive PC se Zero=1
```

## 2 bit

```text
ALUOp:
00 add
01 subtract
10 funct

ALUSrcB:
00 B
01 4
10 sign-extend(IR[15:0])
11 sign-extend(IR[15:0]) << 2

PCSource:
00 ALU output
01 ALUOut
10 jump target
```
