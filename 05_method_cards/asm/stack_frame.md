# Method card - Stack frame MIPS

Fonte: `Lezione6-ProcStack-2025.pdf`, slide 6-11.

## Quando serve

Serve quando una procedura deve salvare:

- `$ra`;
- `$fp`;
- registri `$s`;
- argomenti;
- variabili locali;
- parametri extra oltre i primi 4.

## Prologo tipico

```mips
addi $sp, $sp, -N
sw   $fp, 0($sp)
sw   $ra, 4($sp)
...
addi $fp, $sp, N-4
```

## Epilogo tipico

```mips
lw   $ra, 4($sp)
lw   $fp, 0($sp)
addi $sp, $sp, N
jr   $ra
```

## Regole

- lo stack cresce verso indirizzi piu' bassi;
- allocare = decrementare `$sp`;
- liberare = incrementare `$sp`;
- frame spesso multiplo di 8 byte;
- `$sp` deve tornare al valore iniziale prima di `jr $ra`.

