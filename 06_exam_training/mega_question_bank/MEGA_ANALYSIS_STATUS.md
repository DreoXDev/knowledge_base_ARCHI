# Mega analysis status

Fonte: `raw_assets/Mega/`. Affidabilita: media finche' le foto non sono trascritte singolarmente; alta per i PDF testuali estratti.

## Obiettivo

Trasformare la cartella Mega in una banca domande d'esame:

1. aprire ogni asset;
2. trascrivere ogni domanda;
3. classificare per argomento;
4. collegare alle note ufficiali;
5. produrre risposta o soluzione;
6. calcolare frequenze e ricorrenze.

## Stato al 2026-07-14

- Asset Mega inventariati: 107.
- PDF: 9.
- Immagini: 98.
- Domande candidate estratte dai PDF: 464.
- Wikilink/struttura del vault: gia' verificati nel QA generale.

## File prodotti

- [[06_exam_training/mega_question_bank/mega_asset_inventory|Inventario asset Mega]]
- [[06_exam_training/mega_question_bank/mega_asset_inventory_detailed|Inventario dettagliato asset Mega]]
- [[06_exam_training/mega_question_bank/mega_questions_pdf_extracted|Domande estratte dai PDF Mega]]
- [[06_exam_training/mega_question_bank/mega_question_evidence_map|Mappa domanda-evidenze Mega]]
- [[06_exam_training/mega_question_bank/mega_frequency_map_pdf|Frequenze domande PDF Mega]]
- [[06_exam_training/mega_question_bank/mega_high_frequency_solutions|Soluzioni domande frequenti Mega]]
- [[06_exam_training/mega_question_bank/mega_image_transcriptions|Trascrizioni immagini Mega]]

## Aggiornamento 2026-07-15

- Inventario dettagliato creato con hash SHA256, pagine PDF e dimensioni immagini.
- Asset totali confermati: 107.
- Duplicati esatti SHA256 individuati: 6.
- Mappa evidenze PDF creata: 464 domande candidate raggruppate in 408 gruppi canonici iniziali.
- Priorita' PDF: 8 gruppi high, 36 medium, 364 low.

## Limite attuale

Non e' disponibile un OCR locale robusto per le immagini. Le 98 foto vanno quindi trascritte con lettura visuale singola o dopo preprocessing manuale. Le miniature non sono sufficienti per una trascrizione affidabile.

## Prossima coda

1. Completare trascrizione immagini `[20-21] Foto Esami`, partendo da `ARCHI-Q-2021_1.jpeg`.
2. Continuare con `[21-22] Foto Esami`.
3. Continuare con `Archi Foto Olcio`.
4. Deduplicare le domande fotografiche contro le 464 domande PDF gia' estratte.
5. Completare le soluzioni mancanti nel question bank.

## Schema domanda

Ogni domanda deve avere:

- `id`;
- `fonte`;
- `asset`;
- `numero domanda`;
- `trascrizione`;
- `tipo`: chiusa, aperta, esercizio;
- `categoria`;
- `risposta`;
- `riferimenti KB`;
- `stato`: trascritta, risolta, da verificare, duplicata.
