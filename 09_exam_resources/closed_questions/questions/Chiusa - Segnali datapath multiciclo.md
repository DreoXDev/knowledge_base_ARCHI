---
type: closed-question
topic: datapath
subtopic: segnali-multiciclo
priority: high
frequency: alta
correct_answer: IorD 0 usa PC; ALUSrcA 1 usa A; PCWriteCond richiede Zero
tools: [Appendice A]
memory_dependency: C
sources:
  - 06_exam_training/closed_questions/datapath_filtri.md
---

# Segnali del datapath multiciclo

## Testo originale

> Nel multi-ciclo, IorD=0 significa:

## Opzioni originali

- [x] **la memoria usa il PC come indirizzo**
- [ ] la memoria usa ALUOut come indirizzo
- [ ] il PC viene scritto condizionatamente
- [ ] si scrive il register file

## Risposta corretta

> La memoria usa il PC come indirizzo.

## Spiegazione minima

IorD sceglie l'indirizzo della memoria: PC nel fetch, ALUOut per dati. ALUSrcA sceglie PC oppure A; ALUSrcB può scegliere B, 4, immediato esteso o immediato esteso shiftato. PCWriteCond aggiorna il PC solo se anche Zero è attivo.

## Metodo da esame

Associare ogni segnale al mux: memoria → IorD; primo ingresso ALU → ALUSrcA; secondo ingresso ALU → ALUSrcB; PC → PCSource e write.

## Trick utilizzabile

- **Appendice A:** nessun calcolo; usa le figure e la legenda del datapath.

## Cosa ricordare a memoria

- Fetch: IorD 0, ALUSrcA PC, ALUSrcB 4.
- Branch: A-B e PCWriteCond con Zero.

## Errori tipici

- Confondere ALUOut con MDR.
- Scambiare IorD 0 e 1.

## Varianti note

> ALUSrcA=0 seleziona PC; ALUSrcA=1 seleziona A. PCSource=10 seleziona il jump target.

## Fonte

- 06_exam_training/closed_questions/datapath_filtri.md
