# Ingestion report - IO DMA

## Fonte

- File: [[01_sources/official_lectures/IO_DMA.pdf]]
- Tipo fonte: slide/materiale didattico su DMA.
- Affidabilita: alta per il modello concettuale DMA.
- Nota: il PDF e' basato su immagini; il testo estratto automaticamente non e' affidabile.

## Argomenti principali

- motivazione del DMA;
- periferica autonoma nell'accesso alla memoria;
- registri aggiuntivi per DMA;
- predisposizione del trasferimento;
- attivazione del trasferimento;
- trasferimenti elementari;
- aggiornamento di puntatore e contatore;
- interrupt finale;
- arbitraggio del bus;
- prestazioni DMA;
- variante numerica DMA vs Programmed I/O con setup da 8 cicli.

## Concetti estratti

- DMA evita che la CPU esegua istruzioni per ogni dato trasferito.
- DMA e' utile per sequenze di trasferimenti elementari e grandi quantita di dati.
- La CPU configura il trasferimento e poi puo' fare altro.
- La periferica aggiorna autonomamente puntatore e contatore.
- A fine trasferimento viene generato un interrupt.
- Il DMA richiede arbitraggio perche' CPU e periferica possono voler accedere alla memoria nello stesso momento.

## Passi del trasferimento DMA

1. Predisposizione: la CPU imposta indirizzo, quantita e controllo.
2. Attivazione: la CPU avvia il trasferimento con un bit di controllo.
3. Trasferimenti elementari: la periferica accede alla memoria e aggiorna puntatore/contatore.
4. Interrupt finale: quando `Cont = 0`, la periferica notifica la fine.

## Esercizi presenti

- Rapporto tra tempo CPU DMA e tempo CPU Programmed I/O.
- Variante del file: setup DMA = 8 cicli.
- Risultato: `8 * 10^-12`.
- Nota: [[04_exercises/io/13_dma_vs_programmed_io_ratio]] contiene anche la variante dell'esercitazione 9 con setup = 10 cicli e risultato `10^-11`.

## File KB creati/aggiornati

### Note

- [[03_notes/io/06_dma]]
- [[03_notes/io/12_dma_registri_periferica]]
- [[03_notes/io/13_dma_passi_trasferimento]]
- [[03_notes/io/14_dma_bus_arbitration]]
- [[03_notes/io/07_prestazioni_io]]

### Esercizi

- [[04_exercises/io/15_dma_steps]]
- [[04_exercises/io/16_dma_registers]]
- [[04_exercises/io/13_dma_vs_programmed_io_ratio]]

### Method card

- [[05_method_cards/io/dma]]
- [[05_method_cards/io/dma_steps]]
- [[05_method_cards/io/dma_registers]]
- [[05_method_cards/io/dma_bus_arbitration]]

### Training e retrieval

- [[06_exam_training/closed_questions/io_filtri]]
- [[06_exam_training/open_questions/io_open_questions]]
- [[10_rag/RAG_RETRIEVAL_INDEX]]
- [[10_rag/RAG_PATTERN_MAP]]
- [[00_index/INDEX]]

