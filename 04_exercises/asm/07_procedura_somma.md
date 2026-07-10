# Esercizio ASM - Procedura `somma`

Fonte: `Lezione5-Procedure-2025.pdf`, slide 8-10. Affidabilita: alta, con refuso corretto.

## Traccia

Definire una procedura `somma` che riceve due numeri come parametri e restituisce la loro somma.

Il programma principale chiama la procedura due volte:

1. `num1 + num2`, risultato in `result1`;
2. `num3 + num4`, risultato in `result2`.

## Dati

```mips
.data
num1:    .word 50
num2:    .word 14
result1: .word 0
num3:    .word 50
num4:    .word -66
result2: .word 0
```

## Main

```mips
.text
.globl main

main:
    la $t0, num1

    lw $a0, 0($t0)
    lw $a1, 4($t0)
    jal somma
    sw $v0, 8($t0)

    lw $a0, 12($t0)
    lw $a1, 16($t0)
    jal somma
    sw $v0, 20($t0)
```

## Procedura

```mips
somma:
    add $v0, $a0, $a1
    jr $ra
```

## Risultati attesi

```text
result1 = 50 + 14 = 64
result2 = 50 + (-66) = -16
```

## Spiegazione

- `$a0` e `$a1` contengono i parametri;
- `jal somma` salta alla procedura e salva il ritorno in `$ra`;
- la procedura mette il risultato in `$v0`;
- `jr $ra` torna al chiamante;
- il chiamante salva `$v0` in memoria.

## Refuso corretto dal PDF

Nel PDF compare:

```mips
sw $v0, 8(4t0)
```

La forma corretta e':

```mips
sw $v0, 8($t0)
```

