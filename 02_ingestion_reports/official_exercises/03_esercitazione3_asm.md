# Ingestion report - Esercitazione3 ASM

## Fonte

- File: `01_sources/official_exercises/Esercitazione3-ASM.pdf`
- Tipo fonte: esercitazione ufficiale / materiale didattico ASM-MIPS
- Affidabilita: alta per tracce, struttura e soluzioni
- Argomenti principali: assembly MIPS, registri simbolici, segmenti `.data`/`.text`, label, `lw`, `la`, cicli su array, if-then-else, procedure, `jal`, `jr $ra`, `$ra`, `$sp`, stack

## Esercizi presenti

1. Tracciare istruzioni `add`/`sub` con registri simbolici e codificare in binario.
2. Distinguere `lw`, `la`, label e contenuto in memoria.
3. Raddoppiare 37 word con ciclo e puntatore.
4. Calcolare la somma di 10 numeri in memoria.
5. Tradurre un if-then-else su tre valori.
6. Scegliere il branch corretto per scrivere `8,7,6,5,4,3,2,1,0`.
7. Scrivere una procedura foglia che somma un array.
8. Simulare procedure annidate con stack, `jal`, `jr`, `$ra` e `$sp`.

## Concetti ASM estratti

- Nomi simbolici dei registri MIPS e numeri corrispondenti.
- Label come indirizzi.
- Differenza tra `lw` e `la`.
- Offset in byte negli accessi a word.
- Cicli con puntatore incrementato di 4.
- Uso di contatori e branch di uscita.
- Schema `then` / `else` / `fine`.
- Procedure foglia e non foglia.
- Necessita di salvare `$ra` quando una procedura chiama un'altra procedura.
- Stack pointer che si sposta verso indirizzi piu' bassi quando si alloca spazio.

## File creati

- `03_notes/asm/01_registri_mips_simbolici.md`
- `03_notes/asm/02_data_text_labels.md`
- `03_notes/asm/03_cicli_array_mips.md`
- `03_notes/asm/04_if_then_else_mips.md`
- `03_notes/asm/05_procedure_stack_jal_jr.md`
- `04_exercises/asm/01_registri_operazioni_r_type.md`
- `04_exercises/asm/02_labels_lw_la.md`
- `04_exercises/asm/03_cicli_array.md`
- `04_exercises/asm/04_if_then_else.md`
- `04_exercises/asm/05_procedure.md`
- `05_method_cards/asm/trace_register_values.md`
- `05_method_cards/asm/lw_la_labels.md`
- `05_method_cards/asm/array_loop.md`
- `05_method_cards/asm/procedure_stack.md`
- `06_exam_training/closed_questions/asm_filtri.md`
- `06_exam_training/open_questions/asm_open_questions.md`

## File aggiornati

- `05_method_cards/isa/native_vs_pseudo.md`
- `10_rag/RAG_RETRIEVAL_INDEX.md`
- `10_rag/RAG_PATTERN_MAP.md`
- `00_index/INDEX.md`

## Domande chiuse derivate

Sono state aggiunte domande su:

- registri simbolici `$t0` e `$s0`;
- `lw` vs `la`;
- incremento di 4 byte per word;
- scelta di `bltz` per includere anche 0;
- comportamento di `jal` e `jr $ra`;
- perche' una procedura non foglia deve salvare `$ra`.

## Domande aperte/esercizi pratici derivati

Sono state aggiunte tracce su:

- tracciare valori di registri;
- spiegare `lw` e `la`;
- scrivere cicli su array di word;
- tradurre if-then-else in MIPS;
- spiegare procedure foglia e non foglia.

## Punti verificati

- Esercizio 1:
  - `$t0 = 15`
  - `$t1 = 120`
  - `$t2 = 105`
- Codifiche R-type:
  - `add $t0,$s0,$s1 -> 0x02114020`
  - `add $t1,$s2,$s3 -> 0x02534820`
  - `sub $t2,$t1,$t0 -> 0x01285022`

## Refusi e cautele

- Nella soluzione dell'esercizio 2 compare `0x1001000`; dato `.data 0x10010000`, l'indirizzo coerente e' `0x10010000`.
- Nella soluzione 2 dell'esercizio 3 compare `addi $t3, -1`; la forma MIPS coerente e' `addi $t3, $t3, -1`.
- L'esercitazione usa istruzioni comode come `li`, `la`, `move`, `blt`, `bgt`, `bgtz`, `bltz`, `bgez`, `blez`, `beqz`, `bnez`, `mul`.
- Le soluzioni ufficiali sono conservate, ma le schede segnalano quando una traccia nativa richiede alternative.

## Collegamenti con lezioni/esercitazioni precedenti

- Lezione ISA1: registri, R-type, codifica `add`/`sub`.
- Lezione ISA2: `lw`, `sw`, offset in byte, indirizzamento base.
- Lezione ISA3: branch, jump, if-else.
- Esercitazione2 ISA: differenza tra istruzioni native e pseudoistruzioni.

## Checklist

- [x] PDF salvato in `01_sources/official_exercises/`.
- [x] Creato ingestion report.
- [x] Creata nota registri simbolici.
- [x] Creata nota `.data`, `.text`, label, direttive.
- [x] Creata nota cicli su array.
- [x] Creata nota if-then-else.
- [x] Creata nota procedure/stack.
- [x] Creata scheda esercizio registri e R-type.
- [x] Creata scheda `lw`/`la`/label.
- [x] Creata scheda cicli array.
- [x] Creata scheda if-then-else.
- [x] Creata scheda procedure.
- [x] Creata method card traccia registri.
- [x] Creata method card `lw`/`la`.
- [x] Creata method card ciclo array.
- [x] Creata method card procedure/stack.
- [x] Aggiornata method card native vs pseudo.
- [x] Aggiornate domande chiuse.
- [x] Aggiornate domande aperte.
- [x] Aggiornati RAG_RETRIEVAL_INDEX e RAG_PATTERN_MAP.

