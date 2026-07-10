# Ingestion report - Lezione4 Datapath

## Fonte

- File: `Lezione4-Datapath-2025.pdf`
- Copia KB: `01_sources/official_lectures/Lezione4-Datapath-2025.pdf`
- Tipo fonte: PDF ufficiale delle lezioni
- Affidabilita: alta
- Argomenti principali: datapath MIPS, fetch/decode/execute, mux, single-cycle vs multi-cycle

## Concetti estratti

- subset MIPS: `add`, `sub`, `and`, `or`, `slt`, `lw`, `sw`, `beq`, `j`;
- procedura per realizzare un datapath;
- fetch, decode, execute;
- componenti per fetch: instruction memory, PC, adder;
- decode tramite opcode e, se necessario, funct code;
- execute per R-Type, load/store e `beq`;
- uso dei multiplexer per integrare i componenti;
- confronto singolo ciclo / multi-ciclo.

## Figure importanti

- slide 2-3: subset istruzioni MIPS;
- slide 5: procedura di progettazione datapath;
- slide 6: fetch/decode/execute;
- slide 7-8: fetch e `PC+4`;
- slide 10-12: execute R-Type, load/store, `beq`;
- slide 13-15: vista astratta e multiplexer;
- slide 16: metodologia di clocking.

## Componenti datapath

- PC;
- instruction memory;
- Instruction Register;
- register file;
- ALU;
- data memory;
- sign extend;
- shift left 2;
- adder;
- multiplexer;
- control unit.

## Passi fetch/decode/execute

```text
Fetch  -> IR = Memory[PC], PC = PC + 4
Decode -> opcode, eventualmente funct code
Execute -> dipende dalla classe di istruzione
```

## Istruzioni considerate

- aritmetico-logiche: `add`, `sub`, `and`, `or`, `slt`;
- memory-reference: `lw`, `sw`;
- control-flow: `beq`, `j`.

## Single-cycle vs multi-cycle

- single-cycle: un ciclo per istruzione, ciclo lungo quanto l'istruzione piu' lenta, spreco di tempo;
- multi-cycle: ciclo piu' corto, piu' cicli per istruzione, numero di cicli variabile.

## File KB creati/aggiornati

- `03_notes/datapath/01_intro_datapath_control.md`
- `03_notes/datapath/02_subset_mips_implementato.md`
- `03_notes/datapath/05_instruction_fetch_pc.md`
- `03_notes/datapath/06_register_file_datapath.md`
- `03_notes/datapath/07_r_type_datapath.md`
- `03_notes/datapath/08_lw_sw_datapath.md`
- `03_notes/datapath/09_branch_beq_datapath.md`
- `03_notes/datapath/11_mux_datapath.md`
- `03_notes/datapath/14_single_cycle_vs_multicycle.md`
- `03_notes/datapath/18_fetch_decode_execute.md`
- `03_notes/datapath/19_lezione4_mappa_visuale_datapath.md`
- `04_exercises/datapath/01_instruction_fetch.md`
- `04_exercises/datapath/02_r_type_flow.md`
- `04_exercises/datapath/03_lw_sw_flow.md`
- `04_exercises/datapath/04_beq_flow.md`
- `04_exercises/datapath/08_componenti_fetch_decode_execute.md`
- `05_method_cards/datapath/instruction_flow.md`
- `05_method_cards/datapath/build_datapath_steps.md`
- `05_method_cards/datapath/muxes.md`
- `05_method_cards/datapath/multicycle_overview.md`

## Domande chiuse derivate

Create domande su subset istruzioni, fetch, decode, componenti, R-Type/load/store/beq, single-cycle e multi-cycle.

## Domande aperte derivate

Create tracce su progettazione datapath, fetch/decode/execute, fetch, execute per R-Type/load-store/beq, mux, single-cycle vs multi-cycle.

## Collegamenti con Cap5_Datapath

`Lezione4-Datapath-2025.pdf` e' una sintesi docente basata sul capitolo 5. Va usata come guida prioritaria per il livello di dettaglio richiesto dal corso; `Cap5_Datapath.pdf` resta fonte di approfondimento.
