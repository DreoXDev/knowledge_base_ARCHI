# Ingestion report - Lezione5 Datapath multi-cycle

## Fonte

- File: `Lezione5-Datapath-2025.pdf`
- Copia KB: `01_sources/official_lectures/Lezione5-Datapath-2025.pdf`
- Tipo fonte: PDF ufficiale delle lezioni
- Affidabilita: alta
- Argomenti principali: datapath multi-ciclo, registri intermedi, passi istruzioni, segnali di controllo, FSM

## Concetti estratti

- confronto single-cycle vs multi-cycle;
- ciclo piu' corto nel multi-ciclo;
- riuso di ALU e memoria;
- registri intermedi `IR`, `MDR`, `A`, `B`, `ALUOut`;
- passi comuni fetch e decode/register fetch;
- passi specifici per R-Type, `lw`, `sw`, `beq`, `j`;
- segnali di controllo a 1 bit e a 2 bit;
- FSM di controllo;
- controllo a due livelli: opcode e funct code.

## Figure importanti

- slide 4: confronto single-cycle/multi-cycle;
- slide 5: registri intermedi e riuso unita;
- slide 8-9: regole e passi delle istruzioni;
- slide 10-18: passi e segnali per ciascuna classe;
- slide 19: tabella riassuntiva dei passi;
- slide 20-21: segnali a 1 bit e 2 bit;
- slide 22: FSM di controllo;
- slide 23: circuito sequenziale per il controllo.

## Registri intermedi

| Registro | Significato |
|---|---|
| `IR` | Instruction Register |
| `MDR` | Memory Data Register |
| `A` | valore letto da Read data 1 |
| `B` | valore letto da Read data 2 |
| `ALUOut` | output della ALU |

## Passi delle istruzioni

| Istruzione | Passi |
|---|---:|
| R-Type | 4 |
| `lw` | 5 |
| `sw` | 4 |
| `beq` | 3 |
| `j` | 3 |

## Segnali di controllo a 1 bit

- `RegDst`;
- `RegWrite`;
- `ALUSrcA`;
- `MemRead`;
- `MemWrite`;
- `MemtoReg`;
- `IorD`;
- `IRWrite`;
- `PCWrite`;
- `PCWriteCond`.

## Segnali di controllo a 2 bit

- `ALUOp`;
- `ALUSrcB`;
- `PCSource`.

## FSM di controllo

La control unit multi-ciclo e' una FSM con state register e blocco combinatorio/PLA. Lo stato corrente e l'opcode determinano next-state e output di controllo. Per R-Type serve anche il funct code.

## Circuito sequenziale per il controllo

Componenti:

- opcode;
- state register;
- PLA/blocco combinatorio;
- next-state;
- output.

La slide indica che next-state e output possono essere memorizzati in ROM.

## File KB creati/aggiornati

- `03_notes/datapath/14_single_cycle_vs_multicycle.md`
- `03_notes/datapath/15_multicycle_datapath.md`
- `03_notes/datapath/16_multicycle_control_fsm.md`
- `03_notes/datapath/20_multicycle_passi_istruzioni.md`
- `03_notes/datapath/21_multicycle_fetch_decode.md`
- `03_notes/datapath/22_multicycle_steps_by_instruction.md`
- `03_notes/datapath/23_multicycle_control_signals_1bit.md`
- `03_notes/datapath/24_multicycle_control_signals_2bit.md`
- `03_notes/datapath/25_multicycle_jump.md`
- `04_exercises/datapath/09_multicycle_instruction_steps_by_type.md`
- `04_exercises/datapath/10_multicycle_control_signals.md`
- `04_exercises/datapath/11_multicycle_fsm_control.md`
- `05_method_cards/datapath/multicycle_steps.md`
- `05_method_cards/datapath/multicycle_control_signals.md`
- `05_method_cards/datapath/multicycle_fsm.md`

## Note da verificare

- Le formule con parentesi mancanti nelle slide 11-12 sono state normalizzate.
- Il segnale indicato come `RegDest` nella slide e' stato normalizzato in `RegDst`.
- La FSM della slide 22 e' stata trascritta come tabella operativa; verificare visivamente la figura originale in caso di domanda su archi specifici.
