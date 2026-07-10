# Esercizio ASM - If-then-else su tre valori

Fonte: `Esercitazione3-ASM.pdf`, esercizio 5. Affidabilita: alta.

## Traccia

Leggere tre word dalla label `valori` e salvare nella word subito dopo:

- somma dei tre valori se il primo e' positivo;
- prodotto dei tre valori se il primo e' negativo;
- AND del secondo e del terzo se il primo e' zero.

## Soluzione ufficiale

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

## Spiegazione

- se `$t0 > 0`, salto a `then`;
- se `$t0 < 0`, salto a `else`;
- se nessuna delle due e' vera, allora `$t0 = 0`;
- in quel caso eseguo `and`;
- alla fine salvo a offset 12 perche' e' la word subito dopo i tre valori.

## Nota

`bgt`, `blt` e `mul` possono non appartenere al subset base puro MIPS.

Se l'esame richiede solo istruzioni native, bisogna tradurle o evitarle.

## Variante Lezione4 ASM1

La lezione ripropone lo stesso esercizio con:

```mips
.data
valori: .word 0, 5, 2
        .word 0
```

e usa la label `than` per il ramo then.

Nota: per chiarezza nella KB si puo' usare `then`, ma nel PDF compare `than`.
