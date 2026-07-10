# Esercizio - Componenti per fetch/decode/execute

Fonte: `Lezione4-Datapath-2025.pdf`, slide 6-12.

## Domanda tipo

Associare a ogni fase i componenti usati.

## Fetch

Componenti:

- PC;
- instruction memory;
- instruction register;
- adder/ALU per `PC+4`.

## Decode

Componenti/azioni:

- lettura campi istruzione;
- opcode;
- funct code se necessario;
- control unit.

## Execute

Dipende dall'istruzione:

| Istruzione | Componenti principali |
|---|---|
| R-Type | register file + ALU |
| `lw` | register file + ALU + data memory + sign extend |
| `sw` | register file + ALU + data memory + sign extend |
| `beq` | register file + ALU + sign extend + shift left 2 + adder |
| `j` | instruction target + shift/concatenazione + PC |
