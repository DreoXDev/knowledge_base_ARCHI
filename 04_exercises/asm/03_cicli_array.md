# Esercizi ASM - Cicli su array

Fonte: `Esercitazione3-ASM.pdf`, esercizi 3, 4 e 6. Affidabilita: alta, con pseudoistruzioni e refusi segnalati.

## Esercizio 3 - Raddoppiare 37 word

Traccia:

```text
Raddoppiare i primi 37 valori word memorizzati a partire dall'indirizzo contenuto in $t0.
```

### Soluzione 1

```mips
addi $t1, $zero, 37

perdue:
    lw   $t2, 0($t0)
    add  $t2, $t2, $t2
    sw   $t2, 0($t0)
    addi $t1, $t1, -1
    beq  $t1, $zero, fine
    addi $t0, $t0, 4
    j    perdue

fine:
    ...
```

Nota: l'offset di `lw` e `sw` e' una costante immediata. Per passare all'elemento successivo si aggiorna `$t0`.

### Soluzione 2 della slide, con correzione

```mips
li $t3, 37

ciclo:
    lw   $t2, 0($t0)
    add  $t2, $t2, $t2
    sw   $t2, 0($t0)
    addi $t0, $t0, 4
    addi $t3, $t3, -1
    bgtz $t3, ciclo

fine:
```

Nel PDF compare `addi $t3, -1`; la forma coerente e' `addi $t3, $t3, -1`.

## Esercizio 4 - Somma di 10 numeri

```mips
.data
numeri:    .word 10, 9, 8, 7, 6, 5, 4, 3, 2, 1
risultato: .word 0
dim:       .word 10

.text
    lw  $t6, dim
    add $s0, $zero, $zero
    add $t5, $zero, $zero
    la  $t7, numeri

ciclo:
    lw   $t0, 0($t7)
    add  $s0, $s0, $t0
    addi $t7, $t7, 4
    addi $t5, $t5, 1
    blt  $t5, $t6, ciclo

    sw $s0, risultato
```

Nota: `blt` e' spesso una pseudoistruzione. La soluzione ufficiale e' corretta per l'assembler didattico, ma in un subset nativo va tradotta.

## Esercizio 6 - Scelta branch per scrivere 8..0

Frammento:

```mips
li $t2, 8

ciclo:
    ...
    sw   $t2, 0($t0)
    addi $t0, $t0, 4
    addi $t2, $t2, -1
    j    ciclo

fine_ciclo:
    jr $ra
```

Risposta:

```mips
bltz $t2, fine_ciclo
```

Spiegazione:

- con `$t2 = 8` non esco;
- scrivo 8;
- decremento;
- continuo fino a 0;
- con `$t2 = 0` non esco, quindi scrivo anche 0;
- decremento a -1;
- al ciclo successivo `bltz` esce.

