---
type: closed-question
topic: assembly
subtopic: syscall-e-stringhe
priority: medium
frequency: alta
correct_answer: codice syscall in $v0; print_int=1; print_string=4
tools: [QtSPIM, Appendice A, Tabella ASCII]
memory_dependency: B
sources:
  - 06_exam_training/closed_questions/asm_filtri.md
---

# Syscall, stringhe e byte

## Testo originale

> Per eseguire una syscall MIPS bisogna mettere il codice della chiamata in:

## Opzioni originali

- [ ] $a0
- [x] **$v0**
- [ ] $ra
- [ ] $sp

## Risposta corretta

> $v0.

## Spiegazione minima

Il codice del servizio va in $v0 e gli argomenti nei registri previsti, spesso $a0. print_int usa codice 1 e valore in $a0; print_string usa codice 4 e indirizzo della stringa in $a0. Una .asciiz aggiunge il terminatore NUL; per leggere un carattere serve lb e il puntatore avanza di un byte.

## Metodo da esame

Schema: carica codice in $v0, argomento in $a0, syscall. Per una stringa usa un puntatore e confronta il byte con zero.

## Trick utilizzabile

- **QtSPIM:** verifica direttamente syscalls, byte e contenuto della data memory.
- **Tabella ASCII:** controlla NUL, newline e codici carattere.
- **Appendice A:** consulta lista syscall.

## Cosa ricordare a memoria

- $v0 contiene il codice; $a0 il primo argomento.
- .asciiz termina con zero.

## Errori tipici

- Usare lw invece di lb per un carattere.
- Passare il contenuto invece dell'indirizzo a print_string.

## Varianti note

> print_int = 1; print_string = 4; una stringa si scorre incrementando il puntatore di 1.

## Fonte

- 06_exam_training/closed_questions/asm_filtri.md
