# ALU a 32 bit e ripple carry

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 14. Affidabilita: alta.

## Da 1 bit a 32 bit

Una ALU a 32 bit si ottiene collegando 32 ALU a 1 bit.

Ogni ALU gestisce un bit:

```text
ALU0 gestisce bit 0
ALU1 gestisce bit 1
...
ALU31 gestisce bit 31
```

## Ripple carry

Il `CarryOut` di una ALU diventa il `CarryIn` della ALU successiva.

Schema concettuale:

```text
CarryOut(ALU0) -> CarryIn(ALU1)
CarryOut(ALU1) -> CarryIn(ALU2)
...
```

## Problema

Il carry deve propagarsi da un bit al successivo.

Questo meccanismo e' detto:

```text
ripple carry
```

## Nota da esame

Ripple carry e' semplice, ma puo' essere lento perche' il bit piu' significativo deve aspettare la propagazione dei carry precedenti.

