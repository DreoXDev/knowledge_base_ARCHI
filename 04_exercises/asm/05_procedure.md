# Esercizi ASM - Procedure MIPS

Fonte: `Esercitazione3-ASM.pdf`, esercizi 7 e 8. Affidabilita: alta.

## Esercizio 7 - Procedura foglia somma array

Traccia:

```text
Scrivere un programma assembly che calcola la somma di un array di interi.
La procedura riceve dimensione e indirizzo iniziale dell'array e ritorna la somma.
```

Soluzione ufficiale:

```mips
.data
array: .word 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
dim:   .word 10
somma: .word 0

.text
main:
    lw  $a0, dim
    la  $a1, array
    jal calcola
    sw  $v0, somma

    li $v0, 10
    syscall

calcola:
    move $t5, $a0
    move $t7, $a1
    move $t1, $zero
    move $t2, $zero

ciclo:
    lw   $t6, 0($t7)
    add  $t1, $t1, $t6
    addi $t2, $t2, 1
    addi $t7, $t7, 4
    blt  $t2, $t5, ciclo

    move $v0, $t1
    jr $ra
```

Questa e' una procedura foglia: non chiama altre procedure. Per questo non e' necessario salvare `$ra` nello stack.

### Variante piu' nativa per `move`

```mips
add $t5, $a0, $zero
add $t7, $a1, $zero
add $t1, $zero, $zero
add $t2, $zero, $zero
add $v0, $t1, $zero
```

Nota: restano comunque `la`, `li` e `blt`, che possono essere pseudoistruzioni a seconda del subset.

## Esercizio 8 - Procedure annidate e stack

### Data segment

```mips
.data
msg1: .asciiz "Esecuzione Main...\n"
msg2: .asciiz "Esecuzione Procedura1...\n"
msg3: .asciiz "Esecuzione Procedura2...\n"
msg4: .asciiz "Fine Procedura2.\n"
msg5: .asciiz "Fine Procedura1.\n"
msg6: .asciiz "Fine Main.\n"
```

### Main

```mips
.text
main:
    li $v0, 4
    la $a0, msg1
    syscall

    addi $sp, $sp, -4
    sw   $ra, 0($sp)

    jal procedura1

RIENTRODAPROCEDURA1:
    li $v0, 4
    la $a0, msg6
    syscall

    lw   $ra, 0($sp)
    addi $sp, $sp, 4
    jr   $ra
```

### Procedura 1

```mips
procedura1:
    addi $sp, $sp, -4
    sw   $ra, 0($sp)

    li $v0, 4
    la $a0, msg2
    syscall

    jal procedura2

RIENTRODAPROCEDURA2:
    li $v0, 4
    la $a0, msg5
    syscall

    lw   $ra, 0($sp)
    addi $sp, $sp, 4
    jr   $ra
```

### Procedura 2

```mips
procedura2:
    li $v0, 4
    la $a0, msg3
    syscall

    li $v0, 4
    la $a0, msg4
    syscall

    jr $ra
```

## Perche salvare `$ra`

`procedura1` deve salvare `$ra` perche' chiama `procedura2`.

Se non lo facesse, la `jal procedura2` sovrascriverebbe il return address verso `main`.

`procedura2` e' foglia, quindi puo' tornare direttamente con `jr $ra`.

## Checklist QTSPIM

- osservare PC prima e dopo `jal`;
- osservare `$ra` dopo `jal`;
- osservare `$sp` dopo `addi $sp, $sp, -4`;
- osservare User Stack dopo `sw $ra, 0($sp)`;
- osservare ripristino dopo `lw $ra, 0($sp)`.

