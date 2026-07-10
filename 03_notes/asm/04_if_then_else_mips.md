# If-then-else in MIPS

Fonte: `Esercitazione3-ASM.pdf`, esercizio 5. Affidabilita: alta, con pseudoistruzioni/estese segnalate.

## Schema generale

Per tradurre:

```c
if (condizione)
    then_block;
else
    else_block;
```

si usa spesso:

```mips
branch_falso ELSE
then_block
j FINE
ELSE:
else_block
FINE:
```

## Esempio dell'esercitazione

Traccia:

```text
Leggere 3 valori word da valori.
Salvare dopo il terzo valore:
- somma dei tre valori se il primo e' positivo;
- prodotto dei tre valori se il primo e' negativo;
- AND del secondo e del terzo se il primo e' zero.
```

Soluzione:

```mips
.data
valori: .word 1, 5, 2
        .word 0

.text
main:
    la $t7, valori
    lw $t0, 0($t7)
    lw $t1, 4($t7)
    lw $t2, 8($t7)

    bgt $t0, $zero, then
    blt $t0, $zero, else

    and $s0, $t1, $t2
    j fine

then:
    add $s0, $t0, $t1
    add $s0, $s0, $t2
    j fine

else:
    mul $s0, $t0, $t1
    mul $s0, $s0, $t2
    j fine

fine:
    sw $s0, 12($t7)
```

## Lettura del flusso

- se `$t0 > 0`, si salta a `then`;
- se `$t0 < 0`, si salta a `else`;
- se nessuno dei due branch viene preso, allora `$t0 = 0`;
- in quel caso si esegue l'`and`;
- `j fine` evita di cadere dentro gli altri rami.

## Nota importante

`bgt`, `blt` e `mul` possono non essere istruzioni base nel subset MIPS studiato.

La soluzione ufficiale va conservata, ma in una traccia che richiede solo istruzioni native bisogna tradurre o evitare queste istruzioni.

## Esempio ufficiale ASM1 - Tre casi su primo valore

Fonte aggiuntiva: `Lezione4-ASM-2025.pdf`, slide 24-25.

Traccia:

```text
Leggere tre word a, b, c dalla memoria all'etichetta valori
nei registri $t0, $t1, $t2.

Calcolare:
- somma dei tre valori in $s0 se il primo e' positivo;
- prodotto dei tre numeri in $s0 se il primo e' negativo;
- AND del secondo e del terzo se il primo e' zero.

Memorizzare il risultato nella locazione subito dopo il terzo valore.
```

Soluzione ufficiale:

```mips
.data
valori: .word 0, 5, 2
        .word 0

.text
.globl main

main:
    la $t7, valori

    lw $t0, 0($t7)
    lw $t1, 4($t7)
    lw $t2, 8($t7)

    bgt $t0, $zero, than
    blt $t0, $zero, else

    and $s0, $t1, $t2
    j fine

else:
    mul $s0, $t0, $t1
    mul $s0, $s0, $t2
    j fine

than:
    add $s0, $t0, $t1
    add $s0, $s0, $t2
    j fine

fine:
    sw $s0, 12($t7)
```

Note:

- `12($t7)` indica la word subito dopo tre word, perche' `3*4 = 12`;
- la label `than` nel PDF indica il ramo `then`; in una nota pulita si puo' usare `then`;
- `la`, `bgt`, `blt` e `mul` sono possibili pseudoistruzioni o istruzioni estese rispetto al subset base.
