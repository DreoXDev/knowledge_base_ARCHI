# Method card - SLT e BEQ nella ALU

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 15-24.

## SLT

```text
a < b <=> a - b < 0
```

La ALU sottrae `a - b` e usa il bit di segno del risultato.

Risultato:

- `000...0001` se vero;
- `000...0000` se falso.

## BEQ

```text
a == b <=> a - b = 0
```

La ALU sottrae e produce `Zero = 1` se tutti i bit del risultato sono 0.

## BNE

```text
a != b <=> Zero = 0
```

