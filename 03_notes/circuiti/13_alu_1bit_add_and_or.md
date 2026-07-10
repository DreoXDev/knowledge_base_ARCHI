# ALU a 1 bit - AND, OR, somma

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 11. Affidabilita: alta.

## Operazioni

La ALU a 1 bit viene estesa per supportare:

- AND;
- OR;
- ADD.

## Struttura

Gli ingressi `a` e `b` sono collegati a:

- porta AND;
- porta OR;
- full-adder.

Un multiplexer controllato da `Operation` sceglie il risultato.

Schema logico:

| Operation | Result |
|---|---|
| 0 | AND |
| 1 | OR |
| 2 | ADD |

## CarryOut

Il CarryOut prodotto dal full-adder viene propagato alla ALU del bit successivo.

