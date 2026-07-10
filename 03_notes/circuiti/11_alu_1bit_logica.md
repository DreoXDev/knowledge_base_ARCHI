# ALU a 1 bit - operazioni logiche

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 4. Affidabilita: alta.

## Operazioni implementate

Una prima ALU a 1 bit implementa:

- AND;
- OR.

## Struttura

Gli ingressi `a` e `b` entrano in parallelo in:

- una porta AND;
- una porta OR.

Le due uscite entrano in un multiplexer.

Il segnale `Operation` sceglie il risultato:

| Operation | Result |
|---|---|
| 0 | `a AND b` |
| 1 | `a OR b` |

## Idea da esame

La ALU non decide da sola quale operazione fare: l'operazione e' scelta dal segnale di controllo.

