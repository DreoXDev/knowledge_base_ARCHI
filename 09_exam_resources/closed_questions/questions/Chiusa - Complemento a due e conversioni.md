---
type: closed-question
topic: rappresentazione
subtopic: complemento-a-due-e-basi
priority: high
frequency: alta
correct_answer: intervallo n bit = -2^(n-1) ... 2^(n-1)-1
tools: [Calcolatrice Windows, Python]
memory_dependency: A
sources:
  - 06_exam_training/closed_questions/alu_filtri.md
  - 06_exam_training/mega_question_bank/mega_questions_pdf_extracted.md
---

# Complemento a due e conversioni

## Testo originale

> Quale è il range rappresentabile da un numero con segno in complemento a due su n bit?

## Opzioni originali

- [ ] da -2^n a 2^n
- [x] **da -2^(n-1) a 2^(n-1)-1**
- [ ] da 0 a 2^n-1
- [ ] da -2^(n-1)+1 a 2^(n-1)

## Risposta corretta

> Da -2^(n-1) a 2^(n-1)-1.

## Spiegazione minima

Il bit più significativo ha peso negativo. Il negativo di un valore si ottiene invertendo i bit e aggiungendo uno. L'overflow di una somma avviene sommando due numeri dello stesso segno e ottenendo un risultato di segno opposto.

## Metodo da esame

Per leggere un valore, se MSB è 0 usa il binario normale; se è 1 sottrai 2^n dal valore unsigned. Per conversioni HEX/BIN usa gruppi da 4 bit.

## Trick utilizzabile

- **Calcolatrice Windows:** seleziona word size, BIN/DEC/HEX e operazioni bitwise.
- **Python:** usa value - (1 << bits) quando il bit alto vale 1.

## Cosa ricordare a memoria

- Range e regola del bit di segno.
- Overflow: stesso segno in ingresso, segno diverso in uscita.

## Errori tipici

- Dare intervallo simmetrico.
- Confondere carry out con overflow signed.

## Varianti note

> a-b si esegue come a + (NOT b + 1). In esadecimale ogni cifra vale quattro bit.

## Fonte

- 06_exam_training/closed_questions/alu_filtri.md
- 06_exam_training/mega_question_bank/mega_questions_pdf_extracted.md
