# Ingestion report - Esercitazione Gestione I/O

## Fonte

- File: [[01_sources/official_exercises/Esercitazione9-GestioneIO.pdf]]
- Tipo fonte: esercitazione ufficiale / materiale docente.
- Affidabilita: alta.
- Collegamenti: [[03_notes/io/03_memory_mapped_io]], [[03_notes/io/04_programmed_io_polling]], [[03_notes/io/05_interrupt_driven_io]], [[03_notes/io/06_dma]].

## Argomenti principali

- gestione I/O in SPIM;
- terminal device;
- Receiver e Transmitter;
- registri memory-mapped SPIM;
- busy wait su tastiera;
- interrupt da Receiver;
- Coprocessore 0, `Status`, `Cause`, `EPC`;
- calcoli di uso CPU per Programmed I/O, interrupt e DMA.

## Registri memory-mapped SPIM

| Registro | Indirizzo | Funzione |
|---|---|---|
| Receiver Control | `0xffff0000` | bit 0 ready, bit 1 interrupt enable |
| Receiver Data | `0xffff0004` | byte ASCII ricevuto |
| Transmitter Control | `0xffff0008` | bit 0 ready, bit 1 interrupt enable |
| Transmitter Data | `0xffff000c` | byte ASCII da trasmettere |

## Esempi ASM presenti

- busy wait su `Receiver Control`;
- lettura da `Receiver Data`;
- abilitazione interrupt CPU con `mfc0`/`mtc0`;
- abilitazione interrupt periferica con bit 1 di `Receiver Control`;
- porzione di exception handler per interrupt da Receiver.

## Esercizi numerici presenti

- uso CPU in Programmed I/O: `0,00008%`;
- overhead interrupt: `50%`;
- overhead DMA: `0,3%`;
- rapporto DMA / Programmed I/O: `10^-11`;
- floppy/hard disk: `2%` e `80%`.

## File KB creati/aggiornati

### Note

- [[03_notes/io/03_memory_mapped_io]]
- [[03_notes/io/08_spim_terminal_device]]
- [[03_notes/io/09_spim_receiver_registers]]
- [[03_notes/io/10_spim_transmitter_registers]]
- [[03_notes/io/11_interrupt_spim_coprocessor0]]

### Esercizi

- [[04_exercises/io/07_spim_busy_wait_keyboard]]
- [[04_exercises/io/08_spim_interrupt_keyboard_setup]]
- [[04_exercises/io/09_spim_interrupt_handler_receiver]]
- [[04_exercises/io/10_cpu_usage_programmed_io]]
- [[04_exercises/io/11_cpu_usage_interrupt_io]]
- [[04_exercises/io/12_cpu_usage_dma]]
- [[04_exercises/io/13_dma_vs_programmed_io_ratio]]
- [[04_exercises/io/14_programmed_io_floppy_hard_disk]]

### Method card

- [[05_method_cards/io/spim_terminal_registers]]
- [[05_method_cards/io/spim_busy_wait]]
- [[05_method_cards/io/spim_interrupts]]
- [[05_method_cards/io/io_cpu_usage_calculations]]

### Training e retrieval

- [[06_exam_training/closed_questions/io_filtri]]
- [[06_exam_training/open_questions/io_open_questions]]
- [[10_rag/RAG_RETRIEVAL_INDEX]]
- [[10_rag/RAG_PATTERN_MAP]]
- [[00_index/INDEX]]

## Punti normalizzati

- Correzione dei refusi OCR del PDF.
- `Enable Mapped I/O` evidenziato come prerequisito SPIM.
- SPIM realizza busy wait e interrupt, non DMA.
- Receiver e Transmitter sono indipendenti.
- I bit dei control register sono normalizzati come: bit 0 ready, bit 1 interrupt enable.

