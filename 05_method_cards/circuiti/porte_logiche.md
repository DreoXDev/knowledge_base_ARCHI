# Method card - Porte logiche

Fonte: `5 - Reti Combinatorie (1).pdf`, slide 6-15.

- AND: 1 solo se tutti 1.
- OR: 1 se almeno uno e' 1.
- NOT: inverte.
- NAND: NOT dell'AND.
- NOR: NOT dell'OR.
- XOR: 1 se diversi.
- Universali: NAND e NOR.

## NAND universale

```text
NOT(x) = NAND(x,x)
AND(x,y) = NAND(NAND(x,y), NAND(x,y))
OR(x,y) = NAND(NAND(x,x), NAND(y,y))
```
