# Esercizio - Overflow aritmetico ed EPC

Fonte: `Lezione6-Eccezioni-2025.pdf`.

## Testo

Dato il codice:

```mips
li $t0, 0x7fffffff
li $t1, 2
add $a0, $t0, $t1
li $v0, 1
syscall
jr $ra
```

Il programma parte da `0x00400028`.

Rispondi:

1. quale istruzione causa eccezione?
2. perche'?
3. quali valori assumono `PC`, `EPC`, `Cause`, `BadVAddr` nell'esempio della lezione?

## Soluzione

L'istruzione che causa eccezione e':

```mips
add $a0, $t0, $t1
```

Perche':

```text
0x7fffffff + 2
```

supera il massimo positivo rappresentabile in complemento a 2 su 32 bit.

Valori mostrati:

```text
PC       = 0x80000180
EPC      = 0x00400030
Cause    = 0x00000030
BadVAddr = 0x00000000
```

`PC` punta all'handler, `EPC` punta alla `add`, `Cause` codifica l'overflow e `BadVAddr` resta nullo perche' non c'e' errore di indirizzo.

