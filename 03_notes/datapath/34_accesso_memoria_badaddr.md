# Accesso memoria non allineato e BadVAddr

Fonte: `Lezione6-Eccezioni-2025.pdf`.

## Codice dell'esercizio

```mips
.data
dato:
.word 42

.text
main:
la $t0, dato
lw $t1, 0($t0)
lw $t2, 3($t0)
jr $ra
```

Dati:

```text
programma: 0x00400024
dato:      0x10010000
```

## Istruzione che genera eccezione

```mips
lw $t2, 3($t0)
```

Se `$t0 = 0x10010000`, l'indirizzo effettivo e':

```text
0x10010000 + 3 = 0x10010003
```

Una `lw` carica una word, quindi richiede un indirizzo allineato a 4 byte.

`0x10010003` non e' multiplo di 4.

## Valori attesi

```text
BadVAddr = 0x10010003
Cause    = AdEL
```

`AdEL` significa address error exception per load o instruction fetch.

Se l'esercizio considera `la` come una singola istruzione, allora:

```text
EPC = 0x0040002c
```

## Nota su `la`

`la` e' una pseudoistruzione. Un simulatore puo' espanderla in piu' istruzioni reali.

Per questo, in una verifica con simulatore, l'indirizzo esatto in `EPC` puo' dipendere dall'espansione. Nel ragionamento teorico della slide si usa la sequenza compatta dell'esercizio.

