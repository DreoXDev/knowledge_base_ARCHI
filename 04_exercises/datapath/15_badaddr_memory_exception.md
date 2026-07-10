# Esercizio - BadVAddr e accesso non allineato

Fonte: `Lezione6-Eccezioni-2025.pdf`.

## Testo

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

Il programma parte da `0x00400024` e `dato` si trova a `0x10010000`.

Domande:

1. quale istruzione genera eccezione?
2. cosa indica `Cause`?
3. quali valori hanno `EPC` e `BadVAddr`?

## Soluzione

L'istruzione che genera eccezione e':

```mips
lw $t2, 3($t0)
```

L'indirizzo effettivo e':

```text
0x10010000 + 3 = 0x10010003
```

Una `lw` deve accedere a un indirizzo allineato a 4 byte. `0x10010003` non e' allineato.

Quindi:

```text
BadVAddr = 0x10010003
Cause    = AdEL
```

`AdEL` e' il codice per address error in load o instruction fetch.

Se si conta `la` come singola istruzione, gli indirizzi sono:

```text
0x00400024  la $t0, dato
0x00400028  lw $t1, 0($t0)
0x0040002c  lw $t2, 3($t0)
```

Quindi:

```text
EPC = 0x0040002c
```

Nota: `la` e' una pseudoistruzione, quindi un simulatore puo' espanderla e mostrare un `EPC` diverso.

