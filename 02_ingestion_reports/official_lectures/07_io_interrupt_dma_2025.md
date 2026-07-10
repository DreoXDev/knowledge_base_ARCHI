# Ingestion report - Lezione 7 I/O, Interrupt, DMA 2025

## Fonte

- File: `01_sources/official_lectures/Lezione7-IO-Interrupt-2025.pdf`
- Docente: Claudia Raibulet
- Anno accademico: 2025-2026
- Tipo fonte: lezione ufficiale aggiornata
- Affidabilita: molto alta
- Argomenti principali: Input/Output, periferiche, bus di sistema, memory-mapped I/O, Programmed I/O, Interrupt Driven I/O, DMA, banda passante, latenza, SPIM come riferimento di programma.

## Concetti estratti

- I/O come insieme di architetture e dispositivi per trasferire informazioni da e verso l'elaboratore.
- Eterogeneita delle periferiche per velocita di trasferimento, latenze, sincronizzazione e modalita di interazione.
- Bus di sistema comune con bus dati, bus controllo e bus indirizzi.
- Interfacce standardizzate con componente hardware e software.
- Registri di stato e registri dati come base dell'interfaccia.
- Memory-mapped I/O con registri riservati al sistema e accesso tramite sistema operativo per i programmi utente.

## Tecniche I/O trattate

| Tecnica | Idea | Punto critico |
|---|---|---|
| Programmed I/O | CPU controlla stato e trasferisce dati | CPU bloccata in busy waiting |
| Interrupt I/O | periferica segnala con interrupt request | CPU gestisce ancora il trasferimento |
| DMA | periferica autonoma nell'accesso alla memoria | servono registri aggiuntivi e supporto hardware |

## Definizioni ufficiali

- Interrupt: evento asincrono che interrompe il normale funzionamento del processore.
- Interrupt request: segnale con cui la periferica chiede attenzione.
- Interrupt acknowledge: segnale con cui la CPU informa la periferica di aver rilevato la richiesta.
- Banda passante: quantita di dati trasferiti per unita di tempo.
- Latenza: tempo tra periferica pronta e dato trasferito.

## Confronto con materiali precedenti

Questa lezione A.A. 2025-2026 aggiorna e compatta i materiali precedenti su I/O.

La KB mantiene:

- il wording 2025-2026 come riferimento principale;
- i dettagli piu' specifici delle dispense precedenti, se non contraddittori;
- gli indirizzi SPIM dai materiali precedenti, perche' non sono dettagliati in questa lezione compatta.

## Domande chiuse derivate

Sono state aggiunte domande su definizione di I/O, bus, interfacce, memory-mapped I/O, Programmed I/O, interrupt, DMA, banda passante e latenza.

## Domande aperte derivate

Sono state aggiunte domande aperte di riepilogo su overview I/O, bus, periferiche, memory-mapped I/O, passi semplificati, Programmed I/O, Interrupt I/O, DMA e prestazioni.

## File KB creati o aggiornati

- `03_notes/io/01_intro_input_output.md`
- `03_notes/io/02_bus_sistema.md`
- `03_notes/io/03_memory_mapped_io.md`
- `03_notes/io/05_interrupt_driven_io.md`
- `03_notes/io/06_dma.md`
- `03_notes/io/07_prestazioni_io.md`
- `03_notes/io/19_periferiche_interfaccia.md`
- `03_notes/io/20_registri_interfaccia_periferica.md`
- `03_notes/io/22_controllo_di_programma_busy_wait.md`
- `03_notes/io/25_passi_io_semplificati.md`
- `04_exercises/io/28_io_overview_2025.md`
- `04_exercises/io/29_bus_system_2025.md`
- `04_exercises/io/30_programmed_interrupt_dma_comparison.md`
- `04_exercises/io/31_performance_comparison_2025.md`
- `05_method_cards/io/io_techniques_summary.md`
- `05_method_cards/io/io_performance.md`
- `05_method_cards/io/dma.md`
- `05_method_cards/io/interrupt_io.md`
- `06_exam_training/closed_questions/io_filtri.md`
- `06_exam_training/open_questions/io_open_questions.md`
- `10_rag/RAG_RETRIEVAL_INDEX.md`
- `10_rag/RAG_PATTERN_MAP.md`
- `00_index/INDEX.md`

## Punti verificati

- La distinzione tra modello reale e SPIM/QTSPIM e' esplicitata nella nota memory-mapped.
- Il confronto prestazionale rispetta la lezione: Programmed I/O ha banda alta e latenza minima, Interrupt I/O banda minore e latenza maggiore, DMA banda massima e latenza minima.
- L'interrupt finale del DMA e' mantenuto.
