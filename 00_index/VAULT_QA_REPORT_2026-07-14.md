# Vault QA report - 2026-07-14

Fonte: controllo automatico locale su file Markdown e asset del vault. Affidabilita: alta per integrita' strutturale; media per completezza semantica dei contenuti visuali.

## Risultato

Il vault e' strutturalmente funzionante in Obsidian:

- file Markdown controllati: 485;
- file totali controllati: 668;
- wikilink controllati: 2088;
- link mancanti: 0;
- link brevi ambigui: 0;
- file Markdown vuoti: 0;
- file senza H1: 0;
- file core senza fonte o riferimento: 0.

## Correzioni applicate

- Chiusura dei link ambigui in [[02_teoria/rappresentazione_numeri_reali]].
- Correzione degli anchor Obsidian verso [[02_teoria/ieee_754]] usando i titoli reali delle sezioni.
- Copia locale in `01_sources/official_exercises/` delle tre fonti ufficiali mancanti.
- Creazione dei report di ingestion:
  - [[02_ingestion_reports/official_exercises/04_esercitazione_catena_programmativa]]
  - [[02_ingestion_reports/official_exercises/07_esercitazione_datapath]]
  - [[02_ingestion_reports/official_exercises/08_esercitazione_eccezioni]]
- Creazione degli esercizi ponte:
  - [[04_exercises/asm/11_catena_programmativa]]
  - [[04_exercises/datapath/17_esercitazione7_datapath]]
  - [[04_exercises/datapath/18_esercitazione_eccezioni]]
- Aggiornamento di [[00_index/INDEX]], [[00_index/COMPLETENESS_AUDIT]], [[10_rag/RAG_RETRIEVAL_INDEX]] e [[10_rag/RAG_PATTERN_MAP]].
- Creazione del piano studio: [[00_index/PIANO_STUDIO_ESAME_2026-07-22]].

## Residui non bloccanti

Restano alcune verifiche manuali su materiale visuale o animato:

- figure PLA;
- figure ALU BEQ/Zero e overflow;
- animazioni SR-Latch;
- diagramma FSM lampadine;
- una nota storica su `03_notes/isa/03_memoria_indirizzamento.md`, gia' coperta dalle note load/store.

Questi punti non rompono la navigazione del vault: sono limiti di estrazione OCR/visuale e vanno trattati solo se serve massimizzare la fedelta' alle slide.
