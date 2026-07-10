# Method card - FSM controllo multi-ciclo

Fonte: `Lezione5-Datapath-2025.pdf`.

## Idea

La control unit multi-ciclo e' una FSM.

Ogni stato produce segnali di controllo per uno step dell'istruzione.

## Transizioni base

```text
fetch -> decode
decode -> stato specifico in base all'opcode
completamento istruzione -> fetch
```

## Stati chiave

- 0: fetch;
- 1: decode/register fetch;
- 2: memory address computation;
- 3: memory access load;
- 4: memory read completion;
- 5: memory access store;
- 6: R-Type execution;
- 7: R-Type completion;
- 8: branch completion;
- 9: jump completion.

## Controllo a due livelli

- opcode determina la classe di istruzione;
- per R-Type, funct code determina l'operazione ALU.

## Implementazione

La FSM puo' essere implementata con:

- state register;
- blocco combinatorio / PLA;
- next-state logic;
- output logic.
