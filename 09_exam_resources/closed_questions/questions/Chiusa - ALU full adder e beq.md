---
type: closed-question
topic: reti_logiche
subtopic: alu-full-adder-e-zero
priority: high
frequency: alta
correct_answer: CarryOut vale 1 se almeno due ingressi sono 1
tools: [Calcolatrice Windows]
memory_dependency: B
sources:
  - 06_exam_training/closed_questions/alu_filtri.md
---

# ALU, full adder e confronto beq

## Testo originale

> Il CarryOut di un full-adder vale 1 quando:

## Opzioni originali

- [ ] esattamente un ingresso vale 1
- [x] **almeno due tra a, b, CarryIn valgono 1**
- [ ] tutti gli ingressi valgono 0
- [ ] il selettore vale 0

## Risposta corretta

> Almeno due tra a, b e CarryIn valgono 1.

## Spiegazione minima

Il full adder somma a, b e CarryIn. Per sottrarre la ALU inverte b e pone CarryIn a 1. beq esegue A-B e usa Zero, che vale 1 quando tutti i bit del risultato sono zero.

## Metodo da esame

Per CarryOut conta gli uno; due o tre uno danno riporto. Per beq pensa “sottraggo per verificare uguaglianza”.

## Trick utilizzabile

- **Calcolatrice Windows:** AND, OR, XOR e conversioni binarie per verificare casi.

## Cosa ricordare a memoria

- CarryOut = ab + aCarryIn + bCarryIn.
- beq = sottrazione + Zero.

## Errori tipici

- Usare CarryOut come test di uguaglianza.
- Invertire a invece di b nella sottrazione.

## Varianti note

> slt può calcolare a-b; in una ripple-carry il CarryOut di un bit alimenta il CarryIn del successivo.

## Fonte

- 06_exam_training/closed_questions/alu_filtri.md
