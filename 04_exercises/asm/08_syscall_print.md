# Esercizio ASM - Syscall per stampare stringa e intero

Fonte: `Lezione5-Procedure-2025.pdf`, slide 15. Affidabilita: alta, con refuso corretto.

## Obiettivo

Stampare:

```text
La risposta e' 5
```

## Dati

```mips
.data
str:    .asciiz "La risposta e' "
numero: .word 5
```

## Codice

```mips
.text
.globl main

main:
    li $v0, 4
    la $a0, str
    syscall

    li $v0, 1
    la $t0, numero
    lw $a0, 0($t0)
    syscall
```

## Spiegazione

### Stampa stringa

```mips
li $v0, 4
la $a0, str
syscall
```

- codice 4 = `print_string`;
- `$a0` contiene l'indirizzo della stringa;
- parametro passato per indirizzo.

### Stampa intero

```mips
li $v0, 1
lw $a0, 0($t0)
syscall
```

- codice 1 = `print_int`;
- `$a0` contiene il valore intero;
- parametro passato per valore.

## Refuso corretto dal PDF

Nel PDF compare una forma tipo:

```mips
lw $a0, 0(4t0)
```

Usare:

```mips
lw $a0, 0($t0)
```

