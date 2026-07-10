# Method card - Ripple carry

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 14.

## Idea

Una ALU a 32 bit si ottiene collegando 32 ALU a 1 bit.

Il carry si propaga:

```text
CarryOut bit i -> CarryIn bit i+1
```

## Pro

Semplice da costruire.

## Contro

Il risultato dei bit alti deve aspettare la propagazione del carry dai bit bassi.

