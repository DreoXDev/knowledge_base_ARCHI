---
type: closed-question
topic: assembly
subtopic: registri-stack-e-procedure
priority: high
frequency: alta
correct_answer: $t caller-saved; $s callee-saved; jal scrive $ra
tools: [QtSPIM, Appendice A]
memory_dependency: C
sources:
  - 06_exam_training/closed_questions/asm_filtri.md
---

# Convenzione registri, stack e procedure

## Testo originale

> Una procedura non foglia deve salvare $ra perché:

## Opzioni originali

- [ ] $ra contiene sempre zero
- [x] **una nuova jal sovrascrive $ra**
- [ ] jr $ra cancella $ra
- [ ] $ra è un registro $t

## Risposta corretta

> Una nuova jal sovrascrive $ra.

## Spiegazione minima

jal salva l'indirizzo di ritorno in $ra; una procedura che chiama un'altra procedura deve quindi preservarlo. I registri $t sono caller-saved, i $s callee-saved. Lo stack cresce verso indirizzi minori: per allocare n byte si sottrae n da $sp.

## Metodo da esame

Disegna il frame: salva ciò che deve sopravvivere alla chiamata, poi ripristina nell'ordine inverso. Ricorda args in $a0-$a3 e risultati in $v0-$v1.

## Trick utilizzabile

- **QtSPIM:** esegui jal, osserva $ra e la memoria dello stack.
- **Appendice A:** cerca calling convention, stack frame e syscall.

## Cosa ricordare a memoria

- t = caller-saved; s = callee-saved.
- jal salva in ra; jr ra ritorna.

## Errori tipici

- Invertire segno nell'allocazione dello stack.
- Non salvare $ra in una non-foglia.

## Varianti note

> $t0 è il registro 8; $sp è 29; $ra è 31. Una procedura foglia non chiama altre procedure.

## Fonte

- 06_exam_training/closed_questions/asm_filtri.md
