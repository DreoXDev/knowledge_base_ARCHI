# Segmenti `.data` e `.text`, label e direttive

Fonte: `Esercitazione3-ASM.pdf`, esercizio 2 ed esercizi successivi. Affidabilita: alta, con refuso segnalato sull'indirizzo `0x1001000`.

## `.data`

Contiene dati statici del programma.

```mips
.data
numeri: .word 1, 2, 3
risultato: .word 0
msg1: .asciiz "Esecuzione Main...\n"
```

## `.text`

Contiene istruzioni eseguibili.

```mips
.text
main:
    ...
```

## `.word`

Riserva e inizializza word da 32 bit.

```mips
numeri: .word 1, 2, 3
```

Se `numeri` parte da un certo indirizzo, i valori sono a offset:

```text
numeri[0] -> offset 0
numeri[1] -> offset 4
numeri[2] -> offset 8
```

## `.asciiz`

Riserva una stringa terminata da carattere nullo.

Viene usata con syscall di stampa stringa.

## Label

Una label rappresenta un indirizzo.

```mips
numeri:
```

La label `numeri` e' l'indirizzo del primo valore.

## Differenza tra `lw` e `la`

```mips
lw $t0, numeri
```

carica in `$t0` il contenuto della word all'indirizzo `numeri`.

```mips
la $t1, numeri
```

carica in `$t1` l'indirizzo associato alla label `numeri`.

Quindi, con:

```mips
.data 0x10010000
numeri: .word 1, 2, 3
```

si ottiene:

```text
$t0 = 1
$t1 = 0x10010000
```

e:

```mips
lw $t2, 8($t1)
```

carica il terzo elemento:

```text
$t2 = 3
```

## Nota sul refuso della slide

Nella soluzione dell'esercizio 2 compare `0x1001000`, ma la direttiva e':

```mips
.data 0x10010000
```

L'indirizzo coerente della label iniziale e' quindi `0x10010000`.

## Direttive dell'assemblatore

Fonte aggiuntiva: `Lezione4-ASM-2025.pdf`, slide 15-16.

Le direttive non corrispondono a istruzioni macchina.

Sono indicazioni date all'assembler per:

- associare etichette simboliche a indirizzi;
- allocare spazio per variabili;
- decidere in quali zone di memoria allocare istruzioni e dati.

### `.data <addr>`

Indica che cio' che segue va nel segmento dati, eventualmente a partire da `addr`.

```mips
.data 0x10010000
```

### `.byte b1, ..., bn`

Inizializza valori in byte successivi.

```mips
.byte 1, 2, 3
```

### `.word w1, ..., wn`

Inizializza valori in word successive.

```mips
.word 1, 2, 3
```

### `.text <addr>`

Indica che cio' che segue va nel segmento text, cioe' programma, eventualmente a partire da `addr`.

```mips
.text
```

### `.globl main`

Rende visibile il simbolo `main` all'esterno del modulo.

Nel PDF viene chiamato "meccanismo misterioso": non e' istruzione macchina, ma direttiva per assembler/linker.
