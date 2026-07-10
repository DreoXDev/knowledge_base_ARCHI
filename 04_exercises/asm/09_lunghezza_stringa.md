# Esercizio ASM - Lunghezza di una stringa

Fonte: `Lezione5-Procedure-2025.pdf`, slide 16-18. Affidabilita: alta.

## Traccia

Calcolare la lunghezza di una stringa memorizzata a partire dall'indirizzo `stringa`.

La stringa termina con `\0`.

Memorizzare la dimensione in memoria dopo la stringa, in una word.

Stampare stringa e dimensione tramite syscall.

## Dati

```mips
.data
stringa:  .asciiz "Hello World!"
dim:      .word 0
charfine: .asciiz ""
```

Nota:

```text
"Hello World!" ha 12 caratteri visibili.
Con il terminatore nullo occupa 13 byte.
```

## Soluzione senza procedure

```mips
.text
.globl main

main:
    la  $t0, stringa
    add $t2, $zero, $zero

    la $s5, charfine
    lb $s1, 0($s5)

ciclo:
    lb   $s7, 0($t0)
    beq  $s7, $s1, fine
    addi $t2, $t2, 1
    addi $t0, $t0, 1
    j    ciclo

fine:
    la $t3, dim
    sw $t2, 0($t3)

    li $v0, 4
    la $a0, stringa
    syscall

    li $v0, 1
    la $t0, dim
    lw $a0, 0($t0)
    syscall
```

## Soluzione con procedura

```mips
.data
stringa:  .asciiz "Hello World!"
dim:      .word 0
charfine: .asciiz ""

.text
.globl main

main:
    la $a0, stringa
    jal calcola_dim_stringa

    la $t7, dim
    sw $v0, 0($t7)

    li $v0, 4
    la $a0, stringa
    syscall

    li $v0, 1
    la $t0, dim
    lw $a0, 0($t0)
    syscall

.globl calcola_dim_stringa

calcola_dim_stringa:
    add $t2, $zero, $zero
    la $t5, charfine
    lb $t1, 0($t5)

ciclo:
    lb   $t7, 0($a0)
    beq  $t7, $t1, fine
    addi $t2, $t2, 1
    addi $a0, $a0, 1
    j    ciclo

fine:
    move $v0, $t2
    jr $ra
```

## Spiegazione procedura

- il parametro `$a0` contiene l'indirizzo della stringa;
- la procedura scorre la stringa fino a `\0`;
- il risultato viene messo in `$v0`;
- `jr $ra` ritorna al main.

## Note operative

La procedura `calcola_dim_stringa` incrementa `$a0` durante il ciclo. Questo va bene nel codice dato; se il chiamante avesse bisogno del valore originale, dovrebbe salvarlo prima o la procedura dovrebbe copiarlo in un temporaneo.

## Nota pseudoistruzione

```mips
move $v0, $t2
```

puo' essere tradotta in:

```mips
add $v0, $t2, $zero
```

