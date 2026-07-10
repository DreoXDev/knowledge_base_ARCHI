# Method card - Passi multi-ciclo

Fonte: `Lezione5-Datapath-2025.pdf`.

## Passi comuni

```text
1. Fetch:
   IR <- M[PC]
   PC <- PC + 4

2. Decode/register fetch:
   A <- Reg[IR[25:21]]
   B <- Reg[IR[20:16]]
   ALUOut <- PC + (sign-extend(IR[15:0]) << 2)
```

## Passi per istruzione

| Istruzione | Passi |
|---|---:|
| R-Type | 4 |
| `lw` | 5 |
| `sw` | 4 |
| `beq` | 3 |
| `j` | 3 |

## Flussi specifici

```text
R-Type:
ALUOut <- A op B
Reg[IR[15:11]] <- ALUOut

lw:
ALUOut <- A + sign-extend(IR[15:0])
MDR <- M[ALUOut]
Reg[IR[20:16]] <- MDR

sw:
ALUOut <- A + sign-extend(IR[15:0])
M[ALUOut] <- B

beq:
if A == B then PC <- ALUOut

j:
PC <- {PC[31:28], IR[25:0] << 2}
```
