# ALU - Arithmetic Logic Unit

Fonte: `6 - Reti Combinatorie (2).pdf`, slide 2. Affidabilita: alta, con refuso corretto da `Aritmethic` a `Arithmetic`.

## Definizione

La ALU, Arithmetic Logic Unit, e' la parte del processore che svolge le operazioni aritmetico-logiche.

E' un insieme di circuiti combinatori che implementa:

- operazioni aritmetiche:
  - somma;
  - sottrazione;
  - confronto;
- operazioni logiche:
  - AND;
  - OR;
  - NOR.

## Collegamento con MIPS

Le operazioni implementate dalla ALU corrispondono a istruzioni come:

```mips
and
or
add
sub
nor
slt
beq
bne
```

## Obiettivo progettuale

L'obiettivo e' costruire un circuito generale capace di svolgere piu' operazioni.

La scelta dell'operazione avviene tramite segnali di controllo, spesso indicati come:

```text
Operation
Ainvert
Binvert
CarryIn
Bnegate
Less
Zero
```

## Collegamento con le reti combinatorie

La ALU e' costruita usando blocchi combinatori:

- porte AND;
- porte OR;
- inverter;
- multiplexer;
- full-adder.

