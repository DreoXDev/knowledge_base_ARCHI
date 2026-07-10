# Method card - Multicycle datapath

Fonte: `Cap5_Datapath.pdf`.

## Idea

Spezzare ogni istruzione in passi.

## Registri intermedi

- `IR`;
- `MDR`;
- `A`;
- `B`;
- `ALUOut`.

## Vantaggi

- ciclo piu' corto;
- riuso di risorse;
- istruzioni diverse possono usare numeri diversi di cicli.

## Svantaggi

- controllo piu' complesso;
- serve una FSM.

## Singolo ciclo

- ciclo fisso lungo quanto l'istruzione piu' lenta;
- ogni istruzione in un ciclo;
- spreco di tempo.

## Multi-ciclo

- ciclo fisso piu' corto;
- istruzioni in piu' cicli;
- istruzioni diverse possono richiedere numeri diversi di cicli.

## Registri intermedi

- `IR`: istruzione;
- `MDR`: dato letto dalla memoria;
- `A`, `B`: valori letti dal register file;
- `ALUOut`: risultato ALU.

## Riuso unita

- una sola memoria per istruzioni e dati;
- una sola ALU per PC+4, branch target, indirizzi memoria e operazioni R-Type.
