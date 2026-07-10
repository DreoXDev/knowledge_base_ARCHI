# Esercizi - SLT e BEQ nella ALU

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 15-24.

## SLT

Per implementare:

```mips
slt rd, rs, rt
```

la ALU calcola:

```text
rs - rt
```

Se il risultato e' negativo:

```text
rd = 000...0001
```

altrimenti:

```text
rd = 000...0000
```

## BEQ

Per implementare:

```mips
beq rs, rt, label
```

la ALU calcola:

```text
rs - rt
```

Se il risultato e' zero:

```text
Zero = 1
```

allora il branch puo' essere preso.

## BNE

Per `bne`:

```text
Zero = 0
```

indica che i registri sono diversi.

