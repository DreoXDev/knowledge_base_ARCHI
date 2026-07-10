# Esercizio ASM - Minimo di array con procedure annidate e stack

Fonte: `Lezione6-ProcStack-2025.pdf`, slide 12-17. Affidabilita: alta.

## Traccia

Scrivere un programma assembly che identifica il minimo dei valori di un array di interi.

Il main chiama:

```text
min_array(indirizzo_array, dimensione)
```

La procedura `min_array` ritorna il valore minimo dell'array.

`min_array` chiama a sua volta:

```text
min2numeri(a, b)
```

che ritorna il minimo tra due interi.

## Procedura `min2numeri`

### Parametri

```text
$a0 = primo intero
$a1 = secondo intero
```

### Risultato

```text
$v0 = minimo tra $a0 e $a1
```

### Codice ufficiale

```mips
min2numeri:
    slt  $t0, $a0, $a1
    beq  $t0, $zero, then
    move $v0, $a0
    j fine_min2numeri

then:
    move $v0, $a1

fine_min2numeri:
    jr $ra
```

### Spiegazione

- `slt $t0, $a0, $a1` mette `$t0 = 1` se `$a0 < $a1`;
- se `$t0 = 0`, allora `$a0 >= $a1`, quindi il minimo e' `$a1`;
- altrimenti il minimo e' `$a0`.

### Nota pseudoistruzione

```mips
move $v0, $a0
```

puo' essere tradotta in:

```mips
add $v0, $a0, $zero
```

## Procedura `min_array`

### Parametri

```text
$a0 = indirizzo inizio array
$a1 = dimensione array
```

### Risultato

```text
$v0 = minimo dell'array
```

### Perche serve lo stack?

`min_array` e' una procedura non foglia perche' chiama `min2numeri`.

Quindi deve salvare almeno:

- `$ra`, perche' sara' sovrascritto da `jal min2numeri`;
- eventuali registri/argomenti da preservare;
- `$fp` se usato.

### Prologo ufficiale

```mips
min_array:
    addi $sp, $sp, -24
    sw   $fp, 0($sp)
    sw   $ra, 4($sp)
    sw   $a0, 8($sp)

    addi $fp, $sp, 20
    sw   $a1, 0($fp)
```

Interpretazione del frame:

- frame da 24 byte = 6 word;
- `$fp` viene impostato a `$sp + 20`;
- `$a1` viene salvato a `0($fp)`;
- `$fp`, `$ra`, `$a0` sono salvati con offset rispetto a `$sp`.

### Corpo della procedura

```mips
    move $t0, $a0
    move $t1, $a1

    lw $a0, 0($t0)
    lw $a1, 4($t0)

    addi $t1, $t1, -2
    addi $t0, $t0, 8

ciclo:
    jal min2numeri

    addi $t1, $t1, -1
    bltz $t1, fine_array

    lw   $a0, 0($t0)
    addi $t0, $t0, 4
    move $a1, $v0

    j ciclo
```

### Idea dell'algoritmo

1. Prende i primi due elementi dell'array.
2. Calcola il minimo tra i primi due con `min2numeri`.
3. Scorre i restanti elementi.
4. Ogni volta confronta:
   - elemento corrente;
   - minimo corrente.
5. Alla fine `$v0` contiene il minimo.

### Epilogo ufficiale

```mips
fine_array:
    lw $ra, 4($sp)
    lw $a0, 8($sp)
    lw $a1, 0($fp)
    lw $fp, 0($sp)

    addi $sp, $sp, 24
    jr $ra
```

### Nota su casi limite

La slide assume che l'array abbia piu' di un elemento.

```text
Se l'array e' vuoto o ha un solo elemento, servirebbero casi separati.
```

## Main

### Dati

```mips
.data
array:     .word -1, 10, 3, 57, -100, 7, 9, -10, 9, 0
dim_array: .word 10
```

Il minimo atteso e':

```text
-100
```

### Main ufficiale

```mips
.globl main
.text

main:
    addi $sp, $sp, -40
    sw $fp, 0($sp)
    sw $ra, 4($sp)
    sw $a0, 8($sp)
    sw $a1, 12($sp)
    sw $a2, 16($sp)
    sw $a3, 20($sp)

    addi $fp, $sp, 36

    la $a0, array
    la $t0, dim_array
    lw $a1, 0($t0)

    jal min_array

    move $a0, $v0
    li $v0, 1
    syscall

    lw $ra, 4($sp)
    lw $a0, 8($sp)
    lw $a1, 12($sp)
    lw $a2, 16($sp)
    lw $a3, 20($sp)
    lw $fp, 0($sp)

    addi $sp, $sp, 40
    jr $ra
```

### Nota

Il main viene trattato come una procedura: salva registri e ripristina prima del ritorno.

