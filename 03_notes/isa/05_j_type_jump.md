# Istruzioni J-type e jump

Fonte: `Lezione3-ISA3-2025.pdf`, slide 5. Affidabilita: alta.

## Formato J-type

| Campo | Bit | Significato |
|---|---:|---|
| opcode | 6 | codice operativo |
| address | 26 | jump word address |

Per l'istruzione `j`:

```text
opcode = 000010 = 0x02 = 2
```

## Perche l'indirizzo e' su 26 bit?

Le istruzioni MIPS sono allineate a word, quindi gli indirizzi delle istruzioni sono multipli di 4.

Conseguenza:

```text
i 2 bit meno significativi dell'indirizzo sono sempre 00
```

Nel campo `address` non si salvano direttamente tutti i 32 bit dell'indirizzo in byte, ma un indirizzo di word.

## Ricostruzione dell'indirizzo

Per costruire l'indirizzo effettivo:

```text
indirizzo_effettivo = { bit piu significativi del PC, address, 00 }
```

La lezione dice che i 4 bit piu significativi sono i 4 bit piu significativi del PC.

## Capacita di indirizzamento

Con 26 bit di campo address:

```text
2^26 word
```

Poiche ogni word e' lunga 4 byte:

```text
2^26 * 4 = 2^28 byte
```

Quindi con 26 bit si indirizzano $2^{28}$ byte di memoria programma oppure $2^{26}$ word.

## Esempio

Se il jump word address e':

```text
0000 0000 0000 0001 0000 1110 10
```

l'indirizzo caricato nel PC termina con:

```text
0000 0000 0000 0001 0000 1110 1000
```

perche si aggiungono due zeri a destra.

