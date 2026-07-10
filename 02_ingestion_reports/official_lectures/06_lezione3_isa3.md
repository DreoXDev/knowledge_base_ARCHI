# Ingestion report - Lezione3 ISA3

## Fonte

- File: `Lezione3-ISA3-2025.pdf`
- Copia KB: `01_sources/official_lectures/Lezione3-ISA3-2025.pdf`
- Tipo fonte: PDF ufficiale delle lezioni
- Affidabilita: alta
- Argomenti principali: J-type, jump, branch, PC-relative addressing, pseudodirect addressing, addressing modes, shift, if/else MIPS

## Concetti estratti

- Formato J-type: `opcode + address`.
- `j` ha opcode `000010`.
- Campo address J-type su 26 bit come word address.
- Ricostruzione jump: bit alti del PC + address + `00`.
- Branch condizionato `bne` come I-type.
- Branch PC-relative con formula `target = CA + 4 + offset * 4`.
- Modalita di indirizzamento MIPS: immediate, register, base, PC-relative, pseudodirect.
- Shift left come R-type con `rs = 0`, `shamt` e `funct`.
- Traduzione di `if/else` con `bne` e `j`.

## Formati di istruzione trattati

- R-type: richiamo per shift left.
- I-type: branch condizionato.
- J-type: jump incondizionato.

## Modalita di indirizzamento

- Immediate addressing.
- Register addressing.
- Base addressing.
- PC-relative addressing.
- Pseudodirect addressing.

## Esercizi ufficiali presenti

- Traduzione MIPS di:

```c
if (i == j)
    f = g + h;
else
    f = g - h;
```

con calcolo dell'offset branch e del jump word address.

## Regole operative da salvare nella KB

- Branch offset: `offset = (target - (CA + 4)) / 4`.
- Jump address: `address = target / 4`.
- Branch offset e' in word, non in byte.
- J-type salva il word address, non l'indirizzo byte completo.
- `bne` e' condizionato e I-type.
- `j` e' incondizionato e J-type.

## Possibili domande chiuse

- Quanti bit ha il campo address J-type?
- Qual e' opcode di `j`?
- Perche si aggiungono due zeri all'indirizzo jump?
- Quale formula calcola il target di branch?
- Quale addressing mode usa `bne`?
- Quale addressing mode usa `j`?

## Possibili domande aperte

- Spiegare formato J-type.
- Spiegare branch PC-relative.
- Tradurre un if/else in MIPS.
- Calcolare branch offset.
- Calcolare jump word address.

## Ambiguita / punti da verificare

- Slide 3: compare `addi $t10, $t8, 4`. In MIPS standard i temporanei arrivano a `$t9`; dal contesto dei registri numerici `$10` e `$8`, la forma coerente e' `addi $10, $8, 4` oppure con nomi simbolici `addi $t2, $t0, 4`. La KB non introduce `$t10` come registro valido.

## Verifiche

```text
branch offset verso ELSE = (80012 - (80000 + 4)) / 4 = 2
jump address verso EXIT = 80016 / 4 = 20004
shift left: 9 << 4 = 144
```

## Collegamenti con altri file

- [[../../../03_notes/isa/05_j_type_jump]]
- [[../../../03_notes/isa/06_branch_pc_relative]]
- [[../../../03_notes/isa/07_addressing_modes]]
- [[../../../03_notes/isa/08_shift_instructions]]
- [[../../../04_exercises/isa/03_jump_branch_if_else]]
- [[../../../05_method_cards/isa/branch_offset]]
- [[../../../05_method_cards/isa/jump_address]]
- [[../../../05_method_cards/isa/addressing_modes]]

## Checklist

- [x] PDF salvato in `01_sources/official_lectures/`.
- [x] Creato ingestion report.
- [x] Creata nota J-type / jump.
- [x] Creata nota branch / PC-relative.
- [x] Creata nota modalita di indirizzamento.
- [x] Creata nota shift left.
- [x] Creata scheda esercizi if/else MIPS.
- [x] Creata method card branch offset.
- [x] Creata method card jump address.
- [x] Creata method card addressing modes.
- [x] Aggiornate domande chiuse.
- [x] Aggiornate domande aperte.
- [x] Aggiornato RAG_RETRIEVAL_INDEX.
- [x] Aggiornato RAG_PATTERN_MAP.
- [x] Segnalato possibile refuso `$t10`.
- [x] Verificati branch offset, jump address e shift left.

