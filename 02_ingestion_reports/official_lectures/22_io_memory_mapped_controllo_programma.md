# Ingestion report - I/O memory mapped e controllo di programma

## Fonte

- File: [[01_sources/official_lectures/IOmemContrPr.pdf]]
- Tipo fonte: slide/materiale didattico su I/O.
- Affidabilita: alta per modello concettuale e flussi operativi.
- Nota: il PDF e' basato su immagini; il testo estratto automaticamente non e' affidabile.

## Argomenti principali

- modello didattico con unico bus di sistema;
- Data Bus, Control Bus, Address Bus;
- Memory Mapped I/O;
- spazio riservato oltre `0x7FFFFFFC`;
- periferiche e interfaccia;
- registro di stato e registro dati;
- selezione periferica tramite bus indirizzi;
- esempio stampante;
- PCSPIM, Receiver e Transmitter;
- controllo di programma;
- busy wait;
- trasferimenti multipli;
- criticita delle periferiche.

## Concetti estratti

- Nel modello del corso memoria e periferiche condividono lo stesso bus.
- Nel Memory Mapped I/O i registri delle periferiche appaiono in memoria.
- La periferica viene selezionata quando l'indirizzo sul bus corrisponde al suo indirizzo.
- L'interfaccia minima di una periferica e' composta da registro di stato e registro dati.
- Nel controllo di programma la CPU controlla attivamente il bit `Ready`.
- Il busy wait ha latenza minima ma spreca CPU.
- Nei trasferimenti multipli servono un ciclo interno di attesa e un ciclo esterno sui dati.

## File KB creati/aggiornati

### Note

- [[03_notes/io/02_bus_sistema]]
- [[03_notes/io/03_memory_mapped_io]]
- [[03_notes/io/19_periferiche_interfaccia]]
- [[03_notes/io/20_registri_interfaccia_periferica]]
- [[03_notes/io/21_esempio_stampante_polling]]
- [[03_notes/io/08_spim_terminal_device]]
- [[03_notes/io/09_spim_receiver_registers]]
- [[03_notes/io/10_spim_transmitter_registers]]
- [[03_notes/io/22_controllo_di_programma_busy_wait]]
- [[03_notes/io/23_trasferimenti_multipli_controllo_programma]]
- [[03_notes/io/24_criticita_periferiche]]

### Esercizi

- [[04_exercises/io/22_memory_mapped_concetto]]
- [[04_exercises/io/23_peripheral_selection]]
- [[04_exercises/io/24_printer_polling_example]]
- [[04_exercises/io/25_transmitter_ready_loss]]
- [[04_exercises/io/26_multiple_transfer_programmed_io]]
- [[04_exercises/io/27_programmed_io_performance]]

### Method card

- [[05_method_cards/io/memory_mapped_io_intro]]
- [[05_method_cards/io/peripheral_interface]]
- [[05_method_cards/io/programmed_io]]
- [[05_method_cards/io/programmed_io_multiple_transfer]]
- [[05_method_cards/io/spim_terminal_registers]]

### Training e retrieval

- [[06_exam_training/closed_questions/io_filtri]]
- [[06_exam_training/open_questions/io_open_questions]]
- [[10_rag/RAG_RETRIEVAL_INDEX]]
- [[10_rag/RAG_PATTERN_MAP]]
- [[00_index/INDEX]]

