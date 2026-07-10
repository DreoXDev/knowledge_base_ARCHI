# Ingestion report - Introduzione all'Input/Output

## Fonte

- File: [[01_sources/official_handouts/dispensaIO.pdf]]
- Tipo fonte: dispensa/materiale didattico.
- Titolo: `Introduzione all'Input/Output`.
- Anno accademico: 2022-2023, rev.CF.
- Affidabilita: alta per i concetti generali su I/O.

## Argomenti principali

- definizione di Input/Output;
- canale di comunicazione CPU-periferiche;
- common bus;
- Memory Mapped I/O;
- Programmed I/O;
- polling e busy waiting;
- Interrupt Driven I/O;
- DMA;
- banda passante e latenza.

## Concetti estratti

- L'I/O e' la capacita della CPU di interagire con periferiche esterne tramite un canale di comunicazione.
- La comunicazione e' complessa perche' CPU e periferiche possono avere velocita, formati e modalita operative diverse.
- Servono interfacce standard sia hardware sia software.
- Non esiste una tecnica perfetta: la scelta dipende dal contesto.

## Tecniche I/O trattate

| Tecnica | Idea | Punto forte | Costo |
|---|---|---|---|
| Programmed I/O | la CPU controlla tutto via software | latenza minima | CPU occupata in polling |
| Interrupt I/O | la periferica segnala con interrupt | niente busy waiting | overhead di interrupt e handler |
| DMA | hardware dedicato trasferisce dati memoria-periferica | banda massima e CPU libera | hardware e coordinamento memoria |

## Tabelle/confronti importanti

- banda passante = quantita di dati trasferiti per unita di tempo;
- latenza = tempo tra periferica pronta e dato trasferito;
- programmed I/O: banda alta e latenza minima, ma CPU sprecata;
- interrupt I/O: minore banda e maggiore latenza rispetto al polling, ma CPU non resta in attesa;
- DMA: banda massima e latenza minima secondo la dispensa.

## Collegamenti con MIPS/QTSPIM

- QTSPIM usa Memory Mapped I/O.
- In un sistema reale gli indirizzi delle periferiche sono normalmente accessibili solo al sistema operativo.
- QTSPIM non implementa questa separazione.
- QTSPIM non supporta DMA perche' non simula l'hardware necessario.

## Domande chiuse derivate

Create in [[06_exam_training/closed_questions/io_filtri]].

## Domande aperte derivate

Create in [[06_exam_training/open_questions/io_open_questions]].

## File KB creati/aggiornati

### Note

- [[03_notes/io/01_intro_input_output]]
- [[03_notes/io/02_bus_sistema]]
- [[03_notes/io/03_memory_mapped_io]]
- [[03_notes/io/04_programmed_io_polling]]
- [[03_notes/io/05_interrupt_driven_io]]
- [[03_notes/io/06_dma]]
- [[03_notes/io/07_prestazioni_io]]

### Esercizi

- [[04_exercises/io/01_memory_mapped_io]]
- [[04_exercises/io/02_confronto_tecniche_io]]
- [[04_exercises/io/03_polling_busy_waiting]]
- [[04_exercises/io/04_interrupt_sequence]]
- [[04_exercises/io/05_dma_sequence]]
- [[04_exercises/io/06_prestazioni_io]]

### Method card

- [[05_method_cards/io/io_overview]]
- [[05_method_cards/io/bus_system]]
- [[05_method_cards/io/memory_mapped_io]]
- [[05_method_cards/io/programmed_io]]
- [[05_method_cards/io/interrupt_io]]
- [[05_method_cards/io/dma]]
- [[05_method_cards/io/io_performance]]

