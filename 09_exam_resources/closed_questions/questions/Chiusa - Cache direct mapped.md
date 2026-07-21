---
type: closed-question
topic: cache
subtopic: direct-mapped-tag-indice
priority: high
frequency: alta
correct_answer: blocco = indirizzo/dimensione blocco; indice = blocco mod linee
tools: [Calcolatrice Windows, Python]
memory_dependency: B
sources:
  - 06_exam_training/closed_questions/cache_filtri.md
  - 06_exam_training/mega_question_bank/mega_questions_pdf_extracted.md
---

# Cache direct mapped: blocco, indice e tag

## Testo originale

> In una cache direct mapped, come si determina la linea cache corrispondente a un indirizzo?

## Opzioni originali

- [ ] indice = indirizzo + numero linee
- [x] **blocco = indirizzo / dimensione blocco; indice = blocco mod numero linee**
- [ ] tag = indirizzo mod dimensione blocco
- [ ] tutte le linee possono contenere ogni blocco

## Risposta corretta

> blocco = indirizzo / dimensione blocco; indice = blocco mod numero linee.

## Spiegazione minima

La cache direct mapped assegna ogni blocco di memoria a una sola linea. L'offset seleziona il byte nel blocco, l'indice seleziona la linea e il tag verifica che quella linea contenga proprio il blocco cercato.

## Metodo da esame

Prima dividi l'indirizzo per block size, poi fai modulo per il numero di linee. Se block size e linee sono potenze di due, usa shift e maschera.

## Trick utilizzabile

- **Calcolatrice Windows:** divisione intera, modulo, conversioni HEX/BIN.
- **Python:** calcola blocchi e indici per tutta una sequenza di accessi.

## Cosa ricordare a memoria

- Direct mapped = una sola linea possibile.
- Blocco prima, indice dopo.

## Errori tipici

- Fare il modulo direttamente sull'indirizzo quando block size non è 1.
- Scambiare tag e indice.

## Varianti note

> Fully associative non usa indice; set associative usa indice dell'insieme e scelta interna tra le vie.

## Fonte

- 06_exam_training/closed_questions/cache_filtri.md
- 06_exam_training/mega_question_bank/mega_questions_pdf_extracted.md
