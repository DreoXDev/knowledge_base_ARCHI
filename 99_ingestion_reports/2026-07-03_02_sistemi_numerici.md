# Ingestion report - 02 Sistemi Numerici

## Fonte

- File: `2 - SistemiNumerici.pdf`
- Percorso: `raw_assets/Lezioni Corso/1 - Rappresentazione dell'informazione/2 - SistemiNumerici.pdf`
- Tipo fonte: PDF ufficiale lezioni
- Affidabilita: alta
- Pagine/slide: 38
- Argomento: sistemi numerici, rappresentazione dei valori, conversioni tra basi

## Argomenti coperti

- Introduzione alla rappresentazione binaria.
- Bit, nybble, byte, halfword, word, doubleword.
- Numero di configurazioni con $k$ bit.
- Differenza tra entita/valore e rappresentazione.
- Sistemi posizionali e non posizionali.
- Sistemi decimale, binario, ottale, esadecimale.
- MSB e LSB.
- Uso dell'esadecimale in memoria, codice macchina, assembly e grafica.
- Conversioni base $r$ -> base 10.
- Conversioni base 10 -> base $r$.
- Conversioni binario/hex/ottale.
- Rappresentabilita e overflow.
- Prefissi binari Kilo, Mega, Giga.

## File creati/aggiornati

- `00_index/INDEX.md`
- `00_index/SOURCE_PRIORITY.md`
- `01_sources/official_lectures/02_sistemi_numerici.md`
- `02_notes/sistemi_numerici/00_sistemi_numerici_index.md`
- `02_notes/sistemi_numerici/01_bit_configurazioni.md`
- `02_notes/sistemi_numerici/02_sistemi_posizionali.md`
- `02_notes/sistemi_numerici/03_basi_dec_bin_oct_hex.md`
- `02_notes/sistemi_numerici/04_conversioni_tra_basi.md`
- `02_notes/sistemi_numerici/05_overflow_rappresentabilita.md`
- `02_notes/sistemi_numerici/06_prefissi_binari_kilo_mega_giga.md`
- `03_closed_questions/filters/filtro_sistemi_numerici.md`
- `04_open_questions/sistemi_numerici_open_questions.md`
- `05_method_cards/conversione_base_r_a_decimale.md`
- `05_method_cards/conversione_decimale_a_base_r.md`
- `05_method_cards/conversione_bin_hex_oct.md`
- `05_method_cards/rappresentabilita_overflow.md`
- `10_rag/RAG_RETRIEVAL_INDEX.md`
- `10_rag/RAG_PATTERN_MAP.md`
- `99_ingestion_reports/2026-07-03_02_sistemi_numerici.md`

## Concetti fondamentali estratti

- I bit non hanno significato unico senza standard di codifica.
- Con $k$ bit si hanno $2^k$ configurazioni.
- Nei sistemi posizionali ogni cifra ha un peso determinato dalla base e dalla posizione.
- Con $n$ bit unsigned si rappresenta l'intervallo $[0,2^n-1]$.
- L'esadecimale e' centrale per compattezza e conversione diretta con gruppi da 4 bit.
- L'overflow nasce dal limite fisico del numero di bit disponibili.

## Domande chiuse probabili

Generate 32 domande chiuse in `03_closed_questions/filters/filtro_sistemi_numerici.md`.

Copertura:

- bit, byte, word, halfword, doubleword;
- numero configurazioni;
- sistemi posizionali;
- base/radice;
- decimale/binario/ottale/esadecimale;
- MSB/LSB;
- conversioni;
- overflow;
- massimo unsigned;
- kilo/mega/giga binari.

## Domande aperte probabili

Generate 10 domande aperte in `04_open_questions/sistemi_numerici_open_questions.md`, con risposta breve, punti da dire, errori da evitare e fonte.

## Method card generate

- `05_method_cards/conversione_base_r_a_decimale.md`
- `05_method_cards/conversione_decimale_a_base_r.md`
- `05_method_cards/conversione_bin_hex_oct.md`
- `05_method_cards/rappresentabilita_overflow.md`

## Note di controllo

- Slide 17: la tabella hex/dec/bin e' stata ricalcolata per evitare ambiguita dovute all'estrazione testuale.
- Slide 33: l'estrazione testuale associa `B` a `1110`; il valore corretto e' $B_{16}=1011_2$. La nota segnala l'ambiguita e usa la soluzione corretta.

## Checklist finale

- [x] Tutte le slide 1-38 sono state considerate.
- [x] Ogni file creato ha fonte e pagine/slide indicate.
- [x] Le formule sono in Markdown/LaTeX leggibile in Obsidian.
- [x] Gli esempi numerici sono stati ricalcolati.
- [x] Le domande chiuse hanno una sola risposta corretta.
- [x] Le risposte aperte sono brevi ma complete.
- [x] I collegamenti interni Obsidian sono stati scritti in formato wiki-link.
- [x] Il RAG index contiene il nuovo argomento.
- [x] L'ingestion report elenca file creati e punti da verificare.

## Punti da verificare in futuro

- Integrare con `3 - NumeriConSegno.pdf` per rappresentazioni con segno.
- Collegare l'esempio MIPS alla futura sezione `02_notes/mips/`.
- Valutare un pass OCR solo per materiali d'esame fotografici, non necessario per questo PDF.

