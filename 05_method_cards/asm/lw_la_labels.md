# Method card - `lw`, `la` e label

Fonte: `Esercitazione3-ASM.pdf`, esercizio 2.

## Label

Una label rappresenta un indirizzo.

## `la`

```mips
la $t1, numeri
```

carica in `$t1` l'indirizzo della label `numeri`.

## `lw`

```mips
lw $t0, numeri
```

carica in `$t0` il contenuto della word all'indirizzo `numeri`.

## Accesso con offset

```mips
lw $t2, 8($t1)
```

legge la word all'indirizzo:

```text
$t1 + 8
```

Se l'array contiene word, offset 8 significa terzo elemento.

## Trappola

Con:

```mips
.data 0x10010000
numeri: .word 1, 2, 3
```

`la $t1, numeri` produce l'indirizzo `0x10010000`, mentre `lw $t0, numeri` produce il valore `1`.

## Esempio con `item`

Fonte aggiuntiva: `Lezione4-ASM-2025.pdf`, slide 16.

```mips
.data
item: .word 1

.text
.globl main

main:
    la $t0, item
    lw $t1, 0($t0)
```

Spiegazione:

- `item` e' una label associata all'indirizzo della word;
- `la $t0, item` mette l'indirizzo di `item` in `$t0`;
- `lw $t1, 0($t0)` legge il valore contenuto a quell'indirizzo;
- quindi `$t1 = 1`.
