# Ingestion report - Gerarchie di memoria e gestione cache

## Fonti

- `01_sources/official_lectures/GerarchieDiMemorieCache_1.pdf`
- `01_sources/official_lectures/GerarchieDiMemorieCache_2.pdf`

## Affidabilita

Fonti ufficiali docente, A.A. 2025-2026. Affidabilita molto alta.

## Argomenti principali

- gerarchie di memoria;
- principio di localita;
- cache;
- hit, miss, hit rate, miss rate;
- direct mapped, fully associative, set associative;
- `TAG | INDEX | OFFSET`;
- valid bit e dirty bit;
- gestione hit/miss;
- politiche di sostituzione;
- write-through, write-back, write buffer;
- write allocate e no-write allocate;
- dimensione blocco e miss penalty.

## Collegamento con Esercitazione10-Cache

Le slide teoriche consolidano i pattern pratici gia' estratti da `Esercitazione10-Cache.pdf`:

- calcolo di tag/index/offset;
- simulazioni hit/miss;
- fully-associative con LRU;
- calcolo della dimensione cache;
- prestazioni con miss penalty.

## File KB creati o aggiornati

- `03_notes/memoria/12_gerarchie_memoria.md`
- `03_notes/memoria/13_principio_localita.md`
- `03_notes/memoria/14_definizioni_cache_teoria.md`
- `03_notes/memoria/15_mapping_cache_teoria.md`
- `03_notes/memoria/16_linea_cache_valid_dirty.md`
- `03_notes/memoria/17_gestione_hit_miss_cache.md`
- `03_notes/memoria/18_politiche_sostituzione_cache.md`
- `03_notes/memoria/19_lru_fifo_lfu_mru.md`
- `03_notes/memoria/20_accesso_scrittura_cache.md`
- `03_notes/memoria/21_dimensione_blocchi_miss_penalty.md`
- `04_exercises/memoria/cache/13_tag_index_offset_method.md`
- `04_exercises/memoria/cache/14_hit_miss_direct_mapped_trace.md`
- `04_exercises/memoria/cache/15_politiche_sostituzione.md`
- `04_exercises/memoria/cache/16_lru_trace.md`
- `04_exercises/memoria/cache/17_write_policies.md`
- `04_exercises/memoria/cache/18_miss_penalty_block_size.md`
- `05_method_cards/memoria/cache_overview.md`
- `05_method_cards/memoria/cache_replacement_policies.md`
- `05_method_cards/memoria/cache_lru.md`
- `05_method_cards/memoria/cache_write_policies.md`
- `05_method_cards/memoria/cache_block_size_miss_penalty.md`
- `06_exam_training/closed_questions/cache_filtri.md`
- `06_exam_training/open_questions/cache_open_questions.md`
- `10_rag/RAG_RETRIEVAL_INDEX.md`
- `10_rag/RAG_PATTERN_MAP.md`
- `00_index/INDEX.md`

## Punti verificati

- LRU distinto da FIFO.
- Valid bit distinto da dirty bit.
- Write-through distinto da write-back.
- Write allocate distinto da no-write allocate.
- Set associative descritto come compromesso con costi hardware aggiuntivi.
- Blocchi piu' grandi collegati sia alla localita spaziale sia all'aumento della miss penalty.
