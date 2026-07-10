# Ingestion report - Lezione2 ISA2

## Fonte

- File: `Lezione2-ISA2-2025.pdf`
- Copia KB: `01_sources/official_lectures/Lezione2-ISA2-2025.pdf`
- Tipo fonte: PDF ufficiale delle lezioni
- Affidabilita: alta, con refusi puntuali segnalati
- Argomenti principali: I-type, addi, memoria byte addressable, lw, sw, base + offset, registro base, catena di programmazione

## Concetti estratti

- Formato I-type: `op rs rt immediate`.
- Differenza tra R-type e I-type.
- `addi` con immediato signed su 16 bit.
- Range immediato: `[-32768, 32767]`.
- Memoria indirizzabile a byte.
- Word = 32 bit = 4 byte, half word = 16 bit.
- Word e istruzioni partono a indirizzi multipli di 4.
- `lw` e `sw` usano indirizzo effettivo `base + offset`.
- Offset di `lw`/`sw` in byte.
- Registro base non modificato automaticamente da `lw`/`sw`.
- Il processore non conosce nomi simbolici: lavora su indirizzi.

## Esercizi ufficiali presenti

- Aggiungere 10 a quattro variabili word consecutive in memoria.
- Sommare un valore in registro con un valore in memoria e salvare 3 word piu avanti.
- Codificare `lw $9, 8($10)`.
- Decodificare `0x2149FFFF`.

## Regole operative da salvare nella KB

- I-type: `op rs rt immediate`.
- `addi rt, rs, imm` ma nei bit `rs` precede `rt`.
- `lw rt, offset(rs)`: `rt` e' destinazione.
- `sw rt, offset(rs)`: `rt` e' sorgente.
- Gli offset sono in byte.
- 3 word = 12 byte.
- Non sovrascrivere il registro base se serve ancora.

## Possibili domande chiuse

- Quanti bit ha l'immediato I-type?
- Qual e' il range di un immediato signed a 16 bit?
- In `lw $10, 4($8)`, quale registro e' base?
- In `sw $10, 4($8)`, quale registro contiene il dato?
- Gli offset `lw`/`sw` sono in byte o word?

## Possibili domande aperte

- Spiegare `lw` e `sw`.
- Spiegare perche MIPS usa base + offset.
- Scrivere una sequenza per aggiornare variabili word consecutive.

## Ambiguita / refusi da verificare

- Slide 11: dopo `lw $s1, 4($s0)` compare `sw $s1, 0($s0)`, che salverebbe nella prima locazione. La soluzione corretta della slide 12 usa `sw $t0, 4($s0)`.
- Slide 13: compare `addi $s0, Ss0, 4`; la forma corretta e' `addi $s0, $s0, 4`.

## Verifiche numeriche

```text
lw $9, 8($10) -> 0x8D490008
0x2149FFFF -> addi $9, $10, -1
56 + 3*4 = 68
```

## Collegamenti con altri file

- [[../../../03_notes/isa/02_istruzioni_i_type]]
- [[../../../03_notes/isa/03_memoria_indirizzamento]]
- [[../../../03_notes/isa/04_load_store]]
- [[../../../04_exercises/isa/02_i_type_load_store]]
- [[../../../05_method_cards/isa/encode_decode_i_type]]

## Checklist

- [x] PDF salvato in `01_sources/official_lectures/`.
- [x] Creato ingestion report.
- [x] Creata nota su I-type.
- [x] Creata nota su indirizzamento memoria.
- [x] Creata nota su `lw`/`sw`.
- [x] Creata scheda esercizi load/store.
- [x] Creata method card per codifica/decodifica I-type.
- [x] Aggiornate domande chiuse.
- [x] Aggiornate domande aperte.
- [x] Aggiornato RAG retrieval index.
- [x] Aggiornato RAG pattern map.
- [x] Segnalati refusi slide 11 e 13.
- [x] Verificati `lw`, `addi` e offset 68.

