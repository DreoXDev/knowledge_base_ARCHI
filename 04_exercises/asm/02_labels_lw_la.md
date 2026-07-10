# Esercizio ASM - Label, `lw`, `la`

Fonte: `Esercitazione3-ASM.pdf`, esercizio 2. Affidabilita: alta, con refuso segnalato sull'indirizzo.

## Traccia

```mips
.data 0x10010000
numeri: .word 1, 2, 3

.text
lw $t0, numeri
la $t1, numeri
lw $t2, 8($t1)
```

## Soluzione

```text
$t0 = 1
$t1 = 0x10010000
$t2 = 3
```

## Spiegazione

- `numeri` e' l'indirizzo del primo valore.
- `lw $t0, numeri` carica il contenuto all'indirizzo `numeri`.
- `la $t1, numeri` carica l'indirizzo della label.
- `lw $t2, 8($t1)` legge 8 byte dopo `numeri`, cioe' il terzo elemento.

## Nota di verifica

Nel PDF compare:

```text
$t1 = 0x1001000
```

Dato:

```mips
.data 0x10010000
```

l'indirizzo corretto della label iniziale e':

```text
0x10010000
```

