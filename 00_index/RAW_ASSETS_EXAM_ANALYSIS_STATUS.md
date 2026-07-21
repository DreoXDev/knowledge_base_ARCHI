# Raw assets exam analysis status

Fonte: inventario locale di `raw_assets/` e materiali derivati nella KB. Scopo: sapere quali asset sono gia' usabili per studio da domande concrete e quali richiedono ancora trascrizione/soluzione.

## Stato sintetico

| Area asset | Stato | Output |
|---|---|---|
| `raw_assets/Lezioni Corso/` | analisi ufficiale sostanzialmente chiusa | note, esercizi, method card, ingestion report, piano studio |
| `raw_assets/Mega/2 - Raccolta domande/*.pdf` | estrazione PDF avviata e question bank creato | [[06_exam_training/mega_question_bank/mega_questions_pdf_extracted]], [[06_exam_training/mega_question_bank/mega_frequency_map_pdf]] |
| `raw_assets/Mega/1 - Esami/*.pdf` | estrazione PDF avviata | incluso nel question bank Mega |
| `raw_assets/Mega/1 - Esami/**/*.jpg/jpeg` | inventariato con hash, da trascrivere immagine per immagine | [[06_exam_training/mega_question_bank/mega_asset_inventory_detailed]], [[06_exam_training/mega_question_bank/mega_image_transcriptions]] |
| `raw_assets/Bibbia di Archi.pdf` | non ancora trasformato in banca domande completa | alcune note storiche esistenti, ma manca ingestion sistematica |

## Output flashcard

Deck creati:

- [[06_exam_training/flashcards/mega_real_confirmed]]
- [[06_exam_training/flashcards/official_closed]]
- [[06_exam_training/flashcards/official_open]]
- [[06_exam_training/flashcards/codex_gap_coverage]]
- [[06_exam_training/flashcards/FLASHCARDS_INDEX]]

Totale iniziale: 605 flashcard.

## Cosa significa "completo"

Un asset e' completo solo quando:

1. ogni domanda e' trascritta;
2. ogni domanda ha tipo: aperta, chiusa, esercizio;
3. ogni domanda ha categoria;
4. ogni domanda ha risposta/soluzione;
5. ogni risposta rimanda a una nota ufficiale o a una method card;
6. le ripetizioni sono deduplicate in una frequency map.

## Residuo prioritario

1. Trascrivere le 98 immagini Mega una per una.
2. Risolvere le domande estratte dai PDF Mega non ancora confermate.
3. Estrarre e deduplicare `Bibbia di Archi.pdf`.
4. Aggiungere al deck `mega_real_confirmed` le domande Mega appena risolte.

## Aggiornamento operativo 2026-07-15

- Inventario dettagliato: [[06_exam_training/mega_question_bank/mega_asset_inventory_detailed]].
- Mappa domanda-evidenze PDF: [[06_exam_training/mega_question_bank/mega_question_evidence_map]].
- Coverage Mega confermata: 107 asset, 9 PDF, 98 immagini, 6 duplicati esatti SHA256.

## Regola di studio

Finche' l'analisi Mega non e' completa, studiare con questa priorita':

1. carte Mega gia' confermate;
2. domande ufficiali/KB;
3. frequenze PDF Mega;
4. domande Codex/gap solo per coprire buchi.
