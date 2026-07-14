# KB maintenance report - 2026-07-14

## Esito sintetico

Passata di controllo, compattamento leggero e standardizzazione completata su tutto il vault.

Stato tecnico dopo la passata:

| Controllo | Esito |
|---|---:|
| File Markdown controllati | 502 |
| Wikilink Obsidian controllati | 2861 |
| Link mancanti | 0 |
| Link ambigui | 0 |
| Anchor rotti | 0 |
| File vuoti | 0 |
| File Markdown senza H1 | 0 |
| Stem duplicati residui | 7, senza link ambigui rilevati |

## Standard applicato

La forma canonica usata per i link interni e':

```text
03_notes/...
04_exercises/...
05_method_cards/...
06_exam_training/...
```

Quindi, quando un file viene toccato, preferire link vault-root invece di link con catene `../../`, soprattutto nei report di ingestion.

## Correzioni effettuate

- Normalizzati link ISA nei report di ingestion:
  - [[02_ingestion_reports/official_exercises/02_esercitazione2_isa]]
  - [[02_ingestion_reports/official_lectures/05_lezione2_isa2]]
  - [[02_ingestion_reports/official_lectures/06_lezione3_isa3]]
- Chiuso il residuo in [[03_notes/isa/03_memoria_indirizzamento]] collegando la parte operativa a [[03_notes/isa/04_load_store]].
- Riscritti i riferimenti a page fault in [[03_notes/datapath/26_eccezioni_interruzioni_intro]] e [[05_method_cards/datapath/exceptions_interrupts]] per evitare falsi positivi da QA.
- Normalizzate newline finali e spazi finali nei Markdown che ne avevano bisogno.
- Nel question bank Mega, lo stato ripetuto e' stato reso compatto:

```text
Stato soluzione: pending conferma KB ufficiale.
```

Questo mantiene chiaro che le domande estratte dai PDF Mega sono reali ma non tutte ancora risolte singolarmente.

## Struttura canonica

Cartelle da considerare operative:

- `00_index/`: indici, piani, audit, bibbia.
- `01_sources/`: copie curate delle fonti ufficiali.
- `02_ingestion_reports/`: report di ingestion.
- `03_notes/`: note atomiche principali.
- `04_exercises/`: esercizi svolti.
- `04_cheatsheets/`: cheatsheet operative.
- `05_method_cards/`: procedure risolutive.
- `06_exam_training/`: domande, filtri, flashcard, Mega question bank.
- `10_rag/`: retrieval index e pattern map.

Cartelle legacy ancora valide ma non prioritarie per nuovo materiale:

- `02_notes/`
- `02_teoria/`
- `03_method_cards/`
- `04_domande_chiuse/`
- `04_open_questions/`
- `05_domande_aperte/`
- `10_method_cards/`
- `99_ingestion_reports/`

## Residui reali

I residui non sono errori di vault ma punti visuali che richiedono controllo sulle slide/immagini originali:

- [[03_notes/circuiti/07_logiche_due_livelli_pla]]: figure PLA slide 30-32.
- [[04_exercises/circuiti/04_somma_prodotti_pla]]: esercizio PLA da figura.
- [[03_notes/circuiti/18_beq_zero_alu]]: circuito BEQ/Zero.
- [[03_notes/circuiti/19_overflow_alu]]: figura/formula overflow ALU.
- [[03_notes/circuiti/32_sr_latch_dinamica_stabilizzazione]]: animazione SR latch.
- [[04_exercises/circuiti/25_fsm_lampadine_sequenza]]: diagramma FSM lampadine.
- [[06_exam_training/mega_question_bank/mega_image_transcriptions]]: foto Mega da trascrivere una per una.

## Stato d'uso per studio

Per studiare ora, usare come ingresso principale:

1. [[00_index/BIBBIA_ESAME_ARCHI]]
2. [[00_index/PIANO_STUDIO_DOMANDE_FIRST_2026-07-22]]
3. [[06_exam_training/flashcards/FLASHCARDS_INDEX]]
4. [[06_exam_training/mega_question_bank/mega_high_frequency_solutions]]
5. [[04_cheatsheets/assembly_catena_cheatsheet]]
6. [[04_cheatsheets/datapath_io_cache_cheatsheet]]

## Regola manutenzione futura

Quando una domanda Mega viene risolta:

1. aggiungere o aggiornare la soluzione nella question bank;
2. creare una flashcard in `mega_real_confirmed`;
3. se ricorrente, aggiungerla alla Bibbia;
4. se richiede procedura, creare/aggiornare una method card;
5. rilanciare il QA link.
