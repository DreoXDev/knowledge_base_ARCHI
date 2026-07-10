# Esercitazione 2 ISA - Load/store, native e cicli

Fonte: `Esercitazione2-ISA.pdf`, esercizi 13-16. Affidabilita: alta.

## Esercizio 13 - Accesso in memoria

### Traccia

Sommare il valore nel registro `$17` con il valore memorizzato 14 word piu avanti rispetto all'indirizzo contenuto in `$16`. Memorizzare il risultato 3 word piu avanti rispetto alla locazione attuale del secondo operando.

### Calcolo offset

```text
14 word = 14 * 4 = 56 byte
3 word = 3 * 4 = 12 byte
offset salvataggio = 56 + 12 = 68 byte
```

### Soluzione

```mips
lw  $8, 56($16)
add $9, $17, $8
sw  $9, 68($16)
```

Nota: gli offset di `lw` e `sw` sono in byte, non in word.

## Esercizio 14 - Istruzioni native, no `li`/`move`

### Traccia

Indicare una istruzione nativa MIPS per azzerare il registro `$2` e una per copiare `$2` in `$1`, senza usare pseudoistruzioni.

### Soluzioni per azzerare `$2`

```mips
add $2, $zero, $zero
```

oppure:

```mips
and $2, $2, $zero
```

### Soluzione per copiare `$2` in `$1`

```mips
add $1, $2, $zero
```

Nota: `li` e `move` sono pseudoistruzioni, non istruzioni native.

## Esercizio 15 - Moltiplicazione per 3 e per 4 con `add`

Se `a` e' in `$8`.

Per `3*a` in `$9`:

```mips
add $9, $8, $8
add $9, $9, $8
```

Per `4*a` in `$9`:

```mips
add $9, $8, $8
add $9, $9, $9
```

## Esercizio 16 - Aggiungere 10 a quattro word consecutive

### Traccia

Quattro valori word consecutivi sono in memoria a partire dall'indirizzo contenuto in `$10`. Aggiungere 10 a ciascuno e salvarlo nello stesso indirizzo.

### Soluzione A - offset diversi

```mips
lw   $8, 0($10)
addi $8, $8, 10
sw   $8, 0($10)

lw   $8, 4($10)
addi $8, $8, 10
sw   $8, 4($10)

lw   $8, 8($10)
addi $8, $8, 10
sw   $8, 8($10)

lw   $8, 12($10)
addi $8, $8, 10
sw   $8, 12($10)
```

### Soluzione B - incremento del registro base

```mips
lw   $8, 0($10)
addi $8, $8, 10
sw   $8, 0($10)
addi $10, $10, 4

lw   $8, 0($10)
addi $8, $8, 10
sw   $8, 0($10)
addi $10, $10, 4

lw   $8, 0($10)
addi $8, $8, 10
sw   $8, 0($10)
addi $10, $10, 4

lw   $8, 0($10)
addi $8, $8, 10
sw   $8, 0($10)
```

La soluzione con incremento del registro base si presta alla scrittura di un ciclo. La soluzione con offset fissati diversi non si presta direttamente a un ciclo.

### Versione con ciclo

```mips
addi $9, $zero, 4
add  $11, $zero, $zero

ciclo:
lw   $8, 0($10)
addi $8, $8, 10
sw   $8, 0($10)
addi $10, $10, 4
addi $11, $11, 1
bne  $11, $9, ciclo
```

> Nota di controllo
> La slide 38 ha alcune righe attaccate nell'estrazione testuale; qui sono state separate correttamente, per esempio `sw $8, 8($10)` e `lw $8, 12($10)`.

