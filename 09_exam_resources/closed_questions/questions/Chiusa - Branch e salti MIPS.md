---
type: closed-question
topic: isa_mips
subtopic: branch-e-jump
priority: high
frequency: alta
correct_answer: target branch = PC + 4 + offset*4
tools: [QtSPIM, Calcolatrice Windows, Appendice A]
memory_dependency: B
sources:
  - 06_exam_training/closed_questions/isa_filtri.md
  - 06_exam_training/closed_questions/datapath_filtri.md
---

# Branch e salti MIPS

## Testo originale

> Quale formula descrive il target di un branch MIPS?

## Opzioni originali

- [ ] target = CA + offset
- [ ] target = CA + offset * 4
- [x] **target = CA + 4 + offset * 4**
- [ ] target = PC * 4 + offset

## Risposta corretta

> target = PC + 4 + offset × 4.

## Spiegazione minima

Il branch è PC-relative: l'offset firmato conta word rispetto all'istruzione successiva. beq confronta rs e rt sottraendoli e prende il salto quando Zero è attivo. j usa indirizzamento pseudodiretto, jr prende la destinazione da un registro.

## Metodo da esame

Per un branch: prima PC+4, poi estendi il displacement, fai shift sinistro di 2 e somma. Per beq: A-B, quindi Branch AND Zero.

## Trick utilizzabile

- **QtSPIM:** esegui il programma passo-passo e osserva PC e Text Segment.
- **Calcolatrice Windows:** shift e somme esadecimali.

## Cosa ricordare a memoria

- Branch = PC+4+offset×4.
- beq: sottrazione e Zero.

## Errori tipici

- Dimenticare il +4.
- Usare offset in byte già moltiplicato due volte.

## Varianti note

> bne $s0, $s1, Exit usa un'etichetta trasformata dall'assembler in spiazzamento. j Exit usa indirizzamento pseudodiretto.

## Fonte

- 06_exam_training/closed_questions/isa_filtri.md
- 06_exam_training/closed_questions/datapath_filtri.md
