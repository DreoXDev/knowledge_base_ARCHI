# Cicli su array in MIPS

Fonte: `Esercitazione3-ASM.pdf`, esercizi 3, 4 e 6. Affidabilita: alta, con pseudoistruzioni segnalate.

## Idea generale

Per scorrere un array di word:

1. usare un registro come puntatore all'elemento corrente;
2. leggere con `lw`;
3. elaborare il valore;
4. scrivere con `sw` se serve;
5. incrementare il puntatore di 4 byte;
6. aggiornare un contatore;
7. usare un branch per ripetere.

## Perche +4?

Una word occupa 4 byte.

Per passare alla word successiva:

```mips
addi $t0, $t0, 4
```

## Esempio: raddoppiare 37 word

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

## Nota su offset e registri

L'offset in `lw` e `sw` e' una costante immediata.

Non si puo' scrivere:

```mips
lw $t2, $t3($t0)
```

se `$t3` e' un registro contenente un offset variabile.

Per scorrere un array si modifica il registro base/puntatore oppure si usano offset costanti diversi.

## Variante con `bgtz`

La slide mostra anche una variante con:

```mips
li $t3, 37

ciclo:
    lw   $t2, 0($t0)
    add  $t2, $t2, $t2
    sw   $t2, 0($t0)
    addi $t0, $t0, 4
    addi $t3, $t3, -1
    bgtz $t3, ciclo
```

Nel PDF compare `addi $t3, -1`, ma la forma MIPS coerente e' `addi $t3, $t3, -1`.

`li` e `bgtz` possono essere pseudoistruzioni o istruzioni non appartenenti al subset base richiesto, a seconda del simulatore e della traccia.

