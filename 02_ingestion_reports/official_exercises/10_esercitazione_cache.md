# Ingestion report - Esercitazione Cache

## Fonte

- File: `01_sources/official_exercises/Esercitazione10-Cache.pdf`
- Tipo fonte: esercitazione ufficiale / materiale docente
- Affidabilita: alta
- Argomenti principali: cache direct-mapped, tag/index/offset, hit/miss, valid bit, blocchi multi-word, indirizzi alla word e al byte, dimensione cache, fully-associative, LRU, miss penalty, CPI medio.

## Esercizi presenti

1. Direct-mapped con 32 blocchi da 1 word e indirizzi mappati nel blocco 13.
2. Verifica dell'indirizzo 301 in cache da 32 e 64 blocchi.
3. Simulazione hit/miss con cache da 8 blocchi da 1 word.
4. Tag con cache da 16 blocchi e blocchi da 2 word.
5. Calcolo bit tag/index/word offset.
6. Hit/miss con blocchi da 4 word.
7. Ciclo ripetuto 10 volte e miss di primo caricamento.
8. MIPS, cache 64 KiB, blocchi da 4 word, bit tag.
9. Dimensione totale della cache includendo tag e valid bit.
10. Cicli medi con hit probability e miss penalty.
11. Velocita media in istruzioni/sec.
12. Direct-mapped vs fully-associative LRU.

## Pattern di esercizio estratti

- `index = indirizzo % numero_blocchi_cache` nel caso blocchi da 1 word e indirizzi alla word.
- Calcolo di `TAG | INDEX | OFFSET`.
- Conversione da indirizzo di word a indirizzo di blocco.
- Distinzione tra indirizzi alla word e indirizzi al byte.
- Simulazione hit/miss con valid bit.
- Calcolo della dimensione totale della cache in bit.
- Confronto tra direct-mapped e fully-associative LRU.
- Media pesata per prestazioni cache secondo la convenzione delle slide.

## Formule importanti

```text
index_bits = log2(numero_blocchi_cache)
offset_bits_word = log2(word_per_blocco)
offset_bits_byte = log2(word_per_blocco) + 2
tag_bits = address_bits - index_bits - offset_bits
dimensione_totale = numero_blocchi * (bit_dati_per_blocco + tag_bits + valid_bits)
P(miss) = 1 - P(hit)
istruzioni/sec = frequenza_clock / CPI_medio
```

## Risultati notevoli

- Esercizio 3: `M, M, H, H, M, M, H, M, H`.
- Esercizio 5: `TAG=11`, `INDEX=3`, `WORD OFFSET=2`.
- Esercizio 6: `Miss=9`, `Hit=6`.
- Esercizio 7: `3 miss`.
- Esercizio 8: `TAG=16`.
- Esercizio 9: `147 Kibit`, circa `18 KiByte`.
- Esercizio 10: `7,5 cicli`.
- Esercizio 11: `200 milioni istr/sec`.
- Esercizio 12: direct-mapped `9 miss`, fully-associative LRU `6 miss`.

## File KB creati o aggiornati

- `03_notes/memoria/05_cache_intro.md`
- `03_notes/memoria/06_cache_direct_mapped.md`
- `03_notes/memoria/07_cache_tag_index_offset.md`
- `03_notes/memoria/08_cache_hit_miss_simulation.md`
- `03_notes/memoria/09_cache_capacity_bits.md`
- `03_notes/memoria/10_cache_fully_associative_lru.md`
- `03_notes/memoria/11_cache_performance.md`
- `04_exercises/memoria/cache/01_direct_mapping_modulo.md`
- `04_exercises/memoria/cache/02_indirizzo_mappato_blocco.md`
- `04_exercises/memoria/cache/03_simulazione_cache_8_blocchi.md`
- `04_exercises/memoria/cache/04_tag_blocchi_2_word.md`
- `04_exercises/memoria/cache/05_bit_tag_index_word.md`
- `04_exercises/memoria/cache/06_hit_miss_blocchi_4_word.md`
- `04_exercises/memoria/cache/07_ciclo_10_volte.md`
- `04_exercises/memoria/cache/08_mips_cache_64kib_tag_bits.md`
- `04_exercises/memoria/cache/09_cache_size_with_tags.md`
- `04_exercises/memoria/cache/10_miss_penalty_average_cycles.md`
- `04_exercises/memoria/cache/11_instruction_rate_cache_miss.md`
- `04_exercises/memoria/cache/12_direct_vs_fully_associative_lru.md`
- `05_method_cards/memoria/cache_direct_mapped_mapping.md`
- `05_method_cards/memoria/cache_tag_index_offset.md`
- `05_method_cards/memoria/cache_hit_miss_simulation.md`
- `05_method_cards/memoria/cache_fully_associative_lru.md`
- `05_method_cards/memoria/cache_size_bits.md`
- `05_method_cards/memoria/cache_performance.md`
- `06_exam_training/closed_questions/cache_filtri.md`
- `06_exam_training/open_questions/cache_open_questions.md`
- `10_rag/RAG_RETRIEVAL_INDEX.md`
- `10_rag/RAG_PATTERN_MAP.md`
- `00_index/INDEX.md`

## Punti verificati

- Distinzione indirizzi alla word / indirizzi al byte.
- Distinzione `Kbyte` / `KiB`.
- Inclusione di tag e valid bit nella dimensione totale.
- Nota sulla diversa convenzione possibile del miss penalty.
