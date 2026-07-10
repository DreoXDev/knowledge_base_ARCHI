# Syscall MIPS

Fonte: `Lezione5-Procedure-2025.pdf`, slide 12-15. Affidabilita: alta, con refuso corretto nell'esempio `lw`.

## Idea

In un sistema reale esiste un Sistema Operativo che fornisce servizi generali, in particolare I/O.

Nel simulatore MIPS alcune funzionalita' del sistema operativo sono simulate tramite `syscall`.

Una syscall e' concettualmente analoga a una chiamata a procedura.

## Convenzione generale

Per usare una syscall:

1. mettere in `$v0` il codice della chiamata;
2. mettere eventuali parametri nei registri `$a0-$a3`;
3. eseguire:

```mips
syscall
```

## Syscall essenziali

| Servizio | Codice | Argomenti | Risultato |
|---|---:|---|---|
| `print_int` | 1 | `$a0 = integer` | - |
| `print_string` | 4 | `$a0 = indirizzo stringa` | - |
| `read_int` | 5 | - | integer in `$v0` |
| `read_string` | 8 | `$a0 = buffer`, `$a1 = length` | - |
| `exit` | 10 | - | - |
| `exit2` | 17 | `$a0 = result` | - |

## Parametri per valore e per indirizzo

### `print_int`

```mips
li $v0, 1
lw $a0, 0($t0)
syscall
```

`print_int` riceve il valore intero in `$a0`, quindi il parametro e' passato per valore.

### `print_string`

```mips
li $v0, 4
la $a0, stringa
syscall
```

`print_string` riceve in `$a0` l'indirizzo della stringa, quindi il parametro e' passato per indirizzo.

## Esempio: stampare stringa e numero

```mips
.data
str:    .asciiz "La risposta e' "
numero: .word 5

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

Nota: nel PDF compare un refuso tipo `0(4t0)`. Nella KB si usa la forma corretta `0($t0)`.

