# Ingestion report - IO Interrupt

## Fonte

- File: [[01_sources/official_lectures/IOinterruptSel.pdf]]
- Tipo fonte: slide/materiale didattico su I/O e interruzioni.
- Affidabilita: alta per il modello concettuale.
- Nota: il PDF e' basato su immagini; il testo estratto automaticamente non e' affidabile.

## Argomenti principali

- interrupt per liberare la CPU dal busy wait;
- linea di richiesta interrupt;
- flusso di gestione interrupt;
- routine nel kernel;
- save e restore;
- ritorno dall'interrupt con `rfe`;
- identificazione della periferica interrompente;
- singola linea condivisa e wired OR;
- vettorizzazione;
- caso MIPS32 con unico gestore e `Cause`;
- mascheramento globale e per linea;
- bit 8-15 dello `Status` in MIPS;
- interruzioni non mascherabili;
- banda passante e latenza dell'I/O ad interrupt.

## Flusso di gestione interrupt

1. La periferica richiede attenzione.
2. La linea di interrupt avvisa la CPU.
3. Il controllo passa automaticamente alla routine nel kernel.
4. La routine salva lo stato.
5. Identifica la periferica.
6. Gestisce la periferica.
7. Ripristina lo stato.
8. Ritorna al programma interrotto.

## Identificazione periferica

Con una sola linea condivisa, la CPU sa solo che almeno una periferica ha richiesto interrupt.

Per identificare quale, deve controllare i registri di stato delle periferiche. Questo e' costoso quando le periferiche sono molte.

## Vettorizzazione

La periferica invia un codice identificativo.

La CPU usa il codice come spiazzamento rispetto alla base del vettore delle interruzioni.

Il vettore contiene gli indirizzi dei gestori.

## Mascheramento

- globale: un bit abilita o disabilita gli interrupt;
- per linea: un bit di maschera per ogni bit pendente;
- in MIPS si usano i bit 8-15 dello `Status`;
- alcuni interrupt non sono mascherabili.

## Prestazioni

Rispetto al controllo di programma, l'I/O ad interrupt ha:

- minore banda passante;
- maggiore latenza;

perche' richiede passaggio alla routine, save, identificazione, gestione, restore e ritorno.

## File KB creati/aggiornati

### Note

- [[03_notes/io/05_interrupt_driven_io]]
- [[03_notes/io/15_interrupt_flow]]
- [[03_notes/io/16_interrupt_single_line_identification]]
- [[03_notes/io/17_interrupt_vectorization]]
- [[03_notes/io/18_interrupt_masking]]
- [[03_notes/io/11_interrupt_spim_coprocessor0]]
- [[03_notes/io/07_prestazioni_io]]

### Esercizi

- [[04_exercises/io/17_interrupt_flow]]
- [[04_exercises/io/18_interrupt_single_line_identification]]
- [[04_exercises/io/19_interrupt_vectorization]]
- [[04_exercises/io/20_interrupt_masking]]
- [[04_exercises/io/21_non_maskable_interrupts]]

### Method card

- [[05_method_cards/io/interrupt_flow]]
- [[05_method_cards/io/interrupt_identification]]
- [[05_method_cards/io/interrupt_vectorization]]
- [[05_method_cards/io/interrupt_masking]]
- [[05_method_cards/io/io_performance]]

### Training e retrieval

- [[06_exam_training/closed_questions/io_filtri]]
- [[06_exam_training/open_questions/io_open_questions]]
- [[10_rag/RAG_RETRIEVAL_INDEX]]
- [[10_rag/RAG_PATTERN_MAP]]
- [[00_index/INDEX]]

