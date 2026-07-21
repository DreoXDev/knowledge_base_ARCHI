---
type: closed-question
topic: datapath
subtopic: sequenza-stati
priority: high
frequency: alta
correct_answer: lw 5 passi; R-type 4; beq 3
tools: [Appendice A]
memory_dependency: C
sources:
  - 06_exam_training/closed_questions/datapath_filtri.md
---

# Passi del datapath multiciclo

## Testo originale

> Nel multi-ciclo, una istruzione lw richiede:

## Opzioni originali

- [ ] 3 passi
- [ ] 4 passi
- [x] **5 passi**
- [ ] 1 passo

## Risposta corretta

> 5 passi.

## Spiegazione minima

lw esegue fetch, decode/register fetch, calcolo indirizzo, lettura memoria, write-back. Una R-type richiede 4 passi e beq 3. IR conserva l'istruzione, MDR il dato letto dalla memoria e ALUOut un risultato intermedio.

## Metodo da esame

Segui i dati: per lw “fetch, leggi registri, indirizzo, memoria, registro”; per sw l'ultimo passo è scrittura memoria; per beq il terzo è confronto e possibile PC.

## Trick utilizzabile

- **Appendice A:** ricostruisci dalla figura e dalla FSM, non da una lista isolata.

## Cosa ricordare a memoria

- lw 5; R-type 4; beq 3.
- Fetch: IR ← M[PC], PC ← PC+4.

## Errori tipici

- Attribuire il write-back a sw.
- Dimenticare che il decode calcola anticipatamente il branch target.

## Varianti note

> Passo 3 R-type: ALUOut ← A op B. Passo 5 lw: Reg[rt] ← MDR.

## Fonte

- 06_exam_training/closed_questions/datapath_filtri.md
