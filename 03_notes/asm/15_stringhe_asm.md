# Stringhe in Assembly MIPS

Fonte: `Lezione5-Procedure-2025.pdf`, slide 16-18. Affidabilita: alta.

## `.asciiz`

Una stringa dichiarata con `.asciiz` termina con il carattere nullo `\0`.

Esempio:

```mips
stringa: .asciiz "Hello World!"
```

La stringa `"Hello World!"` ha 12 caratteri visibili, ma occupa 13 byte perche' include il terminatore nullo.

## Calcolare la lunghezza di una stringa

Idea:

1. caricare l'indirizzo iniziale della stringa;
2. inizializzare un contatore a 0;
3. leggere un byte alla volta con `lb`;
4. confrontare il byte letto con `\0`;
5. se non e' `\0`, incrementare contatore e indirizzo;
6. se e' `\0`, terminare.

## Istruzione `lb`

```mips
lb $t7, 0($t0)
```

carica un byte dalla memoria.

Si usa per scorrere stringhe carattere per carattere.

## Regole operative

- usare `lb`, non `lw`;
- incrementare il puntatore di 1 byte, non di 4;
- la lunghezza della stringa non include il terminatore `\0`.

