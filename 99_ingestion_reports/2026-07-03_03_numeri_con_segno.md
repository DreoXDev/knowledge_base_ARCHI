# Ingestion report - 03 Numeri con segno

## Fonte

- File: `3 - NumeriConSegno.pdf`
- Percorso: `raw_assets/Lezioni Corso/1 - Rappresentazione dell'informazione/3 - NumeriConSegno.pdf`
- Tipo fonte: PDF ufficiale lezioni
- Affidabilita: alta
- Pagine/slide: 52
- Argomento: operazioni binarie, rappresentazioni con segno, CA2, overflow, shift, Eccesso 128

## Argomenti coperti

- Somma e sottrazione in binario puro.
- Overflow in binario puro con numero fissato di bit.
- Limite del binario puro sui risultati negativi.
- Modulo e Segno.
- Complemento a 1.
- Complemento a 2.
- Conversione da CA2 a decimale.
- Operazioni aritmetiche in MS e CA2.
- Regole di overflow in CA2.
- Estensione del segno.
- Shift in MS e CA2.
- Eccesso $2^{n-1}$ ed Eccesso 128.

## File creati/aggiornati

- `01_sources/official_lectures/03_numeri_con_segno.md`
- `02_notes/02_sistemi_numerici/02_operazioni_binarie.md`
- `02_notes/02_sistemi_numerici/03_numeri_con_segno.md`
- `02_notes/02_sistemi_numerici/04_modulo_e_segno.md`
- `02_notes/02_sistemi_numerici/05_complemento_a_1.md`
- `02_notes/02_sistemi_numerici/06_complemento_a_2.md`
- `02_notes/02_sistemi_numerici/07_overflow_e_rappresentabilita.md`
- `02_notes/02_sistemi_numerici/08_shift.md`
- `02_notes/02_sistemi_numerici/09_eccesso_128.md`
- `10_method_cards/sistemi_numerici/MC_somma_binaria.md`
- `10_method_cards/sistemi_numerici/MC_sottrazione_binaria.md`
- `10_method_cards/sistemi_numerici/MC_rappresentare_numero_in_MS.md`
- `10_method_cards/sistemi_numerici/MC_rappresentare_numero_in_CA1.md`
- `10_method_cards/sistemi_numerici/MC_rappresentare_numero_in_CA2.md`
- `10_method_cards/sistemi_numerici/MC_convertire_CA2_a_decimale.md`
- `10_method_cards/sistemi_numerici/MC_overflow_CA2.md`
- `10_method_cards/sistemi_numerici/MC_estensione_del_segno.md`
- `10_method_cards/sistemi_numerici/MC_eccesso_128.md`
- `03_exam_training/closed_questions/candidate_questions_sistemi_numerici.md`
- `03_exam_training/open_questions/sistemi_numerici_open.md`
- `04_cheatsheets/sistemi_numerici_cheatsheet.md`
- `05_exercises/sistemi_numerici/esercizi_numeri_con_segno.md`
- `10_rag/RAG_RETRIEVAL_INDEX.md`
- `10_rag/RAG_PATTERN_MAP.md`
- `00_index/INDEX.md`

## Concetti fondamentali estratti

- Il binario puro non rappresenta valori negativi.
- MS e CA1 hanno doppia rappresentazione dello zero.
- CA2 ha zero unico e intervallo $[-2^{n-1},2^{n-1}-1]$.
- In CA2 i positivi non richiedono operazione di complemento.
- Il carry finale in CA2 si scarta.
- Overflow CA2: segni concordi in input e risultato di segno opposto.
- L'estensione del segno replica il MSB.
- Eccesso 128 codifica $X$ come $X+128$.

## Domande chiuse probabili

Generate 15 domande candidate in `03_exam_training/closed_questions/candidate_questions_sistemi_numerici.md`, con risposta corretta, spiegazione, riferimento e trick.

## Domande aperte probabili

Generate 6 domande aperte in `03_exam_training/open_questions/sistemi_numerici_open.md`.

## Method card generate

- `MC_somma_binaria.md`
- `MC_sottrazione_binaria.md`
- `MC_rappresentare_numero_in_MS.md`
- `MC_rappresentare_numero_in_CA1.md`
- `MC_rappresentare_numero_in_CA2.md`
- `MC_convertire_CA2_a_decimale.md`
- `MC_overflow_CA2.md`
- `MC_estensione_del_segno.md`
- `MC_eccesso_128.md`

## Checklist finale

- [x] Le note distinguono chiaramente binario puro, MS, CA1, CA2 ed Eccesso.
- [x] Le formule degli intervalli sono corrette.
- [x] CA2 viene trattato come argomento ad alta priorita.
- [x] E' presente la distinzione tra rappresentazione CA2 e operazione CA2.
- [x] E' spiegato il controllo overflow in CA2.
- [x] E' spiegato che il carry finale in CA2 si scarta.
- [x] E' spiegata l'estensione del segno.
- [x] Sono presenti domande chiuse candidate.
- [x] Sono presenti domande aperte candidate.
- [x] I collegamenti Obsidian sono coerenti.
- [x] RAG_RETRIEVAL_INDEX e RAG_PATTERN_MAP sono aggiornati.
- [x] La cheatsheet generale contiene la sezione sui numeri con segno.

## Punti da verificare in futuro

- Integrare eventuali esempi grafici dalle slide 42 e 44 se servono esercizi aggiuntivi su somma/sottrazione CA2.
- Confrontare le raccolte Mega su overflow e CA2 contro questa fonte ufficiale.

