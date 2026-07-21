---
type: closed-question
topic: isa_mips
subtopic: formati-e-codifica
priority: high
frequency: alta
correct_answer: R usa funct; J usa target 26 bit
tools: [QtSPIM, Calcolatrice Windows, Appendice A]
memory_dependency: B
sources:
  - 06_exam_training/closed_questions/isa_filtri.md
---

# Formati R, I e J; opcode e funct

## Testo originale

> Se l'opcode è 0 in una istruzione MIPS R-type, per identificare l'operazione specifica bisogna guardare:

## Opzioni originali

- [ ] rs
- [ ] rt
- [ ] rd
- [x] **funct**

## Risposta corretta

> funct.

## Spiegazione minima

Nel formato R l'opcode 000000 indica la classe e il campo funct distingue add, sub, and e altre operazioni. Il formato J dedica 26 bit al target; i due zeri finali derivano dall'allineamento delle istruzioni a 4 byte.

## Metodo da esame

Conta i campi: R = 6,5,5,5,5,6; I = 6,5,5,16; J = 6,26. Se opcode è zero, cerca funct.

## Trick utilizzabile

- **QtSPIM:** inserisci una word nel Text Segment e osserva la disassembly.
- **Calcolatrice Windows:** usa binario/esadecimale per separare campi da 6, 5 e 16 bit.

## Cosa ricordare a memoria

- R: opcode 0 e funct.
- J: target 26 bit e due zeri in fondo.

## Errori tipici

- Confondere i 26 bit codificati con 26 bit dell'indirizzo finale.
- Cercare funct nelle istruzioni I.

## Varianti note

> Opcode 001000 → addi. Opcode di j → 000010. Opcode di beq → 000100. Il target J è lungo 26 bit.

## Fonte

- 06_exam_training/closed_questions/isa_filtri.md
