# Esempio di overflow aritmetico

Fonte: `Lezione6-Eccezioni-2025.pdf`.

## Codice

```mips
li $t0, 0x7fffffff
li $t1, 2
add $a0, $t0, $t1
li $v0, 1
syscall
jr $ra
```

Il programma parte da:

```text
0x00400028
```

## Istruzione che causa eccezione

L'istruzione critica e':

```mips
add $a0, $t0, $t1
```

Il valore `0x7fffffff` e' il massimo positivo rappresentabile su 32 bit in complemento a 2. Aggiungere `2` produce overflow aritmetico.

## Valori dopo l'eccezione

La lezione mostra:

```text
PC       = 0x80000180
EPC      = 0x00400030
Cause    = 0x00000030
BadVAddr = 0x00000000
Status   = 0x3000ff12
HI       = 0x00000000
LO       = 0x00000000
```

## Interpretazione

- `PC = 0x80000180`: il controllo passa all'handler.
- `EPC = 0x00400030`: indirizzo dell'istruzione `add` che ha causato l'eccezione.
- `Cause = 0x00000030`: causa codificata come overflow aritmetico.
- `BadVAddr = 0x00000000`: non c'e' un indirizzo dati problematico, perche' il problema e' aritmetico.

## Messaggio del simulatore

Il messaggio "Exception occurred..." viene prodotto dal simulatore.

Non e' una stampa dell'handler, perche' l'handler non ha ancora iniziato a stampare nulla.

