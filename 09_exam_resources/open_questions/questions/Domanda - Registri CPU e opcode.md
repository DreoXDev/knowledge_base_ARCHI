# Domanda — Registri CPU e opcode

## Testo della domanda

> **Si descriva il ruolo di PC e IR e il significato del campo opcode di un'istruzione.**
>
> **In ISA MIPS32 esistono registri che contengono un valore non modificabile?**

## Risposta concisa

Il Program Counter contiene l'indirizzo della prossima istruzione; durante il fetch l'Instruction Register conserva l'istruzione corrente per decodifica ed esecuzione. L'opcode identifica la classe dell'operazione e guida la Control Unit; altri campi specificano registri, immediati o funzione.

In MIPS32 il registro 0, chiamato $zero, legge sempre il valore 0. Scrivere su di esso non ne modifica il contenuto; rende semplici confronti, copie e costanti nulle.

## Fonti

- raw_assets/Mega/1 - Esami/[21-22] Foto Esami/ARCHI-Q-2122_7.jpg
- raw_assets/Mega/1 - Esami/[21-22] Foto Esami/ARCHI-Q-2122_8.jpg
- 06_exam_training/open_questions/istruzioni_mips_open_questions.md

## Appendice

**Stato:** verificata da fotografie.
