# Ingestion report - Esercitazione2 ISA

## Fonte

- File: `Esercitazione2-ISA.pdf`
- Copia KB: `01_sources/official_exercises/Esercitazione2-ISA.pdf`
- Tipo fonte: esercitazione ufficiale / materiale didattico ISA
- Affidabilita: alta, con calcoli verificati prima dell'import
- Argomenti principali: codifica/decodifica istruzioni, R-type, I-type, J-type, jump, branch, load/store, native vs pseudoistruzioni, cicli

## Esercizi presenti

- ASCII assembly vs istruzione macchina.
- Decodifica binaria `addi`.
- Decodifica hex `lw` e `slt`.
- Codifica `sub`, `addi`, `and`, `andi`.
- Campo target `j`.
- Jump piu lontano.
- `beq` con offset 12.
- `bne` massimo salto in avanti.
- Accesso memoria con word offset.
- Istruzioni native senza pseudoistruzioni.
- Moltiplicazione per 3 e 4 con `add`.
- Aggiornamento di quattro word consecutive e versione con ciclo.

## Method card create/aggiornate

- Creata `05_method_cards/isa/decode_machine_instruction.md`.
- Creata `05_method_cards/isa/encode_decode_r_type.md`.
- Creata `05_method_cards/isa/native_vs_pseudo.md`.
- Aggiornata `05_method_cards/isa/encode_decode_i_type.md`.
- Aggiornata `05_method_cards/isa/jump_address.md`.
- Aggiornata `05_method_cards/isa/branch_offset.md`.

## Domande chiuse derivate

Aggiornato `06_exam_training/closed_questions/isa_filtri.md` con domande su:

- dimensione istruzione MIPS;
- ASCII assembly;
- opcode `addi`, `beq`;
- uso di `funct`;
- base addressing;
- offset in byte;
- J-type target;
- pseudoistruzioni.

## Domande aperte/esercizi pratici derivati

Aggiornato `06_exam_training/open_questions/isa_open_questions.md` con tracce su:

- decodifica istruzione macchina;
- codifica R-type;
- codifica I-type;
- jump J-type;
- branch offset.

## Punti da verificare

- Esercizio 12: la soluzione somma direttamente al PC, mentre nella teoria si usa `CA + 4 + offset*4`. La KB segnala che dipende da cosa il testo intende per PC: PC gia incrementato o indirizzo dell'istruzione corrente.
- Esercizio 13: nella KB si usa la notazione canonica `lw rt, offset(rs)` e `sw rt, offset(rs)`.
- Esercizio 16: righe attaccate dalla conversione PDF separate correttamente.

## Esadecimali verificati

```text
sub $2,$3,$4 -> 0x00641022
addi $5,$6,100 -> 0x20C50064
and $27,$24,$25 -> 0x0319D824
andi $15,$16,1 -> 0x320F0001
0x8fa40000 -> lw $4, 0($29)
0x0232502A -> slt $10, $17, $18
target esercizio 12 -> 0x22C5623C
```

## Collegamenti con lezioni precedenti

- [[../../../03_notes/isa/05_r_type_encoding]]
- [[../../../03_notes/isa/02_istruzioni_i_type]]
- [[../../../03_notes/isa/05_j_type_jump]]
- [[../../../03_notes/isa/06_branch_pc_relative]]
- [[../../../03_notes/isa/04_load_store]]

## Checklist

- [x] PDF salvato in `01_sources/official_exercises/`.
- [x] Creato ingestion report.
- [x] Creata scheda codifica/decodifica istruzioni.
- [x] Creata scheda jump/branch.
- [x] Creata scheda load/store/native/cicli.
- [x] Creata method card decodifica istruzione macchina.
- [x] Aggiornata method card I-type.
- [x] Creata method card R-type.
- [x] Aggiornata method card jump.
- [x] Aggiornata method card branch.
- [x] Creata method card native vs pseudo.
- [x] Aggiornate domande chiuse.
- [x] Aggiornate domande aperte.
- [x] Aggiornati RAG_RETRIEVAL_INDEX e RAG_PATTERN_MAP.
- [x] Verificati gli esadecimali principali.
- [x] Segnalata ambiguita PC nell'esercizio 12.
- [x] Corretta impaginazione slide 38.
- [x] Usata notazione canonica `lw rt, offset(rs)` / `sw rt, offset(rs)`.

