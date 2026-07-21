---
type: closed-question
topic: io
subtopic: memory-mapped-io
priority: medium
frequency: media
correct_answer: periferiche accessibili con normali load/store
tools: [Appendice A]
memory_dependency: C
sources:
  - 06_exam_training/closed_questions/io_filtri.md
---

# Memory-mapped I/O

## Testo originale

> Quale vantaggio offre il memory-mapped I/O?

## Opzioni originali

- [ ] richiede un set separato di istruzioni I/O
- [x] **permette di usare le normali load/store per i registri delle periferiche**
- [ ] elimina gli interrupt
- [ ] rende la periferica una cache

## Risposta corretta

> Permette di usare le normali load/store per i registri delle periferiche.

## Spiegazione minima

I registri di dati, stato e controllo della periferica occupano indirizzi nello spazio di memoria. Il processore usa la normale ISA e il decoder seleziona il dispositivo invece della RAM.

## Metodo da esame

Se nella domanda si parla di indirizzi assegnati a registri dispositivo e di lw/sw, è memory-mapped I/O.

## Trick utilizzabile

- **Appendice A:** cerca mappe degli indirizzi e registri delle periferiche.

## Cosa ricordare a memoria

- Stesse istruzioni della memoria, indirizzi speciali.

## Errori tipici

- Confondere memory-mapped I/O con DMA.
- Trattare un registro di stato come normale RAM senza effetti laterali.

## Varianti note

> Un registro può essere data, status o control; una lettura/scrittura può avere effetti sul dispositivo.

## Fonte

- 06_exam_training/closed_questions/io_filtri.md
