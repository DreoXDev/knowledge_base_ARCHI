---
type: closed-question
topic: isa_mips
subtopic: formato-i-e-accesso-memoria
priority: high
frequency: alta
correct_answer: 16 bit; base addressing; offset in byte
tools: [Calcolatrice Windows, QtSPIM, Appendice A]
memory_dependency: B
sources:
  - 06_exam_training/closed_questions/isa_filtri.md
---

# I-type, lw e sw

## Testo originale

> In MIPS, quanti bit sono riservati all'immediato in una istruzione I-type?

## Opzioni originali

- [ ] 5
- [ ] 6
- [x] **16**
- [ ] 32

## Risposta corretta

> 16 bit.

## Spiegazione minima

Il formato I ha opcode, rs, rt e immediato a 16 bit. In lw e sw, rs è la base, l'immediato è un offset in byte e rt è rispettivamente destinazione del load o sorgente dello store.

## Metodo da esame

Scrivi mentalmente: I = opcode 6 + rs 5 + rt 5 + imm 16. Per un array di word, n elementi dopo la base significa offset 4n.

## Trick utilizzabile

- **Calcolatrice Windows:** in modalità Programmatore calcola subito 4 × numero di word.
- **QtSPIM:** esegui un lw/sw con un indirizzo noto e controlla memoria e registri.
- **Appendice A:** verifica sintassi e ruoli dei registri.

## Cosa ricordare a memoria

- I-type: immediato 16 bit.
- lw legge memoria verso rt; sw scrive rt in memoria.

## Errori tipici

- Contare l'offset in word invece che in byte.
- Scambiare base rs e dato rt nello store.

## Varianti note

> Quale registro è la base in lw $10, 4($8)? Risposta: $8. Quale contiene il dato in sw $10, 4($8)? Risposta: $10. Tre word dopo offset 56 corrisponde a 68.

## Fonte

- 06_exam_training/closed_questions/isa_filtri.md
