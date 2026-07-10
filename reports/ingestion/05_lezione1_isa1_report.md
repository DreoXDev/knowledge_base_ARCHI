# Ingestion report - Lezione1-ISA1-2025

## File analizzato

- File: `Lezione1-ISA1-2025.pdf`
- Percorso: `raw_assets/Lezioni Corso/2 - Instruction Set Architecture/Lezione1-ISA1-2025.pdf`
- Tipo fonte: PDF ufficiale delle lezioni
- Affidabilita: alta
- Slide: 28

## Concetti estratti

- Big picture del computer: processore, memoria, input/output, periferiche.
- CPU, control unit, ALU, registri e memoria.
- Macchina di Von Neumann e programma memorizzato.
- RISC vs CISC.
- MIPS come architettura RISC di riferimento.
- 32 registri da 32 bit e istruzioni da 32 bit.
- Formati MIPS: R-type, I-type, J-type.
- Formato R-type: `op rs rt rd shamt funct`.
- Differenza tra assembly e codice macchina.
- Codifica e decodifica di istruzioni R-type.

## File creati

- `02_notes/isa/01_big_picture_computer.md`
- `02_notes/isa/02_cpu_registri_memoria.md`
- `02_notes/isa/03_risc_cisc_mips.md`
- `02_notes/isa/04_formati_istruzioni_mips.md`
- `02_notes/isa/05_r_type_encoding.md`
- `02_notes/isa/06_assembly_vs_machine_code.md`
- `03_method_cards/isa/encode_r_type_instruction.md`
- `03_method_cards/isa/decode_r_type_instruction.md`
- `03_method_cards/isa/assembly_to_machine_code_checklist.md`
- `03_method_cards/isa/mips_registers_quick_reference.md`
- `04_exercises/isa/lezione1_isa1_esercizi_guidati.md`
- `05_closed_questions_bible/isa_domande_chiuse.md`
- `reports/ingestion/05_lezione1_isa1_report.md`

## File aggiornati

- `00_index/INDEX.md`
- `10_rag/RAG_RETRIEVAL_INDEX.md`
- `10_rag/RAG_PATTERN_MAP.md`

## Esercizi integrati

- Esercizio 1: `sub $10, $8, $9` -> `0x01095022`.
- Esercizio 2: campi R-type -> `add $15, $13, $14` -> `0x01AE7820`.
- Esercizio 3: `0x0232502A` -> `slt $10, $17, $18`.
- Esercizio 4: sequenze `add` per `a+a+a` e `a+a+a+a`.

## Domande chiuse aggiunte

Create 16 domande/risposte nella sezione `ISA, MIPS e formato R-type` in `05_closed_questions_bible/isa_domande_chiuse.md`.

## Method card create

- `encode_r_type_instruction.md`
- `decode_r_type_instruction.md`
- `assembly_to_machine_code_checklist.md`
- `mips_registers_quick_reference.md`

## Verifiche esadecimali

Verificato con calcolo bitwise:

```text
add $10,$8,$9 -> 0x01095020
sub $10,$8,$9 -> 0x01095022
campi esercizio 2 -> add $15,$13,$14 -> 0x01AE7820
0x0232502A -> op=0, rs=17, rt=18, rd=10, shamt=0, funct=42 -> slt $10,$17,$18
```

## Dubbi o controlli manuali richiesti

- Slide 24: rimosso carattere spurio prima del secondo `add` in `somma2`.
- Slide 26: nel testo ufficiale compare "copiano"; nelle note operative viene usato "copiando".
- Le slide 15-16 risultano vuote/non informative nell'estrazione testuale.

## Checklist finale

- [x] Note ISA create.
- [x] Method card R-type create.
- [x] Esercizi ufficiali integrati.
- [x] Domande chiuse aggiunte.
- [x] RAG index aggiornato.
- [x] Pattern map aggiornata.
- [x] Esadecimali verificati.

