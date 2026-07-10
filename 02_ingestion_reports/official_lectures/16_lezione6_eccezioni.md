# Ingestion report - Lezione6-Eccezioni-2025

Fonte primaria: `Lezione6-Eccezioni-2025.pdf`.

## Stato

Completata.

## Copia fonte

- [[01_sources/official_lectures/Lezione6-Eccezioni-2025.pdf]]

## Contenuti estratti

- differenza tra eccezione e interruzione;
- gestione generale di eventi inattesi;
- scelta tra indirizzo fisso con registro `Cause` e interruzioni vettorizzate;
- gestione MIPS con `EPC`, `Cause` e handler a indirizzo fisso;
- modifiche al datapath multi-ciclo per eccezioni;
- registri del coprocessore 0;
- codici principali del registro `Cause`;
- esempio di overflow aritmetico;
- esempio di accesso memoria non allineato e `BadVAddr`.

## File creati o aggiornati

### Note

- [[03_notes/datapath/26_eccezioni_interruzioni_intro]]
- [[03_notes/datapath/27_gestione_eccezioni_generale]]
- [[03_notes/datapath/28_indirizzo_fisso_vs_vettorizzate]]
- [[03_notes/datapath/29_eccezioni_mips]]
- [[03_notes/datapath/17_exceptions_datapath]]
- [[03_notes/datapath/30_coprocessore0_registri]]
- [[03_notes/datapath/31_registro_cause_status_badaddr]]
- [[03_notes/datapath/32_tabella_eccezioni_mips]]
- [[03_notes/datapath/33_esempio_overflow_eccezione]]
- [[03_notes/datapath/34_accesso_memoria_badaddr]]

### Esercizi

- [[04_exercises/datapath/12_eccezioni_vs_interruzioni]]
- [[04_exercises/datapath/13_mips_exception_steps]]
- [[04_exercises/datapath/14_overflow_exception_example]]
- [[04_exercises/datapath/15_badaddr_memory_exception]]
- [[04_exercises/datapath/16_coprocessore0_registers]]

### Method card

- [[05_method_cards/datapath/exceptions_interrupts]]
- [[05_method_cards/datapath/mips_exception_handling]]
- [[05_method_cards/datapath/coprocessor0_registers]]
- [[05_method_cards/datapath/exception_register_values]]

### Training e retrieval

- [[06_exam_training/closed_questions/datapath_filtri]]
- [[06_exam_training/open_questions/datapath_open_questions]]
- [[10_rag/RAG_RETRIEVAL_INDEX]]
- [[10_rag/RAG_PATTERN_MAP]]
- [[00_index/INDEX]]

## Punti da ricordare

- Un'eccezione e' sincrona e nasce dentro il processore.
- Un'interruzione e' asincrona e nasce fuori dal processore, di solito da I/O.
- In MIPS semplificato la causa viene salvata in `Cause`, l'indirizzo dell'istruzione corrente in `EPC`.
- Nel datapath multi-ciclo della lezione si usa `EPC <- PC - 4`.
- L'handler parte da `PC = 0x80000180`.
- L'overflow aritmetico dell'esempio produce `EPC = 0x00400030` e `Cause = 0x00000030`.
- Un accesso `lw` non allineato a `0x10010003` produce `BadVAddr = 0x10010003`.

